[← Topic Index](../README.md) | [← Previous](./01_history_of_genre.md) | [Next →](./03_critical_game_compendium.md)

# Chapter 2: Taxonomy of Casual Puzzle Mechanics — Spatial Packing, Match Grammars, Trajectory Physics, Cascades & Failure Modes

If Chapter 1 traced *when* casual and arcade action-puzzle games evolved across four decades of hardware resets, this chapter establishes *how* they function as formal systems. Beneath wildly different visual veneers—neon USSR brackets, gleaming gemstones, smiling jelly blobs, medieval villages, rolling watermelons—every successful title in the forty-eight-game canon can be decomposed into five orthogonal engineering layers: **(1) Piece/Tile Generator**, **(2) Spatial Topology**, **(3) Manipulation Verb**, **(4) Resolution & Cascade Grammar**, and **(5) Failure & Session Contract**.

Viewing mechanics through this five-layer matrix prevents two common product-management mistakes. First, teams frequently confuse *theme* or *meta-wrapper* with core variance; adding a narrative castle around a mediocre Match-3 loop rarely salvages Day-7 retention. Second, designers routinely underestimate **coupling sensitivity**: changing a single variable in one layer (such as swapping a 7-bag generator for memoryless randomness, or allowing diagonal tile swaps in an 8×8 grid) cascades across difficulty curves, average session length, skill ceiling, colorblind accessibility, and monetization conversion.

---

## Five-Layer Mechanical Taxonomy

```mermaid
flowchart TD
    G["Layer 1: Piece & Tile Generator"] --> S["Layer 2: Spatial Topology"]
    S --> V["Layer 3: Manipulation Verb"]
    V --> R["Layer 4: Resolution & Cascade Grammar"]
    R --> F["Layer 5: Failure & Session Contract"]

    G --> G1["Memoryless Uniform RNG"]
    G --> G2["7-Bag Permutation / History Roll"]
    G --> G3["Deck / Deadlock-Safe Refill"]

    S --> S1["10x20 & 6x12 Gravity Wells"]
    S --> S2["6x6 / 8x8 / Notched Swap Grids"]
    S --> S3["Hex Lattice / Polar Launcher / Spline"]
    S --> S4["2D Rigid-Body Container"]

    V --> V1["Fall + Rotate / Pull + Throw"]
    V --> V2["Adjacent Swap / Free Orb Drag / Row Wrap"]
    V --> V3["Tap-Blast / Drag-Polyomino / Aim-Launch"]

    R --> R1["Line Fill / N-Match / 2x2 Sweep"]
    R --> R2["Crash-Gem / Special-Combo Cascades"]
    R --> R3["Numeric & Physics Contact Merge"]

    F --> F1["Ceiling Top-Out / Death Track"]
    F --> F2["Move-Limit Near-Miss Funnel"]
    F --> F3["HP Combat / Deck Depletion / Zen"]
```

---

## 1. Piece & Tile Generators: Fairness, Variance & Drought Control

Casual puzzles live or die by the **perceived fairness of entropy**. Players tolerate punishing losses when they can trace defeat back to a misread setup or greedy cascade gamble; they churn rapidly when randomness feels hostile, unrecoverable, or secretly tilted against them. Across forty-two years of arcade, handheld, desktop, and mobile iteration, studios converged on five generator archetypes—each shifting the balance between dramatic surprise, learnable opener science, and drought protection.

