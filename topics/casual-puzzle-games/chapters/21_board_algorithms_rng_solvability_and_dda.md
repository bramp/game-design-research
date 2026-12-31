[← Topic Index](../README.md) | [← Previous](./20_juice_game_feel_and_audiovisual_reward_architecture.md) | [Next →](./22_art_styles_board_readability_and_colorblind_ux.md)

# Chapter 5: Board Generation, Bag Randomizers, Solvability Verification, Pinch-Point Funnels & Dynamic Difficulty Adjustment

*Pure mathematical randomness is a terrible game designer. Hand a player an independent uniform roll on a Tetris playfield and long droughts of straight `I`-pieces—or lethal zig-zag runs of alternating `S`/`Z` pieces—convince them the machine is broken or malicious. Conversely, make randomness too predictable and puzzles dissolve into rote memorization. Between those poles sits one of casual puzzle design's sharpest engineering arts: **curated stochasticity**—algorithms that feel fair, guarantee legal moves, sculpt sawtooth pacing, and (in free-to-play live-ops) tread the razor-thin boundary between profitable near-misses and perceived rigging.*

Every classic and modern title in Part III ([*Tetris*](./04_tetris.md), [*Threes!*](./13_threes_and_2048.md), [*Bejeweled*](./07_bejeweled.md), [*Candy Crush Saga*](./12_candy_crush_saga.md), [*Royal Match*](./16_royal_match.md)) learned that players never observe a theoretical probability distribution—they observe **one sequence, once, under emotional pressure**. This chapter dissects the randomizer lineage from 1989 NES *Tetris* to *Threes!*' card decks, formalizes guaranteed-solvability invariants and reshuffle ergonomics, unpacks sawtooth difficulty pacing, and separates **verified publisher patents and public engineering talks** from widespread internet myths about "rigged" dynamic difficulty adjustment (DDA).

---

## 1. Perceived Randomness vs. Statistical Randomness

