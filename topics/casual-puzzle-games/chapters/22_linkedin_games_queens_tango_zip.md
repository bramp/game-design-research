[← Topic Index](../README.md) | [← Previous](./21_nyt_games_wordle_connections_pips.md) | [Next →](./23_match_factory_color_block_jam_and_pixel_flow.md)

# Case Study 19: LinkedIn Games — Queens, Tango, Zip, Patches & Sumbreak (2024–2026)

> **Thesis Statement:** LinkedIn did not build its nine-game daily arcade to sell subscriptions or in-app purchases; it proved that **zero-archive, sub-two-minute logic puzzles grafted directly onto a pre-existing workplace social graph** can manufacture an 82%–86% return habit across millions of global professionals while bypassing the localization ceiling of English word games.

---

## 1. Metadata & Critical Dossier

| Attribute | Verified Record |
| :--- | :--- |
| **Platform / Suite** | **LinkedIn Games** (9 free daily puzzle titles: *Pinpoint*, *Queens*, *Crossclimb*, *Tango*, *Zip*, *Mini Sudoku*, *Patches*, *Wend*, *Sumbreak*) |
| **Developer / Owner** | LinkedIn Corporation (subsidiary of Microsoft) — product org led by **Lakshman Somasundaram** (Senior Director of Product Management, Video, Games & Moonshots); **Thomas Snyder** ("Dr. Sudoku," 3× World Sudoku Champion, 1× World Puzzle Champion, Harvard PhD) serves as Principal Puzzlemaster ([GamesBeat, 2026](https://gamesbeat.com/how-linkedins-new-game-patches-demonstrates-its-shift-away-from-word-games/); [Amuse Labs, 2026](https://amuselabs.com/resources/interviews/thomas-snyder-interview/)) |
| **External Design Partner** | **Nikoli** (Tokyo, Japan) consulted directly with LinkedIn PMs and Snyder on *Mini Sudoku* accessibility and 6×6 grid sizing ([Reddit / Press Report, 2025](https://www.reddit.com/r/gamingnews/comments/1moc40l/linkedin_launches_mini_sudoku_pushing_deeper_into/)) |
| **Release Timeline** | **May 1, 2024:** *Pinpoint*, *Queens*, *Crossclimb* · **Oct 7–8, 2024:** *Tango* (official pressroom rollout Oct 7; widely indexed Oct 8) · **Mar 18, 2025:** *Zip* · **Aug 12, 2025:** *Mini Sudoku* · **Mar 18, 2026:** *Patches* · **Jun 8–9, 2026:** *Wend* · **Nov 18, 2026:** *Sumbreak* ([LinkedIn News, 2024](https://news.linkedin.com/2024/October/linkedin-announces-tango-); [GamesBeat, 2026](https://gamesbeat.com/how-linkedins-new-game-patches-demonstrates-its-shift-away-from-word-games/); [The Word Finder, 2026a](https://www.thewordfinder.com/blog/how-to-play-linkedin-games/); [The Word Finder, 2026b](https://www.thewordfinder.com/blog/sumbreak-game/)) |
| **Platforms & Reset** | LinkedIn iOS & Android apps (**70% of players on mobile**) + desktop/mobile web (`linkedin.com/games`, guest mode supported without login) · Global reset **00:00 PT** (3:00 AM ET / 8:00 AM GMT / 9:00 AM CET / 12:30 PM IST) ([GamesBeat, 2026](https://gamesbeat.com/how-linkedins-new-game-patches-demonstrates-its-shift-away-from-word-games/); [ConnectSafely, 2026](https://connectsafely.ai/articles/linkedin-games)) |
| **Business Model** | **\$0 direct revenue stream** (free-to-play, no ads, no IAPs, no Premium paywall); funded as a **B2B platform retention, session-frequency, and social-graph activation engine** ([GamesBeat, 2026](https://gamesbeat.com/how-linkedins-new-game-patches-demonstrates-its-shift-away-from-word-games/)) |
| **Retention Telemetry** | **Oct 2024:** **80%** next-day return, **76%** 7-day return (*Disclosed Actual*, [LinkedIn News, 2024](https://news.linkedin.com/2024/October/linkedin-announces-tango-)) · **Mar 2026:** **86%** next-day return, **82%** 7-day return (*Disclosed Actual*, [GamesBeat, 2026](https://gamesbeat.com/how-linkedins-new-game-patches-demonstrates-its-shift-away-from-word-games/)) |
| **Daily Active Users** | Official LinkedIn stance: *"millions of professionals"* daily (exact count withheld) (*Disclosed Actual*, [Social Media Today, 2026](https://www.socialmediatoday.com/news/linkedin-adds-seventh-in-app-puzzle-game/815147/)) · External tracking: **>3.5M DAU** as of May 2026, up from ~3.2M mid-April and ~2M at start of 2026 (*Third-Party Estimate*, [ConnectSafely, 2026](https://connectsafely.ai/articles/linkedin-games)) |
| **Streak & Notification Policy** | Strict **1 puzzle per game per day**, zero official archive/unlimited replay; up to **2 streak freezes per week**; twice-daily nudge notifications after 1 game played ([Wikipedia, 2026](https://en.wikipedia.org/wiki/LinkedIn); [ConnectSafely, 2026](https://connectsafely.ai/articles/linkedin-games)) |
| **Audience Mix** | Majority of players reside **outside the United States**; 70% play on mobile; strategic pivot toward Gen Z and non-English-first workplaces ([GamesBeat, 2026](https://gamesbeat.com/how-linkedins-new-game-patches-demonstrates-its-shift-away-from-word-games/)) |

> **Chronology Verification Note:** Several third-party SEO guides erroneously list *Tango* as launching in "July 2024" and *Zip* in "late 2024" ([ConnectSafely, 2026](https://connectsafely.ai/articles/linkedin-games)). Primary records contradict both: LinkedIn's official pressroom announcement confirms *Tango* shipped on **October 7, 2024** (global rollout Oct 7–8), while *Zip* launched **March 18, 2025** ([LinkedIn News, 2024](https://news.linkedin.com/2024/October/linkedin-announces-tango-); [The Word Finder, 2026a](https://www.thewordfinder.com/blog/how-to-play-linkedin-games/)). Similarly, *Patches* launched **March 18, 2026** per same-day *GamesBeat* and *Social Media Today* coverage (appearing as March 19 in several international UTC recaps).

---

## 2. Walkthrough Video & Re-Read Primary Source Corpus

All game rules, grid topologies, UI controls, result-card formats, and solver-backed edge cases were checked against oEmbed-verified YouTube captures and primary developer/press sources:

| Source Type | Title / Creator | Verified URL / Reference | Primary Analytical Use |
| :--- | :--- | :--- | :--- |
| **Guide Video (oEmbed OK)** | *How to solve Queens from LinkedIn very fast with these simple tips & tricks!* — Forgotten Towns | [Watch on YouTube](https://www.youtube.com/watch?v=4Uz92RqjlUE) | Irregular color-region *Queens* 9×9 board layout, crown/X notation, elimination heuristics |
| **Guide Video (oEmbed OK)** | *LinkedIn Tango Tips & Tricks + Secret Trick for Difficult Puzzles* — Daily LinkedIn Games Answers | [Watch on YouTube](https://www.youtube.com/watch?v=I8lpRA5y0SA) | Clean *Tango* launch card (`"Harmonize the grid / NO.755"`), parity deduction flow |
| **Speed Guide (oEmbed OK)** | *How to beat LinkedIn Tango Puzzles at record speed* — Barely Braining | [Watch on YouTube](https://www.youtube.com/watch?v=LWXQ5oiKKXI) | Solved 6×6 grid with `=`/`×` clues, `"Flawless"` badge, `0:23` vs. `Today's avg: 0:52` card |
| **Walkthrough (oEmbed OK)** | *Zip #276 Answer Today (LinkedIn Games) — Complete Walkthrough, Best Moves, and Final Solution* — Calderon Bridger | [Watch on YouTube](https://www.youtube.com/watch?v=hiaE_3bk04M) | Live 6×6 walled *Zip* mid-solve, numbered waypoints 1–8, gradient path, Undo/Hint UI |
| **Guide Video (oEmbed OK)** | *Patches! How To Solve LinkedIn New Daily Puzzle Game FREE GAME!* — Puzzling Games | [Watch on YouTube](https://www.youtube.com/watch?v=5oNfDMEJGw0) | Before/after 6×6 *Patches* board showing area+shape clue badges and final partition |
| **Walkthrough (oEmbed OK)** | *LinkedIn Sumbreak #2 Answer – Fastest Solve Explained (19 November 2026)* — Puzzle Pace | [Watch on YouTube](https://www.youtube.com/watch?v=3PgnWatsWNs) | Launch-week *Sumbreak* reduction sequencing (`1`→`2`→`4`→`8` ladder pacing) |
| **Primary Interview** | *Puzzles Are My Paintbrush: Inside the Mind of LinkedIn's Principal Puzzlemaster* (Thomas Snyder) | [Amuse Labs, 2026](https://amuselabs.com/resources/interviews/thomas-snyder-interview/) | Snyder's April 2024 hiring puzzle, *Tango* design iteration, *Zip* breakout status |
| **Primary Strategy Interview** | *LinkedIn Games shows shift from word games to logic puzzles with new game 'Patches'* (Lakshman Somasundaram) | [GamesBeat, 2026](https://gamesbeat.com/how-linkedins-new-game-patches-demonstrates-its-shift-away-from-word-games/) | 86%/82% return rates, 70% mobile share, non-US localization rationale, *Zip* #1 ranking |
| **Official Pressroom** | *LinkedIn Announces Tango: Our 4th Thinking-Oriented Game* | [LinkedIn News, 2024](https://news.linkedin.com/2024/October/linkedin-announces-tango-) | Exact Oct 2024 launch timing, initial 80%/76% retention actuals |
| **Mechanical Reference** | *How to Play LinkedIn Games* · *Meet Wend* · *What Is Sumbreak?* (Naomi Bruwer) | [The Word Finder, 2026a](https://www.thewordfinder.com/blog/how-to-play-linkedin-games/) · [Wend](https://www.thewordfinder.com/blog/meet-wend-linkedins-new-daily-word-game/) · [Sumbreak](https://www.thewordfinder.com/blog/sumbreak-game/) | Formal constraints, Puzzle #1 8-merge *Sumbreak* walkthrough, launch-day *Wend* rules |

---

## 3. Macro-Structure / Suite Cadence & B2B Social-Graph Topology

Whereas *The New York Times* Games (Case Study 18) converts free *Wordle* players into a standalone subscription bundle (\$6–\$7/month or bundled All Access), LinkedIn operates a **reverse monetization architecture**: the games themselves earn zero direct revenue and never gate past puzzles behind a paywall ([GamesBeat, 2026](https://gamesbeat.com/how-linkedins-new-game-patches-demonstrates-its-shift-away-from-word-games/)). As LinkedIn Editor-in-Chief Daniel Roth summarized, *"It is hard for people to stay in touch with each other, and games provide a way to build these network ties"* ([ConnectSafely, 2026](https://connectsafely.ai/articles/linkedin-games)). In B2B product economics, LinkedIn's core revenue lines—Talent Solutions, Marketing Solutions, Sales Navigator, and Premium—scale directly with **daily active surface opens and active connection edges**. Games transform a historically episodic, job-search-skewed utility into a low-stakes morning coffee habit.

```mermaid
flowchart TD
    A["00:00 PT Global Reset (9 Daily Games, 0 Archive)"] --> B["Mobile App / Web Entry (70% Mobile, Guest Allowed)"]
    B --> C["Micro-Session Solve (30-120s per Puzzle, 12-20m Total)"]
    C --> D["Completion Card (Time vs. Daily Avg + Flawless Badge)"]
    D --> E["Workplace Social Graph Layer"]
    E --> E1["Connection Leaderboard (Favorite Connections Pinned)"]
    E --> E2["Alma Mater / Company / Role Percentile Cards"]
    E --> E3["Emoji Reactions & Previous-Day Climber Tracking"]
    E --> F["Feed & Messaging Spillover (Low-Pressure Reconnection)"]
    C --> G["Streak & Habit Engine (Max 2 Freezes / Week)"]
    G --> H["2x Daily Push Nudges After 1 Game Played"]
    H --> A
    F --> I["Core B2B Platform Value (Ads, Recruiting, Sales Nav)"]
```

The portfolio's **strategic pivot from English wordplay to universal logic** reflects that global B2B footprint. When LinkedIn launched on May 1, 2024, two of its three titles—*Pinpoint* and *Crossclimb*—were English word games. Within two years, *Zip* had overtaken the catalog as LinkedIn's single most popular game, while *Pinpoint* and *Crossclimb* ranked at the bottom ([GamesBeat, 2026](https://gamesbeat.com/how-linkedins-new-game-patches-demonstrates-its-shift-away-from-word-games/)). Somasundaram explained why five of the next six launches (*Tango*, *Zip*, *Mini Sudoku*, *Patches*, and *Sumbreak*) avoided prose entirely: *"One of the challenging things about word games is being able to localize them across 20, 30 or 40 different languages... Many people work at companies where you're working with colleagues across languages, across geos—and having games that work across all of that is the most important thing for us. Logic enables that."*

Crucially, LinkedIn enforces **radical scarcity** to preserve workplace appropriateness and competitive parity. Every game publishes exactly one board per day at `00:00 PT`; there is no official archive, no unlimited practice mode, and no paid replay ([ConnectSafely, 2026](https://connectsafely.ai/articles/linkedin-games)). First-time players receive a single onboarding tutorial puzzle before entering the live daily board. Even *Patches*—which uses Monday-through-Sunday escalating difficulty mirroring NYT crosswords—locks once solved, capping a player's entire nine-game ritual to roughly 12–20 minutes per day.

---

## 4. Spatial Grid Atlas & Readability Analysis

Because 70% of LinkedIn Games sessions happen on phones during work breaks or commutes—often in bright office lighting without sound—every visual grammar optimizes for **instantaneous cold-start legibility and zero-tutorial spatial parsing**:

- **Recessed White-Paper Substrates & Thick Structural Dividers:** Across *Queens*, *Tango*, *Zip*, *Patches*, and *Mini Sudoku*, boards sit inside crisp rounded squares on calm neutral gray or warm off-white backdrops (visible in Figures 19.2 and 19.4). Heavy pure-black interior edges denote impassable barrier walls in *Zip* and *Wend*, instantly separating navigable corridors from dead ends without requiring explanatory labels.
- **High-Saturation Region Encoding Without Text:** *Queens* maps irregular polyomino regions in pastel-to-mid saturation (lavender, peach, sky blue, sage green, olive, coral, taupe, pink) separated by solid black boundary lines. Once a player places a crown, crossed-out `X` markers sit lightly centered inside eliminated cells—distinguishing confirmed empties from unclaimed squares at a glance (Figure 19.1).
- **Shape + Area Dual Coding (*Patches*):** Classic Japanese *Shikaku* displays bare integers, forcing players to factor every number mentally (e.g., `6` = `1×6`, `2×3`, `3×2`, or `6×1`). *Patches* encodes **orientation/shape cues directly into each colored clue badge**—a tall capsule for vertical rectangles, a wide bar for horizontal rectangles, a square frame for squares, or an unconstrained/multi-lobed badge when multiple forms or freeform/general regions apply—collapsing ambiguity so beginners grasp valid expansions in sub-second scans ([Shikaku.ch, 2026](https://shikaku.ch/shikaku-vs-patches.html); Figure 19.5).
- **Continuous Chromatic Progress (*Zip*):** Rather than drawing a monotonous gray line, *Zip* fills its Hamiltonian path with a smooth purple→magenta→coral gradient as the player drags through waypoints `1` through `8` (Figure 19.4). Both the head of the trail and the remaining blank cells pop instantly against the pale grid.
- **Magnitude-Scaled Nodes (*Sumbreak*):** In *Sumbreak*, numbered circles physically expand as values double (`1` → `2` → `4` → `8` → `16` → `32` → `64` → `128`), turning arithmetic accumulation into tactile visual weight while leaving empty origin cells marked with subtle dots (or crosses upon deadlock) ([The Word Finder, 2026b](https://www.thewordfinder.com/blog/sumbreak-game/)).
- **Minimal Two-Button Control Chrome:** Nearly every grid game anchors just **two equal-width pill buttons** below the board—`Undo` and `Hint` (Figure 19.4)—eliminating modal clutter and preserving one-thumb portrait ergonomics.

---

## 5. Nine-Game Portfolio, Constraint Rules & Daily Mechanics Ledger

On November 18, 2026, *The Word Finder* logged the exact live puzzle numbering across the entire suite—revealing the synchronized daily cadence since May 1, 2024 (`#932` for the original trio):

| Title | Launch Date | Category | Puzzle # (Nov 18, 2026) | Core Mathematical / Linguistic Grammar | Signature LinkedIn Twist & Tagline |
| :--- | :--- | :--- | :--- | :--- | :--- |
| ***Pinpoint*** | May 1, 2024 | Word / Semantic | `#932` | Progressive semantic category inference (information entropy) | 5 sequential clue reveals; solving on Clue 1 maximizes score (*"Guess the category"*) |
| ***Crossclimb*** | May 1, 2024 | Word + Trivia | `#932` | Hamming-distance-1 word ladder + locked meta bookends | Top & bottom thematic rows stay locked until interior ladder is solved (*"Unlock a trivia ladder"*) |
| ***Queens*** | May 1, 2024 | Logic Grid | `#932` | *Star Battle* (`k=1`) / *N-Queens* on arbitrary polyomino regions | **Non-chess diagonals:** queens only attack a 3×3 king neighborhood; 1/row, 1/col, 1/color (*"Crown each region"*) |
| ***Tango*** | Oct 7–8, 2024 | Binary Logic | `#772` | *Takuzu* / *Binairo+* on a 6×6 grid (3 Suns, 3 Moons per line) | Removes classic unique-row rule; adds mandatory `=` (same) and `×` (opposite) edge clues (*"Harmonize the grid"*) |
| ***Zip*** | Mar 18, 2025 | Path / Graph | `#611` | Ordered Hamiltonian path on a walled planar grid graph | Single unbroken trail hitting `1→2→...→N` **while visiting 100% of cells** (*"Complete the path"*) |
| ***Mini Sudoku*** | Aug 12, 2025 | Number Logic | `#464` | 6×6 Latin square partitioned into **2×3 rectangular boxes** | Co-designed with Nikoli & Thomas Snyder; daily Snyder video solve & tailored hints (*"The classic game, made mini"*) |
| ***Patches*** | Mar 18, 2026 | Spatial Tiling | `#246` | *Shikaku* (area-partition tiling) with non-overlapping shapes | Adds **shape-type badges** (square / wide / tall / freeform) + Mon–Sun difficulty ramp (*"Piece it together"*) |
| ***Wend*** | Jun 8–9, 2026 | Word Path | `#163` | Planar partition into 4 orthogonal words of lengths **3, 4, 5, 6** | Fixed wall blocks force dead-end/corridor topology; every letter tile used once (*"Weave through words"*) |
| ***Sumbreak*** | Nov 18, 2026 | Numbers / Math | `#1` | Fixed-board orthogonal merge reduction (zero gravity, zero spawn) | First arithmetic game in suite; `Last good move` rewind prevents full reset on deadlock (*"Merge identical numbers"*) |

*Sources: [LinkedIn News, 2024](https://news.linkedin.com/2024/October/linkedin-announces-tango-); [GamesBeat, 2026](https://gamesbeat.com/how-linkedins-new-game-patches-demonstrates-its-shift-away-from-word-games/); [The Word Finder, 2026a](https://www.thewordfinder.com/blog/how-to-play-linkedin-games/); [The Word Finder, 2026b](https://www.thewordfinder.com/blog/sumbreak-game/); [Meet Wend, 2026](https://www.thewordfinder.com/blog/meet-wend-linkedins-new-daily-word-game/).*

> **Rule Discrepancy Flag (*Wend*):** One roundup summary loosely mentions diagonal letter tracing in *Wend* ([The Word Finder, 2026a](https://www.thewordfinder.com/blog/how-to-play-linkedin-games/)), whereas launch-day coverage and dedicated strategy guides confirm *Wend* traces **strictly orthogonally adjacent** tiles bending around fixed wall blocks ([The Word Finder, 2026c](https://www.thewordfinder.com/blog/meet-wend-linkedins-new-daily-word-game/); [PlayWendGame, 2026](https://www.playwendgame.com/tips)). Orthogonal walls are essential to *Wend*'s degree-1 dead-end deduction.

---

## 6. Mechanical, Scoring & Synergy Taxonomy & Quantitative Breakdown

Thomas Snyder articulated LinkedIn's design filter succinctly in December 2026: *"We're taking ideas that aren't entirely new but haven't necessarily reached their full potential. The question we keep asking ourselves is, 'Can we turn this into a game that we could publish a thousand times and that people would still love playing three, four, or five years from now?'"* ([Amuse Labs, 2026](https://amuselabs.com/resources/interviews/thomas-snyder-interview/)). Practically, that means **pruning high-friction legacy rules** (e.g., *Takuzu*'s tedious row-uniqueness comparison, *Sudoku*'s 9×9 endurance, *Shikaku*'s open-ended factoring) and **adding modern digital affordances** (automatic `X` placement, live conflict highlights, drag-back erasing, and non-punitive rewinds).

| Dimension | LinkedIn Games Design Choice | Classical Ancestor / Competitor Contrast | Quantitative / Retention Effect |
| :--- | :--- | :--- | :--- |
| **Session Time Budget** | ~30–120s per puzzle; 12–20 min for entire 9-game suite ([ConnectSafely, 2026](https://connectsafely.ai/articles/linkedin-games)) | Traditional 9×9 *Sudoku* or *NYT Crossword* (15–45 min) | Supports *"don't want a 20-minute puzzle"* workplace brief ([Mashable India, 2025](https://in.mashable.com/tech/98473/linkedin-adds-miniature-version-of-this-brain-teasing-japanese-game-heres-how-to-access-and-play)) |
| **Scoring Metric** | **Elapsed solve time** (plus `"Flawless"` zero-hint/error badge & clue count in *Pinpoint*) | Points/combos (*Royal Match*) or win/loss matrix (*Wordle*) | Direct apples-to-apples leaderboard ranking across colleagues (*"Today's avg: 0:52"*) |
| **Return Retention** | **86% D1 / 82% D7** active-player return (Mar 2026, *Disclosed Actual*) | Up from **80% D1 / 76% D7** in Oct 2024 (*Disclosed Actual*) | +6 pp improvement over 17 months as suite expanded from 3→7 titles |
| **Grid Scale Calibration** | *Tango*: **6×6** · *Mini Sudoku*: **6×6 (2×3)** · *Zip*: **6×6+** · *Queens*: up to **9×9+** · *Sumbreak #1*: **3×3 (9 tiles)** | Classical *Star Battle* (10×10, `k=2`), *Binairo* (8×8–14×14), *Shikaku* (10×10–25×25) | Fits comfortably above mobile fold with fat-finger-safe tap targets |
| **Language Dependency** | **6 of 9 games** (66.7%) require zero English vocabulary (*Queens*, *Tango*, *Zip*, *Mini Sudoku*, *Patches*, *Sumbreak*) | *NYT Games* historically anchored in English (*Crossword*, *Wordle*, *Connections*, *Strands*) | Enables cross-geo team leaderboards for non-US majority audience ([GamesBeat, 2026](https://gamesbeat.com/how-linkedins-new-game-patches-demonstrates-its-shift-away-from-word-games/)) |
| **Error Recovery UX** | Unlimited `Undo`, non-punitive `Hint`, and *Sumbreak*'s **`Last good move`** rewind | *Wordle* hard-locks after 6 guesses; *Candy Crush* charges lives + 900 coins | Eliminates rage-quit churn during a work break; protects streak goodwill |

Notice also how *Sumbreak* differentiates itself cleanly from both *2048* (Case Study 11) and *Mini Sudoku*. As Snyder pointed out before launch, *"Sudoku uses numbers, not arithmetic"* ([The Word Finder, 2026b](https://www.thewordfinder.com/blog/sumbreak-game/)). By removing *2048*'s gravity slide and random spawning—and holding every player on the exact same static board—*Sumbreak* converts a probabilistic arcade loop into a deterministic conservation-of-sum puzzle where the final tile always equals the sum of all starting cells.

---

## 7. Walkthrough-Grounded Signature-Systems Analysis

Three concrete solves illuminate the hidden constraint craftsmanship behind LinkedIn's minimalist UI:

1. **The *Queens* Non-Chess Elimination UX & Snyder's "Application Puzzle":** In April 2024, LinkedIn discovered Thomas Snyder on LinkedIn itself and asked whether he could construct *Queens*. Snyder submitted **11 existing puzzles plus 1 bespoke "application puzzle,"** which proved decisive in winning the contract ([Amuse Labs, 2026](https://amuselabs.com/resources/interviews/thomas-snyder-interview/)). On a live 9×9 board (Figure 19.1), players rely on two-state cell toggling—**single tap places an `X`, double tap places a Crown**—because solving *Star Battle* (`k=1`) demands visually stripping rows, columns, and **only the 4 adjacent diagonal corners** (unlike chess queens, which attack full diagonals). Crucially, region-counting deductions drive rapid solves: when a single color occupies only one or two rows/columns (such as the top-left sky-blue L-shape or bottom-right pink 2-cell vertical domino in Figure 19.1), cross-sector eliminations cascade cleanly to a unique global placement without guessing.
2. **The *Zip* Forced-Corridor & Hamiltonian Wall Geometry:** Verified in [Calderon Bridger's *Zip #276* walkthrough](https://www.youtube.com/watch?v=hiaE_3bk04M) (Figure 19.4), *Zip*'s brilliance lies in combining **ordered waypoints (`1`–`8`)** with **two symmetrical black walls** separating top-center and bottom-center columns. Novice players trace greedily from `1` to `2`, only to leave isolated unvisited cells behind—violating the **hidden Hamiltonian rule** that 100% of grid cells must be filled ([The Word Finder, 2026a](https://www.thewordfinder.com/blog/how-to-play-linkedin-games/)). Experts instead solve topologically from degree-2 corners and wall faces: the black vertical divider at top-center forces the trail out of `1`, looping under cell `8` (white, unvisited terminal), dipping down-and-up along the wall corridor, weaving through `2→3→4→5`, crossing under the lower barrier, and threading `6→7` up into the left side of `8`. One-finger drag tracing feels as fluid as drawing a single continuous ink ribbon.
3. **The *Sumbreak #1* Conservation-of-Sum & Diagonal-Trap Recovery:** In launch-day *Sumbreak* Puzzle `#1` (3×3 grid: Row 1 `1, 1, 64`; Row 2 `4, 2, 32`; Row 3 `4, 4, 16`), every merge adds two orthogonally adjacent identical values, meaning the ending tile must equal `1 + 1 + 64 + 4 + 2 + 32 + 4 + 4 + 16 = 128` ([The Word Finder, 2026b](https://www.thewordfinder.com/blog/sumbreak-game/)). The clean 8-merge ladder drags `(1→1)=2`, `(2→2)=4`, `(4→4)=8` in the middle, `(4→4)=8` at bottom-middle, `(8→8)=16`, `(16→16)=32`, `(32→32)=64`, and `(64→64)=128`. Yet dragging bottom-middle `4` *left* onto bottom-left `4` creates an `8` touching the middle `8` **only diagonally**—stranding both tiles! Rather than punishing the player with a frustrating full reset, LinkedIn automatically crosses out empty cells, raises `"No more merges"`, and surfaces a one-tap **`"Last good move"`** button that rewinds exclusively to the branching mistake.

---

## 8. Design Post-Mortem — Peak Brilliance vs. Worst Friction Point

**Peak Brilliance — Weaponizing an Existing Identity Graph:** Most indie daily-puzzle startups (*Wordle* clones, niche math hubs) die fighting discovery and churn because solving alone feels ephemeral. LinkedIn solved distribution on Day 1 by embedding puzzles inside a **pre-authenticated workplace graph** where coworkers, recruiters, alumni, and executives already exist. Sharing a `0:23` *Tango* finish against `Today's avg: 0:52`, reacting to a former manager's *Zip* streak, or seeing playful bragging badges (such as percentile comparisons against CEOs or peers, echoed in creator thumbnails in Figure 19.3) turns cold professional ties into warm daily micro-touchpoints—driving **86% next-day and 82% 7-day active return rates** without spending a dollar on paid UA ([GamesBeat, 2026](https://gamesbeat.com/how-linkedins-new-game-patches-demonstrates-its-shift-away-from-word-games/)).

**Worst Friction Point — Zero-Archive Rigidity, Speed-Timer Anxiety & Third-Party Clone Leakage:** LinkedIn's strict 1-per-day, zero-archive rule creates strong FOMO—driving players straight off-platform to an ecosystem of unofficial unlimited clones and daily solver blogs (*Zip Game Unlimited*, *Tango Unlimited*, *PlayWendGame*, *Shikaku.ch*, *The Word Finder*) that capture high-intent search traffic LinkedIn itself refuses to serve ([ConnectSafely, 2026](https://connectsafely.ai/articles/linkedin-games)). Second, timing every solve turns calm contemplative puzzles (*Queens*, *Mini Sudoku*, *Patches*) into speed-clicking sprints on mobile touchscreens where an accidental double-tap costs leaderboard bragging rights. Finally, **lack of a transparent DAU metric and dedicated direct P&L** leaves games vulnerable to executive reprioritization whenever ad/recruiting quarters tighten—and the twice-daily streak notification cadence risks muting fatigue among professionals who view LinkedIn primarily as work infrastructure.

---

## 9. Visual & UI Evidence

![YouTube tutorial thumbnail showing LinkedIn Queens 9x9 empty colored regions on the left and solved board with crowns and X marks on the right](../screenshots/linkedin_queens_yt_4Uz92RqjlUE.jpg)

*Figure 19.1 — Queens before-and-after 9×9 layout from [Forgotten Towns' tutorial thumbnail](https://www.youtube.com/watch?v=4Uz92RqjlUE) (**note:** YouTube graphic overlay including castle background, three yellow stars, LinkedIn badge, `"QUEENS"`, `"You Win!"`, and giant crown icon). The actual game boards inside show 9 irregular colored regions (purple, peach, sky blue, green, pale gray, coral, olive, taupe, pink) resolved with exactly 1 crown per row, column, and region, while `X` markers track non-attacking eliminations.*

![Clean LinkedIn Tango start screen reading Harmonize the grid, NO.755, and Start game pill button](../screenshots/linkedin_tango_yt_I8lpRA5y0SA.jpg)

*Figure 19.2 — Clean LinkedIn Tango launch card captured from [Daily LinkedIn Games Answers](https://www.youtube.com/watch?v=I8lpRA5y0SA). The stark slate-gray modal strips away every distraction down to the 2×2 quadrant icon (sky blue / amber), title, `"Harmonize the grid"` tagline, sequential puzzle counter (`NO.755`), and single `"Start game"` pill button—maximizing cold-start speed on mobile and desktop alike.*

![YouTube guide thumbnail displaying solved 6x6 LinkedIn Tango board with Sun and Moon symbols, equals and cross edge clues, and Flawless 0:23 result card](../screenshots/linkedin_tango_yt_LWXQ5oiKKXI.jpg)

*Figure 19.3 — Solved 6×6 Tango board and social-proof UI tropes from [Barely Braining's speed-guide thumbnail](https://www.youtube.com/watch?v=LWXQ5oiKKXI) (**note:** YouTube graphic composite with yellow banners and floating card overlays). Note the exact 3-Sun / 3-Moon row-and-column balance, vertical `×` and `=` clues, horizontal `=` clues, shaded pre-filled starting cells, and the viral result cards (`"Flawless / 0:23 / Tango #473 | Today's avg: 0:52"`, `"Top 1% of all players"`, and `"Smarter than 99% of CEOs"`).*

![Clean live mid-solve LinkedIn Zip 6x6 grid with numbered waypoints 1 to 8, black vertical walls, gradient path, and Undo Hint buttons](../screenshots/linkedin_zip_yt_hiaE_3bk04M.jpg)

*Figure 19.4 — Live mid-solve capture of Zip #276 from [Calderon Bridger's walkthrough](https://www.youtube.com/watch?v=hiaE_3bk04M). On this 6×6 grid, two black vertical barrier walls (top center and bottom center) force the continuous purple-to-coral gradient trail to wind sequentially through black circular waypoints `1`→`2`→`3`→`4`→`5`→`6`→`7`, pausing immediately adjacent to the final unvisited white square `8`. Only two pill buttons—`Undo` and `Hint`—sit beneath the playfield.*

![YouTube BEFORE and AFTER thumbnail of LinkedIn Patches showing colored number clue badges on a 6x6 grid and the finished rectangular partition](../screenshots/linkedin_patches_yt_5oNfDMEJGw0.jpg)

*Figure 19.5 — Patches before-and-after comparison from [Puzzling Games' guide thumbnail](https://www.youtube.com/watch?v=5oNfDMEJGw0) (**note:** YouTube thumbnail composite with red/green split backdrop, `"BEFORE"` / `"AFTER"` headers, center `"Patches / Piece it together"` card, and bottom LinkedIn logo). The left 6×6 grid illustrates dual-coded area+shape clue badges (e.g., vertical pill `2`/`3`, horizontal pill `2`/`3`, multi-lobed dashed `4`/`2` badges), while the right grid shows the completed 12-region non-overlapping rectangular/square partition summing to all 36 cells.*

![Partially solved 6x6 classic Nikoli Shikaku grid diagram with bare area numbers and thick borders](../screenshots/shikaku_wiki_04.png)

*Figure 19.6 — Classical ancestor comparison: a partially solved 6×6 Shikaku diagram (Wikimedia Commons) showing bare area integers (`9`, `4`, `3`, `2`, `1`) with thick black and gray region dividers (e.g., the 3×3 `9` square in top-left). Contrasting this bare monochrome factoring puzzle with Patches (Figure 19.5) reveals LinkedIn's exact UX intervention: adding color separation and clue-badge orientation cues to dramatically accelerate casual solve comprehension.*

---

## 10. Senior PM Product Takeaways (Adopt Today vs. Retire / Modernize)

| Strategic Dimension | Adopt Today | Retire / Modernize |
| :--- | :--- | :--- |
| **Global Portfolio Strategy** | Prioritize **language-neutral logic and arithmetic grammars** (*Zip*, *Tango*, *Queens*, *Sumbreak*) when serving multinational or cross-lingual audiences—6 of LinkedIn's 9 titles need zero translation. | Over-indexing a global retention suite on English-idiom word games (*Pinpoint*, *Crossclimb*), which cap international TAM and localization velocity. |
| **Classic-Puzzle Adaptation** | Partner with **world-class human constructors** (e.g., Snyder, Nikoli) to prune punitive legacy rules and add dual-coded shape hints (*Patches*) or forgiving rewinds (*Sumbreak*'s `Last good move`). | Shipping raw newspaper grids unchanged at 9×9–15×15 scales with unforgiving full-board resets that exceed a 2-minute mobile break. |
| **Social-Graph Distribution** | Attach daily puzzles directly to an **existing identity graph** (colleagues, alumni, teams) with percentile framing, score reactions, and `"favorite connections"` pinning—zero UA spend required. | Launching isolated single-player daily web puzzles with no persistent peer comparison, expecting clipboard emoji pastes alone to sustain D30 retention. |
| **Scarcity vs. Archive Leakage** | Preserve **one synchronized daily board (`00:00 PT`)** for streak parity and leaderboard fairness, softened by forgiving streak freezes (up to 2/week). | Leaving zero official practice or past-puzzle replay forever, which cedes massive search and session volume to unofficial clone sites. |
| **Time-Pressure Design** | Offer optional **un-timed `"Zen"` / accuracy ranking modes** alongside speed timers so thoughtful solvers feel rewarded for zero-hint `"Flawless"` deductions. | Making stopwatch milliseconds the sole default victory metric on touchscreens where mis-taps undermine calm logic play. |

---

## 11. References & Primary Sources

1. Amuse Labs / Dangwal, S. (2026). *Puzzles Are My Paintbrush: Inside the Mind of LinkedIn's Principal Puzzlemaster* (Thomas Snyder interview). [amuselabs.com](https://amuselabs.com/resources/interviews/thomas-snyder-interview/)
2. Bruwer, N. (2026a). *How to Play LinkedIn Games: Mechanics, Edge Cases, and Hidden Constraints*. The Word Finder. [thewordfinder.com](https://www.thewordfinder.com/blog/how-to-play-linkedin-games/)
3. Bruwer, N. (2026b). *What Is Sumbreak? How to Play LinkedIn's New Math Game*. The Word Finder. [thewordfinder.com](https://www.thewordfinder.com/blog/sumbreak-game/)
4. Bruwer, N. (2026c). *Meet Wend: LinkedIn's New Daily Word Game*. The Word Finder. [thewordfinder.com](https://www.thewordfinder.com/blog/meet-wend-linkedins-new-daily-word-game/)
5. ConnectSafely (2026). *LinkedIn Games: How to Play Pinpoint, Tango & Queens* (updated June 8, 2026). [connectsafely.ai](https://connectsafely.ai/articles/linkedin-games)
6. Hutchinson, A. (2026). *LinkedIn adds seventh in-app puzzle game* (March 18, 2026). Social Media Today. [socialmediatoday.com](https://www.socialmediatoday.com/news/linkedin-adds-seventh-in-app-puzzle-game/815147/)
7. Lee, A. (2026). *LinkedIn Games shows shift from word games to logic puzzles with new game 'Patches'* (March 18, 2026). GamesBeat. [gamesbeat.com](https://gamesbeat.com/how-linkedins-new-game-patches-demonstrates-its-shift-away-from-word-games/)
8. LinkedIn Corporate Communications (2024). *LinkedIn Announces Tango: Our 4th Thinking-Oriented Game, Plus New Feature Enhancements* (Oct 7, 2024). [news.linkedin.com](https://news.linkedin.com/2024/October/linkedin-announces-tango-)
9. Mashable India (2025). *LinkedIn Adds Miniature Version Of This Brain Teasing Japanese Game* (Aug 13, 2025). [in.mashable.com](https://in.mashable.com/tech/98473/linkedin-adds-miniature-version-of-this-brain-teasing-japanese-game-heres-how-to-access-and-play)
10. PlayWendGame (2026). *Wend Tips & Strategy: How to Solve Wend Faster*. [playwendgame.com](https://www.playwendgame.com/tips)
11. Reddit r/gamingnews (2025). *LinkedIn launches Mini Sudoku, pushing deeper into casual games* (Nikoli Tokyo visit & Thomas Snyder report, Aug 12, 2025). [reddit.com](https://www.reddit.com/r/gamingnews/comments/1moc40l/linkedin_launches_mini_sudoku_pushing_deeper_into/)
12. Shikaku.ch (2026). *Shikaku vs LinkedIn Patches — What's the Difference?* [shikaku.ch](https://shikaku.ch/shikaku-vs-patches.html)
13. TechCrunch (2024). *YouTube and LinkedIn have games now, and here's how you can play them* (July 7, 2024). [techcrunch.com](https://techcrunch.com/2024/07/07/youtube-and-linkedin-have-games-now-and-heres-how-you-can-play-them/)
14. Wikipedia (2026). *LinkedIn — Games section*. [en.wikipedia.org/wiki/LinkedIn](https://en.wikipedia.org/wiki/LinkedIn)
15. Verified YouTube Walkthroughs & Guides (oEmbed HTTP 200): [Forgotten Towns — *Queens* (`4Uz92RqjlUE`)](https://www.youtube.com/watch?v=4Uz92RqjlUE) · [Daily LinkedIn Games Answers — *Tango* (`I8lpRA5y0SA`)](https://www.youtube.com/watch?v=I8lpRA5y0SA) · [Barely Braining — *Tango* speed (`LWXQ5oiKKXI`)](https://www.youtube.com/watch?v=LWXQ5oiKKXI) · [Calderon Bridger — *Zip #276* (`hiaE_3bk04M`)](https://www.youtube.com/watch?v=hiaE_3bk04M) · [Puzzling Games — *Patches* (`5oNfDMEJGw0`)](https://www.youtube.com/watch?v=5oNfDMEJGw0) · [Puzzle Pace — *Sumbreak #2* (`3PgnWatsWNs`)](https://www.youtube.com/watch?v=3PgnWatsWNs)

[← Topic Index](../README.md) | [← Previous](./21_nyt_games_wordle_connections_pips.md) | [Next →](./23_match_factory_color_block_jam_and_pixel_flow.md)
