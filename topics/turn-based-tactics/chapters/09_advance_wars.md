[← Topic Index](../README.md) | [← Previous](./08_jagged_alliance_2.md) | [Next →](./10_silent_storm.md)

# Case Study 6: Advance Wars (2001)

## 1. Metadata & Critical Dossier Table

| Field | Detail |
| :--- | :--- |
| **Title** | *Advance Wars* (JP: *Game Boy Wars Advance*); remade in *Advance Wars 1+2: Re-Boot Camp* (2023) |
| **Developer** | Intelligent Systems (original 2001); WayForward (Switch remake, 2023) |
| **Publisher** | Nintendo |
| **Original Release Dates** | Game Boy Advance — NA: **September 10, 2001**; AU: 2001; EU: **January 11, 2002**; JP: **November 25, 2004** (bundled as *Game Boy Wars Advance 1+2*) ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Advance_Wars)) |
| **Re-Releases & Remake** | Wii U Virtual Console (Apr 3, 2014, NA/EU/JP); *Advance Wars 1+2: Re-Boot Camp* (Nintendo Switch, **April 21, 2023**, MSRP \$59.99, NA/EU only — not released in Japan) ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Advance_Wars); [CGMagazine, 2023](https://www.cgmagonline.com/review/game/advance-wars-1-2-re-boot-camp/)) |
| **Lead Credits** | Director: Toru Narihiro (credited director) / Development lead Makoto Shimojo; Producer: Takehiro Izushi; Programmer: Takanori Hino; Artist: Ryo Hirata; Writer: Masayuki Horikawa; Composer: Taishi Senda ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Advance_Wars)) |
| **Engine / Hardware Target** | Custom 2D tile-sprite GBA engine (240×160 resolution, ARM7TDMI, battery/SRAM save, 1-pak & multi-pak Link Cable 4-player multiplayer) |
| **Grid, Camera & Turn Model** | Strict orthogonal 2D square-tile grid (overhead orthographic); alternating army-phase **IGOUGO** turns (2–4 factions) with property capture, factory production, Fog of War, and asymmetric Commanding Officer (CO) powers |
| **Critical Reception** | **Metacritic: 92/100** (universal acclaim; *GBA*); *IGN* **9.9/10**; *Eurogamer* **10/10**; *Edge* **9/10** (2001) & retroactive **10/10** (2013); *GameSpot* **9.1/10**; *GameSpy* **95%**; *Nintendo Power* **5/5**; AIAS **Hand-Held Game of the Year** (2002) ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Advance_Wars)). *Re-Boot Camp* (2023 Switch): **Metacritic 83/100** ([Prima Games, 2023](https://primagames.com/tips/advance-wars-1-2-re-boot-camp-metascore-revealed)). |
| **Commercial Performance** | **Third-Party Estimate (regional sales tracker compilations):** **~401,100** tracked NA/2001 units and **~200,000*** (estimated) EU/2002 units; Japan *Game Boy Wars Advance 1+2* (2004): **38,659 units**. Overall *Advance Wars* sub-series exceeded **1M+ cumulative units** (~2M+ for the full *Wars* franchise through 2016) ([Video Game Sales Wiki, 2026](https://vgsales.fandom.com/wiki/Wars)). Note: *no single official lifetime global Nintendo figure disclosed*. |
| **Typical Playtime** | Main Story: **15.5 hrs**; Completionist (Advance Campaign, War Room, unlocks): **34 hrs** ([HowLongToBeat, 2026](https://howlongtobeat.com/game/204)) |
| **Direct Lineage** | 7th entry in the *Wars* lineage starting with *Famicom Wars* (1988); directly catalyzed Nintendo's localization of *Fire Emblem: The Blazing Blade* (2003); spawned *Advance Wars 2: Black Hole Rising* (2003), *Dual Strike* (2005), *Days of Ruin* (2008), *Wargroove* (2019), *Into the Breach* clarity ethos, and the *Advance Wars By Web (AWBW)* competitive scene |

*Release-Timing Note:* *Advance Wars* launched in North America on **September 10, 2001**—one day before the September 11 attacks. The attacks prompted Nintendo to delay the European launch to January 2002, while Japan's *Game Boy Wars Advance* (originally slated October 12, 2001) was postponed to avoid cannibalizing *Game Boy Wars 3* (GBC, 2001), arriving only in 2004 inside a 1+2 compilation ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Advance_Wars)).

---

## 2. Walkthrough Video & Re-Read Primary Source Corpus

This chapter triangulates wiki-documented reverse-engineered combat math, contemporaneous and remake reviews, community competitive resources, and six oEmbed-verified YouTube video references:

1. **YouTube Longplays & Walkthroughs (oEmbed HTTP-200 verified):**
   - katkillad, [*Longplay: Advance Wars - Part 2 - Game Boy Advance*](https://www.youtube.com/watch?v=7Zv-kXPSPug) — authentic 2001 GBA hardware pixel presentation, pacing, and sprite animations.
   - StoneMonkWisdom, [*Advance Wars - Part 29 - Mission 21: The Final Battle! (Grit, Andy, Eagle vs. Sturm)*](https://www.youtube.com/watch?v=9DijC6q_S3Q) — full walkthrough of the three-vs-one *Final Battle!* climax using unlocked Blue Moon (*Grit*) and Green Earth (*Eagle*) flanks.
   - Gaming Longplays, [*Nintendo Switch Longplay [054] Advance Wars 1+2: Re-Boot Camp (AW 1 Part 4/4)*](https://www.youtube.com/watch?v=5Ol36jFZU6Y) — Switch remake comparison showing *AW1*'s late campaign and selectable ally COs.
   - Jumpin Jonny Gaming, [*Advance wars Reboot camp Mission 11 Sami's debut Walkthrough*](https://www.youtube.com/watch?v=S2HSrHC3w1o) — mission walkthrough of *Sami*'s debut showcase (`Mission 11` / Campaign #8 depending on branching notation).
   - Gaming Longplays, [*Nintendo Switch Longplay [054] Advance Wars 1+2: Re-Boot Camp (AW 2 Part 2/6)*](https://www.youtube.com/watch?v=ZZRHClYTb7E) — comparative *AW2* sequel reference (note: source thumbnail duplicates `5Ol36jFZU6Y`).
   - Jumpin Jonny Gaming, [*Advance wars 2 Reboot camp Mission 16 Factory blues Walkthrough*](https://www.youtube.com/watch?v=P39IT--GLBo) — *AW2* comparison illustrating evolution into *Black Hole Rising*'s destructible factory pipes.
2. **Primary Wikis, Formulas & Strategy Guides:**
   - Advance Wars By Web (AWBW) Wiki, [*Damage Formula*](https://awbw.fandom.com/wiki/Damage_Formula) and [*Units*](https://awbw.fandom.com/wiki/Units) — exact reverse-engineered damage equation, internal 100-HP vs. visual 1–10 HP rounding quirks, secondary weapons, and resupply rules.
   - AWBW Official Guide, [*FAQ - Advance Wars By Web*](https://awbw.amarriner.com/guide.php) — competitive turn-based replay, Move Planner, and damage-calculator architecture.
   - Wars Wiki, [*The Final Battle!*](https://warswiki.org/wiki/The_Final_Battle!) and [*Sturm*](https://warswiki.org/wiki/Sturm) — property counts, CO unlock conditions, Normal vs. Advance Campaign differences, and *Meteor Strike* math.
   - StrategyWiki, [*Advance Wars/COs*](https://strategywiki.org/wiki/Advance_Wars/COs) — complete 11-CO passive and CO Power ledger.
   - Advance Wars Wiki (Fandom), [*Advance Wars (game)*](https://advancewars.fandom.com/wiki/Advance_Wars_(game)) — full Field Training syllabus and branching campaign overview.
   - Uiraya (2002), [*Advance Wars - CO FAQ*](https://gamefaqs.gamespot.com/gba/471043-advance-wars/faqs/14502), GameFAQs — early HP-scaling analysis and terrain star defense mechanics.
   - IGN (2010/2013), [*Advance Wars Walkthrough*](https://www.ign.com/articles/2010/05/18/advance-wars-947753-walkthrough-1090871) & [*Levels 21-22*](https://www.ign.com/wikis/advance-wars/Levels_21-22) — AI targeting quirks (e.g., APC obsession, FoW asymmetries).

---

## 3. Macro-Structure, Campaign / Strategic-Tactical Topology & Mermaid Diagram

*Advance Wars* solved a commercial hypothesis that had kept the *Wars* series locked inside Japan for thirteen years: **Nintendo feared Western handheld players would bounce off manual-heavy turn-based wargames** ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Advance_Wars)). Intelligent Systems' answer—a **zero-manual, play-first design** wrapped in bright "pop" toy-soldier art—proved so commercially persuasive that designer **Kentaro Nishimura** directly credited its success with convincing Nintendo to localize *Fire Emblem* outside Japan in 2003.

Its macro-structure partitions play cleanly across five tightly coupled modes:
1. **Field Training (14 Bite-Sized Tutorial Scenarios):** Mandatory (yet skippable if the player jumps straight into and beats the *Fog of War* finale) micro-maps introducing *Troop Orders*, *Terrain Intel*, *Base Capture*, *Unit Repair*, *APC ABCs*, *Tank Ops*, *Copter Tactics*, *Air Assault*, *Air Defense*, *Dogfights*, *Naval Forces*, *Climate Status*, *Fog of War*, and *Special Intel* ([Advance Wars Wiki, 2026](https://advancewars.fandom.com/wiki/Advance_Wars_(game))).
2. **Branching Story Campaign (21–22 Missions across 5 Nations):** Orange Star → Blue Moon → Yellow Comet → Green Earth → Black Hole. Rather than a flat linear staircase, choosing **Andy, Max, or Sami** in key missions forks map layouts, alters CO matchups, unlocks **hidden Sonja missions** (speed-clearing Kanbei's three battles in ≤8, ≤10, and ≤12 turns), and determines **which two allied COs fight alongside Andy in *The Final Battle!***—plus whether secret Mission 22 (*Rivals!*) unlocks.
3. **Advance Campaign:** New Game+ remixed campaign scaling enemy deployments and tightening speed par times dramatically.
4. **War Room:** 20 standalone high-score skirmish puzzles scoring players up to 300/999 points (depending on scoring mode) on **Speed** (days elapsed), **Power** (enemies destroyed), and **Technique** (unit survival %).
5. **Versus / Link Cable & Design Room:** 4-player pass-the-GBA hotseat, single-cartridge/multi-cartridge Link Cable battles, and a custom **tile-based Map Editor** that seeded two decades of community maps.

```mermaid
flowchart TD
    A["Field Training (14 Bite-Sized Lessons, Zero Manual Required)"] --> B["Main Campaign: Orange Star vs. Blue Moon (Andy)"]
    B --> C{"CO Choice Fork (Andy / Max / Sami)"}
    C -->|"Max Path"| D["Direct-Fire Maps -> Unlocks Grit"]
    C -->|"Andy Path"| E["Naval/Mixed Maps -> Olaf's Sea Strike Option"]
    C -->|"Sami Path"| F["Yellow Comet / Kanbei Blitz -> Speed Check 8/10/12 Days"]
    F -->|"Par Met"| G["Hidden Sonja Trio (Exposes Clone Andy Plot)"]
    D --> H["Green Earth Theater (Drake & Eagle; Determines Right Ally)"]
    E --> H
    G --> H
    H --> I["Mission 21: The Final Battle! (3 Allied Armies vs. Sturm)"]
    I -->|"If Eagle Unlocked"| J["Bonus Mission 22: Rivals!"]
    I --> K["Coins -> Hachi's Battle Maps Shop (COs, Maps) & War Room"]
```

Crucially, **every mission lasts 10 to 40 minutes**, fitting effortlessly into a subway commute—establishing the **portable chessboard cadence** that modern tactics games from *Wargroove* to *Into the Breach* emulate.

---

## 4. Spatial Battlefield Atlas, Grid/Cover Grammar & Readability Analysis

Running on the **Game Boy Advance's unlit 240×160 reflective TFT LCD** (2001), *Advance Wars* had to deliver instantaneous tactical readability without high-contrast pixel density, tooltips, or mouse hover states. Its solution remains a masterclass in **iconographic terrain semiotics**:

| Terrain Type | Defense Stars (×10% at 10 HP) | Income / Turn | Core Tactical Role |
| :--- | :---: | :---: | :--- |
| **Road / Bridge** | `0 ★` | `0G` | Max wheeled/treaded speed; ambush death-traps |
| **Plains** | `1 ★` | `0G` | Default open ground; slows tires in rain/snow |
| **Sea / Shoal** | `0 ★` | `0G` | Naval lanes; shoals allow Lander disembarkation |
| **Woods / Forest** | `2 ★` | `0G` | Soft ambush cover (invisible in FoW unless adjacent); slows treads/tires |
| **Reef** | `1 ★` | `0G` | Naval ambush cover (invisible in FoW unless adjacent) |
| **Mountain** | `4 ★` | `0G` | Infantry/Mech-only wall; **+3 vision** bonus in FoW; **massive 40% defense** |
| **City** | `3 ★` | `1,000G` | Income engine + **+2 HP / full fuel+ammo repair** (costs prorated funds) |
| **Base / Airport / Port** | `3 ★` | `1,000G` | **Production hubs** (Land / Air / Sea) + repair/resupply matching unit class |
| **HQ (Headquarters)** | `4 ★` | `1,000G` | Capturing HQ wins map instantly (**20 capture points**, 2 turns for full-HP foot soldier) |

Three spatial rules define *Advance Wars*' tactical puzzle texture:
1. **No Unit Permadeath — Only Economic Tempo:** Unlike *Fire Emblem*'s named heroes, units are **mass-produced expendable tokens** (18 unit classes across Infantry, Vehicles, Air, and Naval tiers). Losing a Tank hurts your **Funds-per-turn balance** and Technique score, never your campaign narrative—freeing players to execute brutal **meatshield blocking**, **chokepoint stalling**, and **property-capture races**.
2. **Fog of War (FoW) & Asymmetric Concealment:** Woods, Reefs, and submerged Submarines hide units even inside standard vision radii unless an enemy stands **directly adjacent** (or reveals them via *Sonja*). Infantry standing atop `4 ★` Mountains act as cheap mobile watchtowers. *(Friction point: IGN's walkthrough confirmed the original GBA AI **cheats under FoW**, effectively seeing everywhere except units hidden inside Woods/Reefs or dived Subs ([IGN, 2010](https://www.ign.com/articles/2010/05/18/advance-wars-947753-walkthrough-1090871)).)*
3. **Weather as Global Terrain Distortion:** Rain (common under *Drake*) and Snow (forced by *Olaf*'s *Blizzard*) sharply raise movement costs for treads, tires, and foot units—turning safe two-turn dashes into stranded kills while *Olaf* and *Sturm* skate unhindered (note: *Olaf* actually suffers snow-like penalties in *Rain*!).

---

## 5. Squad Roster, Classes/Loadouts & Enemy AI Behavior Ledger

Because units are symmetrical across nations, **army identity comes entirely from the 11 Commanding Officers (COs)**—each pairing permanent **Day-to-Day (D2D)** passive modifiers with a rechargeable **CO Power** ([StrategyWiki, 2026](https://strategywiki.org/wiki/Advance_Wars/COs)).

### The 11 Commanding Officers of *Advance Wars* (2001)

| Nation | CO | Day-to-Day (D2D) Passive | CO Power (2001 Original) | Strategic Archetype |
| :--- | :--- | :--- | :--- | :--- |
| **Orange Star** | **Andy** | Baseline 100/100 all units | *Hyper Repair*: **+2 HP** to all friendly units | Balanced generalist / attrition counter |
| **Orange Star** | **Max** | Direct vehicles **150% ATK**; indirects `-10%` ATK & **-1 range** | *Max Power*: Directs +25% ATK & **+1 move** | Aggressive armored brawler (infamously dominant in AW1) |
| **Orange Star** | **Sami** | Foot soldiers 120/110; **150% capture speed** | *Double Time*: Foot +30% ATK/+20% DEF, +1 move, no terrain penalty | Tempo / HQ-rush specialist |
| **Orange Star** | **Nell** | Higher random Luck ceiling (secret unlock) | *Lucky Star*: Massive random Luck damage spike | High-variance burst gambler |
| **Blue Moon** | **Olaf** | Snow-immune; Rain slows him like snow | *Blizzard*: Forces **1 turn of Snow** globally | Weather control & staller |
| **Blue Moon** | **Grit** | Indirects **+1 range**; directs `-20%` ATK | *Snipe Attack*: Indirects +65% ATK & **+2 range** | Artillery wall / chokepoint locker |
| **Yellow Comet** | **Kanbei** | All units **120/120**, **+20% unit cost** | *Morale Boost*: +20% ATK & DEF boost | Elite quality-over-quantity anchor |
| **Yellow Comet** | **Sonja** | +1 vision, hidden HP bars, **bad luck (-10%)** | *Enhanced Vision*: +1 vision, pierces Woods/Reefs | Fog-of-War intel specialist |
| **Green Earth** | **Eagle** | Air **110/110** & lower fuel burn; Sea 90/90 | *Lightning Strike*: **Non-infantry act TWICE** (-20% ATK/-30% DEF) | Explosive action-economy closer |
| **Green Earth** | **Drake** | Sea **120/120** (higher rain chance); Air 80/80 | *Tsunami*: **-1 HP** to all enemies (floor 1 HP) | Naval specialist & attrition |
| **Black Hole** | **Sturm** | *Campaign:* **130% ATK / 80% DEF** (immense glass-cannon push; all move costs **1** excl. snow). *VS:* inverted **80% / 120%**. | *Meteor Strike*: **-8 HP** (*Campaign*) / **-4 HP** (*VS*) in 2–3 tile diamond targeting highest fund-value cluster | Boss / apex tempo disruptor |

*(Note: exact AW1 vs. AW2 stat shifts occasionally get conflated across fan wikis; *Wars Wiki* and *StrategyWiki* note Sturm's Campaign D2D as 130/80—i.e., deals 130% damage and takes 120% damage—and *Meteor Strike* costing **50,000G** worth of CO meter charge in AW1, vs. his nerfed VS 80/120 statline; [Wars Wiki, 2026](https://warswiki.org/wiki/Sturm); [StrategyWiki, 2026](https://strategywiki.org/wiki/Advance_Wars/COs).)*

### Unit Combined-Arms Ledger (18 Core Units)
- **Foot Soldiers:** *Infantry* (1,000G — capture workhorse, mountain scout) & *Mech* (3,000G — bazooka vs. armor, machine gun vs. foot, moves 2 tiles slowly).
- **Direct Vehicles:** *Recon* (4,000G — fast anti-infantry & FoW scout), *APC* (5,000G — unarmed transport, **free adjacent fuel/ammo resupply**), *Tank* (7,000G — efficient frontliner), *Md. Tank* (16,000G — heavy breakthrough), *Anti-Air* (8,000G — shreds copters & infantry alike!).
- **Indirect Vehicles (Move OR Fire — Never Counter-Attacked):** *Artillery* (6,000G, range 2–3), *Rockets* (15,000G, range 3–5), *Missiles* (12,000G, anti-air range 3–5).
- **Air Force (Fuel-Burn Per Turn, Crashes at 0 Fuel):** *T-Copter* (5,000G), *B-Copter* (9,000G — asymmetric menace against tanks lacking AA), *Fighter* (20,000G), *Bomber* (22,000G — brutal ground eraser).
- **Navy:** *Lander* (12,000G), *Cruiser* (18,000G — kills Subs/Air), *Sub* (20,000G — dives invisible), *Battleship* (28,000G — range 2–6 coastal siege).

### Enemy AI Behavior Ledger (Exploitable Heuristics)
Decades of S-Rank guides reveal deterministic quirks in *Advance Wars*' 2001 AI ([IGN Walkthrough, 2010](https://www.ign.com/articles/2010/05/18/advance-wars-947753-walkthrough-1090871)):
- **APC Obsession:** The AI heavily prioritizes attacking unarmed **APCs** over lethal tanks/artillery—allowing expert players to park sacrificial APCs as reliable "aggro magnets."
- **Passive Retreat Failure:** The AI frequently leaves crippled units sitting on roads instead of pulling back to let full-HP tanks finish a kill, or inexplicably **Joins** wounded units together to free cash/space.
- **Submarine Surfacing Bug:** Submerged AI subs dive initially but often surface recklessly while chasing targets, exposing them to cheap cruiser/air sinks.
- **Deterministic Move-Order Manipulation:** Exploiting *which* unit moves first lets LTC (low-turn-count) players bait enemy indirects backward with fast *Recons* before capturing exposed HQs.

---

## 6. Tactical Combat, Action-Economy & Encounter Taxonomy (Quantitative Breakdown)

*Advance Wars*' clarity stems from exposing nearly all combat math cleanly via **one-button engagement preview tooltips**—eliminating the *"95% miss"* emotional sting of *XCOM* by bounding RNG strictly to a tiny **0–9% bonus Luck roll** (`+0` to `+9` before defense).

### Exact Reverse-Engineered Damage Formula

As documented by the competitive *Advance Wars By Web* (AWBW) community (note: *AW2* extends the same core structure with Super CO Powers and Comm Towers; `AW1` omits Comm Towers and uses baseline `0–9` Luck for standard COs) ([AWBW Wiki, 2026](https://awbw.fandom.com/wiki/Damage_Formula)):

$$\mathit{Damage}_{\%} = \left( \frac{B \cdot A_V}{100} + L - L_B \right) \cdot \frac{\mathit{HP}_A}{10} \cdot \left( \frac{200 - (D_V + D_{\mathrm{TR}} \cdot \mathit{HP}_D)}{100} \right)$$

Where:
- `B` = hard-coded **Base Damage** matchup entry (e.g., `Tank → Infantry = 70%`, `Infantry → Tank = 5%`, `Md. Tank → Md. Tank = 55%`, `Tank → Tank = 55%`).
- `A_V` = attacking CO's offense value (`100` baseline; `150` for Max direct vehicles; `120` for Kanbei).
- `L` = **Luck** damage roll (`0` to `9` integer for standard COs; raised under *Nell*); `L_B` = **Bad Luck** roll (*Sonja*).
- `HP_A`, `HP_D` = **visual HP** (`1`–`10`, rounded *up* from internal `1`–`100` health!). Note the subtle competitive quirk: a unit at `91%` true HP visually displays `10 HP` and still deals **full 10-HP damage** and receives **full terrain defense**!
- `D_V` = defending CO's defense value (`100` baseline; `120` for Kanbei; `80` for Campaign Sturm).
- `D_TR` = defending **Terrain Stars** (`0` Road → `4` Mountain/HQ).
- **Rounding & Negative Clamp:** Negative totals clamp to `0%`. Final value rounds *up* to nearest `0.05`, then *down* to nearest integer.

### Mathematical Asymmetry: First-Strike Advantage & Terrain Scaling
Because **counterattacks fire *after* the attacker's damage reduces the defender's HP** (using the defender's *new* lower `HP_D`), **first-strike initiative is overwhelmingly dominant**. Consider two `10 HP` Tanks clashing on `0 ★` Road (no CO buffs, `0` luck):
- Attacker hits defender for `55%` → defender drops to `45%` true HP (visual `5 HP`).
- Defender counterattacks at `5/10` strength → `55% * 0.5 = 27.5%` → **`27%` damage**.
- Attacker stands at `73%` (visual `8 HP`), defender at `45%` (visual `5 HP`)—a **+28% HP swing purely from striking first!**

And **defense stacks multiplicatively/super-linearly** relative to offense: putting an Infantry on a `4 ★` Mountain cuts incoming damage by `40%`, turning a losing trade into an unkillable roadblock—while **combining (`Join`) two damaged units** converts any overflow HP above `10` back into **1/10th cash refund per overflow HP** (`(HP_1 + HP_2 - 10) * Cost / 10`), turning wounded scraps into funding AND faster **2-turn HQ capture chains**!

### Economy & Production Tempo
- **Funds / Turn:** `1,000G` per owned City, Base, Airport, Port, and HQ (constant across standard *AW1* maps).
- **Optimal Production Rule ("Fill Your Bases"):** Every empty factory wastes a turn's **unit action slot**—high-level *AW* favors flooding cheap `1,000G` **Infantry** every turn to screen tanks, absorb hits, feed capture chains, and keep *unit count* ahead of the opponent's action economy.
- **No-RNG Snowball Check:** Because CO Power meters fill **from *both* dealing AND receiving fund-value damage**, losing units actually *accelerates* the trailing player's **CO Power** comeback—an elegant rubber-band mechanic (though later entries exacerbated power swings via Super CO Powers!).

---

## 7. Walkthrough-Grounded Mission-by-Mission / Signature-Encounter Forensics

Grounded in StrategyWiki's campaign ledger, Wars Wiki's mission specs, and StoneMonkWisdom's / Jumpin Jonny's oEmbed-verified walkthroughs:

1. **Field Training (`Lessons 1–14`, Nell & Olaf):**
   - *Design Forensics:* Rather than dumping a 60-page manual, *Field Training* isolates **one verb per 3-minute puzzle**—moving (`Troop Orders`), parking in woods/cities (`Terrain Intel`), 2-turn HQ capturing (`Base Capture`), adjacent resupply (`APC ABCs`), and unseen woods ambushes (`Fog of War`). By Lesson 14 (*Special Intel*), players have absorbed *more* combined-arms rules than most PC wargames teach in ten hours—**zero walls of text**.

2. **Mission 11 / *Sami's Debut!* (Jumpin Jonny Gaming, `S2HSrHC3w1o`):**
   - *Design Forensics:* After forcing players through balanced (*Andy*) and armor-brawl (*Max*) styles, the campaign hands command to **Sami** to dramatize **capture tempo**. Infantry and Mechs move swiftly through forests/mountains, capturing cities in **1.5 turns (effectively 2 turns even when slightly damaged, faster than normal wounded infantry)** while *Double Time* unlocks shock HQ-steals past entrenched enemy tanks. Teaching asymmetric faction mechanics through forced one-off campaign spotlights prevents players from sticking rigidly to tank blobs.

3. **Yellow Comet Speed-Gate (*Kanbei Arrives!* / *Mighty Kanbei!* / *Kanbei's Error?*):**
   - *Design Forensics:* Rather than arbitrary menu difficulty toggles, *Advance Wars* weaves **skill-gated secret content** directly into mission pacing: clearing Kanbei's three tough 120/120 defensive maps within **8, 10, and 12 days** unlocks **Sonja's hidden Fog-of-War detective arc**—exposing the *Clone Andy* conspiracy and rewarding mastery with deeper narrative context.

4. **Mission 21: *The Final Battle!* vs. Sturm (`9DijC6q_S3Q`, `5Ol36jFZU6Y`, Wars Wiki):**
   - *Map & Economy Architecture:* The **only 4-army map** in *AW1*—the player simultaneously commands **three distinct allied factions** on a giant pincer battlefield: **Orange Star** (center: *Andy*, 4 Cities / 2 Bases), **Blue Moon** (west: *Max*, *Olaf*, or *Grit*, 4 Cities / 2 Bases), and **Green Earth** (east: *Sami*, *Kanbei*, *Eagle*, or *Drake*, 4 Cities / 2 Bases) converging against **Black Hole** (*Sturm*, **19 Cities / 4 Bases / 2 Airports** in Normal Campaign; **15 Cities / 3 Bases / 3 Airports** in Advance Campaign!) ([Wars Wiki, 2026](https://warswiki.org/wiki/The_Final_Battle!)).
   - *Walkthrough Breakdown (StoneMonkWisdom, `9DijC6q_S3Q`):* With **Grit** shelling western chokepoints safely behind mountain walls, **Andy** absorbing Sturm's center push (and healing chip damage with *Hyper Repair*), and **Eagle** bombing the eastern bases via *Lightning Strike* double-turns, players must **bait** ***Meteor Strike***! Because Sturm's AI targets the **highest fund-value cluster** (subtracting friendly-fire value against his own units), veterans park cheap `1,000G` Infantry near his front and split expensive `16,000G` Md. Tanks—or intentionally clump beside Sturm's high-value units so his own meteor blasts his army! S-Rank requires finishing in **≤14 days** (perfect speed: **≤12 days**). *(Notably, 2023's Re-Boot Camp replaced the hidden unlock rules here by letting players freely pick left/right allied COs before starting!)*

---

## 8. Design Post-Mortem — Peak Brilliance vs. Worst Friction Point

### Peak Brilliance: Instant Semantic Clarity & Play-First Onboarding
*Advance Wars* achieved **92/100 Metacritic** and a retroactive **10/10 from *Edge*** by stripping turn-based war strategy down to pure jewel-like clarity: every HP pip is visible at a glance, every terrain tile shouts its defense stars, every engagement displays exact rounded damage *before* you commit, and zero manual reading is required. The **CO asymmetry layer** multiplied 18 basic military units into dozens of distinct tactical puzzles with almost zero extra art or UI overhead—an efficiency feat every modern indie studio still chases.

### Worst Friction Point: CO Balance Volatility, AI Cheating & Late-Game Campaign Repetition
1. **Severely Broken CO Tiers:** In *AW1*, **Max** (`150%` direct-fire ATK), **Grit** (`+1` indirect range), and **Sami** (tempo capture) trivially overshadow *Andy* and *Sonja*, while *Sturm*'s 130/80 campaign stats plus `8-HP` *Meteor Strike* can feel unfair to unspoiled newcomers who arrive with suboptimal *Olaf/Drake* ally pairings locked in by early blind choices.
2. **Opaque AI FoW Cheating:** Discovering that computer units march directly toward player locations inside Fog of War (short of woods/reefs) erodes fairness in later stealth/forest missions ([IGN, 2010](https://www.ign.com/articles/2010/05/18/advance-wars-947753-walkthrough-1090871)).
3. **S-Rank / Unlock Grind & Formulaic Mid-Game:** Unlocking COs and War Room maps through strict hidden speed thresholds—and repeating similar combined-arms build orders (Infantry spam + Tanks + Artillery)—was cited even in 2023 *Re-Boot Camp* reviews as *"monotonous"* across long back-to-back sessions ([CGMagazine, 2023](https://www.cgmagonline.com/review/game/advance-wars-1-2-re-boot-camp/)).
4. **No Native Online Async PvP in 2001/2023:** *Advance Wars*' natural suitability for **correspondence chess-style PvP** went largely untapped officially—leaving volunteer-run ***Advance Wars By Web (AWBW)*** to preserve competitive balance, move planners, and Elo leagues for 20+ years.

---

## 9. Visual & Tactical UI Evidence

> [!NOTE]
> **Asset Provenance Disclosure:** Figure 6.1 is an **authentic 2001 Game Boy Advance (`240×160` native PNG) live gameplay capture from Wikipedia** ([`File:GBA Advance Wars.png`](https://en.wikipedia.org/wiki/File:GBA_Advance_Wars.png)). Figures 6.2 and 6.3 preserve the two distinct YouTube cover/key-art thumbnails illustrating the franchise's branding evolution from GBA retail box art to the 2023 Switch remake (`advance_wars_yt_ZZRHClYTb7E.jpg` is a byte-identical duplicate of `5Ol36jFZU6Y.jpg` and remains omitted).

![Advance Wars 2001 Game Boy Advance live tactical map screenshot from Wikipedia](../screenshots/advance_wars_wiki_01.png)
*Figure 6.1: Authentic **2001 Game Boy Advance** tactical grid capture (`240×160` native PNG) of *Advance Wars* ([Wikipedia — `File:GBA Advance Wars.png`](https://en.wikipedia.org/wiki/File:GBA_Advance_Wars.png)). Showcases Intelligent Systems' iconic **instant semantic readability**: a compact upper-right banner tracks `DAY 1` and active CO `Sami` (with cropped portrait), while three starkly color-coded armies converge on adjacent central HQs flanked by mountains, blue/green trees, cities, and gray roads — **Blue Moon** infantry, mechs, APC, tank, and artillery (top-left), **Orange Star** infantry, mechs, tanks, and a wounded `3`-HP unit on the top road (right), and **Green Earth** infantry, mechs, and armor including one dimmed, already-acted unit on the bottom road (south). Every faction reads instantaneously even on a tiny unlit 2001 LCD.*

![Advance Wars 2001 Game Boy Advance retail box art thumbnail](../screenshots/advance_wars_yt_7Zv-kXPSPug.jpg)
*Figure 6.2: Original 2001 **Game Boy Advance** retail box-art render (YouTube thumbnail for katkillad's GBA longplay `7Zv-kXPSPug`). Highlights Nintendo's deliberately approachable **"pop" toy-soldier branding**—Andy, Max, and Sami perched atop a brightly painted orange cartoon tank—paired with the `"Link It Up! 1 Game Pak / 4 Players"` marketing badge that turned local turn-based multiplayer into a GBA launch-year differentiator.*

![Advance Wars 1+2 Re-Boot Camp 2023 Nintendo Switch key art thumbnail](../screenshots/advance_wars_yt_5Ol36jFZU6Y.jpg)
*Figure 6.3: **2023 Nintendo Switch remake** key art for *Advance Wars 1+2: Re-Boot Camp* developed by WayForward (YouTube thumbnail for Gaming Longplays `5Ol36jFZU6Y`; `advance_wars_yt_ZZRHClYTb7E.jpg` is visually identical and therefore omitted). Re-interprets the exact 2001 trio-on-a-tank composition in crisp cel-shaded digital illustration beneath the blue wrench logo, illustrating the franchise's 22-year visual continuity.*

---

## 10. Senior PM Product Takeaways (Adopt Today vs. Retire / Modernize)

| Design Dimension | Adopt Today (Proven Retention & Depth Lever) | Retire / Modernize (Avoid 2001 Friction) |
| :--- | :--- | :--- |
| **Onboarding Architecture** | **Play-first micro-lessons** (14 focused 2–5 min maps, zero text manuals) + **optional skip** for veterans. Still the gold standard for teaching SRPGs. | Locking story/CO unlocks behind obscure, un-signposted turn-count thresholds (fixed in *Re-Boot Camp*'s selectable finale COs). |
| **Combat Math & Transparency** | **Near-deterministic combat previews** (capped 0–9% bonus variance) + **first-strike HP degradation**—players trust every loss is their own tactical mistake. | Hiding true internal HP (1–100) behind rounded visual pips (1–10) that create opaque lethal-damage guesswork for high-skill players. |
| **Roster Leverage / Content ROI** | **Asymmetric commanders over 18 shared units** multiplies replayability and faction fantasy on a **tiny art/animation budget**—ideal for 1–5 dev indie teams. | Ship-time CO balance cliffs (*Max 150%*, *Sturm 130/80*). Expose configurable bans/tiers and balance patches for competitive longevity. |
| **Multiplayer & Community Tail** | Bake **asynchronous turn-by-turn online PvP + built-in Map Editor + Replay/Move Planner** directly into launch scope (mirroring *AWBW*'s 20-year retention engine). | Cable-only / live-wait matchmaking that strands adults with busy schedules. |
| **Campaign Anti-Snowball** | **Symmetric damage-charged powers** (taking hits fuels comebacks) + expendable units removing reset-on-death fatigue. | **AI Fog-of-War cheating**—players detect omniscient enemy routing instantly; enforce fair, readable AI perception rules. |

---

## 11. References & Primary Sources

1. Wikipedia (2026). *Advance Wars* — dates, 9/11 delay, *Game Boy Wars Advance 1+2*, development quotes (Shimojo, Nishimura), Metacritic 92/100, *Edge* 10/10, *Re-Boot Camp*. <https://en.wikipedia.org/wiki/Advance_Wars>
2. Prima Games (2023). *Advance Wars 1 + 2: Re-Boot Camp Metascore Revealed* (Switch Metascore 83/100; AW2 Metascore 89/100). <https://primagames.com/tips/advance-wars-1-2-re-boot-camp-metascore-revealed>
3. CGMagazine (2023). *Advance Wars 1+2: Re-Boot Camp (Nintendo Switch) Review* (MSRP \$59.99, WayForward, repetition critique). <https://www.cgmagonline.com/review/game/advance-wars-1-2-re-boot-camp/>
4. Video Game Sales Wiki / Fandom (2026). *Wars* — regional tracked sales (~401K NA, ~200K* EU, 38.7K JP 1+2, 1M+ AW sub-series). <https://vgsales.fandom.com/wiki/Wars>
5. Advance Wars By Web (AWBW) Wiki (2026). *Damage Formula* — exact equation, rounding quirks, base damage table, Luck, counterattacks. <https://awbw.fandom.com/wiki/Damage_Formula>
6. Advance Wars By Web (AWBW) Wiki (2026). *Units* — resupply, repair costs, indirect range modifiers. <https://awbw.fandom.com/wiki/Units>
7. Advance Wars By Web Official Guide (2026). *FAQ — Move Planner, Calculator & Replay Architecture*. <https://awbw.amarriner.com/guide.php>
8. StrategyWiki (2026). *Advance Wars/COs* — full 11-CO passive & CO Power ledger. <https://strategywiki.org/wiki/Advance_Wars/COs>
9. Wars Wiki (2024). *The Final Battle!* — 4-army map specs, property counts, unlock conditions, S-Rank turn limits. <https://warswiki.org/wiki/The_Final_Battle!>
10. Wars Wiki (2026). *Sturm* — Campaign vs. VS stats, 50,000G meter, *Meteor Strike* mechanics. <https://warswiki.org/wiki/Sturm>
11. Advance Wars Wiki / Fandom (2026). *Advance Wars (game)* — Field Training syllabus & plot summary. <https://advancewars.fandom.com/wiki/Advance_Wars_(game)>
12. Uiraya (2002). *Advance Wars - CO FAQ*, GameFAQs. <https://gamefaqs.gamespot.com/gba/471043-advance-wars/faqs/14502>
13. IGN (2010/2013). *Advance Wars Walkthrough* — AI heuristics & Fog-of-War asymmetry. <https://www.ign.com/articles/2010/05/18/advance-wars-947753-walkthrough-1090871>
14. IGN (2014). *Levels 21–22 — Advance Wars Guide*. <https://www.ign.com/wikis/advance-wars/Levels_21-22>
15. HowLongToBeat (2026). *Advance Wars* (15.5 hrs Main / 34 hrs Completionist). <https://howlongtobeat.com/game/204>
16. oEmbed-Verified YouTube Corpus: katkillad ([*GBA Longplay Part 2*](https://www.youtube.com/watch?v=7Zv-kXPSPug)); StoneMonkWisdom ([*Mission 21: The Final Battle!*](https://www.youtube.com/watch?v=9DijC6q_S3Q)); Gaming Longplays ([*Re-Boot Camp AW1 4/4*](https://www.youtube.com/watch?v=5Ol36jFZU6Y), [*Re-Boot Camp AW2 2/6*](https://www.youtube.com/watch?v=ZZRHClYTb7E)); Jumpin Jonny Gaming ([*Mission 11 Sami's Debut*](https://www.youtube.com/watch?v=S2HSrHC3w1o), [*AW2 Mission 16 Factory Blues*](https://www.youtube.com/watch?v=P39IT--GLBo)).
17. Wikipedia. *File:GBA Advance Wars.png* (2001 Game Boy Advance live tactical map capture). <https://en.wikipedia.org/wiki/File:GBA_Advance_Wars.png>

[← Topic Index](../README.md) | [← Previous](./08_jagged_alliance_2.md) | [Next →](./10_silent_storm.md)
