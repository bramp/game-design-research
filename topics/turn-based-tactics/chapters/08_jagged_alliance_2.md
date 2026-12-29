[← Topic Index](../README.md) | [← Previous](./07_final_fantasy_tactics.md) | [Next →](./09_advance_wars.md)

# Case Study 5: Jagged Alliance 2 (1999) & the 1.13 Community Overhaul

## 1. Metadata & Critical Dossier Table

| Field | Detail |
| :--- | :--- |
| **Title** | *Jagged Alliance 2* (original 1999 release); *Gold Pack* (2002); *Wildfire* (2004/2005); *v1.13* community overhaul (2005–present); *JA2-Stracciatella* cross-platform runtime (2006–present) |
| **Developer** | Sir-Tech Canada (original & *Unfinished Business*); i-Deal Games (*Wildfire*); The Bear's Pit / open-source community (*v1.13* & *JA2-Stracciatella*) |
| **Publisher** | TalonSoft (NA, 1999); TopWare Interactive (EU, 1999); Strategy First (*Gold Pack* 2002, *Wildfire* 2004, Steam 2006); Zuxxez Entertainment (*Wildfire* v6, EU 2005) |
| **Original Release Dates** | Windows — GER: April 19, 1999; NA: July 23, 1999; EU: August 6, 1999 ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Jagged_Alliance_2)) |
| **Key Expansions & Ports** | *Unfinished Business / JA 2.5* (Dec 5, 2000); Linux (Tribsoft, Feb 26, 2001); *Gold Pack* v1.12 (Aug 6, 2002; Steam Jul 2006); *Wildfire* (2004, source code bundled non-commercially); OS X (Nov 15, 2013); *JA2-Stracciatella* v0.22.1 (Oct 6, 2025) ([JA2-Stracciatella, 2025](https://ja2-stracciatella.github.io/)) |
| **Lead Credits** | Director / Producer: Ian Currie; Designers: Ian Currie, Shaun Lyng, Linda Currie; Lead Programmer: Andrew T. Emmons; Artist: Scot Loving; Writer: Shaun Lyng; Composer: Kevin Manthei ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Jagged_Alliance_2)) |
| **Engine / Hardware Target** | Custom 2D isometric C/C++ engine (640×480 native, 16-bit color; *Wildfire* v6 raised to 1024×768); source code released under a non-commercial license with *Wildfire* in 2004, enabling SDL cross-platform ports and XML externalization ([JA2-Stracciatella History, 2025](https://ja2-stracciatella.github.io/history/)) |
| **Grid, Camera & Turn Model** | Fixed-angle oblique 2D isometric square-tile grid (with flat-roof vertical layer); **hybrid real-time exploration / turn-based combat** triggered on mutual sightline contact; granular Action Points (AP) with dynamic **interrupts** |
| **Critical Reception** | GameRankings: **85.09%** aggregate; *GameSpot* **8.8/10**; *IGN* **8.5/10**; *Computer Gaming World* **4.5/5** (Editor's Choice); *Computer Games Strategy Plus* **5/5**; *PC Gamer UK* **83/100**; *PC Gamer US* **74/100**; *PC Zone* **80/100** ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Jagged_Alliance_2)) |
| **Live Digital Storefront Notes** | *Jagged Alliance 2 Gold* listed on Steam (App `1620`, MSRP \$19.99, frequent 80% discounts to \$3.99) ([Steam, 2026](https://store.steampowered.com/app/1620/Jagged_Alliance_2_Gold/)). *Wildfire* (App `215930`) holds **Mostly Positive (79%, 1,389 user reviews)** ([Steam Wildfire, 2026](https://store.steampowered.com/app/215930/Jagged_Alliance_2_Wildfire/)). |
| **Commercial Performance** | **Disclosed Actual / Regional Tracker:** Germany surpassed **100,000 units** by Oct 1999 (#1 German PC chart Apr–May 1999; later >150,000 per *GameSpot* 2000 report). North America retail flopped at **24,000 units** through end-1999 (PC Data), earning a *GameSpot* "Best Game No One Played" nomination ([GameSpot, 2000](https://www.gamespot.com/articles/jagged-alliance-25-near/1100-2626313/); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Jagged_Alliance_2)). **Third-Party Estimate:** Global estimates ranged 150,000–500,000, with team member Chris Camfield estimating **~300,000 units** by 2006 (*Pelit*). |
| **Typical Playtime** | *Gold Pack*: Main Story **36.5 hrs**, Main + Sides **52.5 hrs**, Completionist **68 hrs**; vanilla base entry lists up to 61.5 hrs (Main + Extras) / 160 hrs completionist ([HowLongToBeat, 2026](https://howlongtobeat.com/game/4792); [HLTB Base, 2026](https://howlongtobeat.com/game/15740)) |
| **Direct Lineage** | Evolves from *Jagged Alliance* (1994) & *Deadly Games* (1995) and *UFO: Enemy Unknown* (1994); directly spawns Russian "JA-like" successors (*Brigade E5*, *7.62 High Calibre*), *Silent Storm* (2003), *Jagged Alliance: Back in Action* (2012), *Jagged Alliance 3* (2023), and *v1.13* tactical modding culture ([JA2-Stracciatella History, 2025](https://ja2-stracciatella.github.io/history/)) |

*Note on Metacritic:* Original 1999 PC release predates comprehensive Metacritic back-catalog scoring; its Metacritic entry carries no numeric critic Metascore, so **GameRankings (85.09%)** and individual contemporaneous outlet reviews serve as the primary critical benchmark ([Metacritic, 2026](https://www.metacritic.com/game/jagged-alliance-2/)).

---

## 2. Walkthrough Video & Re-Read Primary Source Corpus

This case study synthesizes re-read archival manuals, contemporary guides, open-source runtime documentation, forum wikis, and eight oEmbed-verified YouTube video sources spanning vanilla, *Stracciatella*, and *v1.13*:

1. **YouTube Longplays, Reviews & Tutorials (oEmbed HTTP-200 verified):**
   - Indigo Gaming, [*Jagged Alliance 2 Review & Beginner's Guide*](https://www.youtube.com/watch?v=E1CXEh_sv6E) — comprehensive structural overview of strategic-to-tactical onboarding, tone, and why *JA2* remains the sandbox mercenary benchmark.
   - Zemalf, [*JAGGED ALLIANCE 2 | Part 1 | I.M.P Merc Creation and Hiring Mercs | v1.12 with Stracciatella*](https://www.youtube.com/watch?v=vleBBrot3z0) — canonical walkthrough of the opening I.M.P. personality quiz, A.I.M. contract budgeting, and initial Omerta dropzone prep.
   - Zemalf, [*JAGGED ALLIANCE 2 | Part 31 | Tixa J9 1/2*](https://www.youtube.com/watch?v=gJvqe2p2J3A) — direct tactical infiltration reference matching Figure 5.1 (`J9: Tixa Dungeon`).
   - TheBlueDragon, [*Jagged Alliance 2 Classic HD Gameplay (PC)*](https://www.youtube.com/watch?v=V-VAyx34yIc) — visual framing of high-resolution tactical play and nighttime engagement pacing.
   - Just Some Bozo, [*Getting Involved - Jagged Alliance 2 - Part 1*](https://www.youtube.com/watch?v=d5iM3ACokc8) — onboarding friction and first-sector firefights through a newcomer lens.
   - Squakenet, [*Jagged Alliance 2 gameplay (PC Game, 1999)*](https://www.youtube.com/watch?v=n8F8Gy-xwcM) — archival footage of the unmodded 1999 640×480 presentation.
   - Ardgal Alkeides, [*Jagged Alliance 2 - Tutorial for new players*](https://www.youtube.com/watch?v=za9ZxUor66o) — stance, AP reservation, aimed shot increments, and inventory tutorials.
   - Eyedicious, [*[ Jagged Alliance 2 1.13 ] Fresh start*](https://www.youtube.com/watch?v=MDcuWcgPANM) — comparison baseline demonstrating *v1.13*'s expanded gear, LBE inventory, and XML-tuned early difficulty.
2. **Primary Written Guides & Sector Atlases:**
   - Lilura1, [*Jagged Alliance 2 Maps: Sector Guide*](https://lilura1.blogspot.com/p/jagged-alliance-2.html) — verified sector-by-sector quest triggers for Omerta (`A9`/`A10`), Drassen (`B13`/`C13`/`D13`), Skyrider random spawns (`B15`, `C16`, `D12`, `E14`), Pablo's \$20 bribe, and Father Walker.
   - GameFAQs archives: ND's [*Strategy Guide*](https://gamefaqs.gamespot.com/pc/197667-jagged-alliance-2/faqs/2543) (loyalty & militia mechanics) and BRobinson's [*Strategy Guide*](https://gamefaqs.gamespot.com/pc/197667-jagged-alliance-2/faqs/2542) (stealth aiming & instant-kill mechanics).
   - Andy "NS" Chorosinski, [*Jagged Alliance 2 Unofficial Guide PC*](https://archive.org/stream/Jagged_Alliance_2_Unofficial_Guide_PC/Jagged_Alliance_2_Unofficial_Guide_PC_djvu.txt) (Internet Archive) — baseline attributes, energy, morale, and town-loyalty references.
   - Hélio "Patusco" Andrade, [*Jagged Alliance 2 Strategy Guide*](https://www.scribd.com/document/85486060/Patuscos-JA2-Strategy-Gui3) — multi-squad pincer attacks, Bobby Ray's Day 8 restock timing, and skill-training exploits.
3. **Open-Source History & *v1.13* Documentation:**
   - [*JA2-Stracciatella* Official Site](https://ja2-stracciatella.github.io/), [Historical Timeline](https://ja2-stracciatella.github.io/history/), and [GitHub Repository](https://github.com/ja2-stracciatella/ja2-stracciatella) — documenting v1.06 vs. v1.12 Gold, the 2004 *Wildfire* source release, and ongoing cross-platform maintenance through Release 0.22.1 (October 2025).
   - [*JA2 v1.13* PBworks Index](http://ja2v113.pbworks.com/Mods-and-projects) and [The Bear's Pit Release Thread](https://thepit.ja-galaxy-forum.com/index.php?t=msg&th=24648&goto=362857&) — cataloging XML externalization, New Chance-to-Hit (`NCTH`), Load-Bearing Equipment (`LBE`), `HAM`, and `S.T.O.M.P.`.
   - [*JA2 v1.13* Mercenary Database](https://ja2.aufdemsofa.ch/) and [Jagged Alliance Wiki: Skills (stats)](https://jaggedalliance.fandom.com/wiki/Skills_(stats)) — stat thresholds, health labels, and perk modifiers.

---

## 3. Macro-Structure, Campaign / Strategic-Tactical Topology & Mermaid Diagram

*Jagged Alliance 2* represents the pinnacle of **coupled strategic-tactical sandbox architecture** in 1990s PC gaming. Where *UFO: Enemy Unknown* (1994) generated randomized tactical missions from a global radar interception layer (*Geoscape*), Sir-Tech Canada replaced procedural UFO sites with a **hand-authored, contiguous 16×16 sector grid (256 map squares, rows A–P, columns 1–16)** representing the fictional Latin American dictatorship of Arulco. Players can walk seamlessly from the northern dropzone of Omerta (`A9`) all the way south to Queen Deidranna's palace in Meduna (`P3`) without scripted mission gates—or linger for weeks running arms-smuggling errands, fighting underground bloodcats, clearing optional Sci-Fi Mode Crepitus hives, and training local militias.

The macro-loop is anchored by an in-fiction **diegetic laptop OS** accessed from the strategic map screen. Inside this desktop interface, players read emails from exiled monarch Enrico Chivaldori, hire or renew mercenaries from two competing agencies (**A.I.M.**, the Association of International Mercenaries, and **M.E.R.C.**, a cheaper rival unlocked after Drassen), order firearms and attachments online via **Bobby Ray's Guns 'N Things** (shipped to the Drassen airport), track quest logs, and inspect financial cash flow. Because mercenary contracts run on **real-time calendar days** (1-day, 1-week, or 2-week billing windows), every hour spent repairing rifles, healing wounds, walking between sectors, or training militia carries direct payroll burn.

```mermaid
flowchart TD
    A["Strategic Map Layer (16x16 Arulco Grid, Real-Time Clock)"] --> B["Diegetic Laptop OS (AIM / MERC Hiring, Bobby Ray's, Emails)"]
    A --> C["Sector Assignments (Squad Travel, Militia, Doctor, Repair, Train)"]
    B --> D["Cash-Flow Loop (Silver & Gold Mines, Daily Payroll Burn)"]
    C --> D
    C --> E["Sector Entry (Multi-Direction Deployment + Day/Night Timing)"]
    E --> F["Tactical Real-Time Recon (Stealth, Looting, Roof Access, NPCs)"]
    F -->|"Mutual Sightline Contact"| G["Turn-Based Combat (Granular AP, Interrupts, Ballistics)"]
    G -->|"2 Turns Without Contact / All Clear"| F
    G -->|"Liberate Mine / Town"| H["Town Loyalty Rise -> Unlock Militia Training & Higher Mine Yield"]
    H --> A
```

**Strategic Pacing & Freedom:** Notably, Ian Currie's team rejected multiplayer precisely to protect this non-linear RPG world state ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Jagged_Alliance_2)). Players may liberate cities in almost any order—the standard recommended flow proceeds Omerta → Drassen → Chitzena/Cambria/Alma → Grumm → Balime/Orta/Tixa → Meduna—but bold veterans can skip straight toward Alma for military-grade rifles or night-raid Drassen Airport on Day 1. Meanwhile, the strategic map **pushes back** dynamically: Deidranna dispatches mobile patrol squads along highways to retake undefended mines, forcing players either to station rotating militias or intercept patrols in open-road ambushes.

**Two-Tier Official & Community Evolution:** Understanding *JA2*'s macro-structure also requires distinguishing its three historical builds:

```mermaid
flowchart LR
    V1["Vanilla JA2 v1.06 (1999, 640x480)"] --> UB["Unfinished Business / JA 2.5 (2000, Linear + Editor)"]
    V1 --> GOLD["JA2 Gold Pack v1.12 (2002, Ironman/Timed Options)"]
    UB --> GOLD
    GOLD --> WF["Wildfire v5/v6 (2004/2005, Source Release)"]
    WF --> STRAC["JA2-Stracciatella (2006-2025, SDL Fidelity Port)"]
    WF --> V113["JA2 v1.13 (2005+, XML Externalization, NCTH, LBE)"]
    V113 --> SUB["Total Conversions (Urban Chaos 1.13, Arulco Revisited, HAM)"]
```

Notice the sharp architectural contrast between *Unfinished Business* (which stripped out the open strategic map for a linear, few-hour gauntlet—and was panned for it) and the **2004 *Wildfire* source-code release**, which spawned *both* a conservative preservation branch (*Stracciatella*, v0.22.1 in October 2025) and the most ambitious community systems overhaul in tactics history (*v1.13*).

---

## 4. Spatial Battlefield Atlas, Grid/Cover Grammar & Readability Analysis

Every Arulco sector renders as a **fixed-angle oblique isometric 2D tile map** with a **two-tier verticality model** (ground level plus climbable flat rooftops, alongside distinct underground subterranean sectors for mines, Tixa's dungeon, and rebel/Orta basements). While *JA2* lacks a visual fog-of-war shroud over already-explored terrain, enemy units remain invisible until an allied mercenary or militia member establishes line-of-sight (LoS) or hears nearby movement/gunfire ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Jagged_Alliance_2)).

Key spatial grammar innovations that defined late-1990s tactical readability include:

1. **Three-Stance Silhouette & Hit-Box Physics:** Standing, crouching, and crawling (prone) are not cosmetic animations—they directly reshape bullet collision trajectories, line-of-sight clearance over waist-high walls, AP firing modifiers, and visual exposure. Going prone behind sandbags or low concrete curbs shrinks incoming hit probability dramatically, while crouching lets mercenaries peer over window sills.
2. **True Destructible 2D Architecture:** Walls, wooden doors, fences, windows, and interior partitions can be blasted open with TNT, C4, LAW rockets, grenades, or mortars—permanently opening fresh breach lanes out of killboxes and denying snipers rooftop cover. Locks can be picked, blown off with shotguns/C4, or forced with crowbars depending on squad skills.
3. **Diurnal Lighting & Night-Ops Readability:** Sector time matches the live strategic clock down to the minute (`Day 8, 21:31` in Figure 5.3). Night combat compresses visual detection radii severely unless combatants deploy **Night Vision Goggles (NVGs)**, **UV goggles**, **flare / break-lights**, or muzzle flashes. Critically, ambient gunfire and illuminated doorways briefly expose shooters—turning night raids into high-stakes asymmetric ambushes where *Night Ops* specialists with suppressed SMGs and extended ears dominate larger daylight forces.
4. **Multi-Edge Entry & Pincer Staging:** Most sectors allow entry from **any cardinal edge** matching the strategic map vector, and unchecking "Go to Sector" lets players launch **multi-squad simultaneous pincers** entering north and east edges together to flank entrenched defenders ([Andrade Guide, 2000](https://www.scribd.com/document/85486060/Patuscos-JA2-Strategy-Gui3)).
5. **Tactical Sightline & Sound Signifiers:** Unseen footsteps or off-screen door clicks register as directional acoustic indicators (red question marks / noise cues), prompting cautious corner-peeking (`Alt` key movement) or grenade blind-tossing. In *v1.13*, toggleable **line-of-sight and cover overlay indicators** modernize the otherwise unlabelled 1999 tile grammar—showing precisely which tiles lie in enemy vision cones or offer flanking exposure without requiring memorized pixel-hunting.

---

## 5. Squad Roster, Classes/Loadouts & Enemy AI Behavior Ledger

Unlike *UFO: Enemy Unknown*'s nameless, disposable rookies, *Jagged Alliance 2* operates **without rigid classes**. Instead, **over 60 voiced mercenaries** in vanilla (**over 130** in *v1.13*) possess handcrafted personalities, portraits, email threads, daily fee contracts, inter-merc friendships/hatreds, and 100-point attribute/skill profiles ([NamuWiki JA2, 2026](https://en.namu.wiki/w/%EC%9E%AC%EA%B8%B0%EB%93%9C%20%EC%96%BC%EB%9D%BC%EC%9D%B4%EC%96%B8%EC%8A%A4%202); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Jagged_Alliance_2)). Squad size caps at **6 mercenaries per squad** (up to 18 total hired mercs in vanilla; *Wildfire* v6 raises active squad size to 10; *v1.13* makes squad and roster caps XML-configurable).

### Mercenary Archetype & Recruitment Channels

| Channel | Representative Roster Examples | Economic & Mechanical Role | Social / Personality Hooks |
| :--- | :--- | :--- | :--- |
| **I.M.P. Custom Merc** | Player-created merc (e.g., *Fusty* / Justin Hall in Fig. 5.2) | **\$0 daily salary** (`CONTRACT N/A`); created via psychological multiple-choice quiz | Free long-term core anchor; quiz assigns personality traits (e.g., Psycho, Optimist, Loner) and up to 2 specialties |
| **A.I.M. (High/Mid Tier)** | *Wolf*, *Buns*, *Spider*, *Hitman*, *Blood*, *Nails*, *Lynx*, *Raven* | Paid 1-day, 1-week, or 2-week contracts; gear scales with starting tier; **salaries jump ~25% per Level-up** | Refuse hire if disliked rival is on payroll; boost morale with friends; quit if morale collapses or unpaid |
| **M.E.R.C. (Budget Tier)** | *Biff*, *Flo*, *Razor*, *Haywire*; late unlocks *Cougar*, *Gaston*, *Stoji* | Ultra-cheap early labor (repair, militia training, mule); unlocked progressively via total spend (else goes bankrupt) | Comedic underdog archetypes ("psycho squad" synergies with Fidel/Razor/Buzz) |
| **Arulco RPCs (Locals)** | *Ira* (Omerta), *Dimitri*, *Carlos*, *Miguel*, *Shank*, *Dynamo*, *Conrad* | **\$0 salary** (rebel idealists) or low fixed fees; low initial stats offset by zero burn and high growth potential | Unlock regional lore, quests (e.g., Ira negotiates Father Walker's food run), and emotional stakes |

### Core Stats, Specialties & Gear Modularity

- **Physical & Mental Attributes (0–100):** Health (`HLT`, governs HP and stamina cap), Agility (`AGI`, governs AP ceiling, stealth, and dodging), Dexterity (`DEX`, melee, throwing, lockpicking, repairs, healing), Strength (`STR`, carry weight & melee damage), Wisdom (`WIS`, learning speed and trap detection), and Leadership (`LDR`, militia training speed & NPC negotiations).
- **Skills (0–100) + Level (`LVL` 1–10):** Marksmanship (`MRK`), Mechanical (`MEC`), Explosives (`EXP`), and Medical (`MED`). Note a classic *JA2* economic wrinkle: a merc with **0** in a skill can never raise it, while leveling `LVL` raises interrupt priority, trap spotting, and stealth—*but increases A.I.M./M.E.R.C. contract renewal rates* ([Strategy Guide, 2000](https://www.scribd.com/doc/121342541/Jagged-Alliance-2-Strategy-Guide)).
- **Specialties / Traits:** Up to two levels (e.g., *Night Ops*, *Stealthy*, *Auto Weapons*, *Heavy Weapons*, *Ambidextrous*, *Throwing*, *Martial Arts*, *Lockpicking*, *Teaching*, *Electronics*). *v1.13* expands this via `S.T.O.M.P.` into rich multi-tier class-like professions such as *Marksman*, *Machinegunner*, *Ranger*, *Gunfighter*, *Bombardier*, and *Covert Ops* ([JA2 v1.13 PBworks, 2015](http://ja2v113.pbworks.com/Mods-and-projects)).
- **Dual-Hand & Modular Attachments:** Mercs can wield one rifle/heavy weapon or **dual-wield two one-handed firearms**. Attachments (silencers, scopes, laser sights, bipods, duckbills, barrel extenders, underbarrel grenade launchers) meaningfully shift AP draw, effective range, and stealth noise—expanded to **hundreds of real-world weapons and tactical vests (`LBE` / Load-Bearing Equipment)** in *v1.13*.

### Enemy AI Behavior Ledger

| Enemy Tier | Visual Cue | Typical Loadout | Observed Tactical AI Tendencies |
| :--- | :--- | :--- | :--- |
| **Admin / Yellowshirts** | Yellow uniforms | Pistols, `.38` revolvers, light SMGs, minimal armor | Guard early towns (Omerta, Drassen); easily lured into doorway killboxes; low interrupt level |
| **Regular Troops (Redshirts)** | Red shirts | SMGs, shotguns, early assault rifles, flak vests | Take cover inconsistently, throw grenades when clustered, patrol rooftops, radio/reinforce adjacent fights |
| **Elites (Blackshirts)** | Black tactical gear | Scoped ARs, LMGs, Spectra armor, NVGs, mortars, LAWs | High `LVL` interrupt rates, aggressive flanking, use **rooftop overwatch** and heavy explosives in Alma, Tixa, Orta, and Meduna |
| **Tanks (Meduna)** | Tracked armor | Main cannon + coaxial MG | Guard Meduna outer/palace sectors; require LAW rockets, mortars, or heavy explosives from cover |
| **Bloodcats & Crepitus** | Beasts / Giant bugs (Sci-Fi) | Melee / acid spit (zero ranged cover) | Rush noise sources in packs; reward hollow-point (`HP`) ammo, stealth elixirs, and chokepoint killboxes |

Critics noted early on that *JA2*'s AI exhibits **"smart moments alongside crude blindspots"**—*Computer Gaming World*'s Jeff Green praised its hardcore mercenaries and replayability while explicitly critiquing uneven AI intelligence ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Jagged_Alliance_2)). Enemies frequently rush single-file through open doorways into pre-aimed interrupt arcs, and players can lure reluctant campers out by firing shots into the air ([DLH Strategy Archive, 2013](https://www.dlh.net/de/cheats/2594/jagged-alliance-2.html)).

---

## 6. Tactical Combat, Action-Economy & Encounter Taxonomy (Quantitative Breakdown)

*Jagged Alliance 2*'s enduring genius lies in its **continuous, risk-reward Action Point (AP) granular economy**—far more expressive than modern two-action systems, yet tightly bounded so turns rarely bloat into 100-TU spreadsheets.

### Granular AP Economy & Action Costs

In vanilla *JA2*, mercenaries typically command **up to 25 base AP per turn** (temporarily exceeding 25 with combat booster drugs such as Regeneration/Booster shots), scaling dynamically with `AGI`, `DEX`, `HLT`, `LVL`, current **Energy** (blue bar — depleted by running, stealth, hits, tear gas, and encumbrance), and **Health** (red bar — wounds scale AP down proportionally) ([NamuWiki JA2, 2026](https://en.namu.wiki/w/%EC%9E%AC%EA%B8%B0%EB%93%9C%20%EC%96%BC%EB%9D%BC%EC%9D%B4%EC%96%B8%EC%8A%A4%202); [JA2 v1.13 DB, 2026](https://ja2.aufdemsofa.ch/)). *JA2 v1.13* optionally rescales this to a **100-AP granular system** for finer weapon-timing calibration.

- **Carryover & Interrupt Economy:** Unspent AP **partially carries over** into the next round (up to a cap) and funds **real-time defensive interrupts** whenever an enemy steps into a merc's sight cone during the enemy phase. Higher `LVL` and `AGI` plus remaining AP govern interrupt win checks: if your merc wins the check, **the yellow `INTERRUPT!` banner fires** (seen in Figure 5.1), handing you immediate control mid-enemy-turn to shoot, drop prone, or throw a grenade before the enemy completes their move!
- **Incremental Aiming:** Right-clicking a targeted enemy steps up the aiming reticle in discrete **+1 AP aiming pips** (up to 4 extra AP in vanilla; further refined in *v1.13* with scopes and bipods). Each AP spent aiming buys sharp hit-chance gains—creating a constant trade-off between **snap shots**, **fully aimed headshots**, **burst fire** (3–5 rounds, penalized by recoil/range unless *Auto Weapons*), or **saving 5+ AP** to crouch/retreat back behind cover and hold an interrupt angle.
- **Body-Part Targeting:** Players explicitly target **Torso**, **Head** (harder hit, massive damage / instant-kill chance, bypasses chest armor), or **Legs** (crippling/knockdown utility).
- **Throw-Between-Mercs Action Chains:** Because inventory tossing costs minimal AP, veterans can **literally throw a scoped sniper rifle** across tiles to a teammate who still holds full AP—turning six separate AP pools into a single cooperative logistics network ([Strategy Guide, 2000](https://www.scribd.com/doc/121342541/Jagged-Alliance-2-Strategy-Guide)).

### Quantitative Comparison: Vanilla *JA2* (v1.12 Gold) vs. *JA2 v1.13* Community Overhaul

| System Dimension | Vanilla *JA2* / *Gold Pack* (1999–2002) | *JA2 v1.13* Community Overhaul (2005–present) |
| :--- | :--- | :--- |
| **AP Scale** | Up to **25 base AP** (boostable by drugs) | Configurable **25-AP** or **100-AP** precision scale |
| **Hit-Chance Model** | Classic *OCTH* (abstract `MRK` + range + aim AP + stance) | Optional **`NCTH`** (New Chance-to-Hit): muzzle velocity, optics, recoil, breathing, weapon length, sway |
| **Suppression Mechanics** | Limited/indirect morale drops | Explicit **suppression fire** pinning, shock, and cover-seeking (`HAM` integration) |
| **Inventory & Loadout** | Fixed grid slots (4 large / 8 small pockets + head/vest/legs) | Optional **`LBE` (New Inventory System)**: MOLLE vests, backpacks, mag pouches, hydration rigs |
| **Roster & Weapons** | ~60 mercenaries; ~70–80 era weapons | **130+ mercenaries** (adds *JA1* cast); **thousands of XML-moddable items**, ammo types, and attachments |
| **Configurability & Modding** | Hardcoded C/C++ structs | Externalized **`JA2_Options.INI` & XML tables**; plug-in sub-mods (*Urban Chaos 1.13*, *Arulco Revisited*, *S.T.O.M.P.*) |
| **Strategic Pushback** | Standard garrison & highway patrols | Optional massive counter-attacks (notably the infamous **Drassen Mine counter-attack**!) & roving militia |

### Militia, Mines & Loyalty Economy

Every liberated town sector tracks **Loyalty (0–100%)**. Once town loyalty crosses the activation threshold, mercenaries with high `LDR` (and *Teaching*) can run the **`TRAIN → MILITIA`** assignment (Figure 5.2). Training consumes **in-game hours + cash**, spawning batches of 10 **Green** militia up to a cap of **20 defenders per sector**, and subsequent passes promote Green → **Regular** → **Elite** militia. Militias **autonomously defend sectors** via auto-resolve (or live alongside the player if mercs are present!), freeing the player's expensive A.I.M. squad to push south toward Grumm, Tixa, and Meduna. Meanwhile, **five active mines** (Drassen, Chitzena, Cambria, Alma, Grumm; San Mona's mine is abandoned) scale daily dollar yield directly with **town loyalty %**—making Drassen Mine's \$8,360 (95%) figure visible in Figure 5.2 a direct mechanical reward for hearts-and-minds play rather than pure conquest.

### Learning & Stat Progression Formulae (Selected Verified Mechanics)

*JA2* uses pure **learn-by-doing + assigned training** rather than XP-point spending screens:
- **Attribute / Skill Gains:** Physical attributes advance by `+1` per **50 hidden progress points**; skills advance by `+1` per **25 progress points**, with diminishing probability as stats approach 100 ([NamuWiki Stats, 2026](https://en.namu.wiki/w/%EC%9E%AC%EA%B8%B0%EB%93%9C%20%EC%96%BC%EB%9D%BC%EC%9D%B4%EC%96%B8%EC%8A%A4%202/%EB%8A%A5%EB%A0%A5%EC%B9%98)).
- **Level Threshold:** Advancing `LVL` requires **Current Level × 350** experience points (kills, quest completions, successful field actions).
- **Doctor Healing Rate:** Governed in the released code by `(AGI + DEX + LVL * MED) / 500` (adjusted for doctor health/energy penalties)—notably rewarding **higher `LVL`** alongside raw `MED` score ([NamuWiki Stats, 2026](https://en.namu.wiki/w/%EC%9E%AC%EA%B8%B0%EB%93%9C%20%EC%96%BC%EB%9D%BC%EC%9D%B4%EC%96%B8%EC%8A%A4%202/%EB%8A%A5%EB%A0%A5%EC%B9%98)).
- **Health Readout Tiers (Hover Status):** `90+` Excellent, `75+` Strong, `60+` Healthy, `45+` Wounded, `30+` Poor, `15+` Critical, `0+` Dying ([JA2 v1.13 DB, 2026](https://ja2.aufdemsofa.ch/)).
- **Note on AP Formula & Unmodded Source Exactness:** While the community wiki notes base AP caps at 25 (driven primarily by `AGI`, `DEX`, `HLT`, `LVL`, and remaining Energy), exact integer divisor tables differ between vanilla v1.12 and *v1.13*'s customizable 100-AP conversion INI—and should be verified directly against the target build's `CalcActionPoints` function rather than assumed identical across forks.

---

## 7. Walkthrough-Grounded Mission-by-Mission / Signature-Encounter Forensics

Drawing directly from Lilura1's sector guide, Patusco's strategy guide, and Zemalf's *Stracciatella* walkthrough (`vleBBrot3z0`, `gJvqe2p2J3A`), four iconic locations illustrate *JA2*'s progression arc:

1. **Omerta (`A9` Dropzone → `A10` Rebel Hideout):**
   - *Tactical Beat:* Helicopters drop your opening squad into ruined village sector `A9` armed mostly with pistols, `.38` revolvers, or one starter rifle (if you front-loaded an expensive A.I.M. merc). Clearing the yellowshirt patrol triggers **Fatima** (`A9`), who accepts Enrico's letter and escorts you east to `A10`.
   - *Strategic Onboarding:* Inside `A10`'s basement hideout, players meet **Dimitri**, **Carlos**, and rebel leader **Miguel Cordona**, who tasks the squad with delivering food via Father Walker in Drassen. Crucially, players recruit **Ira** here—their **first zero-cost Arulcan RPC** (and high-growth future doctor/trainer). Note: veterans deliberately keep one starter building looted for **wire cutters and crowbars** before marching east.

2. **Drassen (`B13` Airport → `C13` Town → `D13` Silver Mine):**
   - *Tactical Beat:* Drassen transforms *JA2* from a pistol skirmish into a **full logistics war**. Securing `B13` Airport unlocks **Bobby Ray's** online gun store and **M.E.R.C.** via web links inside the laptop. Talking to hangar mechanic **Waldo** directs players to locate missing helicopter pilot **Skyrider** randomly hidden in one of four eastern swamp sectors (`B15`, `C16`, `D12`, or `E14`), unlocking fast airmobile deployment ([Lilura1, 2019](https://lilura1.blogspot.com/p/jagged-alliance-2.html)).
   - *Emergent World Detail:* Airport baggage handler **Pablo** steals incoming Bobby Ray shipments *unless* players bribe him ("grease Pablo's palms" with \$20 cash), threaten him, or kill him (replacing him with Sal). Meanwhile, `D13` yields **head miner Fred** (turning on the player's first sustained daily income stream—up to ~\$8,000+ per day at high loyalty) and **Father Walker** (supplying Miguel's food run to unlock Dimitri). Optional factory-boss quest **Doreen** forces a classic RPG moral/loyalty choice. (*Warning for modders:* in *v1.13*, seizing `D13` mine triggers the notorious multi-wave **Drassen Counter-Attack**, requiring rooftop defense and full squad prep!)

3. **Tixa Prison (`J9` Surface → `J9` Dungeon — Direct Match to Fig. 5.1):**
   - *Tactical Beat:* Positioned in Arulco's brutal southern jungle-prison belt (`J9`), Tixa cannot raise local militia and serves as an **optional high-value raid** holding tortured political prisoners **Shank** and **Dynamo** (whose release links to fuel/repair economy quests and loyalty boosts).
   - *Dungeon Forensics (Zemalf Part 31, `gJvqe2p2J3A` & Fig. 5.1):* Descending into the subterranean concrete corridor turns *JA2* into lethal **close-quarters room clearing (CQB)**. Sightlines compress to 4–8 tiles through steel server banks, barred cell doors, and narrow doorway bottlenecks—dramatically spiking the value of **interrupts, grenades, tear gas, and shotguns/SMGs**. As Figure 5.1 shows live, *Wolf*'s held AP reserves let him trigger an **`INTERRUPT!`** directly in the server-room hallway, gaining `+1 Marksmanship` mid-turn against entrenched prison guards while *Fusty*, *Hitman*, *Blood*, *Buns*, and *Nails* stack tight behind cover corners.

4. **Meduna (`N3`–`P3` Palace Complex & Bunker Finale):**
   - *Tactical Beat:* The climactic siege pits players against **Blackshirt elites**, **tracked enemy tanks** guarding the southern approaches (`N3`/`O3`), minefields, mortar crews, and palace hedge mazes.
   - *Design Payoff:* Everything trained over 40 hours converges—wire cutters for perimeter fences, thermal/UV night-vision for outer SAM/park clearances, **LAW anti-tank rockets and C4** to crack tanks and blast straight through exterior brick walls (skipping trapped doorways entirely), and multi-squad pincer assaults culminating in Queen Deidranna's underground bunker throne room. Optional **Sci-Fi Mode** interjects a bizarre mid-campaign detour hunting subterranean **Crepitus** alien bugs for mine-clearing armor-jelly upgrades—a charming B-movie surprise that polarized realism purists but cemented *JA2*'s cult personality.

---

## 8. Design Post-Mortem — Peak Brilliance vs. Worst Friction Point

### Peak Brilliance: Unrivaled Systemic Coherence + Living Mercenary Personalities
No turn-based tactics game released between 1999 and 2026 has matched *JA2*'s simultaneous **depth of physical simulation** and **warmth of character writing**. Its mercs are not stat vessels or *XCOM* nicknames: *Fidel* refuses to follow orders if bored without violence, *Buns* and *Fox* trade venomous jabs, *Shadow* whispers professionally in camouflage, and *Wolf* bellows dry action-movie bravado mid-interrupt. Paired with a contiguous, persistent country where bullets drop magazines, C4 opens custom wall breaches, loyalty funds militias, and time flows continuously across laptop emails and nighttime raids, *JA2* creates genuine **unscripted war stories** rather than curated tactical puzzles. Crucially, releasing the source code in 2004 turned a 300,000-copy cult hit into a **27-year living engineering platform** (*Stracciatella* and *v1.13*).

### Worst Friction Point: Inventory/UI Micro-Management, 1999 Onboarding & Exploit Loops
In unmodded 1999 form, *JA2* is **aggressively hostile to newcomers**:
1. **Zero Modern Telemetry:** Exact hit-chance percentages, sight cones, enemy weapon ranges, and AP previews for multi-step shot-and-duck chains are hidden behind arcane mouse clicks and trial-and-error.
2. **Inventory & Logistics Tedium:** Hauling loot across 256 sectors, dragging individual magazines and medical kits between mercs, repairing armor one slot at a time, and waiting out slow enemy turns in crowded sectors creates massive mid-to-late-game drag.
3. **Training Exploits & Wage Inversion:** Repeatedly arming/disarming explosives (requiring two mercs post-v1.04) or punching civilian miners to sprint behind them in stealth lets players cheese `EXP`/`AGI` to 100 in minutes ([Patusco Guide, 2000](https://www.scribd.com/document/85486060/Patuscos-JA2-Strategy-Gui3); [NamuWiki Stats, 2026](https://en.namu.wiki/w/%EC%9E%AC%EA%B8%B0%EB%93%9C%20%EC%96%BC%EB%9D%BC%EC%9D%B4%EC%96%B8%EC%8A%A4%202/%EB%8A%A5%EB%A0%A5%EC%B9%98)), while the level-up salary hike ironically incentivizes players to bench favorite mid-tier mercs rather than celebrate their growth.
4. **Late-Stage *v1.13* Complexity Bloat:** While *v1.13* is miraculous engineering, its default weapon proliferation (hundreds of near-identical rifles and ammo calibers) and punishing early spikes (e.g., Drassen Counter-Attack) can drown casual strategists in Excel-sheet configuration—proving why *Stracciatella* ("vanilla + chocolate chips") remains vital as a clean baseline.

---

## 9. Visual & Tactical UI Evidence

All three images below are sourced from the Steam store gallery of ***Jagged Alliance 2 Gold*** (App `1620`, representing the 2002 v1.12 Gold Edition running at the original 640×480 pixel-art resolution—*not* *Wildfire* 1024×768 or *v1.13*).

![Jagged Alliance 2 Gold Tixa Dungeon interrupt screenshot](../screenshots/jagged_alliance_2_01.jpg)
*Figure 5.1: Original 640×480 tactical CQB view from Jagged Alliance 2 Gold inside `J9: Tixa Dungeon` (`Day 25, 01:13`). Note the top yellow `INTERRUPT!` banner interrupting the enemy turn, the upper-left portrait callout for `WOLF` (`"Firepower. The difference between life and death."`), and the floating yellow combat log reporting `WOLF GAINED 1 POINT OF MARKSMANSHIP SKILL.` The six-merc bottom HUD displays `Fusty` (AP 20), `Hitman` (AP 20), `Blood` (AP 17), `Buns` (AP 24), `Nails` (AP 19), and active merc `Wolf` (AP 0, M16-pattern rifle with `25` rounds), flanked by four vertical bars (health, stamina, morale/suppression indicators) and stance buttons. Visible dungeon props include barred cell doors on the left, wooden desks/chairs, blood splatters, CRT monitors, and server-rack cover flanking the doorway chokepoint.*

![Jagged Alliance 2 Gold strategic Arulco map and assignment menus](../screenshots/jagged_alliance_2_02.jpg)
*Figure 5.2: Strategic map and sector-assignment UI in Jagged Alliance 2 Gold (`Day 7, 20:05`, `Paused`). The right pane renders the 16×16 Arulco grid (columns `1–16`, rows `A–P`) labeling `CHITZENA MINE`, `SAN MONA MINE ABANDONED`, `GRUMM MINE`, `CAMBRIA MINE`, `DRASSEN MINE $8,360 (95%)`, and `ALMA MINE`, with `B13: Drassen Airp...` selected in yellow beneath an active `?` enemy-intel marker. The left pane displays custom mercenary `Justin Hall` (`Fusty`, `CONTRACT N/A $0`, `AGI 71`, `DEX 71`, `STR 65`, `LDR 71`, `WIS 70`, `MRK 67`, `LVL 1`, `HEALTH 72/72`, `MORALE STABLE`) alongside nested cascading menus (`ON DUTY(1)`, `DOCTOR`, `REPAIR`, `TRAIN` → `PRACTICE`, `MILITIA`, `TRAINER`, `STUDENT` → individual skills). The bottom status strip reports `Current Balance $22,461`, `Daily Income $8,360`, and real-time log entries for `Buns` and `Spider` gaining Leadership.*

![Jagged Alliance 2 Gold nighttime woods road ambush](../screenshots/jagged_alliance_2_03.jpg)
*Figure 5.3: Nighttime outdoor road engagement in `B10: Woods, road` (`Day 8, 21:31`, `PLAYER'S TURN`) in Jagged Alliance 2 Gold. Darkness restricts visual readability dramatically across the rural crossroads, highlighting why night-ops traits and flares dominate early-game play. Five mercs occupy the bottom HUD (`Spider` selected at AP `14` with a `6`-round revolver, `Fusty` AP `20`, `Buns` AP `20`, `Blood` AP `21`, `Hitman` AP `16` carrying pistol + grenade). Bright yellow/orange footprint icons trace `Spider`'s movement path back to a diamond cursor marked with a downed/prone silhouette, while three fallen enemies lie across the dirt road and an alert orange-vested hostile remains silhouetted deeper in the northern trees.*

---

## 10. Senior PM Product Takeaways (Adopt Today vs. Retire / Modernize)

| Design Dimension | Adopt Today (Proven Retention & Depth Lever) | Retire / Modernize (Avoid 1999 Friction) |
| :--- | :--- | :--- |
| **Squad Identity & Casting** | Handcrafted mercs with conflicting friendships/rivalries, voiced situational barks, and distinct daily contracts (adopted by *Jagged Alliance 3* [2023] & *Battle Brothers*). | Level-up wage hikes that punish keeping starter favorites; un-skippable overlapping radio chatter with zero frequency throttling. |
| **Action Economy** | **Granular AP + incremental aiming + active enemy-turn interrupts**, giving players fine risk-reward expression on every shot and peek. | Hidden AP/interrupt formulas and opaque 25-tile integer jumps without preview tooltips showing post-move remaining AP and hit odds. |
| **Strategic-Tactical Coupling** | Persistent world map, destructible breaches, diegetic procurement UI (laptop/storefront), and **loyalty-driven mine income + autonomous militias**. | Manual piece-by-piece loot hauling and single-item repair queues; replace with **sector-wide stash/auto-loot & batch repair** (as *v1.13* & *JA3* added). |
| **Modding & Long-Tail Economics** | **Externalize balance tables to JSON/XML from Day 1** (following *v1.13*'s blueprint) and consider source-available/SDK support post-sunset to turn a niche release into a multi-decade cult asset. | Hardcoded C++ weapon/stat arrays and 640×480 fixed UI anchors that lock resolution and force brittle binary hacks. |
| **Onboarding & UI Clarity** | Dynamic **day/night stealth loops** and multi-edge pincer deployments—both remain major differentiators vs. flat *XCOM* pod arenas. | Zero hit-chance previews, invisible vision cones, and obtuse cascading dropdown menus (Fig. 5.2). Provide clear diegetic sightlines, hotkeyed toggles, and optional complexity presets (*Stracciatella* vs. *v1.13* toggle philosophy). |

---

## 11. References & Primary Sources

1. Wikipedia (2026). *Jagged Alliance 2* — release dates, credits, sales (*Pelit*, PC Data), GameRankings (85.09%), review scores, *Gold*/*Wildfire*/*v1.13* overview. <https://en.wikipedia.org/wiki/Jagged_Alliance_2>
2. GameSpot (2000 / archived 2006). *Jagged Alliance 2.5 Near?* — German >150,000 unit sales & Sir-Tech distribution context. <https://www.gamespot.com/articles/jagged-alliance-25-near/1100-2626313/>
3. Metacritic (2026). *Jagged Alliance 2 (PC)* — release metadata & un-aggregated critic page note. <https://www.metacritic.com/game/jagged-alliance-2/>
4. Valve / Steam (2026). *Jagged Alliance 2 Gold* (App `1620`). <https://store.steampowered.com/app/1620/Jagged_Alliance_2_Gold/>
5. Valve / Steam (2026). *Jagged Alliance 2 - Wildfire* (App `215930`) — user review ratio (79% / 1,389) & feature list. <https://store.steampowered.com/app/215930/Jagged_Alliance_2_Wildfire/>
6. JA2-Stracciatella Team (2025). *Official Homepage (Release 0.22.1, Oct 6, 2025)*. <https://ja2-stracciatella.github.io/>
7. JA2-Stracciatella Team (2025). *History of Jagged Alliance 2*. <https://ja2-stracciatella.github.io/history/>
8. JA2-Stracciatella Team (2026). *GitHub Source Repository*. <https://github.com/ja2-stracciatella/ja2-stracciatella>
9. JA2 v1.13 Community Wiki (PBworks, 2015). *Mods and projects (`NCTH`, `LBE`, `HAM`, `S.T.O.M.P.`)*. <http://ja2v113.pbworks.com/Mods-and-projects>
10. The Bear's Pit Forum (2021). *How to get: latest 1.13, 7609, feature-descriptions and more*. <https://thepit.ja-galaxy-forum.com/index.php?t=msg&th=24648&goto=362857&>
11. JA2 auf dem Sofa (2026). *JA2 v1.13 Mercenary Stats & Skills Database*. <https://ja2.aufdemsofa.ch/>
12. Jagged Alliance Wiki / Fandom (2026). *Skills (stats)*. <https://jaggedalliance.fandom.com/wiki/Skills_(stats)>
13. NamuWiki (2026). *Jagged Alliance 2* & *Jagged Alliance 2/Stats* — AP/level thresholds, doctor healing formula, *v1.13* comparisons. <https://en.namu.wiki/w/%EC%9E%AC%EA%B8%B0%EB%93%9C%20%EC%96%BC%EB%9D%BC%EC%9D%B4%EC%96%B8%EC%8A%A4%202> · <https://en.namu.wiki/w/%EC%9E%AC%EA%B8%B0%EB%93%9C%20%EC%96%BC%EB%9D%BC%EC%9D%B4%EC%96%B8%EC%8A%A4%202/%EB%8A%A5%EB%A0%A5%EC%B9%98>
14. Lilura1 (2019). *Jagged Alliance 2 Maps: Sector Guide* (Omerta, Drassen, Skyrider, Pablo). <https://lilura1.blogspot.com/p/jagged-alliance-2.html>
15. ND (2002). *Jagged Alliance 2 Strategy Guide*, GameFAQs. <https://gamefaqs.gamespot.com/pc/197667-jagged-alliance-2/faqs/2543>
16. BRobinson (1999). *Jagged Alliance 2 Strategy Guide*, GameFAQs. <https://gamefaqs.gamespot.com/pc/197667-jagged-alliance-2/faqs/2542>
17. Hélio "Patusco" Andrade (2000). *Jagged Alliance 2 Strategy Guide* (Scribd Archive). <https://www.scribd.com/document/85486060/Patuscos-JA2-Strategy-Gui3>
18. DLH.net Strategy Archive (2013). *Jagged Alliance 2 Tips & Walkthrough*. <https://www.dlh.net/de/cheats/2594/jagged-alliance-2.html>
19. HowLongToBeat (2026). *Jagged Alliance 2: Gold Pack* & base *Jagged Alliance 2* completion times. <https://howlongtobeat.com/game/4792> · <https://howlongtobeat.com/game/15740>
20. oEmbed-Verified YouTube Corpus: Indigo Gaming ([*Review & Beginner's Guide*](https://www.youtube.com/watch?v=E1CXEh_sv6E)); Zemalf ([*Part 1: I.M.P & Hiring*](https://www.youtube.com/watch?v=vleBBrot3z0), [*Part 31: Tixa J9*](https://www.youtube.com/watch?v=gJvqe2p2J3A)); TheBlueDragon ([*Classic HD Gameplay*](https://www.youtube.com/watch?v=V-VAyx34yIc)); Just Some Bozo ([*Part 1*](https://www.youtube.com/watch?v=d5iM3ACokc8)); Squakenet ([*1999 Gameplay*](https://www.youtube.com/watch?v=n8F8Gy-xwcM)); Ardgal Alkeides ([*Tutorial for New Players*](https://www.youtube.com/watch?v=za9ZxUor66o)); Eyedicious ([*1.13 Fresh Start*](https://www.youtube.com/watch?v=MDcuWcgPANM)).

[← Topic Index](../README.md) | [← Previous](./07_final_fantasy_tactics.md) | [Next →](./09_advance_wars.md)