### 1.1 Memoryless Uniform RNG
Each new piece is drawn independently from the legal pool (for example, `1/7` chance per tetromino in early *Tetris* ports, or uniform/weighted draws limited to the five smallest fruits—cherry, strawberry, grape, dekopon, and persimmon—from the eleven-fruit cycle in *Suika Game* ([Wikipedia, 2026a](https://en.wikipedia.org/wiki/Suika_Game))).
- **Mathematical behavior:** Memoryless generators produce an unbounded drought tail. While the expected wait for a specific `I`-tetromino is `7` pieces, the probability of enduring at least a `25`-piece drought equals `(6/7)^25 ≈ 2.1%`—meaning roughly once every few extended marathon games, a player is starved of a line piece for nearly two dozen drops. A `15`-piece drought occurs in `(6/7)^15 ≈ 9.9%` of windows, and a `10`-piece drought happens constantly (`~21.4%`).
- **Design trade-off:** Unbounded variance creates electric arcade drama and streamable "clutch saves," which directly fueled *Suika Game*'s VTuber clip virality ([Wikipedia, 2026a](https://en.wikipedia.org/wiki/Suika_Game)) and classic NES *Tetris* championship upsets. Yet it punishes deterministic opener strategies and frustrates newcomers who cannot distinguish bad luck from poor placement.

### 1.2 The 7-Bag Permutation Generator (*Random Generator*)
Mandated by **The Tetris Guideline** (introduced in 2001–2002 alongside *Tetris Worlds* and revised through 2009), the 7-bag generator places all seven tetrominoes (`I, J, L, O, S, T, Z`) into a virtual bag, shuffles them uniformly, and deals without replacement before drawing a fresh permutation ([Hard Drop Wiki, 2024](https://harddrop.com/wiki/Tetris_Guideline); [Hard Drop Wiki, 2017](https://harddrop.com/wiki/Random_Generator)).
- **Mathematical behavior:** Exact long-run frequency parity (`14.29%` per shape), **maximum drought strictly bounded at 12 pieces** (when a piece appears first in Bag `k` and last in Bag `k+1`), and zero 3-in-a-row duplicates (maximum two consecutive identical pieces across a bag boundary).
- **Design trade-off:** Paired with the Hold box and a multi-piece next queue, 7-bag converted modern competitive *Tetris* into a hyper-deterministic opener and T-Spin science ([Tetris Wiki, 2026](https://tetris.fandom.com/wiki/Tetris_Guideline)). It sharply raises the survival floor for casual audiences while risking memorized, scripted starts at elite tournament tiers.

### 1.3 History-Based Retry Randomizers (TGM Model)
Arcade cult series *Tetris: The Grand Master* (1998 onward) rejected strict bag determinism in favor of a **4-roll or 6-roll history filter**: the engine tracks the last four dealt pieces, draws uniformly, and rerolls up to 4 (later 6) times if the candidate duplicates recent history ([Tetris Wiki, 2026](https://tetris.fandom.com/wiki/Tetris_Guideline)). This design dampens punishing triple-`S`/`Z` floods to negligible odds while keeping medium-horizon prediction fuzzy—preserving improvisational survival mastery without sterile opener choreography.

### 1.4 Weighted Card Decks & Finite Draw Stacks
Used in *Threes!* (2014), *Dorfromantik* (2021/2022), and *Drop Duchy* (2025), finite deck generators enforce structural fairness over bounded cycles. For instance, *Threes!* draws from a shuffled mini-deck balancing `1`s, `2`s, and `3`s so players can never be permanently starved of one half of a `1+2=3` pairing—contrasting sharply with *2048*'s memoryless spawn rule (`90%` chance of a `2` tile, `10%` chance of a `4` tile in a random empty cell ([Rosetta Code, 2026](https://rosettacode.org/wiki/2048))). In roguelite hybrids, players actively sculpt the generator itself: *Drop Duchy* ships **over 110 unique cards** spanning buildings and unit upgrades that rewrite upcoming piece ratios ([Steam, 2026](https://store.steampowered.com/app/2525310/)).

### 1.5 Dynamic Color-Weighted & Deadlock-Safe Refill
Static swap grids (*Bejeweled*, *Candy Crush Saga*, *Royal Match*) face two catastrophic failure modes: **accidental opening auto-matches** that rob players of agency on turn zero, and **zero-move deadlocks** that halt sessions artificially. Classic *Bejeweled* rejected illegal matches during initial board seeding and triggered automatic reshuffles—or offered a finite `SCRAMBLES` reserve in *Chuzzle* ([Wikipedia, 2026b](https://en.wikipedia.org/wiki/Chuzzle)). Modern F2P Match-3 backends go further, weighting replacement tile colors dynamically against level win-rate telemetry: preventing chaotic blowouts on easy onboarding stages while shaping scarcity on pinch-point levels to surface high-emotion `+5 Moves` moments (analyzed algorithmically in `21_board_algorithms_rng_solvability_and_dda.md`).

| Generator Archetype | Worst-Case Drought | Player Learnability | Best Genre Fit | Primary Failure Risk |
| :--- | :--- | :--- | :--- | :--- |
| Memoryless Uniform | Unbounded (`~2.1%` ≥25) | Low (reactive only) | Classic arcade, physics-merge | Perceived "rigged" streaks |
| 7-Bag Permutation | Strictly `12` pieces | Very High (openers) | Modern *Tetris* / SRS | Scripted optimal openings |
| History Retry (4/6-roll) | Soft-bounded | Medium–High | High-speed arcade survival | Opaque tail probability |
| Finite / Drafted Deck | Bounded per deck cycle | High (card counting) | *Threes!*, *Dorfromantik*, *Drop Duchy* | Deck dilution bloating draws |
| Dynamic / Deadlock-Safe | Guaranteed ≥1 legal move | Medium (mediated) | *Bejeweled*, *Candy Crush*, *Royal Match* | Distrust if rigging suspected |

---

## 2. Spatial Topologies & Aspect-Ratio Affordances

Board geometry is never cosmetically neutral. Column count, aspect ratio, lattice adjacency, and viewport orientation directly govern **cognitive scan load**, **combo density**, **thumb ergonomics**, and **split-screen spectator clarity**.

- **10×20 Vertical Well (*Tetris*):** Ten columns strike the classic equilibrium between horizontal placement permutations and single-screen peripheral vision; crucially, the 2009 *Tetris* Guideline mandates an invisible buffer above row 20 (a full `10×40` logical matrix) so pieces can spawn and rotate near the ceiling without arbitrary clipping ([Tetris Wiki, 2026](https://tetris.fandom.com/wiki/Tetris_Guideline)).
- **6×12 Chain Well (*Puyo Puyo*, *Panel de Pon*) & 7×12 Column Field (*Magical Drop III*):** Narrower 6-column wells concentrate vertical stacking, dramatically accelerating **column-collapse chain setups** where erasing one base trigger drops half a column directly onto paired colors above ([Play Magical Drop, 2026](https://www.playmagicaldrop.com/basic-strategy)). Equally important for 1990s coin-op engineering, narrow vertical wells fit neatly side-by-side in **4:3 or 16:9 split-screen duels**, reserving a central gutter for next-piece previews and pending nuisance indicators.

![Puyo Puyo Champions 2-player competitive 6x12 board showing Fever overlay, garbage indicators, and X spawn markers](../screenshots/puyo_puyo_champions_01.jpg)
*Modern Steam release of **Puyo Puyo Champions** (2018/2019; **note:** modern HD esports port depicting the canonical 1991/1994 *Puyo Puyo Tsu* 6×12 versus grammar, not original 1994 arcade pixel capture). On the right (`CPU1`), red `X` top-out markers cap columns 3 and 4 above grey nuisance (*ojama*) Puyo piled along the upper left, while the central gutter holds both players' double-next queues, garbage arcs, and live scores (`00004577` vs. `00006537`). Left side displays Arle's `FEVER!` comeback overlay.*

- **8×8 Orthogonal Swap Grid (*Shariki*, *Bejeweled*, *Puzzle Quest*, *Block Blast!*):** Sixty-four tiles hit the visual-motor sweet spot for desktop mice and portrait smartphones alike: spacious enough to house multi-step cascades and special-piece crafting without shrinking tiles beneath comfortable ~44×44 pt thumb targets. Shrinking the grid intentionally elevates move friction: *Chuzzle* compresses to **6×6** because dragging an entire row wraps every tile across the opposite border ([Wikipedia, 2026b](https://en.wikipedia.org/wiki/Chuzzle)), while *Threes!* and *2048* compress to **4×4** because every directional swipe moves *every* unobstructed tile simultaneously. Modern F2P Match-3 (*Royal Match*, *Candy Crush Saga*) sculpts that 8×8–9×9 envelope with **notched corners, portals, conveyor belts, and split islands** so each stage introduces fresh spatial bottlenecks.
- **Hexagonal Lattices vs. Offset Square Illusions:** Hex grids unlock **6-neighbor adjacency** (*Hexic HD*, *Dorfromantik*)—enabling elegant flower rings and multi-biome meadow borders ([Wikipedia, 2026c](https://en.wikipedia.org/wiki/Hexic); [Wikipedia, 2026d](https://en.wikipedia.org/wiki/Dorfromantik)). Yet raw hex geometry carries documented mass-market resistance: PopCap CCO Jason Kapalka observed that stark hex layouts tested *"repellent"* to casual PC players—evoking *"war games, and hex paper"*—prompting PopCap to disguise *Bookworm*'s hexagonal logic beneath **50%-offset square tiles** ([Game Developer, 2009](https://www.gamedeveloper.com/design/casual-game-design-popcap-s-jason-kapalka-and-i-bejeweled-twist-i-)). *Dorfromantik* overcame that aversion by dissolving wireframe hex math inside lush, painted meadow edges and soft ambient lighting.
- **Polar-Angle Launchers (*Puzzle Bobble*, *Peggle*, *Peglin*) & Spline Tracks (*Zuma*, *Luxor*):** Replacing discrete grid selection with continuous angular aiming injects **kinesthetic risk-reward**—bank shots off walls or bouncing into moving buckets feel deeply expressive even with one button or drag gesture.
- **2D Rigid-Body Containers (*Suika Game*, *Ballionaire*):** Abandoning quantized cells unlocks **emergent tipping, rolling, wedge compression, and accidental popcorn explosions**, generating hilarious spectacle tailor-made for livestreams—at the cost of frame-rate determinism across heterogeneous hardware.
- **Hybrid Polyomino Tactical Grids (*Drop Duchy*):** Not every modern builder adopts hexes. *Drop Duchy* (2025) preserves a **10-column square falling-block well**, grafting *Tetris*-style spatial packing onto *Carcassonne*-like terrain adjacency, resource harvesting, and deckbuilt enemy castles inside a portrait-framed central board flanked by card queues and faction quests.

![Drop Duchy square-grid falling-polyomino deckbuilder board showing terrain tiles, left piece queue, and Stone Fortress enemy card](../screenshots/drop_duchy_01.jpg)
*Pre-1.0 Steam build preview of **Drop Duchy** (`Version 0.35.6`, prior to May 2025 1.0 launch; square-grid tactical well, **not** a hex grid). Ten columns hold interconnected terrain polyominoes—mountains, plains, forests, water, and winding rivers—raising troop banners (`14`, `15`, `24`). Left rail queues upcoming polyominoes beneath `Strategic Pavilion` (`1`); right rail previews `Stone Fortress` (`2`). Top-left `ACTIVE FACTION QUESTS`, top-right tally (`28 / 60`, `FAITH: 0`), and bottom-right resources (stone `92`, gold `242`, wood `270`, wheat `318`) pack roguelite depth without real-time speed panic.*

---

## 3. Manipulation Verbs & Move-Space Pruning

How a player physically touches the board dictates tempo more profoundly than any wall clock. One of the PopCap era's sharpest discoveries was **deliberate move-space pruning**: expanding the number of legal player manipulations routinely makes a casual game *slower, flatter, and more intimidating*, not richer. Explaining why *Bejeweled* prohibited diagonal swaps and why *Bejeweled Twist* restricted wheel rotations to clockwise-only, Jason Kapalka explained:

> "It increases the number of possible moves by a dramatic amount, so it slows down the way you play... for the average player, it makes the game more difficult, even though it actually theoretically makes it easier, because you have to consider a lot more to play it." ([Game Developer, 2009](https://www.gamedeveloper.com/design/casual-game-design-popcap-s-jason-kapalka-and-i-bejeweled-twist-i-))

This principle explains the long-term evolutionary migration across manipulation verbs:

| Manipulation Verb | Exemplars | Action Latency | Scan Complexity | Ergonomic Platform Fit |
| :--- | :--- | :--- | :--- | :--- |
| Fall + Discrete Rotate | *Tetris*, *Dr. Mario*, *Puyo Puyo* | Fast (frame-critical) | Medium (active piece) | D-pad / Arcade Stick / Keys |
| Pull & Throw Column | *Magical Drop III* | Ultra-fast | Low–Medium (vertical) | Arcade Stick + 2 buttons |
| Polar Aim + Fire | *Puzzle Bobble*, *Zuma*, *Peggle*, *Peglin* | Variable (aim pause) | Low (single vector) | Mouse / Trackpad / Touch drag |
| Adjacent Swap (no diag.) | *Bejeweled*, *Panel de Pon*, *Candy Crush* | Instant | Balanced (pruned) | Mouse / One-thumb Portrait |
| Free Orb Drag (timed) | *Puzzle & Dragons* | Sustained drag | Very High (pathing) | Capacitive Touch / Stylus |
| Row/Col Toroidal Wrap | *Chuzzle* | Fast slide | High (edge wrap) | Mouse / Touch drag |
| Whole-Grid Global Slide | *Threes!*, *2048* | Instant swipe | High look-ahead | One-thumb / Arrow keys |
| Tap-Blast (connected group) | *SameGame*, *Toon Blast* | Single tap | Very Low (pre-grouped) | One-thumb Portrait Touch |
| Drag-Place Non-Rotating | *1010!*, *Block Blast!* | Deliberate drag | Medium (3-piece tray) | Portrait Touch (offline) |
| Polyomino/Hex Rotate-Place | *Dorfromantik*, *Drop Duchy* | Calm / untimed | Medium–High (edges) | Mouse / Handheld Controller |

Between 2012 and 2026, mobile design converged decisively on **single-thumb, error-tolerant gestures**. *Toon Blast*'s single-tap cluster detonation erased accidental wrong-direction swaps, while *Block Blast!*'s forgiving snap-to-grid tray eliminated rotation buttons entirely—turning bumpy subway commutes into effortless flow states supporting **70M DAU** ([Block Blast Official, 2026](https://www.blockblast.com/news/reinforces-free-mobile-games)).

---

## 4. Matching, Clearing & Trigger-Chain Grammars

Resolution rules govern *when* and *why* board state collapses, shaping both cognitive satisfaction and accessibility baselines:

1. **Complete Geometric Fill (*Tetris*, *Block Blast!*):** Rows (or rows and columns in *Block Blast!*'s 8×8 grid) clear at 100% occupancy. Zero color discrimination is required to compute a legal clear—giving geometric packing unmatched baseline accessibility for colorblind players.
2. **Orthogonal / Diagonal Linear Match (*Columns*, *Dr. Mario*, *Bejeweled*):** Clears 3+ (or 4+ in *Dr. Mario*) contiguous identical cells along cardinal axes (plus diagonals in *Columns*). Linear rules invite clean `4-in-a-row`, `L-shape`, and `T-shape` **super-piece crafting** inside modern F2P boards.
3. **Connected-Component Flood Fill (*SameGame*, *Puyo Puyo*, *Magical Drop*, *Toon Blast*):** Removes any orthogonally linked cluster of size ≥2 (*SameGame*, *Toon Blast*) or ≥4 (*Puyo Puyo*). Because blobs bend into organic hooks, staircases, and `L`-shapes, *Puyo Puyo* sustains vastly denser **10–19-step planned chains** than strict linear matches.
4. **Temporal Sweeper / Delayed Detonation (*Lumines*, *Super Puzzle Fighter II Turbo*):** Decoupling *forming* a match from *clearing* it manufactures gripping risk-reward pacing. *Lumines* holds illuminated 2×2 monochromatic squares intact until a beat-synced **Time Line** sweeps left-to-right ([Wikipedia, 2026e](https://en.wikipedia.org/wiki/Lumines)), turning song BPM directly into mechanical difficulty. *Super Puzzle Fighter II Turbo* accumulates oversized *Power Gems* until a round matching *Crash Gem* triggers massive simultaneous explosions ([Wikipedia, 2026f](https://en.wikipedia.org/wiki/Super_Puzzle_Fighter_II_Turbo)).
5. **Contact-Growth / Tiered Numeric Synthesis (*Triple Town*, *Threes!*, *2048*, *Merge Dragons!*, *Suika Game*):** Instead of deleting tiles permanently, matched pairs **upgrade in place** (`2+2 → 4`, `3 Grass → 1 Bush`, or advancing up *Suika Game*'s eleven-fruit ladder until **two watermelons vanish upon merging** ([Wikipedia, 2026a](https://en.wikipedia.org/wiki/Suika_Game))). Notably, *2048* enforces *non-greedy* single-merge-per-turn semantics so newly doubled tiles cannot immediately cascade inside the same swipe ([Rosetta Code, 2026](https://rosettacode.org/wiki/2048)). This grammar inverts spatial relief: early merges clear clutter, yet higher-tier objects become larger and harder to pair, driving mounting claustrophobia.
6. **Kinetic Peg-Trigger & Autocascade (*Peggle*, *Peglin*, *Ballionaire*):** Resolution relies on physical ricochets; in *Ballionaire* (2024), pegs operate as **economic engine triggers**—spawning extra balls, multiplying bankrolls (`$1200 × 2`), or destroying neighbors across blazing multi-second cascades ([Wikipedia, 2026g](https://en.wikipedia.org/wiki/Ballionaire)).

---

## 5. Cascade, Special-Piece & Garbage Economies

Second-order state resolution separates hypnotic *action*-puzzles from flat static puzzles:

```mermaid
stateDiagram-v2
    [*] --> IdleInput
    IdleInput --> PlayerAction : Valid swap / drop / tap
    PlayerAction --> EvaluateMatches : Check line / cluster / merge
    EvaluateMatches --> IdleInput : No match & no active timer
    EvaluateMatches --> SpawnSpecials : 4+/5+/L/T match detected
    SpawnSpecials --> HitstopFeedback : Pitch chime + particles
    EvaluateMatches --> HitstopFeedback : Standard match
    HitstopFeedback --> GravityCollapse : Clear cells & apply gravity
    GravityCollapse --> RefillQueue : Spawn replacement tiles
    RefillQueue --> EvaluateMatches : Cascade step (multiplier +1)
    RefillQueue --> DeadlockCheck : No further cascades
    DeadlockCheck --> ReshuffleBoard : 0 valid moves
    ReshuffleBoard --> IdleInput
    DeadlockCheck --> CheckEndState : >= 1 valid move
    CheckEndState --> IdleInput : Alive & moves/time left
    CheckEndState --> GameOver : Top-out / 0 moves / HP=0
```

- **Synchronous Lock-Out vs. Asynchronous Input:** Early *Bejeweled* locked the board until cascades settled; *Bejeweled 3*, *Candy Crush*, and *Royal Match* permit **concurrent swaps** elsewhere to preserve rhythm. *Panel de Pon*'s **Active Chain** paused rising stacks during hitstop so skilled players extended 10+ combos mid-chain ([Wikipedia, 2026h](https://en.wikipedia.org/wiki/Tetris_Attack)).
- **Garbage Offsetting (*Sōsai*) & Special Combos:** *Puyo Puyo Tsu* (1994) converted incoming garbage into pending debt canceled by counter-chains ([Wikipedia, 2026i](https://en.wikipedia.org/wiki/Puyo_Puyo_2)). Solo F2P hits replace PvP garbage with **special-piece fusions** (*Rocket + Bomb*, *Light Ball + Rocket*) protected by win-streak shields (*Super Light Ball*).

---

## 6. Failure Contracts, Pacing & Coupling Sensitivity

1. **Spatial Overflow (*Tetris*, *Puyo Puyo*, *Suika Game*, *Block Blast!*):** Pure physical loss; *Suika Game* adds suspense by letting rim-crossing fruit linger momentarily before defeat.
2. **Wall-Clock Timers (*Bejeweled TimeTrial*, *Zuma*, *Lumines*, *Diamond Dash*):** Guarantee **60s–3m bursts**, though relentless clocks shrink casual TAM.
3. **Finite Move Limits (*Candy Crush*, *Two Dots*, *Royal Match*):** Trade clock panic for sunk-cost planning—peaking right at `+5 Moves` near-misses ([Ch. 11](./27_dual_ecosystem_monetization_and_unit_economics.md)).
4. **Finite Deck / Balls (*Dorfromantik*, *Islanders*, *Peggle*):** Soften endings into optimization scores (*Extreme Fever*, *Perfect Tile* refills) inviting *"one more run."*
5. **HP / Wave Combat (*Puzzle Quest*, *10000000*, *Grindstone*, *Peglin*, *Drop Duchy*):** Convert misplays into damage, unlocking RPG builds at higher balancing cost.
6. **Zero-Loss Cozy (*A Little to the Left*, *Picross S* rewind, *Bejeweled Zen*):** Replace defeat with tactile completion and forgiving hints ([LepsLair, 2026](https://lepslair.com/franchise/picross)).

### 6.1 Layer Coupling Sensitivity Matrix

| Change | Primary Layer | Cascade Effect | Consequence |
| :--- | :--- | :--- | :--- |
| Memoryless → 7-Bag | Layer 1 (Generator) | Layer 5 survival & opener determinism | Higher floor; scripted pro openers (*Tetris*) |
| Ban Diagonals / CCW | Layer 3 (Verb) | Cuts Layer 2 scan branching | Faster flow (*Bejeweled* vs. *Twist*) |
| Timer → Move Limits | Layer 5 (Failure) | Shifts Layer 1 toward near-miss odds | Larger TAM + `+5 Moves` IAP (*Candy Crush*) |
| Painted Hex Edges | Layer 2 (Topology) | Changes visual affordance | Dissolves *"wargame"* repulsion (*Dorfromantik*) |
| Grid → Rigid Bodies | Layers 2 & 4 | Drops determinism; adds rolling chaos | VTuber virality (*Suika Game*, *Ballionaire*) |

---

## 7. Comprehensive "Worked Well vs. Failed & Why" Matrix

| Pattern | Worked Well | Failed / Backfired | Why It Diverged |
| :--- | :--- | :--- | :--- |
| **Randomizer** | 7-bag removes *Tetris* `I`-droughts. | 25+ droughts; chaotic *Peggle Blast* (52 Metascore) ([Metacritic, 2026a](https://www.metacritic.com/game/peggle-blast/)). | Variance needs visible agency (Hold, aim, comedy). |
| **Lock-Delay** | Bounded delay + SRS enables T-Spins. | *Tetris Worlds* **"Easy Spin"** infinite stalls ([Wikipedia, 2026j](https://en.wikipedia.org/wiki/Tetris)). | Uncapped resets broke speed curves until Guideline's `15`-move cap. |
| **Topology** | *Bejeweled* shape+color; *Dorfromantik* meadows. | Stark hexes tested *"repellent"* ([Game Developer, 2009](https://www.gamedeveloper.com/design/casual-game-design-popcap-s-jason-kapalka-and-i-bejeweled-twist-i-)); monochrome GB *Dr. Mario* ([Wikipedia, 2026k](https://en.wikipedia.org/wiki/Dr._Mario)). | Never rely on hue alone or cold wireframe geometry. |
| **Move-Space** | *Bejeweled* orthogonal swaps; *Toon Blast* 1-tap. | Diagonal swaps / dual-spin wheels caused paralysis ([Game Developer, 2009](https://www.gamedeveloper.com/design/casual-game-design-popcap-s-jason-kapalka-and-i-bejeweled-twist-i-)). | Pruned move sets speed flow scanning. |
| **Vs. Valve** | *Puyo Puyo Tsu* *sōsai* sustains 30-yr esports. | *Puyo 1* & *Magical Drop III* speed-drop snowballs ([Video Chums, 2018](https://videochums.com/review/aca-neogeo-magical-drop-iii)). | Competition needs a defensive counterplay valve. |
| **Clear Clock** | *Lumines* Time Line; *Panel de Pon* Active Chains. | Slow *Lumines* skins stall clears while stacks top out ([Wikipedia, 2026e](https://en.wikipedia.org/wiki/Lumines)). | Clear latency must match inflow tempo. |
| **Merge Rules** | *Threes!* (92) `1+2=3` + single slide stops camping. | *2048* full-row slides allow trivial corner-hugging. | Micro-constraints prevent degenerate dominant strategies. |
| **Physics** | *Suika Game* & *Ballionaire* spark streamable clips. | Opaque triggers/misfires (*Ballionaire*, *Peglin*: 76) ([Wikipedia, 2026g](https://en.wikipedia.org/wiki/Ballionaire); [Metacritic, 2026b](https://www.metacritic.com/game/peglin/)). | Pair chaotic physics with previews and clear logs. |
| **Hybrid Meta** | *Puzzle Quest* (87) & *Drop Duchy* (83) cohere well. | Pool dilution without banish; thin `faith` tutorial ([Metacritic, 2026c](https://www.metacritic.com/game/drop-duchy-complete-edition/)). | Meta depth raises onboarding cost; allow pool pruning. |
| **Async Input** | *Royal Match* / *Bejeweled 3* concurrent swaps. | 1.5–2.0 s turn-locked idle waits bleed flow. | Responsiveness separates leaders from clones. |
| **Monetization** | *Candy Crush* move limits; \$14.99 cozy indies. | F2P lives inside *Peggle Blast* (52 Metascore) ([Metacritic, 2026a](https://www.metacritic.com/game/peggle-blast/)). | Paywalls poison celebratory-randomness brands. |
| **IAA Cadence** | *Block Blast!* hits 70M DAU via round-end ads. | 30s mid-flow interstitials trigger uninstalls. | Ads scale only at natural exhale points. |
| **Cozy Loops** | *Dorfromantik* quests & *Daily Tidy* stars. | Goal-less sandboxes bore strategy critics ([Wikipedia, 2026d](https://en.wikipedia.org/wiki/Dorfromantik)). | Cozy games still benefit from *optional* micro-goals. |

---

## References

- [Block Blast Official (2026) — Reinforces Its Position Among the Free Mobile Games (70M DAU / 300M MAU)](https://www.blockblast.com/news/reinforces-free-mobile-games)
- [Game Developer (2009) — Casual Game Design: PopCap's Jason Kapalka and *Bejeweled Twist*](https://www.gamedeveloper.com/design/casual-game-design-popcap-s-jason-kapalka-and-i-bejeweled-twist-i-)
- [Hard Drop Wiki (2017) — Random Generator (7-Bag)](https://harddrop.com/wiki/Random_Generator)
- [Hard Drop Wiki (2024) — Tetris Guideline](https://harddrop.com/wiki/Tetris_Guideline)
- [LepsLair (2026) — *Picross* Franchise Overview & Rewind Feature](https://lepslair.com/franchise/picross)
- [Metacritic (2026a) — *Peggle Blast* Reviews](https://www.metacritic.com/game/peggle-blast/)
- [Metacritic (2026b) — *Peglin* Reviews](https://www.metacritic.com/game/peglin/)
- [Metacritic (2026c) — *Drop Duchy: Complete Edition* Critic Reviews](https://www.metacritic.com/game/drop-duchy-complete-edition/)
- [Play Magical Drop (2026) — *Magical Drop III* Strategy Basics](https://www.playmagicaldrop.com/basic-strategy)
- [Rosetta Code (2026) — *2048* Rules Specification (90%/10% Spawn & Non-Greedy Merge)](https://rosettacode.org/wiki/2048)
- [Steam (2026) — *Drop Duchy* Official Store Page (110+ Cards, Factions)](https://store.steampowered.com/app/2525310/)
- [Tetris Wiki (2026) — Tetris Guideline (Hold, Buffer, Lock Cap, Borg Clause)](https://tetris.fandom.com/wiki/Tetris_Guideline)
- [Video Chums (2018) — *ACA NeoGeo: Magical Drop III* Review](https://videochums.com/review/aca-neogeo-magical-drop-iii)
- [Wikipedia (2026a) — *Suika Game*](https://en.wikipedia.org/wiki/Suika_Game)
- [Wikipedia (2026b) — *Chuzzle*](https://en.wikipedia.org/wiki/Chuzzle)
- [Wikipedia (2026c) — *Hexic*](https://en.wikipedia.org/wiki/Hexic)
- [Wikipedia (2026d) — *Dorfromantik*](https://en.wikipedia.org/wiki/Dorfromantik)
- [Wikipedia (2026e) — *Lumines*](https://en.wikipedia.org/wiki/Lumines)
- [Wikipedia (2026f) — *Super Puzzle Fighter II Turbo*](https://en.wikipedia.org/wiki/Super_Puzzle_Fighter_II_Turbo)
- [Wikipedia (2026g) — *Ballionaire*](https://en.wikipedia.org/wiki/Ballionaire)
- [Wikipedia (2026h) — *Tetris Attack*](https://en.wikipedia.org/wiki/Tetris_Attack)
- [Wikipedia (2026i) — *Puyo Puyo 2*](https://en.wikipedia.org/wiki/Puyo_Puyo_2)
- [Wikipedia (2026j) — *Tetris*](https://en.wikipedia.org/wiki/Tetris)
- [Wikipedia (2026k) — *Dr. Mario*](https://en.wikipedia.org/wiki/Dr._Mario)

[← Topic Index](../README.md) | [← Previous](./01_history_of_genre.md) | [Next →](./03_critical_game_compendium.md)
