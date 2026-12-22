# Camelot

It is the 6th century.  Claim the throne as the valorous Arthur or dolorous Mordred.

## Format

* **100 unique cards** (no rarity) split into **two 50-card decks**
* **10-card starting hand** (JRUCS standard)
* **Deck composition (each 50-card deck):**
  * **16 Realms** *(Object)* — Arthurian locations that tap to create `✠` or `☾`
  * **19 Creatures** *(Object)* — Knights, monarchs, sorcerers, and monsters
  * **4 Relics** *(Object)* — Legendary artifacts and arms
  * **11 Spells** *(Event)* — One-time oaths, quests, ambushes, and curses

---

## Elements: Valorous (`✠`) vs. Dolorous (`☾`)

| Element | Symbol | Core Tension |
| :--- | :---: | :--- |
| **Valorous** | `✠` | Fellowship, Order, Endurance — wants a long, honorable battle of formations and relics |
| **Dolorous** | `☾` | Ambition, Treachery, Doom — wants a dirty, fast war of ambushes, sabotage, and doom |

### Valorous (`✠`) — *Fellowship, Order, Endurance*
* **Identity:** The ideal of Camelot and the Pentecostal Oath—kingship, sworn brotherhood, sacred quests, and grace under trial. Even when outnumbered, Valorous wins by holding the line together.
* **Playstyle:**
  * **Board Synergy & Lords:** Knights strengthen one another (*King Arthur Pendragon*, *The Round Table*, *Sir Kay*, *Code of Chivalry*, *Stand of the Round Table*).
  * **Defense & Persistence:** *"Doesn't tap while attacking"* (*Arthur*, *Galahad*, *Bors*), damage prevention (*Scabbard of Excalibur*, *Abbey Hospitaller*, *Intervention of the Grail*), healing (*Isle of Avalon*, *Healing of Avalon*), and *Range* (*Camelot Longbowman*).
  * **Clean Answers & Tutors:** Precision removal (*Banish to the Wilderness*, *Shatter Enchantment*, *Judgment of the High King*) and relic/legend searching (*Lady of the Lake*, *Pull the Sword from the Stone*).
  * **Win Condition:** Stabilize against early ambushes, assemble a strengthened Knight formation or a Legendary Relic (*Excalibur*, *The Holy Grail*), and outlast Dolorous in a fair fight.
  * **Weakness:** Relies on keeping its pieces alive together; vulnerable to hand disruption, direct life loss, and sweepers that break the fellowship.

### Dolorous (`☾`) — *Ambition, Treachery, Doom*
* **Identity:** Everything that unravels Camelot from without and within—Mordred’s usurpation, Morgan le Fay’s dark sorcery, blood feuds, cursed wounds, and monsters of the Waste Land. Power taken at any price.
* **Playstyle:**
  * **Burst, Pressure & Overflow:** Fast resource generation (*Dark Ritual of Tintagel*), aggressive attackers (*Saxon Raider*, *Sir Breuse Saunce Pité*), and brutal **Overflow** threats (*The Green Knight*, *The Questing Beast*, *Giant of Mont St. Michel*).
  * **Direct Removal & Burn:** Unfair kills (*Treachery in the Dark*, *Poisoned Apple*, *Serpent of Camlann*), Relic sabotage (*Stolen Scabbard*), and direct damage (*Morgan le Fay*, *Curse of the Dolorous Stroke*, *Mantle of Flame*, *Black Spear of Mordred*).
  * **Disruption & Attrition:** Hand attack (*Whisper of Treason*, *Shadow of Brocéliande*, *Castle of Sir Tarquin*, *Sir Agravaine*), graveyard recursion (*Raise the Fallen of Camlann*, *Chapel Perilous*), and self-healing bruisers (*The Green Knight*).
  * **Win Condition:** Punish Valorous before the Round Table forms—pick off key Knights, strip cards from their 10-card hand, and close the game with Overflow monsters or direct life drain.
  * **Weakness:** Pays its own life for power (*Camlann Field*, *Sir Agravaine*, *Raise the Fallen*, *Battle of Camlann*), and can run out of steam if Valorous stabilizes with healing and Relics.

---

## Repository Contents

* `valorous/` & `dolorous/` — 100 JRUCS YAML card specs organized by element and type (`realm/`, `creature/`, `relic/`, `spell/`) with the c. 1250 Morgan Picture Bible art prompt template
* `cards/` — 100-card set CSVs (`camelot-100.csv`, `deck-1-valorous.csv`, `deck-2-dolorous.csv`)
* `art-prototypes/` — Tarot-sized prototype cards across all 4 card types (Creature, Realm, Relic, Spell)
* `art-references/` — Public domain 13th–15th century medieval art references (including the c. 1250 Morgan Picture Bible and c. 1400 *King Arthur* Tapestry)
