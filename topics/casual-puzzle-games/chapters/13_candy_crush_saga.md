[← Topic Index](../README.md) | [← Previous](./12_angry_birds_and_cut_the_rope.md) | [Next →](./14_threes_and_2048.md)

# Case Study 10: Candy Crush Saga (2012)

## 1. Metadata & Critical Dossier Table

| Field | Detail |
| :--- | :--- |
| **Title** | *Candy Crush Saga* |
| **Developer & Publisher** | King (formerly Midasplayer.com / King.com; Stockholm, Sweden & London/Barcelona studios; acquired by Activision Blizzard in Feb 2016, then Microsoft in Oct 2023) |
| **Key Creators** | Sebastian Knutsson (Co-founder, Chief Creative Officer, original *Candy Crush* designer), Tommy Palm (early mobile lead, one of four core *Saga* developers), Riccardo Zacconi (Co-founder, CEO), Therese Sander (Lead Level Designer) |
| **Release Timeline** | **Browser / Facebook:** April 12, 2012 · **iOS:** November 14, 2012 · **Android:** December 14, 2012 · **Fire OS & Windows Phone:** December 11, 2014 · **Windows 10 (preinstalled deal):** July 29, 2015 |
| **Genre / Subgenre** | Free-to-play (F2P) move-limited match-3 / Saga-map live-service puzzle |
| **Grid & Input Model** | Up to 9×9 flexible masked grid (expanded beyond 9×9 at Level 20,000 in August 2025); mouse swap (Facebook) and one-thumb touch swipe / portrait lock (modern mobile) |
| **Monetization Model** | Freemium IAP (Gold Bars, `+5 Moves`, 5-lives refills, pre-level & in-level boosters, episode gates; launch ads removed in 2013) |
| **Critical Reception** | **Metacritic (iOS):** `79/100` (*Generally Favorable*, 9 critic reviews) · **User Score:** *Generally Unfavorable* (`64%` Negative across 136 ratings) · **Eurogamer:** Ellie Gibson's 2013 Game of the Year pick · **9th IMGA:** Best Social Game |
| **Commercial Scale (Labeled)** | **\$20B+ lifetime franchise revenue** across *Candy Crush* titles/platforms as of September 2023 (`Disclosed Actual`, King press release) · **5B+ franchise downloads** (`Disclosed Actual`, King Sept 2023) · **\$5.9B** Activision Blizzard acquisition of King announced Nov 2015 (`Disclosed Actual`) · **\$1.33B** 2014 IAP spend (`Third-Party Estimate`, via Guardian/Wikipedia) · **\$1.28B** Jan–Nov 2024 King casual net IAP (`Third-Party Estimate`, AppMagic) · **97.7% non-paying / 2.3% paying** players (`Third-Party Estimate`, 2014 Guardian report; peak ~4% cited by van Dreunen 2016) |
| **Content Scale** | 65 levels at Facebook launch (April 2012) → 500 (Oct 2013) → 2,000 (Sept 2016) → **15,000** (Sept 2023) → **20,000** (Aug 2025), adding episodes weekly |

---

## 2. Walkthrough Video & Re-Read Primary Source Corpus

This analysis synthesizes primary developer accounts, official financial disclosures, community redesign logs, and HTTP-200 oEmbed-verified walkthrough and GDC talk footage:

