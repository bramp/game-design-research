[← Topic Index](../README.md) | [← Previous](./14_threes_and_2048.md) | [Next →](./16_grindstone.md)

# Case Study 12: Tetris Effect: Connected (2018 / 2020)

## 1. Metadata & Critical Dossier Table

| Field | Detail |
| :--- | :--- |
| **Title** | *Tetris Effect* (2018) · *Tetris Effect: Connected* (2020 multiplayer expansion) |
| **Developer & Publisher** | Monstars Inc., Resonair & Stage Games · Published by Enhance (Enhance Experience Inc.) |
| **Key Creators** | Tetsuya Mizuguchi (Co-producer, Enhance Founder — *Rez*, *Lumines*), Takashi Ishihara (Director & Art Director), Hydelic (Original Score & Sound Design; vocals incl. Kate Brady & Alina Renae), Henk Rogers (Executive Licensing Collaboration, The Tetris Company) |
| **Release Timeline** | **PS4 / PS VR:** Nov 9, 2018 · **Windows (Epic Games Store / VR):** Jul 23, 2019 · **Meta Quest:** May 14, 2020 · ***Connected* (Xbox One, Xbox Series X\|S, Win10 / Game Pass):** Nov 10, 2020 · **Steam + Free Cross-Platform Update:** Aug 18, 2021 · **Switch:** Oct 8, 2021 · **Amazon Luna:** Aug 26, 2022 · **PS5 / PS VR2 (UE5):** Feb 22, 2023 |
| **Engine & Tech** | Unreal Engine 4 (original) → **Unreal Engine 5** (PS5 / PS VR2, 2023); HDR, VR (PS VR, PS VR2 w/ eye-tracking Zone trigger, PC VR, Quest), DualSense haptics & Switch HD Rumble / TATE mode |
| **Genre / Subgenre** | Synesthetic falling-block arcade puzzle / competitive & co-op *Tetris* |
| **Monetization Model** | Premium single-purchase (\$39.99–\$40 tier typical launch MSRP across console/PC) + free *Connected* expansion for existing owners + Xbox Game Pass Day-1 (*Connected* launch) |
| **Critical Reception** | **Metacritic:** PS4 **`89/100`** · Xbox Series X **`88/100`** (Best Series X Game of 2020) · **Switch `94/100`** (5th all-time on Switch at launch) · **2018 GOTY:** Eurogamer & Giant Bomb · **SXSW:** Excellence in Musical Score · **Develop:Star:** Best Audio · **D.I.C.E. 2021:** Online Game of the Year nominee |
| **Commercial Notes (Labeled)** | Sold **4,372 physical/tracked launch-week units in Japan** on PS4 (`Disclosed Actual`, Famitsu via Wikipedia); full global digital & Game Pass totals **not disclosed** by Enhance (cross-platform multiplayer ecosystem maintained through 2026) |

---

## 2. Walkthrough Video & Re-Read Primary Source Corpus

This chapter draws on official Enhance guides, creator interviews, wiki documentation, and HTTP-200 oEmbed-verified longplays and tournament tutorials:

