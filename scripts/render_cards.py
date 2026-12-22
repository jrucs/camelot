#!/usr/bin/env python3
import concurrent.futures
import glob
import os
import re
import subprocess
import sys
import time

REPO = "/Users/ben/antigravity/camelot"
GEMINI_BIN = "/Users/ben/.local/bin/gemini-api"
MORGAN_REF = os.path.join(REPO, "sources/art/flat-medieval/04-morgan-bible-c1250.jpg")
BLACK_HOURS_REF = os.path.join(REPO, "sources/art/flat-medieval/06-black-hours-c1475.jpg")

# Already finalized prototypes (skip unless --force)
SKIP_EXISTING = {
    "valorous/creature/King Arthur Pendragon.jpg",
    "valorous/realm/Camelot, Seat of Kings.jpg",
    "valorous/relic/Excalibur, Blade of Britain.jpg",
    "dolorous/creature/Mordred the Usurper.jpg",
}

def parse_card_yaml(path):
    """Lightweight parser for our deterministic JRUCS card YAML files."""
    text = open(path, encoding="utf-8").read()
    def get_scalar(key):
        m = re.search(rf"^  {key}:\s*(.+)$", text, re.M)
        if not m:
            return ""
        v = m.group(1).strip()
        if v.startswith('"') and v.endswith('"'):
            v = v[1:-1].replace('\\"', '"').replace("\\\\", "\\")
        return v

    def get_list(key):
        m = re.search(rf"^  {key}:\n((?:    - .+\n?)+)", text, re.M)
        if not m:
            return []
        items = []
        for line in m.group(1).splitlines():
            v = line.strip()[2:].strip()
            if v.startswith('"') and v.endswith('"'):
                v = v[1:-1].replace('\\"', '"').replace("\\\\", "\\")
            items.append(v)
        return items

    return {
        "id": get_scalar("id"),
        "name": get_scalar("name"),
        "element": get_scalar("element"),
        "type": get_scalar("type"),
        "cost": get_scalar("cost"),
        "combat": get_scalar("combat"),
        "text": get_list("text"),
        "prompt": get_list("prompt"),
    }

def build_prompt(card):
    name = card["name"]
    element = card["element"]
    ctype = card["type"]
    cost = card["cost"]
    combat = card["combat"]
    text_lines = card["text"]
    initial = name[0].upper()

    # Extract miniature scene from prompt list
    scene = ""
    for p in card["prompt"]:
        if p.startswith("Miniature scene:"):
            scene = p.replace("Miniature scene:", "").strip()
            break

    if len(text_lines) >= 2:
        rules_line, flavor_line = text_lines[0], text_lines[1]
    else:
        rules_line, flavor_line = "", text_lines[0] if text_lines else ""

    type_footer = f"{ctype} — {combat}" if ctype == "Creature" and combat else ctype
    cost_footer = "Bottom left: leave blank (no cost for a Realm)." if not cost else f"Bottom left: {cost}."
    text_block = f"Rules line: {rules_line} Italicized flavor line: {flavor_line}" if rules_line else f"Italicized flavor line: {flavor_line}"

    if element == "Valorous":
        return (
            f"Create a vertical 9:16 Tarot-sized trading card modeled strictly on the attached c. 1250 Morgan Picture Bible leaf. "
            f"Worn, organic speckled cream sheepskin vellum parchment, flat opaque mineral tempera pigments "
            f"(lapis ultramarine blue, vermilion, verdigris green, ochre yellow, bone white) and worn burnished gold-leaf sky, "
            f"bold uneven hand-drawn quill ink outlines, archaic naive 13th-century medieval faces, chainmail hauberks where armored figures appear, "
            f"ZERO 3D shading or modern glossy fantasy polish. "
            f"Upper left in dark hand-inked gothic textura calligraphy with a small worn gold-and-lapis illuminated initial {initial}: {name}. "
            f"Central tall arched miniature framed by flat chevron-patterned lapis and vermilion borders with tiny gothic battlements and turrets: {scene} "
            f"Lower text area directly on the worn cream vellum with faint red/brown hand-drawn ruling lines and crisp dark calligraphy: {text_block} "
            f"{cost_footer} Bottom right in dark gothic calligraphy: {type_footer}. "
            f"Thin hand-drawn dark ink outer border. Spell every word accurately and legibly."
        )
    else:
        return (
            f"Create a vertical 9:16 Tarot-sized trading card combining the flat 13th-century archaic figure drawing of the first reference "
            f"(c. 1250 Morgan Picture Bible) painted onto the worn soot-black charcoal-dyed vellum of the second reference (c. 1475 Black Hours). "
            f"Flat opaque medieval pigments (madder crimson, bone white, deep midnight lapis blue, verdigris, tarnished silver and gold leaf) glowing off the soot-black vellum, "
            f"bold uneven hand-drawn quill ink outlines, archaic naive medieval faces, ZERO 3D shading or modern glossy polish. "
            f"Upper left in pale silver-white gothic textura calligraphy with a small crimson-and-silver illuminated initial {initial}: {name}. "
            f"Central tall arched miniature framed by flat chevron-patterned dark-indigo and crimson borders with tiny gothic battlements and turrets: {scene} "
            f"Lower text area directly on the soot-black dyed vellum with faint tarnished-silver ruling lines and crisp pale silver-white calligraphy: {text_block} "
            f"{cost_footer} Bottom right in pale silver-white gothic calligraphy: {type_footer}. "
            f"Thin tarnished-silver and crimson outer border. Spell every word accurately and legibly."
        )