- **Primary Developer & Live-Ops Talks:** King level designer Jeremy Kang's GDC Europe 2016 lecture [*Level Design Saga: Creating Levels for Casual Games*](https://www.youtube.com/watch?v=LuNH9Rz2e2k) (detailing the "4 Ts" framework—Theory, Thought, Tools, and Testing—alongside its [Game Developer write-up](https://www.gamedeveloper.com/design/video-king-s-guide-to-level-design-for-casual-games)), King's engineering-pipeline overview [*The tech and tools Candy Crush Saga maker King uses to make and release games*](https://www.youtube.com/watch?v=9kLe9RKeuBQ) (PocketGamer.biz), and Mashable's [*The Fascinating Story Behind the Explosive Success of Candy Crush*](https://www.youtube.com/watch?v=vC4BpmNkKoA).
- **Verified No-Booster Walkthroughs:** Two contrasting HTTP-200 oEmbed-verified captures of the milestone Episode 34 (*Meringue Moor*) era: Johnny Crush's [*Candy Crush Saga LEVEL 500 NO BOOSTERS*](https://www.youtube.com/watch?v=_7Qm5iC9NwM) (notably displaying **Level 495** in the top-left HUD due to title mismatch / level-numbering shifts across King's editions) and Serv Gaming's [*Candy Crush Saga Level 500 (No Boosters)*](https://www.youtube.com/watch?v=x0f8M6RKbrE) (displaying **Level 500** with its Hard-level devil icon and Cake Bomb layout). Special-piece interaction rules are cross-checked against GamerU's [*Candy Crush Saga - Wrapped Candy Combo and Effects*](https://www.youtube.com/watch?v=-IbKHo1qPlk).
- **Historical, Commercial & Mechanical Documentation:** [*Candy Crush Saga* on Wikipedia](https://en.wikipedia.org/wiki/Candy_Crush_Saga), [Metacritic iOS dossier](https://www.metacritic.com/game/candy-crush-saga/), [PocketGamer.biz's *Mobile Masterworks: Candy Crush*](https://www.pocketgamer.biz/mobile-masterworks-candy-crush/) and [\$20B milestone report](https://www.pocketgamer.biz/candy-crush-celebrates-20-billion-revenue-milestone/), [Game World Observer's Q2 2023 & AppMagic 2024 breakdown](https://gameworldobserver.com/2023/09/27/candy-crush-saga-revenue-20-billion-king), [GamesBeat's Tommy Palm departure profile](https://gamesbeat.com/candy-crush-saga-mastermind-tommy-palm-leaves-king-for-a-new-startup/) and [Windows Phone release report](https://gamesbeat.com/windows-phone-gets-candy-crush-saga/), plus the [Candy Crush Saga Wiki *Redesigning/Notable Levels*](https://candycrush.fandom.com/wiki/Redesigning/Notable%20Levels), [*Level 495*](https://candycrush.fandom.com/wiki/Level_495), [*Level 500*](https://candycrush.fandom.com/wiki/Level_500), and [*Special Candy*](https://candycrush.fandom.com/wiki/Special_Candy) logs.

---

## 3. Macro-Structure / Saga Map Topology & Mermaid Diagram

King did not invent swap-3 matching; PopCap's *Bejeweled* (2001) owned that loop for a decade ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Candy_Crush_Saga)). Sebastian Knutsson's breakthrough—tested first in King's October 2011 hit *Bubble Witch Saga* after King migrated off Yahoo!/portal tournament games—was realizing that *Bejeweled*-style score attacks offered "three minutes of great gaming, but that three minutes didn't really evolve" ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Candy_Crush_Saga); [PocketGamer.biz, 2023](https://www.pocketgamer.biz/mobile-masterworks-candy-crush/)). *Candy Crush Saga* grafted a linear **board-game Saga map** onto a **move-limited puzzle engine**, splitting an endless arcade game into discrete 1-to-3-minute micro-levels grouped into **15-level Episodes**.

Each Episode follows a curated difficulty waveform—easy onboarding stages to showcase a new blocker, rising medium friction, and deliberate "Hard" / "Super Hard" / "Legendary" **pinch-point levels**—capped in the game's first years by an Episode Gate requiring three Facebook friend invites, a 72-hour wait, or an IAP unlock ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Candy_Crush_Saga)). On mobile, offline play with asynchronous Facebook progress sync turned commutes into frictionless sessions; Tommy Palm reported first-weekend mobile numbers over **10×** King's internal forecast ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Candy_Crush_Saga)). By January 2013, *Candy Crush Saga* unseated Zynga's *FarmVille 2* atop Facebook.

