[← Topic Index](../README.md) | [← Previous](./06_puzzle_bobble.md) | [Next →](./08_zuma.md)

# Case Study 4: Bejeweled (2001) to Bejeweled 3 (2010)

Every modern mobile match-3 economy—from *Candy Crush Saga*'s saga map to *Royal Match*'s frictionless cascades—descends directly from a Flash browser prototype built in less than a month by three former *Attack Retrieve Capture* colleagues trying to recover from an ill-fated strip-poker venture ([GameSpot, 2011](https://www.gamespot.com/articles/polishing-bejeweled/1100-6301815/); [Wikipedia: Bejeweled, 2026](https://en.wikipedia.org/wiki/Bejeweled_(video_game))). Across a single decade, PopCap Games transformed *Diamond Mine* (2000) into *Bejeweled* (2001), *Bejeweled 2* (2004), and *Bejeweled 3* (2010)—inventing the modern casual-games shareware funnel, pioneering colorblind-first faceted UI, codifying the 4-match / L-T-match / 5-match special-piece trinity, and launching a **\$3 billion** industry ([Wikipedia: Bejeweled, 2026](https://en.wikipedia.org/wiki/Bejeweled_(video_game)); [The Strong Museum of Play, 2021](https://www.museumofplay.org/games/bejeweled/)).

---

## 1. Metadata & Critical Dossier Table

| Field | Detail |
| :--- | :--- |
| **Arc Covered** | *Diamond Mine* (browser, 2000) → *Bejeweled Deluxe* (PC, May 30, 2001) → *Bejeweled 2* (Nov 15/16, 2004) → *Bejeweled 3* (Dec 7, 2010) ([Wikipedia: Bejeweled, 2026](https://en.wikipedia.org/wiki/Bejeweled_(video_game)); [Wikipedia: Bejeweled 2, 2026](https://en.wikipedia.org/wiki/Bejeweled_2); [Wikipedia: Bejeweled 3, 2026](https://en.wikipedia.org/wiki/Bejeweled_3)) |
| **Developer / Publisher** | PopCap Games (cofounders John Vechey, Brian Fiete, Jason Kapalka); Astraware (Palm/Pocket PC); Electronic Arts (acquired JAMDAT mobile rights Feb 2006; acquired PopCap July 2011) ([Wikipedia: Bejeweled, 2026](https://en.wikipedia.org/wiki/Bejeweled_(video_game))) |
| **Key Credits (*Bejeweled 3*)** | Designers: Jason Kapalka, Brian Fiete, Josh Langley, Jeremy Bilas; Composers: Peter Hajba (*Skaven*), Alexander Brandon (*Funky Rustic*); "The Voice": Zachary Throne ([Bejeweled 3 Readme, 2010](https://bejeweled.fandom.com/wiki/Bejeweled_3/readme.html)) |
| **Core Architecture** | 8×8 square grid, orthogonal swap-to-match-3, 7 distinct gems, PopCap Framework / Mersenne Twister RNG ([Bejeweled 3 Readme, 2010](https://bejeweled.fandom.com/wiki/Bejeweled_3/readme.html)) |
| **Storefront & Critic Scores** | *Deluxe* Steam: **87% positive** (`334` reviews, Very Positive; \$4.99 base) ([Steam: Bejeweled Deluxe](https://store.steampowered.com/app/3350/Bejeweled_Deluxe/)); *Bejeweled 3* Steam: **95% positive** (`4,079` English / `6,286` total reviews, Overwhelmingly Positive; \$4.99 base) ([Steam: Bejeweled 3](https://store.steampowered.com/app/78000/Bejeweled_3/)); *Bejeweled 3* PC Metascore: **82/100** (listed via [Steam: Bejeweled 3](https://store.steampowered.com/app/78000/Bejeweled_3/) / [Metacritic: Bejeweled 3](https://www.metacritic.com/game/bejeweled-3/)) |
| **Commercial Scale** | *Deluxe*: **\$30,000–\$40,000/mo** initial net (*Disclosed Actual*, Vechey), **10M+ copies / 150M+ downloads** by 2008 (*Third-Party / Press Estimate*); Franchise (*Bejeweled*, *Twist*, *Blitz*): **50M units** by Feb 2010 ([Game Developer, 2010](https://www.gamedeveloper.com/business/bejeweled-sales-hit-50-million)); **500M+ downloads / 10B+ hours** by 2013 (*Developer Estimate*, [The Strong Museum of Play, 2021](https://www.museumofplay.org/games/bejeweled/)); EA acquisition: **\$750M+** headline (**Disclosed Actual** base, July 2011) ([Wikipedia: Bejeweled, 2026](https://en.wikipedia.org/wiki/Bejeweled_(video_game))) |
| **Honors & Preservation** | *Computer Gaming World* Best Puzzle Game (2001) & Hall of Fame (2005 — only puzzle game alongside *Tetris*); **World Video Game Hall of Fame** inductee (2020 — first mobile game inducted) ([The Strong Museum of Play, 2021](https://www.museumofplay.org/games/bejeweled/); [Wikipedia: Bejeweled, 2026](https://en.wikipedia.org/wiki/Bejeweled_(video_game))) |

---

## 2. Walkthrough Video & Re-Read Primary Source Corpus

All origins, business negotiations, scoring formulas, and mode structures below are anchored in Jason Kapalka's primary GDC 2011 postmortem, PopCap's shipping `readme.html` documentation, live storefront data, and HTTP-200 oEmbed-verified YouTube captures.

| Source Type | Title / Channel | Verified Link & Role |
| :--- | :--- | :--- |
| **GDC 2011 Postmortem (Video)** | *Classic Game Postmortem - Bejeweled* — `GDC Festival of Gaming` | [YouTube (`e1jlw64ddlg`)](https://www.youtube.com/watch?v=e1jlw64ddlg) — Primary creator retrospective on *Colors Game*, MSN leasing, and \$19.99 pricing |
| **GDC 2011 Postmortem (Report)** | *Polishing Bejeweled* — Brendan Sinclair, `GameSpot` (Mar 4, 2011) | [GameSpot](https://www.gamespot.com/articles/polishing-bejeweled/1100-6301815/) — Verbatim Kapalka quotes on fruit rejections, untimed tutorial accident, fat-finger detection, and *Twist*/*Blitz* cycles |
| **Original Browser Run** | *Bejeweled - Simple Mode Full Clean Run No Commentary (Flash Game)* — `mr manager` | [YouTube (`UpLVQ3gHMcc`)](https://www.youtube.com/watch?v=UpLVQ3gHMcc) — Baseline 2000–2001 8×8 rules without special gems or async swapping |
| **Bejeweled 2 Longplay** | *[L] Bejeweled 2 Deluxe (PC) - Puzzle Mode Full Longplay [720p60]* — `Rubycored` | [YouTube (`AdzjTTxnomM`)](https://www.youtube.com/watch?v=AdzjTTxnomM) — Verifies 16-planet / 80-board Puzzle mode isolating Rocks and Bombs |
| **Bejeweled 3 All-Modes Run** | *Bejeweled 3: PC Full Gameplay Walkthrough - All Game Modes (No Commentary)* — `StormThalion` | [YouTube (`fI-ElM6X14U`)](https://www.youtube.com/watch?v=fI-ElM6X14U) — End-to-end showcase of Classic, Zen, Lightning, Quest, Poker, Butterflies, Ice Storm, and Diamond Mine |
| **Diamond Mine High-Score Run** | *Bejeweled 3 - Diamond Mine (4.4 Million)* — `pinballwiz45b` | [YouTube (`P8Pd2aGnof0`)](https://www.youtube.com/watch?v=P8Pd2aGnof0) — Demonstrates horizontal digging, dark-rock clearing, and depth bonus scaling |
| **Diamond Mine Endurance** | *Bejeweled 3 (PC) Diamond Mine - 40 Minutes run (Fixless)[720p50]* — `Rubycored` | [YouTube (`Yv3520y2JN8`)](https://www.youtube.com/watch?v=Yv3520y2JN8) — Extended endurance pacing past deep relic thresholds |
| **Lightning High-Score Run** | *Bejeweled 3 - Lightning Mode (5,789,400 with x13)* — `pinballwiz45b` | [YouTube (`J3dWDP_2lUI`)](https://www.youtube.com/watch?v=J3dWDP_2lUI) — Shows Time Extender banking, Ignition Meter, Blazing Speed, and Last Hurrah |
| **Shipping Manual** | *Bejeweled 3 `readme.html` (v1.0.8.6128, Build Nov 29, 2010)* — PopCap Games | [Bejeweled Wiki (`readme.html`)](https://bejeweled.fandom.com/wiki/Bejeweled_3/readme.html) — Exact formulas, 40 Quest boards, 65 badges, 131 ranks, 11 binaural beats, and Mersenne Twister credit |
| **Industry & Archive Coverage** | *Bejeweled Sales Hit 50 Million* (`Game Developer`, 2010); *History of Bejeweled* (`Business Insider`, 2014); *Hall of Fame* (`The Strong`) | [Game Developer](https://www.gamedeveloper.com/business/bejeweled-sales-hit-50-million) / [Business Insider](https://www.businessinsider.com/the-history-of-bejeweled-2014-2) / [The Strong](https://www.museumofplay.org/games/bejeweled/) |

---

## 3. Macro-Structure / Campaign or Mode Topology & Mermaid Diagram

*Bejeweled*'s decade-long design arc demonstrates disciplined **iterative scope layering**. In 2000–2001, *Bejeweled Deluxe* shipped with just two modes—`Normal` (untimed, ends on "No More Moves") and `Time Trial` (countdown bar)—plus a single-screen chrome kept lean to minimize browser file sizes ([Wikipedia: Bejeweled, 2026](https://en.wikipedia.org/wiki/Bejeweled_(video_game)); [Wikipedia: Bejeweled 2, 2026](https://en.wikipedia.org/wiki/Bejeweled_2)). *Bejeweled 2* (2004) added Special Gems and expanded to four visible modes (`Classic`, `Action`, `Puzzle` across 16 planets / 80 stages, `Endless`) plus four secret modes (`Twilight`, `Hyper`, `Cognito`, `Finity`) and a hidden `Original` ruleset unlocked by circling the menu buttons clockwise eight times ([Wikipedia: Bejeweled 2, 2026](https://en.wikipedia.org/wiki/Bejeweled_2)).

By *Bejeweled 3* (December 7, 2010), PopCap unified ten years of experiments—including async falling swaps and Blazing Speed from *Bejeweled Blitz* (2009) and Instant Replay from *Bejeweled Twist* (2008)—into **eight core modes** (four open, four transparently unlockable, replacing *Bejeweled 2*'s opaque level-281 grind) alongside **65 Badges** and **131 Ranks** (`Novice` to `Elder Bejewelian`) ([Wikipedia: Bejeweled 3, 2026](https://en.wikipedia.org/wiki/Bejeweled_3); [Bejeweled 3 Readme, 2010](https://bejeweled.fandom.com/wiki/Bejeweled_3/readme.html)).

Equally revolutionary was PopCap's **commercial macro-funnel**. After failing to sell *Diamond Mine* outright to Microsoft for **\$50,000** (*Disclosed Actual*), PopCap accepted a **\$1,500/month** MSN Games lease while retaining IP ownership—even consenting to Microsoft's disliked rename (*Bejeweled*, which Kapalka cringed at alongside the 2000 film *Bedazzled*) and ad-sponsored editions for Tyson Foods, the National Pork Board, and Purina ([GameSpot, 2011](https://www.gamespot.com/articles/polishing-bejeweled/1100-6301815/); [Wikipedia: Bejeweled, 2026](https://en.wikipedia.org/wiki/Bejeweled_(video_game))). When dot-com banner rates collapsed, Astraware's Howard Tomlinson persuaded PopCap to price *Bejeweled Deluxe* at **\$19.99** rather than \$2.99 (*"If you sell it for \$2.99, it's crap. If you sell it for \$19.99, they'll know it's good."*)—establishing the free-web-to-paid-download shareware playbook ([GameSpot, 2011](https://www.gamespot.com/articles/polishing-bejeweled/1100-6301815/)).

```mermaid
flowchart LR
    Web["Free Web Demo (MSN Games / Browser)\n50K-60K peak users, ad-funded"] --> Trial["Downloadable Trial (*Bejeweled Deluxe*)\n60-min / session cap, enhanced audio & FX"]
    Trial --> Paid["$19.99 Shareware Unlock (2001)\n$30K-$40K/mo initial net (Disclosed Actual)"]
    Paid --> Port["Multi-Platform Expansion (2001-2009)\nPalm/Pocket PC, XBLA, Razr, iPhone App Store"]
    Port --> Era3["*Bejeweled 3* (2010) & Service Pivot\n8 modes, 65 badges -> EA $750M+ Acquisition (2011)"]
```

Beneath that commercial funnel sits the timeless 8×8 state machine shared from 2001 through 2010:

```mermaid
stateDiagram-v2
    [*] --> IdleBoard: Generate 8x8 (No initial 3-match, >=1 valid swap)
    IdleBoard --> SwapAttempt: Player clicks/drags orthogonal pair (async in B3)
    SwapAttempt --> Revert: No 3+ line formed (unless Hypercube)
    Revert --> IdleBoard
    SwapAttempt --> ClearMatch: Valid 3+/L/T/4/5 match or Special Gem trigger
    ClearMatch --> SpawnSpecial: 4=Flame, L/T=Star, 5=Hypercube, 6=Supernova
    SpawnSpecial --> GravityFill: Drop gems & spawn MT-RNG replacements above
    GravityFill --> ClearMatch: Cascade auto-match (+50 escalating bonus)
    GravityFill --> ValidateMoves: Board settled
    ValidateMoves --> IdleBoard: >=1 valid swap OR Zen/Lightning/endless refill
    ValidateMoves --> GameOver: 0 valid swaps (Classic "No More Moves") or Timer = 0
```

*State logic verified against [Wikipedia: Bejeweled, 2026](https://en.wikipedia.org/wiki/Bejeweled_(video_game)) and [Bejeweled 3 Readme, 2010](https://bejeweled.fandom.com/wiki/Bejeweled_3/readme.html).*

---

## 4. Spatial Well / Board / Arena Atlas & Readability Analysis

Where *Tetris*, *Puyo Puyo*, and *Puzzle Bobble* impose directional asymmetry (danger rising from below or pressing down from above), *Bejeweled* introduced the **symmetrical 8×8 flat matrix** (`64` cells) framed in full calm view. There is no blind top buffer, no ricochet wall, and no piece rotation. Every cell sits equidistant from the player's cursor or fingertip, transforming spatial cognition from real-time piloting into **pattern recognition across local orthogonal adjacency**.

Three deliberate UX choices established an industry gold standard for board legibility:

1. **Colorblind-redundant faceted silhouettes:** After rejecting fruits (too round, hard to find seven distinct hues) and plain flat squares (unappealing—the flaw of its JavaScript inspiration *Colors Game*), Kapalka fused **seven distinct geometric outlines with jeweled facets** ([GameSpot, 2011](https://www.gamespot.com/articles/polishing-bejeweled/1100-6301815/)). As seen clearly in Figure 4.1 (`bejeweled_deluxe_01.jpg`), every hue owns a unique contour: **red** rounded square, **orange** hexagon, **yellow** rotated rhombus, **green** emerald-cut octagon, **blue** inverted diamond/triangle, **magenta/purple** upright triangle, and **white/silver** faceted sphere/buckyball.
2. **Dark recessed checkerboard contrast:** Every installment separates saturated specular jewels from the wallpaper using a low-luminance dark checkerboard grid—keeping figure-ground separation razor-sharp even when *Bejeweled 2* adopted MojoWorld sci-fi planets and *Bejeweled 3* added animated jungle temples and subterranean rock strata ([Wikipedia: Bejeweled 2, 2026](https://en.wikipedia.org/wiki/Bejeweled_2); Figure 4.2 & Figure 4.3).
3. **Evolving Hint & HUD economy:** *Bejeweled Deluxe* (Figure 4.1) housed all controls inside a single-screen blue left bezel to save browser asset weight, overloading one large purple orb as both the last-move score readout (`+15`) and a **point-penalizing Hint button**. *Bejeweled 3* decoupled scoring from hints, replacing the penalty with a **zero-cost cooldown** and pushing the board to **3D-accelerated `1920 × 1200` Ultra resolution** alongside diegetic threat meters—hanging balance vials in *Balance* (Figure 4.2) and drill-rail depth gauges in *Diamond Mine* (Figure 4.3) ([Bejeweled 3 Readme, 2010](https://bejeweled.fandom.com/wiki/Bejeweled_3/readme.html)).

---

## 5. Piece / Entity / Mode / Character Roster & AI/Rule Behavior Ledger

Because *Bejeweled* carries no adversarial AI opponent, its "roster" consists of its **special gem hierarchy** and **eight shipping modes** in *Bejeweled 3* (plus the crucial *Bejeweled 2* negative-space lesson).

| Special Gem / Mode | Trigger / Unlock Condition | Behavioral Rule & Design Purpose |
| :--- | :--- | :--- |
| **Flame Gem** (B2: Power Gem) | Match **4 in a line** | Explodes in a **3×3 area** (destroying itself + 8 neighbors) when matched ([Bejeweled 3 Readme, 2010](https://bejeweled.fandom.com/wiki/Bejeweled_3/readme.html)) |
| **Star Gem** | Match **T-, L-, or +-shape** | Fires energy bolts clearing its **entire row and column** (adapted from *Bejeweled Twist*'s Lightning Gem) ([Wikipedia: Bejeweled 3, 2026](https://en.wikipedia.org/wiki/Bejeweled_3)) |
| **Hypercube** | Match **5 in a straight line** | Swaps with *any* adjacent gem to destroy **all gems of that color**; swapping **two Hypercubes clears the whole board**; can also trigger via Special Gem blasts ([Wikipedia: Bejeweled 3, 2026](https://en.wikipedia.org/wiki/Bejeweled_3)) |
| **Supernova Gem** | Match **6+ in a line** (cascade only) | Clears a massive **3-wide cross** (3 rows × 3 columns centered on gem) ([Wikipedia: Bejeweled 3, 2026](https://en.wikipedia.org/wiki/Bejeweled_3)) |
| **Rocks & Bombs** (B2 only) | *Puzzle*, *Cognito*, *Finity* | Unmatchable blockers & countdown bombs **deliberately excluded from Classic** after testers found them unappealing ([Wikipedia: Bejeweled 2, 2026](https://en.wikipedia.org/wiki/Bejeweled_2)) |
| **Classic Mode** | Open from start | Untimed turn-based play; ends on zero valid swaps ("No More Moves"); level multiplier (`×1, ×2, …`) ([Bejeweled 3 Readme, 2010](https://bejeweled.fandom.com/wiki/Bejeweled_3/readme.html)) |
| **Zen Mode** | Open from start | Endless no-fail play; adds Breath Modulation, **7 ambient soundscapes**, **6 mantra categories**, and **11 binaural beats** (with headphone health warning; *smoking-cessation text cut for ESRB `E` rating!*) ([Wikipedia: Bejeweled 3, 2026](https://en.wikipedia.org/wiki/Bejeweled_3); [Bejeweled 3 Readme, 2010](https://bejeweled.fandom.com/wiki/Bejeweled_3/readme.html)) |
| **Lightning Mode** | Open from start | 1:00 timer + `+5s`/`+10s` Time Gems filling Time Extension tank; Speed Bonus (`+200` to `+1,000`), **Ignition → Blazing Speed** (every match explodes as Flame Gem!), **Last Hurrah** bonus ([Bejeweled 3 Readme, 2010](https://bejeweled.fandom.com/wiki/Bejeweled_3/readme.html)) |
| **Quest Mode** | Open from start | **5 Lost Relics × 8 mini-quests = 40 puzzles** (4 per relic to advance), introducing 11 rulesets (*Butterflies*, *Gold Rush*, *Alchemy*, *StrataMax*, *Balance*, *Avalanche*, *Buried Treasure/Sandstorm*, *Time Bomb*, *Poker*, *Ice Storm*, *Wall Blast*) ([Bejeweled 3 Readme, 2010](https://bejeweled.fandom.com/wiki/Bejeweled_3/readme.html)) |
| **Poker** (Secret) | Classic **Level 5** | Score 5-match poker hands (*Pair* → *Flush*); Flame (`+100`) / Star (`+250`) cards; Hypercube = Wild Card; Skull coin flip (`50/50`) risks game over ([Bejeweled 3 Readme, 2010](https://bejeweled.fandom.com/wiki/Bejeweled_3/readme.html)) |
| **Butterflies** (Secret) | Zen **Level 5** | Butterflies climb 1 row per move toward Spider Gem; match or blast to rescue before top edge ([Wikipedia: Bejeweled 3, 2026](https://en.wikipedia.org/wiki/Bejeweled_3)) |
| **Ice Storm** (Secret) | Lightning **≥100,000 pts** | Horizontal matches push rising ice columns down; vertical matches shatter full columns; tank refill pushes ice down & raises Multiplier ([Bejeweled 3 Readme, 2010](https://bejeweled.fandom.com/wiki/Bejeweled_3/readme.html)) |
| **Diamond Mine** (Secret) | Quest: **4 Relic-1 challenges** | Homage to original 2000 title! Match adjacent to dirt/rocks (up to 3 hits; Dark Rocks need Special Gems) to unearth **gold (\$2K–\$6K)**, **diamonds (\$10K–\$25K)**, and **artifacts (\$7.5K–\$150K)**; clear above line = **+30s**, clear all = **+90s** ([Bejeweled 3 Readme, 2010](https://bejeweled.fandom.com/wiki/Bejeweled_3/readme.html)) |

*(Note: PopCap's July 2012 Chinese re-release also exposed endless *Time Bomb* and *Match Bomb* modes directly from the menu ([Wikipedia: Bejeweled 3, 2026](https://en.wikipedia.org/wiki/Bejeweled_3)).)*

---

## 6. Mechanical, Scoring & Cascade Taxonomy & Quantitative Breakdown

PopCap's official `Bejeweled 3` manual provides transparent base scoring values across every mode ([Bejeweled 3 Readme, 2010](https://bejeweled.fandom.com/wiki/Bejeweled_3/readme.html)). In *Classic* and *Zen*, every 3-gem match starts at **50 points**. *Classic* multiplies all base values by the current level (`Level 1 = ×1`, `Level 2 = ×2`, etc.), whereas *Zen* stays unmultiplied (`×1`). *Lightning* multiplies all basic scoring by **5×** (so a 3-match yields **250 points**)—with one explicit cap: **creating a Hypercube always awards 500 base points** before multiplier scaling.

| Action / Event | Base Score (*Classic* / *Zen*) | *Lightning* Base (`5×`, exc. Hypercube) | Scaling Formula / Notes |
| :--- | ---: | ---: | :--- |
| **Standard 3-match** | 50 | 250 | Multiplied by Level (*Classic*) or Multiplier (*Lightning*) |
| **Simultaneous double match** | 150 | 750 | `50 + 50 + 50` combo bonus |
| **Create Flame Gem (4-line)** | 100 | 500 | Created on match tile |
| **Detonate Flame Gem** | 50 + 20 + 20×N | 5× base | 50 match + 20 detonation + 20 per gem destroyed (incl. Flame) |
| **Create Star Gem (L/T/+)** | 150 | 750 | Row + column laser cross |
| **Detonate Star Gem** | 50 + 50×N | 5× base | 50 detonation + 50 per gem destroyed |
| **Create Hypercube (5-line)** | 500 | **500** | *Explicit exception:* fixed 500 base across all modes |
| **Detonate Hypercube** | 50 + 50×N | 5× base | 50 detonation + 50 per gem destroyed |
| **Cascade bonus (`c`-th step)** | `+50 × (c − 1)` | 5× base | Step 1 = 50; Step 2 = 100; Step 3 = 150 → **300 total for 2 cascades** |
| **Time Extender match** | N/A | 250 | Adds `+5s` or `+10s` to tank; increments Multiplier on refill |
| **Speed Bonus** (*Lightning*) | N/A | `+200` to `+1,000` | Starts `+200`, steps `+100`/fast match up to `+1,000` → Ignition Meter |

Two subtleties turn this simple arithmetic into high-skill optimization. First, **asynchronous falling-board swapping** introduced in *Bejeweled 3* lets skilled players scan and trigger matches in an unaffected quadrant *while cascades resolve elsewhere*—turning *Lightning* (`J3dWDP_2lUI`) from a wait-for-animation game into a blistering 13× multiplier sprint fueled by continuous **Blazing Speed**. Second, **Diamond Mine** decouples scoring from gem matches entirely: matching adjacent gems only *digs* (`horizontal matches dig 3+ tiles vs. vertical digging 1`), rewarding **\$2,000–\$6,000** (gold), **\$10,000–\$25,000** (diamonds), and **\$7,500–\$150,000** (artifacts) as depth increases ([Bejeweled 3 Readme, 2010](https://bejeweled.fandom.com/wiki/Bejeweled_3/readme.html)).

---

## 7. Walkthrough-Grounded Stage / Mode / Signature-Systems Analysis

Cross-referencing the original Flash run (`UpLVQ3gHMcc`), *Bejeweled 2* Puzzle longplay (`AdzjTTxnomM`), and *Bejeweled 3* all-modes and high-score captures (`fI-ElM6X14U`, `P8Pd2aGnof0`, `J3dWDP_2lUI`, `Yv3520y2JN8`) reveals four inflection points in PopCap's design philosophy:

1. **The Fortuitous Untimed "Mistake" (2000):** Advising peers like Pogo.com urged Kapalka to make *Bejeweled* **timed by default**; PopCap only added an untimed version as an afterthought **tutorial** ([GameSpot, 2011](https://www.gamespot.com/articles/polishing-bejeweled/1100-6301815/)). Critics initially dismissed the untimed mode as luck-driven and "not really a game"—yet players overwhelmingly rejected the clock, giving birth to modern stress-free casual play (`UpLVQ3gHMcc`).
2. **Quarantining Friction in *Bejeweled 2* (2004):** During its two-year sequel cycle, PopCap tested unmatchable Rocks and countdown Bombs directly inside Classic play—and discovered players hated them ([Wikipedia: Bejeweled 2, 2026](https://en.wikipedia.org/wiki/Bejeweled_2)). Rather than scrapping the assets, PopCap quarantined them inside *Puzzle Mode* (`AdzjTTxnomM`, 16 planets / 80 deterministic boards with Undo), enforcing a studio law Kapalka articulated at GDC 2011: any addition to *Bejeweled* must feel like an unambiguous upgrade so players *"couldn't result in customers asking if they could play it with the older rules"* ([GameSpot, 2011](https://www.gamespot.com/articles/polishing-bejeweled/1100-6301815/)).
3. **Rescuing Misaligned Mobile Swipes — "Fat Finger Detection":** When porting *Bejeweled* to the early iPhone (launched alongside the App Store era), small touchscreens caused frustrating accidental invalid swaps. PopCap shipped subtle **"fat finger detection"**: when a player's swipe lands slightly off and forms no match, the input resolver checks adjacent candidate moves and executes the likely intended valid swap ([GameSpot, 2011](https://www.gamespot.com/articles/polishing-bejeweled/1100-6301815/)).
4. **The "Last Gasp" of Premium Casual (*Bejeweled 3*, 2010):** Spanning two years of polish (after *Bejeweled Twist* took nearly three years and alienated purists while *Blitz* launched on Facebook in just three months), Kapalka called *Bejeweled 3* *"maybe one of the last gasps of our old development process"*—discrete, self-contained boxed/downloadable packages before live-service F2P (*Bejeweled Stars*, 2016) took over ([GameSpot, 2011](https://www.gamespot.com/articles/polishing-bejeweled/1100-6301815/)). Look at its breadth (`fI-ElM6X14U`): *Diamond Mine* (`P8Pd2aGnof0`, `Yv3520y2JN8`) honors the game's original 2000 cave theme while foreshadowing *Gardenscapes*/*Royal Match* obstacle digging, and *Lightning* (`J3dWDP_2lUI`) injects one-minute arcade adrenaline powered by *Blitz*'s dopamine engine.

---

## 8. Design Post-Mortem — Peak Brilliance vs. Worst Friction Point

### Peak Brilliance: Radical Accessibility + "Simplicity Takes Longer" Polish
Kapalka summed up PopCap's secret at GDC 2011: *"simplicity often takes longer than complexity"* ([GameSpot, 2011](https://www.gamespot.com/articles/polishing-bejeweled/1100-6301815/)). Removing timers, deaths-by-gravity, and arcane rulebooks—while saturating every valid swap with orchestral swells, pitch-escalating chimes, sparkling particle arcs, and velvety async cascades—broadened video games beyond arcade twitch audiences into offices, PDAs, Motorola Razrs, and living rooms. Its **4,079 English Steam reviews at 95% positive** fifteen years post-launch prove that *Bejeweled 3* remains the definitive pay-once match-3 artifact ([Steam: Bejeweled 3](https://store.steampowered.com/app/78000/Bejeweled_3/)).

### Worst Friction Point: Terminal RNG Lockout ("No More Moves") & Live-Ops Transition
In *Classic* mode (2001–2010), *Bejeweled* **refuses to reshuffle** when zero valid swaps remain—simply terminating the run with `"No More Moves"`. While purists defend this as genuine loss-state tension, contemporary critics flagged luck-driven abrupt endings as arbitrary ([GameSpot, 2011](https://www.gamespot.com/articles/polishing-bejeweled/1100-6301815/)). Modern match-3 leaders (*Candy Crush Saga*, *Royal Match*) universally replaced sudden lockout with **automatic free reshuffles** inside fixed move-budget puzzles. Equally telling was PopCap's structural plateau after 2010: once *Bejeweled*'s discrete \$19.99/\$4.99 pay-once model yielded to free-to-play mobile live operations, rival King captured the match-3 throne—showing how a studio can invent a **\$3 billion** genre yet cede the mobile era when monetization paradigms shift ([Wikipedia: Bejeweled, 2026](https://en.wikipedia.org/wiki/Bejeweled_(video_game))).

---

## 9. Visual & UI Evidence

![Bejeweled Deluxe Steam/PC gameplay showing beveled steel left panel with BEJEWELED logo, score 1195, NORMAL/TIMETRIAL buttons, glowing purple Hint/+15 orb, dark checkerboard 8x8 grid with seven distinct faceted gem shapes, floating 15, and level 2 green progress bar](../screenshots/bejeweled_deluxe_01.jpg)

**Figure 4.1 — *Bejeweled Deluxe* (2001 Classic / 2006 Steam Edition).** *Source: local verified Steam capture (`bejeweled_deluxe_01.jpg`).* *Edition note: Steam release (Aug 30, 2006) mirrors the 2001 downloadable PC build.* The left steel bezel exemplifies early-2000s single-screen efficiency: pink `BEJEWELED` wordmark, `score 1195`, `NEW GAME`, `NORMAL` / `TIMETRIAL` selectors, `OPTIONS`, `QUIT GAME`, and the oversized glowing purple **Hint / last-score orb** showing `+15` (matching the yellow floating `15` over column 3 row 1). Across the recessed dark-brown 8×8 grid, all **seven colorblind-safe silhouettes** are unmistakable: blue downward diamond, white faceted sphere, yellow rhombus, magenta triangle, green emerald-cut octagon, orange hexagon, and red rounded square.

![Bejeweled 3 Quest mode Balance showing 29 of 30 indicator, hanging red vial at 15 and blue vial at 14 on gold chains, two flaming Flame Gems on the 8x8 board, blue-white wispy match arcs climbing the right edge, and bottom-left objective box above HINT/MENU/RESET](../screenshots/bejeweled_3_extra_02.jpg)

**Figure 4.2 — *Bejeweled 3* (2010), Quest Mode: *Balance*.** *Source: local verified Steam/PC capture (`bejeweled_3_extra_02.jpg`).* Note how *Bejeweled 3* replaces steel bezels with ornate diegetic framing over an animated jungle waterfall backdrop. The top-left oval tracks **`Balance` (`29 of 30`)** alongside bottom-left rule text (*"Match 15 red and 15 blue gems, but keep things balanced!"*). Two hanging glass vials suspended by gold chains translate abstract math directly into physics: the left orange-red vial reads **`15`**, while the right blue vial reads **`14`** and hangs slightly lower to telegraph imbalance. Two glowing **Flame Gems** sit live on the grid (yellow rhombus col 4 row 2; red square col 6 row 4) as wispy blue-white energy arcs carry cleared match energy up the right edge toward the crossbar.

![Bejeweled 3 secret mode Diamond Mine showing twin steampunk drill pillars, countdown clock 0:42, 164,500-dollar treasure badge above overflowing glass vessel with golden lamp relic, depth counter 160, white clear line, dirt/rock/gold strata, and HINT/MENU/RESET buttons](../screenshots/bejeweled_3_extra_04.jpg)

**Figure 4.3 — *Bejeweled 3* (2010), Secret Mode: *Diamond Mine*.** *Source: local verified Steam/PC capture (`bejeweled_3_extra_04.jpg`).* *(Mode identification note: Pixel inspection confirms this capture depicts the unlockable **Diamond Mine** mode—not **Lightning**—evidenced by twin steampunk drill pillars, subterranean ore strata, depth counter, and cash vessel.)* Above the 8×8 grid, the spark-lit timer reads **`0:42`**, flanked on the left by a treasure badge showing **`\$164,500`** above a glass vessel bursting with gold nuggets, turquoise diamonds, and a floating golden oil-lamp relic. Across rows 6–8, players dig dirt, cracked rock, gold veins (col 7), cyan/blue crystal clusters, and a purple/blue wand relic (col 8) below the white horizontal depth-clear line anchored to mechanical gauge **`160`**. Notice also that only **six gem types** appear in this visible frame (no orange hexagons present), keeping visual clutter low against the glittering ore bed.

---

## 10. Senior PM Product Takeaways (Adopt Today vs. Retire / Modernize)

### Adopt Today
1. **Default Untimed / Low-Stress Onboarding:** Kapalka's accidental untimed tutorial created the casual-games market. Lead onboarding with zero-timer spatial mastery, layering countdown pressure (*Lightning*, *Diamond Mine*) strictly into optional side modes ([GameSpot, 2011](https://www.gamespot.com/articles/polishing-bejeweled/1100-6301815/)).
2. **Shape + Color Redundancy & Forgiving Input:** Every tile should ship with a unique silhouette against a dark neutral recess—and touch products should implement **"fat finger detection"** autocorrecting near-miss invalid swipes toward adjacent valid matches ([GameSpot, 2011](https://www.gamespot.com/articles/polishing-bejeweled/1100-6301815/)).
3. **Quarantine Blockers Before Polluting Core Rules:** *Bejeweled 2* proved you should isolate polarizing obstacles (Rocks, Bombs) into secondary campaign modes rather than forcing them onto players who love the pure core loop ([Wikipedia: Bejeweled 2, 2026](https://en.wikipedia.org/wiki/Bejeweled_2)).
4. **Price for Perceived Quality & Retain IP Ownership:** Rejecting a premature **\$50,000** buyout in favor of a modest **\$1,500/month** MSN lease—then anchoring downloadable value at **\$19.99** rather than \$2.99—preserved the IP that ultimately drove a **\$750M+** exit ([GameSpot, 2011](https://www.gamespot.com/articles/polishing-bejeweled/1100-6301815/); [Wikipedia: Bejeweled, 2026](https://en.wikipedia.org/wiki/Bejeweled_(video_game))).

### Retire / Modernize
1. **Hard "No More Moves" Lockouts & Penalized Hints:** Modern players perceive unpreventable RNG board lockouts as unfair—auto-reshuffle seamlessly, and keep Hints free on cooldown rather than docking score like 2001's *Deluxe* ([Bejeweled 3 Readme, 2010](https://bejeweled.fandom.com/wiki/Bejeweled_3/readme.html)).
2. **Synchronous Cascade Waiting:** Never lock input while distant tiles animate; adopt *Bejeweled 3*'s **async falling-board matching** to elevate game feel and high-skill ceiling immediately ([Wikipedia: Bejeweled 3, 2026](https://en.wikipedia.org/wiki/Bejeweled_3)).
3. **Fire-and-Forget Boxed Launches Without Live Ops:** Even *Bejeweled 3*'s 8-mode anthology couldn't halt King's rise once free-to-play progression maps and seasonal events reshaped mobile discovery. Pair premium core polish with repeatable quest loops or hybrid live-ops cadence ([GameSpot, 2011](https://www.gamespot.com/articles/polishing-bejeweled/1100-6301815/)).

---

## 11. References & Primary Sources

1. Sinclair, Brendan (March 4, 2011), *GameSpot* — *Polishing Bejeweled* (GDC 2011 Jason Kapalka Postmortem): https://www.gamespot.com/articles/polishing-bejeweled/1100-6301815/
2. PopCap Games (2010) — *Bejeweled 3 `readme.html` (v1.0.8.6128)*: https://bejeweled.fandom.com/wiki/Bejeweled_3/readme.html
3. Wikipedia — *Bejeweled (video game)*: https://en.wikipedia.org/wiki/Bejeweled_(video_game)
4. Wikipedia — *Bejeweled 2*: https://en.wikipedia.org/wiki/Bejeweled_2
5. Wikipedia — *Bejeweled 3*: https://en.wikipedia.org/wiki/Bejeweled_3
6. The Strong National Museum of Play (August 20, 2021) — *World Video Game Hall of Fame: Bejeweled*: https://www.museumofplay.org/games/bejeweled/
7. Alexander, Leigh (February 9, 2010), *Game Developer* — *Bejeweled Sales Hit 50 Million*: https://www.gamedeveloper.com/business/bejeweled-sales-hit-50-million
8. *Business Insider* (February 2014) — *The History of Bejeweled*: https://www.businessinsider.com/the-history-of-bejeweled-2014-2
9. Valve Steam Store — *Bejeweled Deluxe* (App `3350`): https://store.steampowered.com/app/3350/Bejeweled_Deluxe/
10. Valve Steam Store — *Bejeweled 3* (App `78000`): https://store.steampowered.com/app/78000/Bejeweled_3/
11. Metacritic — *Bejeweled 3* (PC): https://www.metacritic.com/game/bejeweled-3/
12. YouTube (`GDC Festival of Gaming`) — *Classic Game Postmortem - Bejeweled*: https://www.youtube.com/watch?v=e1jlw64ddlg
13. YouTube (`mr manager`) — *Bejeweled - Simple Mode Full Clean Run No Commentary (Flash Game)*: https://www.youtube.com/watch?v=UpLVQ3gHMcc
14. YouTube (`Rubycored`) — *[L] Bejeweled 2 Deluxe (PC) - Puzzle Mode Full Longplay [720p60]*: https://www.youtube.com/watch?v=AdzjTTxnomM
15. YouTube (`StormThalion`) — *Bejeweled 3: PC Full Gameplay Walkthrough - All Game Modes (No Commentary)*: https://www.youtube.com/watch?v=fI-ElM6X14U
16. YouTube (`pinballwiz45b`) — *Bejeweled 3 - Diamond Mine (4.4 Million)*: https://www.youtube.com/watch?v=P8Pd2aGnof0
17. YouTube (`Rubycored`) — *Bejeweled 3 (PC) Diamond Mine - 40 Minutes run (Fixless)[720p50]*: https://www.youtube.com/watch?v=Yv3520y2JN8
18. YouTube (`pinballwiz45b`) — *Bejeweled 3 - Lightning Mode (5,789,400 with x13)*: https://www.youtube.com/watch?v=J3dWDP_2lUI

[← Topic Index](../README.md) | [← Previous](./06_puzzle_bobble.md) | [Next →](./08_zuma.md)