In 1972, cognitive psychologists **Daniel Kahneman and Amos Tversky** identified the **representativeness heuristic** (sometimes framed around the "law of small numbers"): humans intuitively expect a *short* random sample to mirror the global proportions of the entire distribution ([UX Collective, 2026](https://uxdesign.cc/tetris-had-to-cheat-to-feel-random-201913dc69ed)). When told 72 six-child families had birth order `GBGBBG`, subjects judged `BGBBBB` far less likely even though both sequences share identical probability. In puzzle games, that cognitive bias triggers an immediate accusation: *"This game refuses to give me the piece I need!"*

Apple famously acknowledged the exact same UX reality when introducing *Smart Shuffle* in iTunes 5 (September 2005), noting that making playlists mathematically *less* random made listeners perceive them as *more* random ([UX Collective, 2026](https://uxdesign.cc/tetris-had-to-cheat-to-feel-random-201913dc69ed)). Across 40 years of puzzle engineering, three independent *Tetris* lineages converged on the exact same corrective instinct: **suppress immediate repeats and cap worst-case droughts**.

### 1.1 Comparative Taxonomy of Puzzle Randomizers

| Randomizer Algorithm | Landmark Title(s) | Core Mechanism | Worst-Case Drought (Target Piece) | Immediate Repeat Odds | Design Consequence |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Pure Independent Uniform (i.i.d.)** | *Sega Tetris* (1988), naive clones | `rand(1..7)` per spawn, zero memory | **Unbounded** (mathematically infinite tail; alternating `S`/`Z` forces loss within ~69,600 pieces) | `1/7` (`14.3%`) | Brutal survival endurance; high perceived unfairness |
| **Single-Reroll History** | *Tetris* (NES, 1989) | Roll 0–7; if repeat of last piece **or** hits dummy slot `7`, reroll once via alternate formula | **Unbounded** (million-piece sim shows `I`-piece droughts >75 pieces!) | `~1/32` most pieces (`~1/16` for `O`-piece due to 8→7 mapping) | Slightly starves `I`-piece (`~13.8%` vs `14.3%` true uniform) ([UX Collective, 2026](https://uxdesign.cc/tetris-had-to-cheat-to-feel-random-201913dc69ed)) |
| **4-Piece History Reroll** | *TGM 1* (1998) / *TGM 2* (2000) | Maintain 4-piece history; reroll if matched (**4 attempts** in TGM1, **6 attempts** in TGM2) | Soft-capped (dramatically thinned tail) | `~(4/7)^4 ≈ 10.7%` (TGM1) down to `~(4/7)^6 ≈ 3.5%` (TGM2) | Rewards agile, defensive downstacking without bag-counting |
| **35-Piece Pool Bag** | *TGM 3* (2005) | Pool of 35 pieces (5 of each); swap least-recently-seen piece back in on each draw | Heavily suppressed extreme droughts | Very low | Balances high-speed arcade unpredictability with drought safety |
| **Guideline 7-Bag** | *Tetris Effect*, *PPT*, *TETR.IO* | Shuffle all 7 unique tetrominoes; deal all 7 before reshuffling | **Strictly capped at 12 pieces** (first of bag 1, last of bag 2) | Only possible across bag seam (`1/49` overall per seam) | Enables T-spin setups, piece-counting, and theoretically **loss-avoiding infinite play** ([UX Collective, 2026](https://uxdesign.cc/tetris-had-to-cheat-to-feel-random-201913dc69ed)) |
| **14-Bag (Double Bag)** | Older web/custom variants (*N-Blox*) | Shuffle 2 copies of each tetromino (14 pieces) | Capped at **26 pieces** | Possible within same bag | Softens rigid 7-bag predictability while capping catastrophic droughts |
| **12-Card Deck + Bonus** | [*Threes!*](./13_threes_and_2048.md) (2014) | Deck of four `1`s, four `2`s, four `3`s; reshuffle when empty. When max tile > 24, `1/21` bonus card from `6` to `max/8` | Strictly bounded for `1`/`2`/`3` pairing | Bounded by remaining deck count | Rewards **card-counting** and prevents lethal `1`/`2` starvation ([Algorithms for Threes, 2014](https://nbickford.wordpress.com/2014/04/18/how-to-beat-threes-and-2048/)) |
| **Pure Two-Value i.i.d.** | *2048* (2014) | Spawn `2` (`90%`) or `4` (`10%`) uniformly in any empty cell | Unbounded (`4` streaks disrupt corners) | High (by design) | Lower cognitive friction than *Threes!*, enabling casual viral mastery |

Notice how a *bug* in randomizer code reshapes an entire metagame. On Game Boy Color's *Tetris DX*, disassembly documented by the Hard Drop community shows a flawed `rerollCount` branch that literally assigns the piece ID *equal to `rerollCount`* instead of re-randomizing—causing the `T`-piece (`ID=1`) to spawn nearly **twice as often** as expected and `Z` (`ID=2`) to follow right behind ([Hard Drop Wiki — Tetris DX](https://harddrop.com/wiki/Tetris_DX)). Similarly, NES *Tetris*'s 8→7 second-roll modulo skew leaves the `I`-piece as the marginally rarest shape (`~13.8%`), yet competitive CTWC players cherish precisely that harsh tail because it separates adaptive stacking from memorized Guideline openers ([GDC Vault, CTWC](https://www.gdcvault.com/play/1025775/-Tetris-World-Championship-Building)).

For modern puzzle PMs, the choice is never "fair vs. unfair"—it is **which cognitive skill your RNG protects**:
- Use **Guideline 7-Bag / Deck Randomizers** (*Tetris Effect*, *Threes!*) when **forward planning, combo setups, and esports/score-chasing integrity** drive retention.
- Use **Soft History Rerolls / 14-Bags** when you want players to react on the fly without trivializing the board via deterministic card-counting.
- *Never* ship pure i.i.d. randomness for interdependent pieces (like *Threes!* `1`s and `2`s or *Dr. Mario* capsule halves) without drought protection.

---

## 2. Board Generation Invariants, Solvability & Reshuffle Ergonomics

On swap/match grids (*Bejeweled*, *Candy Crush Saga*, *Royal Match*, *Puzzle Quest*), randomness governs **two moments**: initial board spawn and post-clear top-edge refill. Both demand strict engineering invariants.

```mermaid
flowchart TD
    A["Generate Initial / Refill Board"] --> B{"Pre-existing Match-3 Detected?"}
    B -->|"Yes (Prevent Unwanted Free Auto-Clears)"| A
    B -->|"No"| C{"At Least 1 Valid Move Available?"}
    C -->|"No (Dead Board)"| D["Trigger Deterministic Guaranteed-Move Shuffle"]
    C -->|"Yes"| E["Validate Blocker/Target Reachability"]
    E --> F{"Special Case: Opening Tutorial?"}
    F -->|"Yes"| G["Load Authored Seed (Forced Move 1-3)"]
    F -->|"No"| H["Hand Control to Player"]
    D --> H
```

1. **Zero Pre-Matched Initial Boards (Unless Authored):** A newly opened level should never explode into an involuntary cascade before the player takes Move 1—unless deliberately choreographed as a celebratory opening spectacle. Rejection sampling (re-rolling any tile that forms a 3-in-a-row horizontally or vertically during board init) enforces a quiet starting state in microseconds.
2. **Guaranteed Valid-Move Invariant:** Every board state resting in `WAIT_FOR_INPUT` **must** contain at least one legal move. When cascades leave zero legal matches, the engine detects deadlock automatically and executes a **reshuffle**.
3. **Reshuffle Monetization Ethics (*Royal Match* vs. Punitive Rivals):** Historically, some match-3 and solitaire-adjacent mobile titles tempted players to buy a Shuffle booster when stranded. As documented in Naavik's 2025 teardown, [*Royal Match*](./16_royal_match.md) turns deadlock detection into a **trust-building feature**: when no moves remain, the game **instantaneously reshuffles for free** (and guarantees at least one valid move post-shuffle) with crisp animation, reinforcing the perception that the game respects player resources ([Naavik, 2025](https://naavik.co/digest/why-dream-games-success-is-a-challenge-to-replicate/)).
4. **Spawn-Color Tuning (4 vs. 5 vs. 6+ Colors):** Color count is the single highest-leverage math lever in match-3 physics:
   - **6–7 Colors** (*Bejeweled Deluxe* / *Bejeweled 3*): Low accidental cascade rate, tighter strategic scanning, rare auto-generated specials. Better for endless survival score-chasers.
   - **5 Colors** (classic *Candy Crush Saga* standard / pre-2021 *Homescapes*): Balanced tension where players must engineer 4- and 5-matches deliberately.
   - **4 Colors** (*Royal Match* standard; adopted by Playrix's *Homescapes* in its June 2021 rebalance alongside dropping average moves from **35 to 25**): Explosive chain-reaction density, higher auto-special frequency, faster board turnover, and massive dopamine output inside shorter 60–90 second levels ([Naavik, 2025](https://naavik.co/digest/why-dream-games-success-is-a-challenge-to-replicate/)).
5. **Combinatorial Dead-End Elimination on Mechanics:** Naavik highlights two subtle *Royal Match* / *Royal Kingdom* invariants that rivals repeatedly miss: (a) **multi-propeller coordination** (firing multiple propellers targets the *same* multi-HP soil tile until cleared rather than scattering wasted hits across the board—0% wasted launches), and (b) **last-move open-state forcing** (enemies or blockers that alternate open/closed every turn are *forced open* on the player's final move—and remain open on the first `+5 Moves` purchase—so players never suffer an unplayable shield-locked loss) ([Naavik, 2025](https://naavik.co/digest/why-dream-games-success-is-a-challenge-to-replicate/)).

---

## 3. Sawtooth Difficulty Curves & Pinch-Point Level Funnels

Unlike premium arcade or console campaigns that climb monotonically toward a final boss, endless F2P saga puzzles (*Candy Crush Saga*, *Royal Match*, *Toon Blast*) operate without a final endpoint. As noted in the *Crack Attack* mobile postmortem (*Game Developer*, 2015), console-trained designers intuitively build smooth upward slopes, whereas F2P mobile players expect a **sawtooth difficulty curve**: repeated cycles of rising tension punctuated by sharp relief drops ([Game Developer, 2015](https://www.gamedeveloper.com/business/going-mobile-the-right-way-a-i-crack-attack-i-postmortem)).

```mermaid
xychart-beta
    title "Illustrative Sawtooth Level Pacing (15-Level Episode Arc)"
    x-axis ["L1", "L2", "L3", "L4", "L5", "L6", "L7", "L8", "L9", "L10", "L11", "L12", "L13", "L14", "L15"]
    y-axis "Perceived Difficulty Index (0-100, Illustrative Model)" 0 --> 100
    line [20, 28, 38, 52, 74, 25, 36, 48, 62, 84, 30, 40, 55, 92, 22]
```

*(Note: Diagram values represent an **Illustrative Model** of a classic 15-level saga episode cadence—not proprietary King or Dream Games telemetry.)*

In live *Candy Crush Saga*, **King** explicitly signposts spike peaks to players on the saga map: hexagon nodes carry **Hard**, **Super Hard** (historically thunderstorm-themed, introduced Feb 2017; ~6.77% of documented Reality levels per fan-wiki catalog as of 2026), and **Nightmarishly Hard / Legendary** labels with distinct blue/turquoise/skull iconography ([Candy Crush Saga Wiki](https://candycrush.fandom.com/wiki/Super_Hard_Level); [Google Play Editorial](https://play.google.com/store/apps/editorial?id=mc_editorialevergreen_post_install_candy_crush_saga_game_modes_cpe)). Signposting spikes serves two vital psychological functions:
- **Framing & Attribution:** A player losing on a *labeled* "Super Hard" skull stage attributes the loss to the prestigious challenge rather than unfair design—and feels pride earning a streak reward or clearing it.
- **Relief Levels Restore Self-Efficacy:** Immediately following a wall (e.g., `L15` after `L14` above), an ultra-generous **relief level** triggers massive cascades, refills win-streak confidence, and gives commuters a **positive emotional session endpoint** so they return tomorrow ([Elseland / GDC Analysis, 2026](https://www.elseland.ai/blog/candy-crush-level-design)).

### 3.1 Anatomy of the Pinch-Point Conversion Funnel

In free-to-play move-limited puzzles, monetization clusters around **"near-miss" pinch points**—boards tuned so average failure states leave **1 to 3 objectives remaining** when `Moves` hits `0`. At that exact psychological instant, sunk-cost momentum (`I almost beat Level 412 after 14 minutes!`) meets risk-aversion (`I will lose my Super Light Ball / win streak!`), making a **`+5 Moves` coin continue** (e.g., 900 coins in *Royal Match*) overwhelmingly attractive ([Naavik, 2025](https://naavik.co/digest/why-dream-games-success-is-a-challenge-to-replicate/)).

Notice Dream Games' precision on the **second continue**: if a player buys `+5 Moves`, *still* falls short, and is offered a higher-priced second continue bundle, *Royal Match* includes a bonus rocket and deterministically spawns it **directly aligned with the final objective tile**—maximizing the probability that the player's spend converts into relief rather than rage-quit betrayal ([Naavik, 2025](https://naavik.co/digest/why-dream-games-success-is-a-challenge-to-replicate/)).

---

## 4. Dynamic Difficulty Adjustment (DDA), Pity Timers & Separating Facts from Myths

Few topics attract more folklore—and legal/ethical scrutiny—than hidden RNG manipulation in F2P puzzle games. Players routinely post on forums claiming *Candy Crush Saga* or *Royal Match* "secretly rig boards to force spending, then magically hand out a win if you stop playing for two days" ([King Community Forum, 2026](https://community.king.com/en/candy-crush-saga/discussion/591796/caught-ya-level-difficulties-changing-as-you-play); [Naavik, 2025](https://naavik.co/digest/why-dream-games-success-is-a-challenge-to-replicate/)). Senior PMs must strictly separate **verified primary evidence** from **unverified speculation**.

| Claim / Artifact | Verification Status | What the Primary Source Actually Says | Common Myth / Misattribution to Avoid |
| :--- | :--- | :--- | :--- |
| **EA Patent `US20170259177A1`** (*Dynamic difficulty adjustment*) | **Verified Filing** ([Google Patents](https://patents.google.com/patent/US20170259177A1/en)) | Describes granular, potentially undetectable adjustment driven by a **retention prediction model** estimating expected play duration | Does *not* prove deployment in *Candy Crush Saga* (King is Microsoft/ABK, not EA) or specific real-money coercion |
| **Activision Patent `US20160005270A1` / `US9789406B2`** | **Verified Grant (2017)** ([Google Patents](https://patents.google.com/patent/US20160005270A1/en)) | Multiplayer matchmaking system that can pair junior players with marquee players holding desirable items to influence microtransactions; follow-on `US10857468B2` weights match variables | Frequently mis-cited by gamers as a *Candy Crush* board-rigging patent—it targets **multiplayer shooter matchmaking**, not solo match-3 spawns |
| **Patent `US20130310134A1` ("Zynga Sawtooth")** | **DEBUNKED Blog Myth** ([Google Patents](https://patents.google.com/patent/US20130310134A1)) | Actually covers *"Gaming Systems and Method Providing Game With Multidirectional Spinning Symbol Displays"* (casino reel hardware), **not** adaptive sawtooth puzzle pacing! | Widely repeated in SEO game-design blogs—never cite without checking Google Patents directly |
| **King's Automated Level-Tuning & QA Bots (`BAIT`)** | **Verified Public Disclosure** ([InfoQ, 2019](https://www.infoq.com/articles/candy-crush-QA-AI-saga/); [The Gradient / ABK AI Labs, 2024](https://thegradientpub.substack.com/p/update-78-accelerating-candy-crush)) | King runs AI bots (including `BAIT` for visual/localization regression and MCTS/ML agents for level balance) to estimate pass rates and shuffle impact *before* shipping levels | Bots inform human designers' tuning—ABK publicly stresses human designers still define fun and pacing |
| **Live Per-Cohort Difficulty Tuning / A-B Testing** | **Verified Industry Practice** ([King Community, 2026](https://community.king.com/en/candy-crush-saga/discussion/591796/caught-ya-level-difficulties-changing-as-you-play); [Naavik, 2025](https://naavik.co/digest/why-dream-games-success-is-a-challenge-to-replicate/)) | Move counts and difficulty badges visibly update across builds/cohorts (e.g., King Wiki notes weekly Super Hard list updates) | Players often mistake **server-pushed A/B level rebalances** or **variance across attempts** for personalized "AI targeting my wallet" |
| **Undisclosed "Pity Timers" / "Churn-Save Seeds"** | **Plausible Practice — Unconfirmed per Title** | Standard retention hypothesis: softening spawn weights slightly after `N` consecutive failures (or long lapse) prevents rage-uninstalls; UK Parliament & FTC reports scrutinize opaque behavioral tuning ([UK Parliament, 2019](https://publications.parliament.uk/pa/cm201719/cmselect/cmcumeds/1846/1846.pdf)) | *Never* state specific unpublished *Candy Crush* or *Royal Match* pity-timer thresholds as disclosed facts |

### 4.1 The Ethical & Regulatory Line on Adaptive Tuning

Notice why **consumer-trust economics** and **regulatory attention** (such as the UK House of Commons DCMS Committee report on immersive/monetized mechanics, 2019, and ongoing academic examinations of monetization patents; [ResearchGate, 2019](https://www.researchgate.net/publication/334489308_Unfair_play_Video_games_as_exploitative_monetized_services_An_examination_of_game_patents_from_a_consumer_protection_perspective)) converge on the same strategic warning: **players tolerate hard levels; they revolt against feeling lied to.** Naavik observes that *Royal Match* operates a **"trust bank"**—generous core mechanics (free reshuffles, smart propellers, zero forced ads) deposit goodwill, while tough pinch-point levels withdraw it ([Naavik, 2025](https://naavik.co/digest/why-dream-games-success-is-a-challenge-to-replicate/)).

If your studio *does* implement adaptive assistance (commonly framed in benign arcade design as "mercy scaling" or hidden pity timers):
- **Assist *downward* toward fairness, never *upward* to punish spenders.** Giving a player who failed 8 times in a row a slightly kinder opening seed protects retention. Intentionally starving spawns for players who previously bought `+5 Moves` (a common player accusation) destroys lifetime trust and invites 1-star review-bombing and regulatory blowback.
- **Keep competitive/leaderboards strictly non-adaptive.** Any mode with global scores, PvP brackets, or cash/prize tournaments (*Candy Crush All Stars*, *Tetris Effect* Connected, *Puyo Puyo* esports) **must** use shared deterministic seeds or audited symmetric bag rules.

---

## 5. What Worked vs. What Failed & Why

| Mechanism | What Worked | What Failed | Why It Matters Commercially |
| :--- | :--- | :--- | :--- |
| **Piece Randomizers** | *Guideline 7-Bag* (max drought 12); *Threes!* 12-card deck | Pure i.i.d. RNG causing 25+ piece droughts or impossible `1`/`2` starvation | Players blame the game for statistical tails; constrained bags preserve agency & mastery |
| **Match-3 Color Count** | *Royal Match* 4-color + 25-move explosive loops (copied by *Homescapes* 2021) | Stale 5–6 color sluggish boards dragging 35+ moves with sparse cascades | Higher cascade density increases excitement per minute and mobile session completion |
| **Deadlock Reshuffle** | Free, instant, guaranteed-move reshuffle (*Royal Match*, *Bejeweled*) | Taxing players with a paid Shuffle booster or silently locking the board | Eliminates perceived unfairness; zero-cost recovery deposits trust |
| **Sawtooth Pacing** | Explicit *Super Hard* signposting + immediate relief breathers every 5–10 stages | Flat monotonic ramps or 3 consecutive wall levels in one episode | Relief levels prevent burnout churn spikes and create happy session endpoints |
| **Second-Chance Monetization** | Guaranteed objective-aligned rocket on second continue (*Royal Match*) | Selling `+5 Moves` into a closed/shielded blocker state that wastes turn 1 | Converting spend into joy protects repeat payer propensity (`ARPPU` longevity) |
| **DDA Transparency** | Fixed-rule deterministic seeds on competitive/leaderboard runs | Opaque "punish-payers" tuning rumors and unverified pity spikes | One viral exposé accusing a studio of rigging tanks organic ASO ratings and LTV |

---

## 6. Senior PM Decision Guidelines

1. **Specify Your RNG Contract in the Tech Spec:** Every puzzle game design doc should define (a) the exact sampling algorithm (7-bag, history-reroll, weighted deck, rejection sampling), (b) maximum legal drought bound, and (c) seeded replay determinism so QA can reproduce any player-reported "impossible board" via a 64-bit seed integer.
2. **Audit Level Curves as Episode Waves, Not Isolated Boards:** Enforce a mandatory beat chart before live-ops production: `Easy/Relief → Teach → Practice → Medium → Hard Spike → Relief`. Any level exceeding target churn thresholds (>2× baseline quit rate without corresponding monetization lift) is a **broken spike**, not a "good pinch point."
3. **Eliminate Unfair Terminal States First:** Before considering complex DDA, ship the three low-tech fairness invariants pioneered by PopCap and Dream Games: **(a)** zero pre-matched opening stalls, **(b)** free instant reshuffle with ≥1 guaranteed valid move, and **(c)** turn-based blockers forced vulnerable on final-move / continue states.
4. **Separate Live-Ops Economy Tuning from Core Physics Rules:** If you run A/B tests on difficulty, test transparent, auditable parameters (`move_count`, `target_qty`, `spawn_color_count`, `objective_layout`) rather than opaque mid-session spawn-sabotage heuristics—and keep leaderboard/PvP modes locked on uniform symmetric RNG.
5. **Never Cite Secondary Patent Rumors in Legal/PR Copy:** Verify every IP, patent, or competitor-mechanic claim against primary filings (`patents.google.com`) or official GDC talks before briefing executives or journalists.

---

## References

- Candy Crush Saga Wiki. *Super Hard Level*. [candycrush.fandom.com/wiki/Super_Hard_Level](https://candycrush.fandom.com/wiki/Super_Hard_Level)
- Electronic Arts Inc. (2017). *US20170259177A1 — Dynamic difficulty adjustment*. Google Patents. [patents.google.com/patent/US20170259177A1/en](https://patents.google.com/patent/US20170259177A1/en)
- Elseland. (2026). *Candy Crush Match-3 Level Design Lessons*. [elseland.ai/blog/candy-crush-level-design](https://www.elseland.ai/blog/candy-crush-level-design)
- Game Developer. (2015). *Going mobile the right way: A Crack Attack postmortem*. [gamedeveloper.com/business/going-mobile-the-right-way-a-i-crack-attack-i-postmortem](https://www.gamedeveloper.com/business/going-mobile-the-right-way-a-i-crack-attack-i-postmortem)
- GDC Vault. *'Tetris' World Championship: Building Explosive Esports on 8-bit Hardware*. [gdcvault.com/play/1025775/-Tetris-World-Championship-Building](https://www.gdcvault.com/play/1025775/-Tetris-World-Championship-Building)
- Google Patents. *US20160005270A1 / US9789406B2 — System and method for driving microtransactions in multiplayer video games* (Activision Publishing, Inc.). [patents.google.com/patent/US20160005270A1/en](https://patents.google.com/patent/US20160005270A1/en)
- Google Patents. *US20130310134A1 — Gaming Systems and Method Providing Game With Multidirectional Spinning Symbol Displays*. [patents.google.com/patent/US20130310134A1](https://patents.google.com/patent/US20130310134A1)
- Google Play Editorial. *Challenges and game modes in Candy Crush Saga*. [play.google.com/store/apps/editorial?id=mc_editorialevergreen_post_install_candy_crush_saga_game_modes_cpe](https://play.google.com/store/apps/editorial?id=mc_editorialevergreen_post_install_candy_crush_saga_game_modes_cpe)
- Hard Drop Tetris Wiki. (2024). *Tetris DX*. [harddrop.com/wiki/Tetris_DX](https://harddrop.com/wiki/Tetris_DX)
- InfoQ / Andelkovic, A. (2019). *How King uses AI to test Candy Crush Saga*. [infoq.com/articles/candy-crush-QA-AI-saga/](https://www.infoq.com/articles/candy-crush-QA-AI-saga/)
- Karvande, H. / Naavik. (2025). *The Royal Blueprint: Easy to Copy … Or Not?* [naavik.co/digest/why-dream-games-success-is-a-challenge-to-replicate/](https://naavik.co/digest/why-dream-games-success-is-a-challenge-to-replicate/)
- King Community Forum. (2026). *Caught ya! Level difficulties changing as you play*. [community.king.com/en/candy-crush-saga/discussion/591796/caught-ya-level-difficulties-changing-as-you-play](https://community.king.com/en/candy-crush-saga/discussion/591796/caught-ya-level-difficulties-changing-as-you-play)
- Random(Blog) / Bickford, N. (2014). *Algorithms for Threes and 2048*. [nbickford.wordpress.com/2014/04/18/how-to-beat-threes-and-2048/](https://nbickford.wordpress.com/2014/04/18/how-to-beat-threes-and-2048/)
- ResearchGate / King, D. L., et al. (2019). *Unfair play? Video games as exploitative monetized services: An examination of game patents from a consumer protection perspective*. [researchgate.net/publication/334489308](https://www.researchgate.net/publication/334489308_Unfair_play_Video_games_as_exploitative_monetized_services_An_examination_of_game_patents_from_a_consumer_protection_perspective)
- The Gradient. (2024). *Update #78: Accelerating Candy Crush Development and Neural Nets* (summarizing ABK AI Labs interview). [thegradientpub.substack.com/p/update-78-accelerating-candy-crush](https://thegradientpub.substack.com/p/update-78-accelerating-candy-crush)
- UK House of Commons DCMS Committee. (2019). *Immersive and Addictive Technologies*. [publications.parliament.uk/pa/cm201719/cmselect/cmcumeds/1846/1846.pdf](https://publications.parliament.uk/pa/cm201719/cmselect/cmcumeds/1846/1846.pdf)
- UX Collective. (2026). *Tetris had to cheat to feel random*. [uxdesign.cc/tetris-had-to-cheat-to-feel-random-201913dc69ed](https://uxdesign.cc/tetris-had-to-cheat-to-feel-random-201913dc69ed)

[← Topic Index](../README.md) | [← Previous](./20_juice_game_feel_and_audiovisual_reward_architecture.md) | [Next →](./22_art_styles_board_readability_and_colorblind_ux.md)