```mermaid
flowchart TD
    A["Saga Map (15-Level Episodes)"] --> B["Enter Level (5-Life Energy Pool)"]
    B --> C{"Pre-Level Boosters?"}
    C -->|"Optional IAP / Earned"| D["9x9 Masked Board (Fixed Move Budget)"]
    C -->|"Play Free"| D
    D --> E["Swap -> Match 3/4/5/L/T/2x2 -> Spawn Specials"]
    E --> F["Gravity Fill + Cascades + Blocker Spread (e.g., Chocolate)"]
    F --> G{"Objective Cleared Before 0 Moves?"}
    G -->|"Yes"| H["Sugar Crush Bonus + 1-3 Stars -> Next Node"]
    G -->|"No (0 Moves or Bomb Explodes)"| I{"Monetization Pinch: +5 Moves?"}
    I -->|"Spend Gold Bars"| D
    I -->|"Decline"| J["Lose 1 Life (30-Min Regen / Friend Ask / IAP)"]
    J --> A
```

A notable retired macro-experiment was **Dreamworld** (launched November 2013, retired permanently later), which mirrored early episodes on a secondary map with its own lives pool and a perched owl, Odus, whose seesaw scale tipped if players matched too many of one designated color—triggering a *Moon Struck* board-clearing burst once filled ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Candy_Crush_Saga)). King eventually consolidated development onto the mainline map plus live-ops events and the annual **Candy Crush All Stars** tournament (launched 2020; **\$1M** prize pool, **\$500K** top prize, **15 million** entrants in 2024, `Disclosed Actual`, [Wikipedia, 2026](https://en.wikipedia.org/wiki/Candy_Crush_Saga)).

---

## 4. Spatial Grid / Board Atlas & Readability Analysis

Where *Bejeweled* locked players inside a rigid 8×8 square, *Candy Crush Saga* adopted a **9×9 (81-cell) boolean-masked canvas**—a geometry that held for more than 13 years until Level 5000's August 2025 redesign and Level 20,000's official expansion past nine rows or columns ([TV Tropes, 2026](https://tvtropes.org/pmwiki/pmwiki.php/Timeline/CandyCrushSaga)). Carving empty cutouts, pinched hourglass necks, isolated island quadrants, and stair-step voids out of a 9×9 template gave King near-infinite silhouette variety without writing new physics:

- **Flow Control & Gravity Chutes:** Removing two corner columns restricts top spawns, forcing cascades through narrow central corridors (as seen in the diamond mask of Level 495). Conversely, single-cell **holes** act like invisible walls that split horizontal matches and divert falling candies diagonally around dead zones (clearly visible in the three staggered square cutouts across the lower-left blocker field of Level 500).
- **Color Count as Primary Difficulty Knob:** Boards run on 4, 5, or 6 standard candy colors. Dropping from 6 to 5 colors—a frequent King nerf documented across dozens of stages in *Redesigning/Notable Levels* ([Candy Crush Wiki, 2026](https://candycrush.fandom.com/wiki/Redesigning/Notable%20Levels))—exponentially raises match-4/5 probability and spontaneous cascade frequency.
- **Shape-Color Redundancy:** Standard candies pair distinct hues with silhouettes (red bean/drop, orange lozenge, yellow tear, green pillow square, blue sphere, purple cluster). In late-era portraits and classic Flash desktop renders, glossy specular highlights separate foreground active pieces from lower-contrast pastel backgrounds (lemon-yellow and berry-pink stripes).
- **Spatial Readability Hazards:** Heavy overlapping layers—e.g., *double jelly* underneath *marmalade*, underneath a *licorice lock* X-cage, next to *multi-layer frosting*—can compress visual hierarchy on small phone screens. Classic Flash horizontal layouts placed the vertical HUD rail on the left (lives, level badge, giant italic move counter, objective box, star bar, and circular booster buttons), while modern mobile builds locked the viewport strictly into **portrait orientation** to optimize one-thumb ergonomics and thumb-reach clearance ([Candy Crush Wiki Versions, 2025](https://candycrush.fandom.com/wiki/Candy_Crush_Saga/Versions)).

---

## 5. Special Piece / Blocker Roster & Rule Behavior Ledger

*Candy Crush Saga*'s core depth lies in the friction between **generative power-ups** (earned through shaped matches) and **asymmetric board blockers** that counter specific blasts—a design vocabulary far richer than *Bejeweled*'s Flame/Star/Hypercube trio.

| Entity | Creation / Placement | Rule Behavior & Key Asymmetries |
| :--- | :--- | :--- |
| **Striped Candy** | Match 4 in a line (horizontal/vertical stripe matches swipe orientation) | Clears entire row or column; stops against **Licorice Swirls** (destroys only the first swirl struck) ([TV Tropes, 2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/CandyCrushSaga)). |
| **Wrapped Candy** | Match 5+ in an L- or T-shape | Detonates a 3×3 burst, settles with gravity, then detonates a second 3×3 burst. Ineffective on top of immovable *Ingredients* ([TV Tropes, 2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/CandyCrushSaga)). |
| **Color Bomb** | Match 5 in a straight line | Swapping with a regular candy destroys all pieces of that hue; historically damaged only adjacent Icing, later expanded to damage most adjacent blockers ([TV Tropes, 2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/CandyCrushSaga)). |
| **Jelly Fish (Swedish Fish)** | Booster historically; **2×2 square match** officially added across mainline in 2025 | Flies to an objective square (e.g., remaining Jelly or blocker above a Gummi Dragon); tuned in April 2025 to emit 1 smarter targeted fish instead of 3 random ones ([TV Tropes YMMV, 2025](https://tvtropes.org/pmwiki/pmwiki.php/YMMV/CandyCrushSaga); [Candy Crush Wiki, 2026](https://candycrush.fandom.com/wiki/Special_Candy)). |
| **Jelly (Single / Double)** | Fixed board-floor backing | Objective layer cleared by matching or blasting candies occupying the tile. |
| **Frosting (fka Icing)** | 1-to-5-layer solid blocker | Blocks falling pieces; damaged only by adjacent matches or special blasts (renamed Frosting in 2020) ([TV Tropes, 2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/CandyCrushSaga)). |
| **Licorice Lock & Swirl** | Lock = transparent cage over candy; Swirl = movable black spiral | Lock absorbs a match to free the piece inside without clearing it. Swirls move with gravity and **absorb Striped blasts**, hard-countering naive line clears. |
| **Chocolate & Fountain** | Self-replicating blocker + indestructible generator | If player fails to clear at least one Chocolate on a turn, it consumes an adjacent candy (or even specials) and spreads by 1 tile. |
| **Candy Bomb (Timer)** | Spawned with move countdown | Instant fail if countdown hits `0` (later soft-tested as non-lethal *Countdown Crystals* spawning blockers instead) ([TV Tropes Timeline, 2026](https://tvtropes.org/pmwiki/pmwiki.php/Timeline/CandyCrushSaga)). |
| **Cake Bomb (2×2)** | Multi-tile centerpiece (introduced May 2013) | 4-quarter / 8-slice pastry cleared by adjacent matches/blasts; once empty, triggers a **full-board detonation** peeling 1 layer from every tile and blocker ([TV Tropes, 2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/CandyCrushSaga)). |
| **Candy Cannons & Teleporters** | Fixed spawn headers / paired portals | Cannons inject regulated cadences of swirls, bombs, or special candies; blue-to-pink teleporters route columns across detached masks. |

---

## 6. Mechanical, Combo & Economy Taxonomy & Quantitative Breakdown

Unlike *Bejeweled*, where specials mainly detonate independently, *Candy Crush Saga*'s **pairwise special-candy swap matrix** lets players *combine* any two adjacent power-ups regardless of color, creating risk-reward tension ("cash in the Striped Candy now, or gamble three moves to park a Wrapped Candy beside it?").

| Swap Combination | Board-Clearing Effect | Strategic Use Case |
| :--- | :--- | :--- |
| **Striped + Striped** | Cross-blast clearing 1 full row + 1 full column from swap cell | Sniping two corner jellies or a Candy Bomb behind frosting |
| **Striped + Wrapped** | Giant **3-row × 3-column** cross-blast across board | Workhorse board opener for thick double-jelly and frosting fields |
| **Wrapped + Wrapped** | Massive **5×5** double detonation (explodes twice) | Carving out tight pockets, Cake Bomb slices, or multi-layer frosting |
| **Color Bomb + Regular** | Clears every candy of the swapped color | Deck-thinning to force 4-color cascade storms or defuse matching bombs |
| **Color Bomb + Striped** | Converts all candies of that color into alternating H/V Striped candies, then fires sequentially | Highest raw multi-objective coverage; weak only on pure score-star targets with minimal cascades ([Candy Crush Wiki, 2026](https://candycrush.fandom.com/wiki/Colour_Bomb_(special_candy))) |
| **Color Bomb + Wrapped** | Converts all candies of that color into Wrapped candies and detonates them | Devastating concentrated damage against clustered blockers |
| **Color Bomb + Color Bomb** | **Full-board wipe**, clearing 1 layer from every non-immune cell | Rare "win button"; occasionally required directly by Order levels |
| **Jelly Fish + Special** | Launches targeted fish carrying Striped/Wrapped payload (April 2025 buff grants 5×5 Wrapped blast) | Surgical cleanup of last 1–2 isolated jellies ([TV Tropes YMMV, 2025](https://tvtropes.org/pmwiki/pmwiki.php/YMMV/CandyCrushSaga)) |

**Objective & Economy Taxonomy:** Four modes anchor the live catalog: **Jelly** (clear floor layers), **Ingredients** (drop cherries/hazelnuts—globally replaced by *Gummi Dragons* in May 2023), **Candy Order** (collect colors, specials, combos, or blockers), and **Rainbow Rapids** (introduced mid-2020) ([TV Tropes Timeline, 2026](https://tvtropes.org/pmwiki/pmwiki.php/Timeline/CandyCrushSaga)). Timed modes were retired for clashing with deliberate move planning. With **97.7%** spending **\$0** and **2.3%–4%** paying ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Candy_Crush_Saga)), revenue clusters at **near-miss `+5 Moves` prompts** (~\$0.99 / Gold Bars) on Hard stages with `0` moves left, buffered by a **5-life cap** (30-min regen):

- **2013:** \$633,000/day US iOS gross (`Third-Party Estimate`, AppAdvice via Wikipedia); 500M+ downloads.
- **2014–2016:** \$1.33B 2014 spend (`Third-Party Estimate`, Guardian); **Activision Blizzard bought King for \$5.9B** (Nov 2015, `Disclosed Actual`).
- **2023–2026:** Q2 2023 net revenue **\$747M (33% of Activision Blizzard)** on **238M MAU** (`Disclosed Actual`, [Game World Observer, 2023](https://gameworldobserver.com/2023/09/27/candy-crush-saga-revenue-20-billion-king)); **\$20B+ lifetime revenue** and **5B+ downloads** Sept 2023 ([PocketGamer.biz, 2023](https://www.pocketgamer.biz/candy-crush-celebrates-20-billion-revenue-milestone/)); AppMagic estimates **\$1.28B** King casual net IAP Jan–Nov 2024 (`Third-Party Estimate`, [Game World Observer, 2024](https://gameworldobserver.com/2023/09/27/candy-crush-saga-revenue-20-billion-king)).

---

## 7. Walkthrough-Grounded Level & Signature-Systems Analysis

Two Episode 34 (*Meringue Moor*) no-booster captures expose 9×9 mask engineering and King's relentless live rebalancing:

**1. Diamond Funnel (HUD `495`, titled *Level 500* by [Johnny Crush](https://www.youtube.com/watch?v=_7Qm5iC9NwM)):**
A symmetric diamond (`3–5–9–9–9–9–9–5–3`, **61 playable cells**) pins four locked cherries on row 3 above peppermint swirls, frosting swirls, and locked purple candies (`82` jelly + `4` cherries, `23` moves, 5 bottom exits). Only crown purples/greens open on move 1, forcing top-down carving. Later reworked into **3 Gummi Dragons / 18 moves** ([Candy Crush Wiki, 2026](https://candycrush.fandom.com/wiki/Level_495)).

**2. Cake-Bomb Siege (HUD `500`, [Serv Gaming](https://www.youtube.com/watch?v=x0f8M6RKbrE)):**
Under the **blue Hard badge**, `23` moves target **`132` jelly**. Four cannons feed an upper-right 4×4 pocket sealed by white frosting from lower-left **licorice swirls**, three **grid holes**, and locked red candies—anchored by an 8-slice **2×2 pink-star Cake Bomb** bottom-right. Only **Striped + Wrapped** or **Color Bomb** blasts triggering the Cake Bomb beat the budget. Later reworked into **41 double-jelly + 4 Gummi Dragons / 27 moves** ([Candy Crush Wiki, 2026](https://candycrush.fandom.com/wiki/Level_500)).

**3. "4 Ts" Live-Ops Factory:** Jeremy Kang's GDC Europe 2016 talk ([YouTube](https://www.youtube.com/watch?v=LuNH9Rz2e2k); [Game Developer, 2016](https://www.gamedeveloper.com/design/video-king-s-guide-to-level-design-for-casual-games)) frames **Theory**, **Thought** (one hook per stage), **Tools**, and **Testing** (pass-rate heatmaps). During the *Systematic Era*, ~95% of older levels lost 5 moves or hit a 15-move floor ([Candy Crush Wiki Versions, 2025](https://candycrush.fandom.com/wiki/Candy_Crush_Saga/Versions)).

---

## 8. Design Post-Mortem — Peak Brilliance vs. Worst Friction Point

**Peak Brilliance:** **Tactile "juice" fused with micro-session pacing.** Escalating cascade callouts (*Sweet! Tasty! Delicious! Divine!*), move-limited special combos, offline cross-device sync, and weekly episodes turned a six-month prototype into a decade-plus pillar ("10 years of development after that," Tjodolf Sommestad, [Game World Observer, 2023](https://gameworldobserver.com/2023/09/27/candy-crush-saga-revenue-20-billion-king)).

**Worst Friction Point:** **RNG monetization friction and brand hostility.** Punishing Hard-level budgets yield polarized sentiment (`64%` Negative user ratings vs. `79` critic score, [Metacritic, 2026](https://www.metacritic.com/game/candy-crush-saga/)). Early friend gates, 2014 `"candy"`/`"saga"` trademark disputes (*CandySwipe*, *The Banner Saga*, [Wikipedia, 2026](https://en.wikipedia.org/wiki/Candy_Crush_Saga)), UK OFT scrutiny, Windows 10 preinstalls, a short-lived 2017 CBS show, and 2025 AI-linked layoffs ([Game World Observer, 2025](https://gameworldobserver.com/2023/09/27/candy-crush-saga-revenue-20-billion-king)) eroded goodwill.

---

## 9. Visual & UI Evidence

![Candy Crush Saga classic diamond-board capture labeled Level 495 in-game, showing 23 moves, 82 jelly and 4 cherry objectives, locked flanking cherries, peppermint swirls, frosting layers, and five bottom exit arrows](../screenshots/candy_crush_saga_yt__7Qm5iC9NwM.jpg)

*Figure 9.1 — Classic horizontal layout ([Johnny Crush](https://www.youtube.com/watch?v=_7Qm5iC9NwM), titled "LEVEL 500 NO BOOSTERS"; HUD reads `1 | 495`). The 61-cell diamond limits top spawns; row 3 pins four locked cherries above peppermint swirls, frosting swirls, and five bottom exits. Left rail: `23` moves, `82` jelly + `4` cherries, Free Switch (`11`), saucer/UFO (`86`), Lollipop Hammer (`92`).*

![Candy Crush Saga Level 500 Hard capture showing blue UI panel, 23 moves, 132 jelly objective, four top-right candy cannons, licorice swirls and locks, three empty cutouts, and a 2x2 Cake Bomb in the bottom-right corner](../screenshots/candy_crush_saga_yt_x0f8M6RKbrE.jpg)

*Figure 9.2 — Level 500 ([Serv Gaming](https://www.youtube.com/watch?v=x0f8M6RKbrE)). Blue Hard rail + devil badge (`23` moves, `132` jelly); four top-right dispensers feed a 4×4 corner sealed from lower-left black licorice swirls, locked red candies, three empty cutouts, and the 2×2 pink-star Cake Bomb.*

---

## 10. Senior PM Product Takeaways (Adopt Today vs. Retire / Modernize)

| Strategic Dimension | Adopt Today | Retire / Modernize |
| :--- | :--- | :--- |
| **Core Loop** | Move-limited objectives + 2-piece **special-candy combo matrix** (60–150s portrait sessions). | Timed modes and rigid unmasked 8×8 grids. |
| **Level Factory** | Masked boards + Cake-Bomb levers tuned via **4 Ts telemetry** and color count. | Silent legacy move cuts breaking player guides. |
| **Monetization** | Near-miss `+5 Moves` + win streaks, ad-free core (*Royal Match*, Ch. 16). | Mandatory **3-friend gates** and harsh un-earnable energy walls. |
| **Readability** | **Shape + color redundancy** over low-contrast backdrops. | 3–4 stacked blockers lacking colorblind modes. |
| **Governance** | Weekly live ops, cloud sync, flagship tournaments (*All Stars*). | Generic-word trademark claims, OS bloatware, opaque AI layoffs. |

---

## 11. References & Primary Sources

1. Wikipedia. *Candy Crush Saga*. [https://en.wikipedia.org/wiki/Candy_Crush_Saga](https://en.wikipedia.org/wiki/Candy_Crush_Saga)
2. Metacritic. *Candy Crush Saga (iOS) Reviews*. [https://www.metacritic.com/game/candy-crush-saga/](https://www.metacritic.com/game/candy-crush-saga/)
3. PocketGamer.biz (July 20, 2023). *Mobile Masterworks: Candy Crush*. [https://www.pocketgamer.biz/mobile-masterworks-candy-crush/](https://www.pocketgamer.biz/mobile-masterworks-candy-crush/)
4. PocketGamer.biz (September 28, 2023). *Candy Crush celebrates massive \$20 billion revenue milestone*. [https://www.pocketgamer.biz/candy-crush-celebrates-20-billion-revenue-milestone/](https://www.pocketgamer.biz/candy-crush-celebrates-20-billion-revenue-milestone/)
5. Game World Observer (September 27, 2023; updated 2024/2025 coverage). *Candy Crush Saga hits \$20 billion in lifetime revenue*. [https://gameworldobserver.com/2023/09/27/candy-crush-saga-revenue-20-billion-king](https://gameworldobserver.com/2023/09/27/candy-crush-saga-revenue-20-billion-king)
6. GDC Festival of Gaming / Jeremy Kang (GDC Europe 2016; YouTube upload 2019). *Level Design Saga: Creating Levels for Casual Games*. [https://www.youtube.com/watch?v=LuNH9Rz2e2k](https://www.youtube.com/watch?v=LuNH9Rz2e2k)
7. Game Developer (2016). *Video: King's guide to level design for casual games*. [https://www.gamedeveloper.com/design/video-king-s-guide-to-level-design-for-casual-games](https://www.gamedeveloper.com/design/video-king-s-guide-to-level-design-for-casual-games)
8. PocketGamer.biz (November 27, 2016). *The tech and tools Candy Crush Saga maker King uses to make and release games* [Video]. [https://www.youtube.com/watch?v=9kLe9RKeuBQ](https://www.youtube.com/watch?v=9kLe9RKeuBQ)
9. Mashable (October 17, 2018). *The Fascinating Story Behind the Explosive Success of Candy Crush — MashTalk* [Video]. [https://www.youtube.com/watch?v=vC4BpmNkKoA](https://www.youtube.com/watch?v=vC4BpmNkKoA)
10. Johnny Crush (YouTube walkthrough, oEmbed verified). *Candy Crush Saga LEVEL 500 NO BOOSTERS* (displays Level 495 in-HUD). [https://www.youtube.com/watch?v=_7Qm5iC9NwM](https://www.youtube.com/watch?v=_7Qm5iC9NwM)
11. Serv Gaming (YouTube walkthrough, oEmbed verified). *Candy Crush Saga Level 500 (No Boosters)*. [https://www.youtube.com/watch?v=x0f8M6RKbrE](https://www.youtube.com/watch?v=x0f8M6RKbrE)
12. GamerU (June 18, 2014). *Candy Crush Saga - Wrapped Candy Combo and Effects* [Video]. [https://www.youtube.com/watch?v=-IbKHo1qPlk](https://www.youtube.com/watch?v=-IbKHo1qPlk)
13. GamesBeat / Dean Takahashi (January 20, 2015). *Candy Crush Saga mobile mastermind Tommy Palm leaves King for a new startup*. [https://gamesbeat.com/candy-crush-saga-mastermind-tommy-palm-leaves-king-for-a-new-startup/](https://gamesbeat.com/candy-crush-saga-mastermind-tommy-palm-leaves-king-for-a-new-startup/)
14. GamesBeat / Jeff Grubb (December 11, 2014). *Candy Crush Saga finally hits Windows Phone*. [https://gamesbeat.com/windows-phone-gets-candy-crush-saga/](https://gamesbeat.com/windows-phone-gets-candy-crush-saga/)
15. Candy Crush Saga Wiki (Fandom). *Redesigning/Notable Levels*, *Level 495*, *Level 500*, *Special Candy*, *Colour Bomb*, and *Versions*. [https://candycrush.fandom.com/wiki/Redesigning/Notable%20Levels](https://candycrush.fandom.com/wiki/Redesigning/Notable%20Levels) · [https://candycrush.fandom.com/wiki/Level_495](https://candycrush.fandom.com/wiki/Level_495) · [https://candycrush.fandom.com/wiki/Level_500](https://candycrush.fandom.com/wiki/Level_500) · [https://candycrush.fandom.com/wiki/Special_Candy](https://candycrush.fandom.com/wiki/Special_Candy) · [https://candycrush.fandom.com/wiki/Colour_Bomb_(special_candy)](https://candycrush.fandom.com/wiki/Colour_Bomb_(special_candy)) · [https://candycrush.fandom.com/wiki/Candy_Crush_Saga/Versions](https://candycrush.fandom.com/wiki/Candy_Crush_Saga/Versions)
16. TV Tropes. *Candy Crush Saga*, *Timeline / Candy Crush Saga*, and *YMMV / Candy Crush Saga*. [https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/CandyCrushSaga](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/CandyCrushSaga) · [https://tvtropes.org/pmwiki/pmwiki.php/Timeline/CandyCrushSaga](https://tvtropes.org/pmwiki/pmwiki.php/Timeline/CandyCrushSaga) · [https://tvtropes.org/pmwiki/pmwiki.php/YMMV/CandyCrushSaga](https://tvtropes.org/pmwiki/pmwiki.php/YMMV/CandyCrushSaga)

[← Topic Index](../README.md) | [← Previous](./12_angry_birds_and_cut_the_rope.md) | [Next →](./14_threes_and_2048.md)
