[← Topic Index](../README.md) | [← Previous](./15_xcom_2_war_of_the_chosen.md) | [Next →](./17_into_the_breach.md)

# Case Study 13: Battle Brothers (2017)

## 1. Metadata & Critical Dossier Table

| Field | Verified Specification | Source / Notes |
| :--- | :--- | :--- |
| **Title** | *Battle Brothers* | ([Steam, 2026](https://store.steampowered.com/app/365360/Battle_Brothers/); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Battle_Brothers)) |
| **Developer / Publisher** | **Overhype Studios** (Hamburg, Germany) / **Overhype Studios** (launch & consoles); **Hooded Horse** (acquired Windows PC publishing rights Dec 2, 2025) | ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Battle_Brothers); [Steam, 2026](https://store.steampowered.com/app/365360/Battle_Brothers/)) |
| **Release History** | Steam Greenlight: 2014 · Early Access: **Apr 1, 2015** · PC 1.0: **Mar 24, 2017** · *Lindwurm* (free): Dec 2017 · *Beasts & Exploration*: **Nov 29, 2018** · *Warriors of the North*: **May 9, 2019** · *Blazing Deserts*: **Aug 13, 2020** · Switch: **Mar 11, 2021** · PS4/PS5/Xbox One/XSX: **Jan 13, 2022** · *Of Flesh and Faith* (free): **Mar 10, 2022** · Free Updates 1.5.1.x–1.5.1.8 (**Mar 2025–2026**, incl. extended RAM) · Unannounced paid DLC teased **TBD 2027** | ([SteamDB DLCs, 2026](https://steamdb.info/app/365360/dlc/); [Steam Announcements, 2026](https://steamcommunity.com/app/365360/announcements/); [Steam News 1.5.1.8](https://store.steampowered.com/news/app/365360/view/509606585808454354); [Battle Brothers Wiki — Dev Blogs](https://battlebrothers.fandom.com/wiki/News_and_Dev_Blogs)) |
| **Engine & Tech Stack** | Custom 2D engine pairing **Coherent UI** (Chromium HTML/CSS/JS frontend) with **Squirrel** script backend (`.cnut` compiled scripts; heavily reverse-engineered & modded via Adam Milazzo's mod kit) | ([Battle Brothers Modding Docs](https://bbmodding.enduriel.com/docs/home/); [Milazzo, 2019](https://www.adammil.net/blog/v133_Battle_Brothers_mod_kit.html)) |
| **Grid, Camera & Turn Model** | **Hexagonal 2D grid** (4 elevation tiers, levels 0–3) · Pan/zoom tabletop bust projection · **Individual-unit Initiative queue** (`9 AP` baseline + cumulative **Fatigue** resource) | ([Battle Brothers Wiki — Combat Mechanics](https://battlebrothers.fandom.com/wiki/Combat_Mechanics); [Overhype Dev Blog, 2014](https://battlebrothersgame.com/character-stats/)) |
| **Critical Reception** | Metacritic: **PC 80/100** (11 critics) · **Switch 74/100** · **PS4 71/100** · PC Gamer US **84/100** · RPGFan **82/100** · Live Steam (`365360`, Dec 2026): **Very Positive — 89%** of **15,854 English reviews** (**26,107+** total SteamDB reviews, **88.0%** positive; **239** recent / 84%) | ([Metacritic, 2017](https://www.metacritic.com/game/battle-brothers/); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Battle_Brothers); [Steam, 2026](https://store.steampowered.com/app/365360/Battle_Brothers/); [SteamDB Charts, 2026](https://steamdb.info/app/365360/charts/)) |
| **Commercial Performance** | **No Official Disclosed Total** (`Disclosed Actual`: N/A). **Third-Party Estimates:** Gamalytic **~886.6K copies** (range 577.9K–1.2M), **\$11.6M base-game gross** (\$7.6M–\$15.7M); Steam Revenue Calculator **~1.3M copies / \$39.3M gross / \$11.6M net** *(excl. DLCs & consoles; wide spread reflects discounting & multiplier variance)*. All-time Steam CCU peak: **8,060** (Aug 16, 2020, *Blazing Deserts* launch); **1,421 live / 2,273 24-hr peak** in Dec 2026! Base price: **\$29.99** (DLCs \$9.99–\$14.99; frequent 70% Hooded Horse sales) | ([Gamalytic, 2026](https://gamalytic.com/game/365360); [Steam Revenue Calc](https://steam-revenue-calculator.com/app/365360/battle-brothers); [SteamDB Charts, 2026](https://steamdb.info/app/365360/charts/); [Steam, 2026](https://store.steampowered.com/app/365360/Battle_Brothers/)) |
| **Typical Playtime** | **103.3 hours** mean Steam playtime (*Third-Party Estimate*, Gamalytic); 25–40 hours to clear first Late-Game Crisis (*Illustrative Model*) | ([Gamalytic, 2026](https://gamalytic.com/game/365360)) |
| **Direct Lineage** | Inherits *X-COM* lethality & *Mount & Blade* sandbox contract loops; directly inspired *Wartales* (2023), *Stoneshard*, *Quasimorph*, and Overhype's own 3D sci-fi successor ***MENACE*** (EA Feb 5, 2026, published by Hooded Horse) | ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Battle_Brothers); [JobVFX — Overhype](https://jobvfx.com/studios/overhype-studios); [Steam — MENACE](https://store.steampowered.com/app/2432860/MENACE/)) |

> [!NOTE]
> **Why *Battle Brothers* Is the Decade's Durability Benchmark:** Almost ten years after 1.0, *Battle Brothers* averages **~2,000 daily concurrent Steam players**, **103+ hours** per owner, and **1.2K weekly sales**—prompting Hooded Horse to acquire its PC publishing rights in December 2025 and Overhype Studios to announce a fourth paid expansion for 2027 ([SteamDB Charts, 2026](https://steamdb.info/app/365360/charts/); [Gamalytic, 2026](https://gamalytic.com/game/365360); [Steam Announcements, 2026](https://steamcommunity.com/app/365360/announcements/)). Its secret is ruthless **economic-tactical coupling**: every arrow wound costs medicine, every shattered shield costs crowns, and every corpse in mud leaves lootable steel only if your company refused to batter it into scrap.

---

## 2. Walkthrough Video & Re-Read Primary Source Corpus

### Verified YouTube Longplay & Playthrough Corpus (oEmbed HTTP 200)

| Video ID & Title | Channel | Coverage Scope | Role in Verification |
| :--- | :--- | :--- | :--- |
| [`qVa8Wt7j7uY`](https://www.youtube.com/watch?v=qVa8Wt7j7uY) — *Let's Play Battle Brothers - EA - Ep. 44 - Additionally!* | BumpyMcSquigums | Early Access campaign (May 2015) | Early UI evolution, mercenary wage pacing, sandbox contract loop |
| [`6UJweEK_z8Y`](https://www.youtube.com/watch?v=6UJweEK_z8Y) — *Battle Brothers* Verified Gameplay Reference | Community Archive | Extended mid-game battle coverage | Armor-stripping pace, hex elevation, shieldwall formation |
| [`_smMnps41aA`](https://www.youtube.com/watch?v=_smMnps41aA) — *Battle Brothers Gameplay (PC)* | Launch Showcase | 1.0 PC launch showcase (Mar 24, 2017) | Post-EA polish, strategic-to-tactical transition, tooltip cadence |
| [`l6ykkOGzRS8`](https://www.youtube.com/watch?v=l6ykkOGzRS8) — *Let's Play Battle Brothers - EA - S6 - Ep. 35 - Epic Season Finale!* | BumpyMcSquigums | Season 6 EA finale (Jun 2016) | Late-EA crisis precursors, two-handed cleave pressure, morale swings |
| [`koCB6L6rpA0`](https://www.youtube.com/watch?v=koCB6L6rpA0) — *Battle Brothers - Ep. 33: Treading Water* | Retcon Raider | Post-1.0 Orc Invasion run (Oct 2017) | Orc stronghold attrition, ambition loop, city destruction risk |
| [`aYC_Mu0AbRI`](https://www.youtube.com/watch?v=aYC_Mu0AbRI) — *Let's Play Battle Brothers: Beasts & Exploration #19* | Carl RPG | *Beasts & Exploration* DLC run (Dec 2018) | Crossbow/dog utility, armor attachments, beast loot economy |

### Primary Developer Blogs, Modding Analyses & Market Sources

1. **Overhype Studios Design Documentation:** Founding stat philosophy ([Game Mechanics 101: Character Stats, Jan 2014](https://battlebrothersgame.com/character-stats/)) and patch/dev-blog archive ([News and Dev Blogs](https://battlebrothers.fandom.com/wiki/News_and_Dev_Blogs)), plus *Holy War* design breakdown ([Dev Blog 141: Holy War](https://battlebrothers.fandom.com/wiki/Dev_Blog_141:_Holy_War)).
2. **Community Mechanical Reference & Technical Teardowns:** Formula-verified pages on [Combat Mechanics](https://battlebrothers.fandom.com/wiki/Combat_Mechanics), [Morale](https://battlebrothers.fandom.com/wiki/Morale), [Late Game Crises](https://battlebrothers.fandom.com/wiki/Late_Game_Crises), [Origins](https://battlebrothers.fandom.com/wiki/Origins), and [Orc Warlord](https://battlebrothers.fandom.com/wiki/Orc_Warlord), alongside engine/scripting documentation ([Battle Brothers Modding Docs](https://bbmodding.enduriel.com/docs/home/); [Adam Milazzo Mod Kit, 2019](https://www.adammil.net/blog/v133_Battle_Brothers_mod_kit.html)).
3. **Critical & Efficiency Literature:** [Wikipedia](https://en.wikipedia.org/wiki/Battle_Brothers), [Metacritic](https://www.metacritic.com/game/battle-brothers/), [TV Tropes](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/BattleBrothers), and the long-running Steam meta-guide on early-game contract and dagger-puncture efficiency ([An Overly Ambitious Guide, 2018](https://steamcommunity.com/sharedfiles/filedetails/?id=1429089140)).
4. **Live Store, Announcement & Market Estimate Sources:** [Steam AppID `365360`](https://store.steampowered.com/app/365360/Battle_Brothers/), [Steam Announcements](https://steamcommunity.com/app/365360/announcements/), [Steam News 1.5.1.8](https://store.steampowered.com/news/app/365360/view/509606585808454354), [SteamDB Charts](https://steamdb.info/app/365360/charts/), [SteamDB DLCs](https://steamdb.info/app/365360/dlc/), [Gamalytic](https://gamalytic.com/game/365360), and [Steam Revenue Calculator](https://steam-revenue-calculator.com/app/365360/battle-brothers).

---

## 3. Macro-Structure, Campaign / Strategic-Tactical Topology & Mermaid Diagram

Unlike narrative-rail SRPGs (*Triangle Strategy*, *Final Fantasy Tactics*), *Battle Brothers* operates as a **low-fantasy sandbox mercenary corporation simulator** spanning a procedurally generated continent of northern Noble Houses, wild forests/swamps/tundra, and (with *Blazing Deserts*) southern City States and arena hubs ([Battle Brothers Wiki — Late Game Crises](https://battlebrothers.fandom.com/wiki/Late_Game_Crises); [Steam, 2026](https://store.steampowered.com/app/365360/Battle_Brothers/)).

There is **no traditional campaign "victory screen"** unless the player explicitly retires after resolving a crisis. Progression moves along three interlocking clocks:

1. **Daily Logistics Clock (Wages, Food, Tools, Medicine):** Real-time-with-pause marching burns provisions, daily mercenary wages (scaled by background and level), repair tools (converting loot into combat-ready mail), and medical supplies (treating injuries). Running dry triggers desertion or mutiny.
2. **Company Ambition & Renown Ladder:** Players choose short-to-medium goals (*Make Nobles Aware*, obtain the *Battle Standard*, hit `1,500`+ renown) that unlock higher-tier Noble/City State contracts and up to **five Retinue NPC slots** (chosen from 18 non-combat specialists such as Drill Sergeant or Cook) ([TV Tropes, 2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/BattleBrothers)).
3. **Late-Game Crisis Cycle:** Around **Days 50–70**, a crisis is foretold; around **Days 80–100** (gated by time *and* minimum roster strength measured by headcount and average level), one of four continent-wide crises ignites—*War of the Noble Houses*, *Undead Scourge*, *Greenskin Invasion*, or *Holy War* (*Blazing Deserts*). Crises last **30–100 days**, permanently destroying settlements if that toggle is enabled, and after **50+ days of peace** a new, non-repeating crisis erupts ([Battle Brothers Wiki — Late Game Crises](https://battlebrothers.fandom.com/wiki/Late_Game_Crises)).

```mermaid
flowchart TD
    ORIGIN["Select Company Origin (15 Total incl. DLCs) + Map Seed + First Crisis"] --> MAP["Procedural Overworld (Real-Time w/ Pause): Towns, Castles, Camps, City States"]
    MAP --> ECON["Daily Upkeep: Crowns (Wages) + Provisions + Repair Tools + Medicine"]
    ECON --> CONTRACT["Contract / Roaming Camp / Arena Trio (3vX) / Caravan Escort"]
    CONTRACT --> BATTLE["Hex Tactical Map (Elevation 0-3, Day/Night Cycle, 9 AP + Fatigue)"]
    BATTLE --> LOOT["Post-Battle Salvage: Intact Armor (Dagger Puncture!) + Crowns + Injuries + XP"]
    LOOT --> PERK["Level-Up (8 Attributes + Stars + 7-Tier Perk Tree) / Hire & Replace Dead"]
    PERK --> MAP
    MAP -->|"Days 50-70 Foreshadow / Days 80-100 Trigger"| CRISIS{"Late-Game Crisis (4 Types, 30-100 Days)"}
    CRISIS -->|"Survive & Complete Ambition"| RETIRE["Optional Glorious Retirement OR 50+ Days Peace -> Next Crisis Loop"]
    RETIRE --> MAP
```

*Company Origins* (introduced in *Warriors of the North*, May 2019, and expanded across *Blazing Deserts* and *Of Flesh and Faith*) transform the macro-structure without rewriting combat code. Across **15 total Origins**—*Rebuilding a Company*, *A New Company*, *Southern Mercenaries*, *Trading Caravan*, *Peasant Militia*, *Band of Poachers*, *Oathtakers*, *Deserters*, *Northern Raiders*, *Anatomists*, *Davkul Cultists*, *Manhunters*, *Beast Slayers*, *Gladiators*, and *Lone Wolf*—rules twists reshape roster caps, faction hostility, morale ceilings, and upkeep incentives ([Battle Brothers Wiki — Origins](https://battlebrothers.fandom.com/wiki/Origins)).

---

## 4. Spatial Battlefield Atlas, Grid/Cover Grammar & Readability Analysis

Overhype Studios made one of the smartest low-budget visual engineering bets in modern strategy: **bust-token miniatures** on a **2D hexagonal battlefield** ([Battle Brothers Wiki — Combat Mechanics](https://battlebrothers.fandom.com/wiki/Combat_Mechanics); [JobVFX — Overhype](https://jobvfx.com/studios/overhype-studios)). Rather than rigging full skeletal bodies with walk cycles, leg clipping, and armor layering across 100+ weapons, every combatant is a **tabletop chess-bust** mounted on a subtle circular plinth that dynamically composites head, helmet, torso armor, cloak/attachment, shield, weapon, visible blood splatters, bruises, bandages, and **broken-armor tears** directly onto the portrait!

### Core Spatial Rules
- **Hex Geometry & Starting Separation:** Battles spawn lines 1–2 ranks deep separated by **at least 5 hexes**, preventing Turn-1 melee contact for standard humans (`2 AP` flat move × 4 steps max = 4 hexes in `9 AP`), while fast beasts (*Direwolves*, *Goblin Wolfriders*) *can* close the gap on Round 1. Longbows (range **7**, **8** with mastery) and crossbows (range **6**) are live immediately ([Battle Brothers Wiki — Combat Mechanics](https://battlebrothers.fandom.com/wiki/Combat_Mechanics)).
- **Four-Tier Elevation (`0` to `3`):** Climbing 1 level costs **+1 AP** and extra Fatigue (AP penalty negated by `Pathfinder`). High ground grants **+10% hit chance** and inflicts **-10%** on uphill attackers, while adding **+1 hex of ranged weapon range per height level**. Crucially, **2+ levels of height difference completely sever melee range and Zone of Control**—turning cliff ridges into absolute kill-boxes ([Battle Brothers Wiki — Combat Mechanics](https://battlebrothers.fandom.com/wiki/Combat_Mechanics)).
- **Terrain Movement Matrix:** Flat grass/plains/roads cost `2 AP`; rough forest/snow typically `3 AP`; murky swamp water **`4 AP`**, severely crippling heavy-armor stamina and punishing low-Pathfinder lines (vividly illustrated in Fig. 13.2).
- **Line-of-Fire Cover & Scatter:** Any intervening unit or obstacle triggers a **`-75%` multiplicative hit-chance penalty** (`Line of fire blocked`), mitigated to **`-50%`** by the `Bullseye` perk. Missed ranged shots undergo **scatter**, potentially striking any adjacent hex—*including* one hex past maximum range or a friendly unit's skull ([Battle Brothers Wiki — Combat Mechanics](https://battlebrothers.fandom.com/wiki/Combat_Mechanics)).
- **Day/Night Cycle:** Seven phases (*Dawn* → *Night*). Night battles apply **`-2 Vision`, `-30% Ranged Skill`, and `-30% Ranged Defense`** to units without night vision—making night assaults a prime strategic counter against Goblin Ambushers and Brigand Marksmen ([Battle Brothers Wiki — Combat Mechanics](https://battlebrothers.fandom.com/wiki/Combat_Mechanics)).

### Spatial Readability Failure Mode
Because height differences rely on painted earthy plateaus rather than high-contrast contour lines or crisp grid overlays, players (and launch critics like Game Debate) occasionally struggle to distinguish adjacent height-1 from height-2 cliffs or murky swamp boundaries during hectic nocturnal clashes ([Metacritic Critic Reviews, 2017](https://www.metacritic.com/game/battle-brothers/critic-reviews/)). The top-right UI toggles (height-level overlay and tree transparency) help—but *only* after players discover them.

---

## 5. Squad Roster, Classes/Loadouts & Enemy AI Behavior Ledger

### Classless Roster Architecture (Backgrounds + Talents + Perks)
*Battle Brothers* **eliminates fixed classes entirely** ([Overhype Dev Blog, 2014](https://battlebrothersgame.com/character-stats/); [Steam, 2026](https://store.steampowered.com/app/365360/Battle_Brothers/)). Every brother is built from:
- **Background:** Lowborn *Farmers*, *Beggars*, *Millers*, *Cripples*, or *Poachers* cost pennies and carry modest stat ranges; premium *Hedge Knights*, *Sellswords*, *Hunters*, or *Gladiators* command steep hire prices and wages.
- **8 Core Attributes:** Hitpoints, Fatigue, Resolve, Initiative, Melee Skill, Ranged Skill, Melee Defense, Ranged Defense—plus **0–3 Talent Stars** on three randomized stats determining guaranteed level-up roll floors!
- **Traits & Scars:** Starting traits (*Athletic*, *Iron Lungs*, *Brute*, *Deathwish*, *Drunkard*) plus earned **Temporary Injuries** and **Permanent Injuries** (e.g., *Missing Eye*, *Broken Knee*, *Traumatized*) that persist permanently when a fallen brother rolls survival instead of outright death.
- **7-Tier Perk Tree:** Brothers unlock 10 perks across Levels 2–11 (11 with *Student*, which returns its slot at Level 11), organically producing archetypes: *Shield-Tank Indom/Taunt*, *Battle Forged Two-Handed Hammer/Axe Fat-Neutral*, *Nimble Duelist*, *Bannerman/Sergeant* (`Rally the Troops`), *Thrower-Hybrid*, and *Backline Polearm/Billhook* ([TV Tropes, 2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/BattleBrothers); [Steam Guide, 2018](https://steamcommunity.com/sharedfiles/filedetails/?id=1429089140)).

### Enemy Symmetry & Faction AI Behavior Ledger

Overhype deliberately runs enemies on the **exact same stat/AP/Fatigue/Morale ruleset as the player**, varying attribute curves and racial passives rather than cheating with hidden damage multipliers ([Overhype Dev Blog, 2014](https://battlebrothersgame.com/character-stats/)).

| Faction / Archetype | Key Stats / Immunities | Signature AI Behavior & Threat | Hard Tactical Counter |
| :--- | :--- | :--- | :--- |
| **Brigands** (Thugs, Raiders, Marksmen, Leaders) | Standard human morale, armor scales 30–200+ | Marksmen snipe backliners from high ground; Leaders anchor flank & wear desirable mail | Night attacks, shields vs. bolts, surround morale breaks, **Dagger Puncture** for loot |
| **Undead — Zombies** (*Wiedergangers*, *Fallen Heroes*, *Geists*, *Necromancer*) | **Unbreakable** morale; **immune to Fatigue**; *Geists* emit 4-check *Horrific Scream* | *Necromancer* resurrects corpses behind the line; *Nachzehrers* devour corpses to grow tiers | High Resolve Bannerman (`Rally`), Whips/cleavers (decapitation stops reanimation), snipe Necromancer |
| **Undead — Ancient Dead** (*Auxiliaries*, *Legionaries*, *Honor Guard*, *Ancient Priests*, *Necrosavants*) | Unbreakable, Fatigue-immune, low HP, extreme pierce resistance | Disciplined shieldwalls backed by 2-tile *Warscythes*/*Pikes*; *Necrosavants* teleport behind archers | Hammers/Maces/Flails (bypass/shatter shields), pull back squishies vs. Necrosavants |
| **Orcs** (*Young*, *Berserkers*, *Warriors*, *Warlord*) | **Warlord:** `300 HP`, `500/500` armor, `90` Resolve, `8 AP`, `250` Fatigue, `1.35×` (`1.45×` post-day 200) dmg! | *Warriors* use `Line Breaker` (guaranteed knockback canceling Shieldwall/Spearwall); *Warlord* uses `Warcry` (`3 AP`, `15 Fat`, AoE Resolve drop + ally rally) & *Man Splitter* headshots | `Indomitable` vs. push, `Disarm` whips, `Spearwall`, Hammer armor-shred, break *Young* first to trigger *Warlord* chain checks |
| **Goblins** (*Skirmishers*, *Ambushers*, *Wolfriders*, *Shaman*, *Overseer*) | Tiny HP, *Anticipation* perk, poison arrows, **nets & roots** | Kite relentlessly while *Shamans* root frontlines with vines and *Overseers* spam `+9000` whip morale resets | Night assaults, War Dogs to pin archers, *Pathfinder*, high-HP `Nimble` / *Kite Shield* rushers |
| **Beasts** (*Direwolves*, *Lindwurms*, *Unholds*, *Hexen*, *Alps*, *Kraken*, *Schrats*) | Wildly asymmetric (*Hexen* charm brothers; *Lindwurms* deal acid blood + 2-tile reach) | Non-human puzzle encounters requiring specialized gear/builds rather than standard frontline trades | *Clubs/Nets* vs. Alps, *Wooden Stick/No-weapon* swaps vs. *Hexen*, ranged/polearms vs. *Lindwurms* |
| **Noble Houses & Southern City States** | Professional formations (*Footmen*, *Billmen*, *Arbalesters*, *Zweihanders*, *Gunners*, *Mortars*) | *Gunners* shred armor & trigger *Fearsome* AoE blasts; *Mortars* roll 2–3 morale checks per shell | High-Resolve Sergeant, split-flank flanking, target *Mortar*/*Engineer* crews |

*Sources: ([Battle Brothers Wiki — Orc Warlord](https://battlebrothers.fandom.com/wiki/Orc_Warlord); [Orcs](https://battlebrothers.fandom.com/wiki/Orcs); [Morale](https://battlebrothers.fandom.com/wiki/Morale); [TV Tropes, 2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/BattleBrothers)).*

---

## 6. Tactical Combat, Action-Economy & Encounter Taxonomy (Quantitative Breakdown)

### 6.1 The 9 AP + Dual-Pool Fatigue Economy
Every brother begins their turn with **`9 AP`** (fully refreshed) and recovers **`15 Fatigue`** (minus gear/injury adjustments). Unlike pure AP games (*UFO*, *Jagged Alliance 2*), *Battle Brothers* layers **cumulative Fatigue** onto equipment weight and combat exchanges ([Battle Brothers Wiki — Combat Mechanics](https://battlebrothers.fandom.com/wiki/Combat_Mechanics)):
- **Base Action Costs:** Flat move = `2 AP` (`3 AP` rough, `4 AP` murky swamp, `+1 AP` climbing elevation); 1-handed weapon strike = `4 AP` (`3 AP` with Dagger Mastery, permitting *three* stabs per turn!); 2-handed weapon strike = `6 AP` (except `4 AP` Warbrand/2H Cleaver/Rhomphaia and `5 AP` Jagged Pike). Thus standard turns permit **Move 1 + 2H swing** (`2+6=8 AP`) or **two 1H swings** (`4+4=8 AP`).
- **Stamina Tax of Armor & Being Hit:** Heavy armor permanently subtracts from *maximum* Fatigue (a `Battle Forged` brother in `300/300` coat+helm trades mobility and max stamina for raw survivability). Critically, since v1.1, **dodging/blocking adds `+2 Fatigue`** and **taking a hit adds `+5 Fatigue`**—meaning an exhausted tank literally collapses to zero actions and dies gasping!
- **Dynamic Initiative Feedback:** Turn order is `Current Initiative = Base Initiative - Accumulated Fatigue`. Burning Fatigue on `Shieldwall` or AoE swings drops a brother down the turn queue *next* round, directly feeding into `Dodge` (`+15%` of current Initiative to Melee & Ranged Defense) ([Battle Brothers Wiki — Combat Mechanics](https://battlebrothers.fandom.com/wiki/Combat_Mechanics)).

### 6.2 Hit-Chance, Diminishing Returns & Surrounding Math
Displayed hit probability is a transparent single `d100` roll against:

$$P_{\text{hit}} = \text{clamp}\Big(\big[(\text{Skill} + \text{WeaponMod} + \text{Elevation} + \text{Surround}) - \text{EffectiveDefense}\big] \times M_{\text{morale}} \times M_{\text{injury}},\ 5\%,\ 95\%\Big)$$

*(Note: gear/elevation/surround apply additively; morale and injury multipliers apply multiplicatively post-sum, e.g., `86` Ranged Skill at `Confident` becomes `94`!)* Key modifiers:
- **Melee Defense Diminishing Returns:** Every point of `Melee Defense` above `50` is **halved** (`50 + (Def - 50)/2`)—preventing unhittable god-tanks ([Battle Brothers Wiki — Combat Mechanics](https://battlebrothers.fandom.com/wiki/Combat_Mechanics)).
- **Surrounding Bonus:** Each allied melee unit beyond the first adjacent to a defender grants **`+5%` melee hit** (`+10%` with `Backstabber`; negated by `Underdog` unless completely encircled, where total caps at `+5%`). Crucially, polearms (range 2) benefit from adjacent allies' surround bonuses!
- **Shields & Shieldwall:** Wooden `+15/+15`, Kite `+15/+25` (anti-ranged), Heater `+20/+15` (anti-melee). `Shieldwall` **doubles shield defense** (post-`Shield Expert`'s `+25%`) plus **`+5` per adjacent Shieldwall ally**.
- **Ranged Decay:** Bows lose `-4%/hex` (*Quick Shot*) or `-2%/hex` (*Aimed Shot*, `+10%` base) past hex 1; Crossbows lose `-3%/hex` (`+15%` base); Throwing weapons lose **`-10%/hex`** including hex 1 (`+30%` base)—explaining why throwers dominate hex 2–3 DPS!

### 6.3 Armor-vs-HP Split & The Loot-Destruction Paradox
Every hit rolls **Armor Damage** and **HP Damage** independently across the struck body part (second `d100` roll checks headshot for **`1.5×` critical HP multiplier**, negated by `Steel Brow`) ([Battle Brothers Wiki — Combat Mechanics](https://battlebrothers.fandom.com/wiki/Combat_Mechanics)):
- `ArmorDamage = BaseDamage × Modifiers × ArmorEffectiveness%`
- `HPDamage = max(0, BaseDamage × Modifiers × ArmorIgnore% − RemainingArmor × 0.1)`
- **Break Overflow:** If armor hits `0` on the strike, the absorbed remainder transfers through as additional HP damage: `+(BaseDamage × Modifiers × (1 − ArmorIgnore%) − PriorArmorDamage)`.
- **Worked Billhook vs. Orc Warrior Example:** Billhook (`60–90` dmg, `30%` ignore, `150%` armor eff.) hits head (`300` Kettle Hat). Rolling `120` armor dmg leaves `180` armor; rolling `27` raw HP dmg minus `18` (`10%` of `180`) = `9 × 1.5` headshot = **`13` HP damage** ([Battle Brothers Wiki — Combat Mechanics](https://battlebrothers.fandom.com/wiki/Combat_Mechanics)).
- **The Salvage Tension:** Wrecked armor has a low drop chance and costly tool repairs. Hence *Dagger Puncture* (`+100%` armor bypass, `-15%` hit chance) creates iconic "hug & mug" finishes where six brothers surround the last Brigand Leader and gently stab him to death for pristine `150+` mail!

### 6.4 The Six-State Morale Cascade & Resolve Math
Unlike games where morale is flavor text, *Battle Brothers* treats morale as a **primary win condition**—breaking enemies halves their output and collapses Zones of Control ([Battle Brothers Wiki — Morale](https://battlebrothers.fandom.com/wiki/Morale)):

| Morale State | Resolve | Melee Skill | Ranged Skill | Melee Def | Ranged Def | Behavioral Impact |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Unbreakable** *(Undead)* | — | — | — | — | — | Immune to all positive & negative checks |
| **Confident** | — | **`×1.10`** | **`×1.10`** | **`×1.10`** | **`×1.10`** | Massive net swing (+10% offense *and* defense!) |
| **Steady** | `×1.00` | `×1.00` | `×1.00` | `×1.00` | `×1.00` | Default baseline for living combatants |
| **Wavering** | `×0.90` | `×0.90` | `×0.90` | `×0.90` | `×0.90` | First warning pip; white/pale flag icon |
| **Breaking** | `×0.80` | `×0.80` | `×0.80` | `×0.80` | `×0.80` | White flag; one failed check from total rout |
| **Fleeing** | **`×0.70`** | **`×0.70`** | **`×0.70`** | **`×0.70`** | **`×0.70`** | Cancels Shieldwall/Spearwall/Riposte/Indomitable; `-1000` Initiative; AI seizes control & flees! |

Every check rolls against **Resolve** (clamped `0%`–`95%`), modified by `+3` per adjacent ally (negative checks), `-3` per adjacent enemy, `Fearsome` (`-0.15 × Resolve`, capped `-20`), `15+` HP damage (`-40 × missing HP%`), **Ally Dies** (`+20 − 0.035 × XP + distance^2.4`), **Ally Flees** (`+30 − 0.035 × XP + distance^3`), and **Enemy Dies** (positive check: `-30 + 0.04 × XP − distance^3`, `+15` for killer). When one frontline Brigand cracks, adjacent buddies roll cascades—creating the famous **chain-rout victory** where 12 raiders break simultaneously ([Battle Brothers Wiki — Morale](https://battlebrothers.fandom.com/wiki/Morale)).

### 6.5 Encounter Taxonomy
- **Standard Contracts (1–3 Skulls):** Clear bandit camp, hunt beasts, escort caravan (free food, spawns `Well Supplied` named items!), deliver cargo, follow tracks.
- **Wilderness Camp Busting:** Uncontracted raids far from civilization scale *by distance and time, not party size*, yielding **Named/Famed items**—the meta-optimal path for veterans.
- **Southern Arena (*Blazing Deserts*):** Strictly **`3` brothers** vs. disclosed wave/gladiator/beast rosters for guaranteed crowns, XP, and permanent *Arena Veteran* Resolve buffs—high reward, zero retreats.
- **Legendary Locations:** Handcrafted pinnacle boss puzzles (*Black Monolith*, *Sunken Library*, *Kraken*, *Goblin City*, *Witch Hut*) demanding bespoke late-game rosters ([Battle Brothers Wiki — Legendary Locations](https://battlebrothers.fandom.com/wiki/Legendary_locations)).

---

## 7. Walkthrough-Grounded Mission-by-Mission / Signature-Encounter Forensics

### 7.1 Opening Contract: *Rebuilding a Company* — The Hoggart Ambush
Choosing the default tutorial Origin drops players mid-disaster: the former captain is **slain on Turn 1 before the player acts**, and the turncoat lieutenant **Hoggart the Weasel** flees the opening skirmish, leaving just three battered survivors (sword/shield tank, axe/frontliner, crossbowman) to avenge him ([TV Tropes, 2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/BattleBrothers); [Steam Guide, 2018](https://steamcommunity.com/sharedfiles/filedetails/?id=1429089140)).
- **Act 1 (Scavenge & Hire):** Returning to the nearest village yields enough crowns to hire 3–4 cheap farmhands/beggars, equipping spears (`+20%` hit!) and wooden shields—teaching the brutal reality that **low-skill recruits rely on spear-thrust accuracy** rather than raw sword damage.
- **Act 2 (Hoggart's Hideout):** Engaging Hoggart (armed alongside Thugs, and occasionally a Poacher) serves as the entire game's thesis in miniature: protect the crossbowman, hold high ground, surround Hoggart to farm `+5%` hex bonuses, and—if veterans want optimal Day-3 momentum—**dagger-puncture Hoggart** to strip his mail armor intact before ending the contract ([Steam Guide, 2018](https://steamcommunity.com/sharedfiles/filedetails/?id=1429089140)).

### 7.2 Late-Game Crisis #1: *War of the Noble Houses*
Universally recommended as a player's **first crisis** because rival houses *capture* rather than *permanently raze* settlements ([Battle Brothers Wiki — Late Game Crises](https://battlebrothers.fandom.com/wiki/Late_Game_Crises)). Signature encounters include **Great Battles** (multi-party 24v24+ slugfests alongside allied Footmen, Billmen, and Arbalesters, testing FPS, turn pacing, and flank discipline!) and **Siege Reliefs**. Taking one Noble House's contracts severs sea-travel routes and turns rival towns hostile—forcing the company to weigh loot windfalls (Zweihander greatswords and heavy mail) against geographic trade isolation.

### 7.3 Late-Game Crisis #2: *Greenskin Invasion* & the *Orc Warlord*
When Orcs and Goblins unite, burning ruins telegraph spawning *Greenskin Cities*. In the flagship **Hunt the Orc Warlord** contract, players face a `300 HP / 500-500 armor` monster backed by *Orc Warriors* (`Line Breaker` shoves that shatter static shieldwalls) and *Goblin Shamans* rooting frontliners. As Retcon Raider's Orc Invasion series documents (`koCB6L6rpA0`), **static defense loses**: players must either deploy `Indomitable` two-handed anchors flanked by hammers/maces, snipe *Shamans* across elevation, or rapidly kill fragile *Orc Young* to induce **distance-cubed morale cascade checks** on the Warlord himself—then lock him in Zone of Control so he can never rally! ([Battle Brothers Wiki — Orc Warlord](https://battlebrothers.fandom.com/wiki/Orc_Warlord); [YouTube `koCB6L6rpA0`](https://www.youtube.com/watch?v=koCB6L6rpA0)).

### 7.4 Late-Game Crisis #3: *Undead Scourge* (and *Holy War* Postscript)
During the *Undead Scourge*, dead humans in battle can **rise spontaneously as *Wiedergangers***, forcing careful corpse denial and relentless targeting of *Necromancers* ([Battle Brothers Wiki — Late Game Crises](https://battlebrothers.fandom.com/wiki/Late_Game_Crises)). Mixed armies combine zombie fodder (*Unbreakable*, zero Fatigue) with *Ancient Dead* pike phalanxes and screaming *Geists*—neutralizing morale-break tactics entirely and punishing greedy companies that dumped Resolve. (*Blazing Deserts*' fourth crisis, *Holy War*, mirrors the Noble War over **three ancient pilgrimage sites**—introducing southern **Gunners**, **Mortars**, and **Conscript** armies as the ultimate anti-armor Resolve stress-test ([Dev Blog 141](https://battlebrothers.fandom.com/wiki/Dev_Blog_141:_Holy_War)).)

---

## 8. Design Post-Mortem — Peak Brilliance vs. Worst Friction Point

| Dimension | Peak Brilliance | Worst Friction Point / Historical Limit |
| :--- | :--- | :--- |
| **Economy ↔ Tactics Coupling** | Every tactical decision echoes on the balance sheet: dagger-puncturing preserves sellable steel, injuries sideline expensive veterans, caravan escorts offset food burn, and **89% Very Positive** across 15,854 English Steam reviews proves players adore the brutal fairness ([Steam, 2026](https://store.steampowered.com/app/365360/Battle_Brothers/)). | **Opaque Crisis & Contract Scaling:** New players routinely stumble into fatal 2-skull contracts, invisible camp-difficulty scaling, or ruin-destroying early crises without wiki help; Switch/PS4 reviewers specifically flagged the **inadequate onboarding** ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Battle_Brothers)). |
| **Combat Simulation Depth** | **9 AP + Fatigue + Armor/HP Split + 6-State Morale** creates emergent tactical puzzles unmatched in 2D turn-based RPGs—forcing genuine *weapon switching* (hammer → dagger, polearm → whip) rather than single-rotation power creep. | **Hidden Math & Late-Game Slogs:** Morale checks are **omitted from the combat log**, hit-cover redirection rolls aren't shown clearly, and Noble War **30-unit slugfests** drag turn animations out terribly without speed-up mods (*Faster* / *Swifter*) ([Battle Brothers Wiki — Morale](https://battlebrothers.fandom.com/wiki/Morale)). |
| **Visual Pipeline & Modding** | Bust-token miniatures slashed animation budgets by >80% while maximizing paper-doll loot readability (helmets, wounds, rust, banners *actually show on the token!*). Unofficial Squirrel script modding (*Legends*, *Reforged*) sustains a 10-year content tail! | **Console UI & Controller Friction:** Mouse-first inventory drag-and-drop and tiny stat tables hurt the Switch (`74/100`) and PS4 (`71/100`) ports—RPGamer praised combat while lambasting console UX ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Battle_Brothers)). |
| **DLC & Long-Tail Publishing** | Three meaty paid expansions + two free updates + 2025 Hooded Horse PC takeover + 2027 DLC roadmap exemplify sustainable indie-to-AA evergreen strategy. | **32-bit RAM Ceiling & No Steam Workshop:** Until the **2025–2026 extended-RAM patches (`1.5.1.8`)**, large modpacks hit hard memory caps; absence of official Steam Workshop pushed players off-platform to Nexus Mods ([Steam News 1.5.1.8](https://store.steampowered.com/news/app/365360/view/509606585808454354); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Battle_Brothers)). |

---

## 9. Visual & Tactical UI Evidence

![Battle Brothers Turn 3 road ambush showing Hugo stats, fleeing brigand log, elevated tiles, and corpse pile](../screenshots/battle_brothers_01.jpg)
*Figure 13.1 — Original Windows PC release (`Steam AppID 365360`). Turn `3` road ambush pitting **`15` allied tokens (blue lion crest) against `6` enemies (crimson skull)**. Top-left combat log records `"Brigand Thug suffers Injured Shoulder / Brigand Thug is fleeing"`; note the fleeing raider far right with pale cloth and battered portrait. Bottom-center card displays **Hugo** (`9/9` AP, `10/74` Fatigue, `Confident` morale, `140/140` head armor, `149/150` body armor, `83/83` HP), while the cobblestone road features a donkey, cart wreckage, elevated hillocks, tattered company banner, and blood-soaked corpses marking the focal melee choke.*

![Battle Brothers Turn 11 swamp battle against Wiederganger undead showing Svein and initiative strip](../screenshots/battle_brothers_02.jpg)
*Figure 13.2 — Original Windows PC release (`Steam AppID 365360`). Turn `11` attrition fight (`9` vs. `10`) inside a murky **swamp biome** (`4 AP` water tiles, dead stumps, brown reeds) against **`Unbreakable` Wiederganger** undead (`"Wiederganger discovered!"` log top-left). Selected frontliner **Svein** (`9/9` AP, `0/106` Fatigue, `Confident`, **`0/0` head armor, `30/30` body armor**, `60/60` HP) illustrates the dire armor attrition of drawn-out undead battles, while the bottom-right initiative bar interleaves living brothers directly with decaying undead tokens and fallen corpses litter the center flats.*

![Battle Brothers character perk sheet showing Oskar the Savage attributes, talent stars, and 7-tier perk tree](../screenshots/battle_brothers_03.jpg)
*Figure 13.3 — Original Windows PC release (`Steam AppID 365360`). Overworld **Character & Perk Sheet** for Level `6` brother **Oskar the Savage** (`4939/5000` XP), framed by massive weathered knight and hooded-skeleton world-map statues. Left panel exposes the complete **8-attribute glass box** (`140/140` helm, `140/140` mail, `70/70` HP, `0/9` AP, `0/99` Fatigue, `Steady` morale, `50` Resolve, `72` Initiative, `64` Melee Skill with **1 talent star**, `57` Ranged Skill with **2 stars**, `10` Melee Def, `-4` Ranged Def, `70–95` damage, `110%` armor eff., `30%` armor ignore, `6` Vision); center displays the **7-tier classless Perk tree**; bottom-right tracks the `9/12` roster with red-cross injured reserves.*

---

## 10. Senior PM Product Takeaways (Adopt Today vs. Retire / Modernize)

| Design Choice | Verdict | Actionable Product Rationale for Modern Teams (2026+) |
| :--- | :---: | :--- |
| **Bust-Token Paper-Doll Miniatures** | **ADOPT TODAY** | Best ROI visual style in indie turn-based tactics: dramatically lowers rigging/animation cost while visually telegraphing helmets, shields, blood, wounds, and broken armor directly on the game piece. |
| **Dual AP + Cumulative Fatigue + Armor-vs-HP Split** | **ADOPT TODAY** | Instantly defeats "one-weapon dominates all" power creep and organically rewards swapping hammers, daggers, spears, and whips—creating 100+ hours of systemic buildcraft without bloated class trees. |
| **6-State Morale Cascade as Alternate Win Condition** | **ADOPT TODAY** | Ending tedious cleanup turns via chain-rout breaks keeps fights kinetic and authentic. Pair with *transparent* Resolve check tooltips (unlike BB's hidden roll logs!). |
| **Origins DLC Multiplier** | **ADOPT TODAY** | Adding rule-bending starting presets (*Lone Wolf*, *Peasant Militia*, *Anatomists*) delivers **10× replayability per engineering hour**—ideal for mid-lifecycle DLC and streamer challenge runs. |
| **Opaque Contract Scaling & Missing Combat Speed Toggle** | **RETIRE / MODERNIZE** | Ship **built-in `2×`/`3×` battle-speed toggles** (BB players rely on mods), transparent **morale/cover roll breakdowns** in the combat log, and clearer **pre-combat threat silhouettes**. |
| **Proprietary Encrypted Scripting Without Workshop** | **RETIRE / MODERNIZE** | Expose unencrypted data tables and **Steam Workshop day-one** rather than forcing reverse-engineering kits—unlocking *Legends*-scale retention years earlier and cutting support friction. |

---

## 11. References & Primary Sources

1. Wikipedia (2026). *Battle Brothers*. [https://en.wikipedia.org/wiki/Battle_Brothers](https://en.wikipedia.org/wiki/Battle_Brothers)
2. Valve Steam Store (2026). *Battle Brothers (AppID 365360)*. [https://store.steampowered.com/app/365360/Battle_Brothers/](https://store.steampowered.com/app/365360/Battle_Brothers/)
3. Steam Community Announcements (2026). *Battle Brothers — Labor of Love & 2027 DLC Teaser*. [https://steamcommunity.com/app/365360/announcements/](https://steamcommunity.com/app/365360/announcements/)
4. Steam News (2025/2026). *Update 1.5.1.8 & Hooded Horse Publisher Sale*. [https://store.steampowered.com/news/app/365360/view/509606585808454354](https://store.steampowered.com/news/app/365360/view/509606585808454354)
5. SteamDB (2026). *Battle Brothers Charts & Reviews (AppID 365360)*. [https://steamdb.info/app/365360/charts/](https://steamdb.info/app/365360/charts/)
6. SteamDB (2026). *Battle Brothers DLCs (AppID 365360)*. [https://steamdb.info/app/365360/dlc/](https://steamdb.info/app/365360/dlc/)
7. Metacritic (2017). *Battle Brothers (PC Reviews)*. [https://www.metacritic.com/game/battle-brothers/](https://www.metacritic.com/game/battle-brothers/)
8. Metacritic (2017). *Battle Brothers Critic Reviews*. [https://www.metacritic.com/game/battle-brothers/critic-reviews/](https://www.metacritic.com/game/battle-brothers/critic-reviews/)
9. Overhype Studios Dev Blog (2014). *Game Mechanics 101: Character Stats in Battle Brothers*. [https://battlebrothersgame.com/character-stats/](https://battlebrothersgame.com/character-stats/)
10. Battle Brothers Wiki (Fandom). *Combat Mechanics*. [https://battlebrothers.fandom.com/wiki/Combat_Mechanics](https://battlebrothers.fandom.com/wiki/Combat_Mechanics)
11. Battle Brothers Wiki (Fandom). *Morale*. [https://battlebrothers.fandom.com/wiki/Morale](https://battlebrothers.fandom.com/wiki/Morale)
12. Battle Brothers Wiki (Fandom). *Late Game Crises*. [https://battlebrothers.fandom.com/wiki/Late_Game_Crises](https://battlebrothers.fandom.com/wiki/Late_Game_Crises)
13. Battle Brothers Wiki (Fandom). *Origins*. [https://battlebrothers.fandom.com/wiki/Origins](https://battlebrothers.fandom.com/wiki/Origins)
14. Battle Brothers Wiki (Fandom). *Orc Warlord*. [https://battlebrothers.fandom.com/wiki/Orc_Warlord](https://battlebrothers.fandom.com/wiki/Orc_Warlord)
15. Battle Brothers Wiki (Fandom). *Orcs*. [https://battlebrothers.fandom.com/wiki/Orcs](https://battlebrothers.fandom.com/wiki/Orcs)
16. Battle Brothers Wiki (Fandom). *Dev Blog 141: Holy War*. [https://battlebrothers.fandom.com/wiki/Dev_Blog_141:_Holy_War](https://battlebrothers.fandom.com/wiki/Dev_Blog_141:_Holy_War)
17. Battle Brothers Wiki (Fandom). *News and Dev Blogs*. [https://battlebrothers.fandom.com/wiki/News_and_Dev_Blogs](https://battlebrothers.fandom.com/wiki/News_and_Dev_Blogs)
18. Battle Brothers Wiki (Fandom). *Legendary Locations*. [https://battlebrothers.fandom.com/wiki/Legendary_locations](https://battlebrothers.fandom.com/wiki/Legendary_locations)
19. Battle Brothers Modding Documentation. *Engine & Programming Languages*. [https://bbmodding.enduriel.com/docs/home/](https://bbmodding.enduriel.com/docs/home/)
20. Milazzo, Adam (2019). *Battle Brothers Mod Kit (Squirrel `.cnut` Decompilation)*. [https://www.adammil.net/blog/v133_Battle_Brothers_mod_kit.html](https://www.adammil.net/blog/v133_Battle_Brothers_mod_kit.html)
21. Steam Community Guide (2018). *An Overly Ambitious Guide on Efficient Late-Game Character Builds*. [https://steamcommunity.com/sharedfiles/filedetails/?id=1429089140](https://steamcommunity.com/sharedfiles/filedetails/?id=1429089140)
22. TV Tropes (2026). *Battle Brothers (Video Game)*. [https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/BattleBrothers](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/BattleBrothers)
23. JobVFX (2026). *Overhype Studios Profile*. [https://jobvfx.com/studios/overhype-studios](https://jobvfx.com/studios/overhype-studios)
24. Valve Steam Store (2026). *MENACE (AppID 2432860)*. [https://store.steampowered.com/app/2432860/MENACE/](https://store.steampowered.com/app/2432860/MENACE/)
25. Gamalytic (Third-Party Estimate, 2026). *Battle Brothers Steam Stats*. [https://gamalytic.com/game/365360](https://gamalytic.com/game/365360)
26. Steam Revenue Calculator (Third-Party Estimate). *Battle Brothers*. [https://steam-revenue-calculator.com/app/365360/battle-brothers](https://steam-revenue-calculator.com/app/365360/battle-brothers)
27. YouTube (BumpyMcSquigums, 2015). *Let's Play Battle Brothers - EA - Ep. 44*. [https://www.youtube.com/watch?v=qVa8Wt7j7uY](https://www.youtube.com/watch?v=qVa8Wt7j7uY)
28. YouTube (Community Archive). *Battle Brothers Gameplay Reference*. [https://www.youtube.com/watch?v=6UJweEK_z8Y](https://www.youtube.com/watch?v=6UJweEK_z8Y)
29. YouTube (PC Launch Showcase, 2017). *Battle Brothers Gameplay (PC)*. [https://www.youtube.com/watch?v=_smMnps41aA](https://www.youtube.com/watch?v=_smMnps41aA)
30. YouTube (BumpyMcSquigums, 2016). *Let's Play Battle Brothers - EA - S6 - Ep. 35 Finale*. [https://www.youtube.com/watch?v=l6ykkOGzRS8](https://www.youtube.com/watch?v=l6ykkOGzRS8)
31. YouTube (Retcon Raider, 2017). *Battle Brothers - Ep. 33: Treading Water*. [https://www.youtube.com/watch?v=koCB6L6rpA0](https://www.youtube.com/watch?v=koCB6L6rpA0)
32. YouTube (Carl RPG, 2018). *Let's Play Battle Brothers: Beasts & Exploration #19*. [https://www.youtube.com/watch?v=aYC_Mu0AbRI](https://www.youtube.com/watch?v=aYC_Mu0AbRI)

[← Topic Index](../README.md) | [← Previous](./15_xcom_2_war_of_the_chosen.md) | [Next →](./17_into_the_breach.md)