- **Verified Longplays, Boss Raids & Esports Tutorials:** Lazy 4k's full playthrough [*Tetris Effect Connected Longplay - Journey Mode Full Playthrough*](https://www.youtube.com/watch?v=mJgjzrvT7to), Flook611's [*Tetris Effect: Connected (Steam) Journey Mode Full Longplay (Normal, All SS Rank)*](https://www.youtube.com/watch?v=SC4RUtCTpz0), GamewayUA's [*Area 7 Metamorphosis*](https://www.youtube.com/watch?v=1pfAwpnoSBQ), Classic Tetris's [*Zone Battle Tutorial featuring Chris Tang and Beastinshen!*](https://www.youtube.com/watch?v=-8a_2La2nEc), Wumbotize's [*Connected Final Boss: Area 5 - Insane (3p Boss Raid)*](https://www.youtube.com/watch?v=m98Hs63nDK0), and Overhazard's [*Tetris Effect: Connected - Area 1*](https://www.youtube.com/watch?v=Gx6Ky-upjG4).
- **Official Guides & Studio Interviews:** [*Beginner's Community Guide* (`tetriseffect.game`)](https://tetriseffect.game/beginners-community-guide/), [Enhance's PS5 / PS VR2 release announcement](https://www.tetriseffect.game/2023/02/22/tetris-effect-connected-is-now-available-on-playstation-5-and-playstation-vr2/), [PlayStation Blog June 2018 Zone preview](https://blog.playstation.com/2018/06/25/tetris-effect-adds-a-new-strategic-layer-to-the-decades-old-game-and-it-works/), [Push Square's Mizuguchi/Ishihara/MacDonald interview](https://www.pushsquare.com/features/interview-lumines-arise-could-be-the-most-emotional-high-end-puzzle-game-you-ever-play), [Game Developer's Enhance profile](https://www.gamedeveloper.com/production/lumines-arise-developer-enhance-is-forever-chasing-god), and [VGC's 25-year *Rez* retrospective](https://www.videogameschronicle.com/features/the-story-of-rez-25-years-on/).
- **Technical & Reference Documentation:** [*Tetris Effect* on Wikipedia](https://en.wikipedia.org/wiki/Tetris_Effect), [*Tetris Effect* on Tetris Wiki (Fandom)](https://tetris.fandom.com/wiki/Tetris_Effect), [Hard Drop Tetris Wiki](https://harddrop.com/wiki/Tetris_Effect), [GameFAQs Single-Player Guide](https://gamefaqs.gamespot.com/pc/296457-tetris-effect-connected/faqs/78800/single-player), [Shacknews Zone-rank explainer](https://www.shacknews.com/article/108550/what-are-ultimatris-perfectris-and-decahextris-in-tetris-effect), and [NamuWiki *Tetris Effect*](https://en.namu.wiki/w/Tetris%20Effect).

---

## 3. Macro-Structure / Journey Mode, Effect Modes & Connected Topology

Nearly two decades after *Rez* (2001) and *Lumines* (2004)—the latter born *only* because Electronic Arts held *Tetris*'s PSP license and blocked Tetsuya Mizuguchi from making a music-driven *Tetris* in 2004 ([Push Square, 2025](https://www.pushsquare.com/features/interview-lumines-arise-could-be-the-most-emotional-high-end-puzzle-game-you-ever-play))—Mizuguchi reconnected with The Tetris Company's Henk Rogers around **2012** to launch *Tetris Effect* ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Tetris_Effect)). Named after the psychological phenomenon where marathon players hallucinate falling tetriminos behind closed eyelids, the game reframes classic *Tetris* across **three macro-pillars**:

1. **Journey Mode (27 Core Stages / 7 Areas):** Structured like a 60–90-minute concept album (`3 + 4 + 4 + 5 + 5 + 5 + 1 = 27` stages), each stage contains **3 internal speed segments** shifting at 1/3 and 2/3 of the line quota (`30` lines Beginner, `36` Normal, `48` Expert; finale *Metamorphosis* requires **`90` lines** across every difficulty) ([Tetris Wiki, 2026](https://tetris.fandom.com/wiki/Tetris_Effect); [Hard Drop, 2026](https://harddrop.com/wiki/Tetris_Effect)). Critically, Enhance rejects monotonic arcade acceleration: **speed curves undulate**, dropping back down into serene low-gravity cooldown stages after punishing climax tracks so the player breathes emotionally. Clearing an Area awards ranks `E` through `SS` (`85k`–`135k` pts on Expert); beating all 7 Areas unlocks **Theater Mode** and **Total Score** marathon runs capped by a 1-minute **Infinity Zone** ([GameFAQs, 2023](https://gamefaqs.gamespot.com/pc/296457-tetris-effect-connected/faqs/78800/single-player)).
2. **Effect Modes (10+ Single-Player Rulesets):** Split across *Relax* (Chill Marathon, Quick Play, Sea/Wind/World Playlists with zero Game Over), *Focus* (All Clear, Combo, Target), *Classic* (Marathon, Sprint, Ultra, Master `M1–M30` inspired by *TGM*, plus 2023's single-player Classic Score Attack), and *Adventurous* (Countdown, Purify, Mystery).
3. ***Connected* Multiplayer Expansion (2020 / Free Update 2021):** Four modes turning a solitary meditation into an esports and co-op spectacle: **Connected** (3v1 boss raid fusing three 10-column wells into one **30-column canvas**), **Connected VS** (player controls the zodiac boss during Full Moon weekend events!), **Zone Battle** (1v1 modern guideline + Zone duels), **Score Attack**, and **Classic Score Attack** (NES *Tetris* rules curated with CTWC icon Tomohiro "GreenTea" Tatejima) ([NamuWiki, 2026](https://en.namu.wiki/w/Tetris%20Effect); [Community Guide](https://tetriseffect.game/beginners-community-guide/)).

```mermaid
flowchart TD
    A["Main Menu (VR / HDR / Flat / TATE)"] --> B["Journey Mode: 27 Stages, 7 Areas (Undulating Speed)"]
    A --> C["Effect Modes: Relax / Focus / Classic / Adventurous"]
    A --> D["Connected Multiplayer (Cross-Platform 2021+)"]
    B --> E["Build Zone Meter (7/8/10 Lines per Quarter)"]
    E --> F["Trigger Zone: Gravity Halts, Cleared Lines Sink"]
    F --> G["Exit Zone: Simultaneous 4 to 27-Line Explosion"]
    D --> H["3v1 Connected: 3x10 Wells Merge into 30-Column Attack"]
    D --> I["1v1 Zone Battle: Freeze Incoming Garbage + Unleash Spike"]
    D --> J["Classic Score Attack: NES NRS, No Hold, No Hard Drop"]
```

---

## 4. Spatial Well Atlas, Camera Spectacle & Readability Analysis

The playing field obeys strict modern **Tetris Guideline** geometry: a **10×20 Matrix** with 7-bag randomizer, Hold box (upper left), Next queue (upper right), Ghost piece, and **Super Rotation System (SRS)** wall kicks ([Community Guide](https://tetriseffect.game/beginners-community-guide/)). Only **Classic Score Attack** breaks guideline convention, dropping back to NES/NRS rules (pure-ish RNG, no Hold, no hard drop, 1 Next slot).

What makes *Tetris Effect*'s well extraordinary is **figure-ground synthesis and spatial depth**:

- **Synesthetic Stage Framing:** Rather than floating a sterile rectangle over a wallpaper, each stage wraps the 10×20 translucent glass Matrix inside a living 3D Unreal particle biosphere—bioluminescent humpback whales gliding in *The Deep*, rotating geometric sacred mandalas in *Karma Wheel*, floating jazz skyscrapers in *Downtown Jazz*, fluttering paper lanterns in *Celebration*, and ascending cosmic rings in *Metamorphosis*. In VR (or PS VR2), zooming the well forward via thumbstick isolates focus into pure sensory immersion.
- **Diegetic Input-to-Audio Mapping:** Every lateral shift (`DAS` default `166ms` / 10 frames, `ARR` `30Hz`), rotation, soft drop, and hard drop triggers **quantized musical notes, percussion hits, or vocal chops** locked to the track's BPM—plus synchronized DualSense / HD Rumble pulses—so skilled players *perform* the soundtrack with their thumbs ([Community Guide](https://tetriseffect.game/beginners-community-guide/); [VGC, 2026](https://www.videogameschronicle.com/features/the-story-of-rez-25-years-on/)).
- **Legibility Trade-Offs (Custom Blocks & Color Inversion):** Bespoke stage themes alter mino geometry and shading (for example, stained-glass blocks in *Da Vinci* or monochrome blocks in *Yin & Yang*), creating genuine competitive readability complaints from high-speed players ([Reddit r/TetrisEffect](https://www.reddit.com/r/TetrisEffect/comments/18aqwnm/tetris_effect_journey_mode_levels_tier_list_from/)). Enhance partially solved this with **Zone Brilliance** intensity controls (`MIN`/`MID`/`MAX`) for the full-screen color-inversion flash above 8 Zone lines ([Tetris Wiki, 2026](https://tetris.fandom.com/wiki/Tetris_Effect)), standard-color overrides in multiplayer, **Initial Hold/Rotation System (IHS/IRS)** toggles, and the Switch's 2023 **90° TATE mode** for vertical tabletop play ([NamuWiki, 2026](https://en.namu.wiki/w/Tetris%20Effect)).

---

## 5. Mechanics, Effect Modes & Connected Boss Roster Ledger

Beyond standard 7-bag SRS tetriminos, *Tetris Effect: Connected* introduces its **Zone system**, **Magic Minos**, **Mystery hazards**, and **zodiac boss archetypes** across 12 boss encounters (4 tiers × 3 constellations, starting with `Pisces`, `Sagittarius`, and `Taurus`, [Overhazard, 2021](https://www.youtube.com/watch?v=Gx6Ky-upjG4)).

| System / Entity | Availability | Rule Behavior & Tactical Counterplay |
| :--- | :--- | :--- |
| **Zone Gauge & Time-Stop** | Journey, Zone Battle, Connected | Charges in **25% quarters** (`7` lines Beginner, `8` Normal, `10` Expert in Journey; scaling thresholds per Zone Battle phase). **25% ≈ `7s`**, **100% ≈ `22s`**. Stops gravity & freezes incoming garbage; completed lines sink to bottom as glowing white bars until Zone expires ([GameFAQs, 2023](https://gamefaqs.gamespot.com/pc/296457-tetris-effect-connected/faqs/78800/single-player)). |
| **Zone Top-Out Boundary** | Journey & Zone Battle | Unlike normal *Tetris*, blocks placed **partially** above row 20 keep Zone alive; only spawning inside an existing mino or placing *entirely* above row 20 ends Zone cleanly without killing you ([Community Guide](https://tetriseffect.game/beginners-community-guide/)). |
| **Magic Mino** | *Connected* & *Connected VS* (Zone Attack phase) | Purple-glowing tetrimino; upon lock, **all minos below it cascade downward** to fill holes below—essential for salvaging messy teammate wells ([Community Guide](https://tetriseffect.game/beginners-community-guide/)). |
| **Boss: `Hard Field` / `Hard Block`** | *Connected* Area 2+ (Normal) | Converts 1–4 rows or 1–3 next pieces into armored double-clear blocks requiring **two line clears** to delete ([NamuWiki, 2026](https://en.namu.wiki/w/Tetris%20Effect)). |
| **Boss: `Spin` & `Next Seal`** | *Connected* Area 3+ (Hard) | Shifts 4+ rows horizontally sideways, shuffling hole alignment, or masks Next preview for `20s` ([NamuWiki, 2026](https://en.namu.wiki/w/Tetris%20Effect)). |
| **Boss: `Pop In` / `Pop Out` / `Laser`** | *Connected* Boss Blitzes | Randomly adds/deletes 1-cell minos (breaking clean T-spin setups) or slices rows/diagonals across player fields ([NamuWiki, 2026](https://en.namu.wiki/w/Tetris%20Effect)). |
| **Mystery Mode Disruptors** | Effect Mode: Mystery (every 10–15 pieces) | 17 rotating modifiers: *No Next*, *No Hold*, *No Ghost*, *Horizontal Flip*, *Upside Down* (inverted controls!), *Giant* (`4×` size pieces!), *7-in-a-row*, *Fractured*, *Cross/Diamond Bombs*, *Speed Reset*, *Lucky All Clear*, *Bonus Rally* (`2×` gold score) ([Community Guide](https://tetriseffect.game/beginners-community-guide/)). |

---

## 6. Zone Clear Taxonomy & Quantitative Progression Breakdown

The **Zone** transforms *Tetris*'s 4-line ceiling into an extensible **combo-stacking canvas** where world-record hunters routinely stack past row 20 to shatter traditional naming limits:

| Simultaneous Zone Lines | Official / Community Callout | Discovery / Rule Notes |
| :---: | :--- | :--- |
| **4–7 lines** | **Tetris** | Standard baseline Zone clear; ideal for early-stage survival or short Zone Battle counters |
| **8–11 lines** | **Octoris** | Triggers **Zone Brilliance** full-screen color-inversion shader ([Tetris Wiki, 2026](https://tetris.fandom.com/wiki/Tetris_Effect)) |
| **12–15 lines** | **Dodecatris** | Reliable high-level Zone Battle spike using 8-0 two-wide combo well or rapid T-spin doubles |
| **16–17 lines** | **Decahexatris** | First achieved by Trey Harrison in **PS VR** (Nov 2018), crediting VR focus isolation ([Shacknews, 2018](https://www.shacknews.com/article/108550/what-are-ultimatris-perfectris-and-decahextris-in-tetris-effect)) |
| **18–19 lines** | **Perfectris** | Requires careful side-first stacking near row 20 while keeping center spawn lanes open |
| **20 lines** | **Ultimatris** | Clears the entire standard 20-row Matrix in one Zone burst |
| **21 lines** | **Kirbtris** | Permanently renamed by Enhance honoring first achiever **Kirby703** (previously showed *Ultimatris*) ([Tetris Wiki, 2026](https://tetris.fandom.com/wiki/Tetris_Effect)) |
| **22 lines** | **Impossibilitris** | First achieved by Kirby703 stacking above the Matrix |
| **23 lines** | **Infinitris** | Single-player theoretical milestone (Kirby703, Feb 15, 2021, using 10 vertical I-pieces across top, [Tetris Wiki, 2026](https://tetris.fandom.com/wiki/Tetris_Effect)) |
| **24–25 lines** | **Electris** | *Connected* co-op record named after **Electra** leveraging boss-blitz garbage interactions |
| **27+ lines** | **WTFtris** | Achieved Dec 25, 2022 (`knighting`, `Sionara`, `box`) using `Bump Up` garbage exploitation ([Tetris Wiki, 2026](https://tetris.fandom.com/wiki/Tetris_Effect)) |

**Quantitative Journey Mode Speed & Score Structure:** On **Expert** difficulty (`48` lines/stage; `90` on *Metamorphosis*), speed tiers step up every `16` lines (`30` lines on *Metamorphosis*). Achieving `SS` Area Rank demands approximately **`85,000` pts** (3-stage Area 1), **`110,000` pts** (4-stage Areas 2–3), **`135,000` pts** (5-stage Areas 4–6), and **`57,000` pts** for finale *Metamorphosis* ([Hard Drop, 2026](https://harddrop.com/wiki/Tetris_Effect)). Notably, **Zone-cleared lines do *not* count toward a stage's line-clear quota**, incentivizing score chasers to trigger Zone *repeatedly* to farm extra lines and points before each stage ends ([PlayStation Blog, 2018](https://blog.playstation.com/2018/06/25/tetris-effect-adds-a-new-strategic-layer-to-the-decades-old-game-and-it-works/)).

---

## 7. Walkthrough-Grounded Stage & Multiplayer Systems Analysis

**1. Opening Contrast — *The Deep* (`"Connected (Yours Forever)"`, [Flook611](https://www.youtube.com/watch?v=SC4RUtCTpz0)):**
Speed Lv 1 (`tetris_effect_01.jpg`) eases players underwater as every lock plays watery synth plucks while dolphins and a **particle whale** circle the eclipse ring. Area 1 (*The Deep* → *Pharaoh's Code* → *Karma Wheel*) pairs gentle gravity with Kate Brady's rising vocals, teaching novices how clears drive song progression.

**2. Climax — Area 7 *Metamorphosis* ([GamewayUA, 2022](https://www.youtube.com/watch?v=1pfAwpnoSBQ)):**
The lone Area 7 stage (`"Always Been, but Never Dreamed"`) requires **`90` non-Zone lines** across three accelerating phases ending in luminous golden particles—embodying Mizuguchi's maxim: *"Experience is king, synesthesia is queen... and above that sits `Kando`"* ([Lumines Arise / Game Developer, 2025](https://lumines.game/2025/11/12/game-developer-goes-behind-the-scenes-of-enhances-creative-process-for-lumines-arise/)).

**3. 3v1 *Connected* Co-Op Fusion (`tetris_effect_03.jpg`, [Wumbotize, 2020](https://www.youtube.com/watch?v=m98Hs63nDK0)):**
Once all three guardians fill their circular Zone gauges, their 10-column matrices **fuse into one 30-column well** facing boss well `DEFENSE / Pisces`. Teammates take synchronized turns anywhere across all 30 columns with **Magic Minos** collapsing holes beneath—turning complete 30-wide rows into massive boss garbage while spectators send floating likes.

**4. 1v1 *Zone Battle* (`tetris_effect_02.jpg`, [Classic Tetris Tutorial, 2021](https://www.youtube.com/watch?v=-8a_2La2nEc)):**
Zone serves as **sword and shield**, halting incoming garbage so defenders near row 18 can counter-spike with `Octoris`/`Dodecatris` bursts—spawning tense "chicken games" over who triggers Zone first.

---

## 8. Design Post-Mortem — Peak Brilliance vs. Worst Friction Point

**Peak Brilliance:** Winning **2018 GOTY** with a 34-year-old grid by pairing crisp SRS physics with **quantized action-to-audio synesthesia**. **Zone** is *Tetris*'s biggest mechanical leap since Hold/T-Spins: panic valve for novices, 20-line canvas for experts, and 3v1 co-op centerpiece—cemented by the free 2021 cross-platform *Connected* update (`94` Switch Metacritic).

**Worst Friction Point:** **Spectacle vs. competitive clarity and hardware demand.** Stylized skins (*Da Vinci*, *Dolphin Surf*) and flash bursts can obscure stacks without manual overrides ([NamuWiki, 2026](https://en.namu.wiki/w/Tetris%20Effect); [Push Square, 2025](https://www.pushsquare.com/features/interview-lumines-arise-could-be-the-most-emotional-high-end-puzzle-game-you-ever-play)). Heavy Unreal/VR requirements, slower default `DAS`/`ARR` versus esports clients (*TETR.IO*) until IHS/IRS are enabled, and **3v1 turn-lock stalls** from hesitant novices add friction ([Overhazard, 2021](https://www.youtube.com/watch?v=Gx6Ky-upjG4)).

---

## 9. Visual & UI Evidence

![Tetris Effect: Connected Journey Mode ocean stage showing luminous particle whale leaping on the right, eclipse ring behind central 10x20 well, TETRIS popup, 26/30 lines, and partially charged Zone ring](../screenshots/tetris_effect_01.jpg)

*Figure 11.1 — Journey Mode Area 1 (*The Deep*, Steam/PC). A **particle whale** leaps past the eclipse-ring well as four white lines flash under **`TETRIS`**. HUD: `SPEED LV 1`, `LINES 26/30`, **`ZONE`** ring (bottom-left), `TIME 02:20`, `AREA SCORE 7,928`, cyan `I` Hold, purple Next.*

![Tetris Effect: Connected 1v1 Zone Battle split-screen between SteamQueen (gold) and TripleMonitorPC (cyan), showing particle fighters, Zone rings, WINS pips, scores, and spectator thumbs-up avatars](../screenshots/tetris_effect_02.jpg)

*Figure 11.2 — 1v1 **Zone Battle** (Steam/PC).* SteamQueen *(gold left: `6 LINES`, `6,323`, half `ZONE`, silver garbage wedge) faces* TripleMonitorPC *(cyan right: `9 LINES`, `8,199`, nearly full `ZONE`, cyan lock beam). Bottom `WINS` tracks best-of-5; spectators `NBWin10`, `xboxer84`, `mech keyboard 89` react live.*

![Tetris Effect: Connected 3v1 co-op boss mode merging three teammates' 10-column wells into a unified 30-column battlefield with gold, cyan, and red stacks attacking the Pisces boss defense well](../screenshots/tetris_effect_03.jpg)

*Figure 11.3 — 3v1 **Connected** raid (Steam/PC). `TripleMonitorPC` (gold), `.xboxer84` (cyan), and `SteamQueen` (red) merge into a **30-column well** clearing `2 LINES` together against right-side AI boss **`DEFENSE / Pisces`**.*

---

## 10. Senior PM Product Takeaways (Adopt Today vs. Retire / Modernize)

| Strategic Dimension | Adopt Today | Retire / Modernize |
| :--- | :--- | :--- |
| **Classic-IP Revitalization** | Preserve sacred physics (SRS + NES toggle) with **quantized action-to-audio framing**. | Gimmick rewrites breaking muscle memory. |
| **Signature Risk-Reward** | **Dual-purpose time-stop burst** (*Zone*): novice safety valve + master `Octoris`–`Kirbtris` ceiling. | Passive smart-bombs removing player skill. |
| **Spectacle vs. Clarity** | Player sliders (`Zone Brilliance`, piece skins, zoom, screen-shake). | Mandatory low-contrast skins or unadjustable flashes. |
| **Live-Ops & Platforms** | **Cross-play**, **Game Pass day-1 density**, free parity updates (*Connected* 2021). | Fragmented lobbies or missing `IHS`/`IRS` & `TATE`. |
| **Emotional Pacing** | **Undulating speed waveforms** + zero-fail *Relax* playlists. | Monotonic punishing ramps locking out casual players. |

---

## 11. References & Primary Sources

1. Enhance / *Tetris Effect: Connected* Official Guide. *Beginner's Community Guide*. [https://tetriseffect.game/beginners-community-guide/](https://tetriseffect.game/beginners-community-guide/)
2. Enhance (February 22, 2023). *Tetris Effect: Connected is Now Available on PlayStation 5 and PlayStation VR2*. [https://www.tetriseffect.game/2023/02/22/tetris-effect-connected-is-now-available-on-playstation-5-and-playstation-vr2/](https://www.tetriseffect.game/2023/02/22/tetris-effect-connected-is-now-available-on-playstation-5-and-playstation-vr2/)
3. Wikipedia. *Tetris Effect*. [https://en.wikipedia.org/wiki/Tetris_Effect](https://en.wikipedia.org/wiki/Tetris_Effect)
4. Tetris Wiki (Fandom). *Tetris Effect*. [https://tetris.fandom.com/wiki/Tetris_Effect](https://tetris.fandom.com/wiki/Tetris_Effect)
5. Hard Drop Tetris Wiki. *Tetris Effect*. [https://harddrop.com/wiki/Tetris_Effect](https://harddrop.com/wiki/Tetris_Effect)
6. NamuWiki. *Tetris Effect*. [https://en.namu.wiki/w/Tetris%20Effect](https://en.namu.wiki/w/Tetris%20Effect)
7. GameFAQs (February 22, 2023). *Single Player — Tetris Effect: Connected Walkthrough & Guide*. [https://gamefaqs.gamespot.com/pc/296457-tetris-effect-connected/faqs/78800/single-player](https://gamefaqs.gamespot.com/pc/296457-tetris-effect-connected/faqs/78800/single-player)
8. Lazy 4k (November 16, 2020). *Tetris Effect Connected Longplay - Journey Mode Full Playthrough* [Video]. [https://www.youtube.com/watch?v=mJgjzrvT7to](https://www.youtube.com/watch?v=mJgjzrvT7to)
9. Flook611 (January 28, 2024). *Tetris Effect: Connected (Steam) Journey Mode Full Longplay (Normal, All SS Rank)* [Video]. [https://www.youtube.com/watch?v=SC4RUtCTpz0](https://www.youtube.com/watch?v=SC4RUtCTpz0)
10. GamewayUA (August 21, 2022). *(PS5) Tetris Effect: Connected Final Mission Walkthrough | Area 7 Metamorphosis* [Video]. [https://www.youtube.com/watch?v=1pfAwpnoSBQ](https://www.youtube.com/watch?v=1pfAwpnoSBQ)
11. Classic Tetris (December 7, 2021). *Tetris Effect: Connected Zone Battle Tutorial featuring Chris Tang and Beastinshen!* [Video]. [https://www.youtube.com/watch?v=-8a_2La2nEc](https://www.youtube.com/watch?v=-8a_2La2nEc)
12. Wumbotize (November 13, 2020). *Tetris Effect Connected Final Boss: Area 5 - Insane (3p Boss Raid)* [Video]. [https://www.youtube.com/watch?v=m98Hs63nDK0](https://www.youtube.com/watch?v=m98Hs63nDK0)
13. Overhazard (October 17, 2021). *Tetris Effect: Connected - Area 1* [Video]. [https://www.youtube.com/watch?v=Gx6Ky-upjG4](https://www.youtube.com/watch?v=Gx6Ky-upjG4)
14. PlayStation Blog (June 25, 2018). *Tetris Effect Adds A New Strategic Layer to the Decades-Old Game — and It Works*. [https://blog.playstation.com/2018/06/25/tetris-effect-adds-a-new-strategic-layer-to-the-decades-old-game-and-it-works/](https://blog.playstation.com/2018/06/25/tetris-effect-adds-a-new-strategic-layer-to-the-decades-old-game-and-it-works/)
15. Shacknews (November 15, 2018). *What are Ultimatris, Perfectris, and Decahexatris in Tetris Effect*. [https://www.shacknews.com/article/108550/what-are-ultimatris-perfectris-and-decahextris-in-tetris-effect](https://www.shacknews.com/article/108550/what-are-ultimatris-perfectris-and-decahextris-in-tetris-effect)
16. Push Square (November 3, 2025). *Interview: Lumines Arise Could Be the Most Emotional, 'High-End' Puzzle Game You Ever Play* (Mizuguchi, Ishihara & MacDonald retrospective on *Tetris Effect*). [https://www.pushsquare.com/features/interview-lumines-arise-could-be-the-most-emotional-high-end-puzzle-game-you-ever-play](https://www.pushsquare.com/features/interview-lumines-arise-could-be-the-most-emotional-high-end-puzzle-game-you-ever-play)
17. Game Developer (November 11, 2025). *Lumines Arise developer Enhance is forever chasing God*. [https://www.gamedeveloper.com/production/lumines-arise-developer-enhance-is-forever-chasing-god](https://www.gamedeveloper.com/production/lumines-arise-developer-enhance-is-forever-chasing-god)
18. Video Games Chronicle (November 26, 2026). *The story of Rez, 25 years on* (Mizuguchi & Ishihara collaboration context). [https://www.videogameschronicle.com/features/the-story-of-rez-25-years-on/](https://www.videogameschronicle.com/features/the-story-of-rez-25-years-on/)

[← Topic Index](../README.md) | [← Previous](./14_threes_and_2048.md) | [Next →](./16_grindstone.md)