def render_one(yaml_path, force=False):
    rel_jpg = os.path.relpath(yaml_path, REPO).replace(".yaml", ".jpg")
    out_jpg = os.path.join(REPO, rel_jpg)

    if not force and os.path.exists(out_jpg) and rel_jpg in SKIP_EXISTING:
        return ("SKIP", rel_jpg, "finalized prototype")
    # Also skip already-rendered files on resume (except Curse of the Dolorous Stroke which needs Black Hours re-render)
    if not force and os.path.exists(out_jpg) and rel_jpg != "dolorous/spell/Curse of the Dolorous Stroke.jpg":
        return ("SKIP", rel_jpg, "already exists")

    card = parse_card_yaml(yaml_path)
    prompt = build_prompt(card)

    cmd = [
        GEMINI_BIN, "image",
        "-m", "gemini-nano-banana-2.1",
        "--image-size", "2K",
        "--aspect-ratio", "9:16",
        "--output-mime-type", "image/jpeg",
        "-i", MORGAN_REF,
    ]
    if card["element"] == "Dolorous":
        cmd += ["-i", BLACK_HOURS_REF]
    cmd += ["--out", out_jpg, prompt]

    last_err = ""
    for attempt in range(1, 4):
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
            if proc.returncode == 0 and os.path.exists(out_jpg) and os.path.getsize(out_jpg) > 50000:
                return ("OK", rel_jpg, f"{os.path.getsize(out_jpg)//1024} KB")
            last_err = (proc.stderr or proc.stdout).strip()[:200]
        except Exception as e:
            last_err = str(e)
        time.sleep(attempt * 3)
    return ("FAIL", rel_jpg, last_err)

def main():
    yamls = sorted(glob.glob(os.path.join(REPO, "valorous/*/*.yaml")) + glob.glob(os.path.join(REPO, "dolorous/*/*.yaml")))
    # Put Curse of the Dolorous Stroke first so we re-render it on Black Hours right away
    curse = os.path.join(REPO, "dolorous/spell/Curse of the Dolorous Stroke.yaml")
    if curse in yamls:
        yamls.remove(curse)
        yamls.insert(0, curse)

    print(f"Found {len(yamls)} card YAML files. Starting 4-worker 2K batch render...", flush=True)
    ok_cnt = skip_cnt = fail_cnt = 0
    failed = []
    t0 = time.time()

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(render_one, y): y for y in yamls}
        for i, fut in enumerate(concurrent.futures.as_completed(futs), start=1):
            status, rel, info = fut.result()
            if status == "OK":
                ok_cnt += 1
            elif status == "SKIP":
                skip_cnt += 1
            else:
                fail_cnt += 1
                failed.append((rel, info))
            print(f"[{i:03d}/{len(yamls)}] {status:4s} {rel} ({info})", flush=True)

    elapsed = int(time.time() - t0)
    print(f"\nDONE in {elapsed}s — OK: {ok_cnt}, SKIP: {skip_cnt}, FAIL: {fail_cnt}", flush=True)
    if failed:
        print("Failed cards:", flush=True)
        for rel, err in failed:
            print(f"  - {rel}: {err}", flush=True)
        sys.exit(1)

if __name__ == "__main__":
    main()
