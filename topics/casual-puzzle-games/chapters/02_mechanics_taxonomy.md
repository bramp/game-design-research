[← Topic Index](../README.md) | [← Previous](./01_history_of_genre.md) | [Next →](./03_critical_game_compendium.md)

# Chapter 2: Taxonomy of Casual Puzzle Mechanics — Spatial Packing, Match Grammars, Trajectory Physics, Daily Logic & Hybrid-Casual Buffers

If Chapter 1 traced *when* casual and arcade action-puzzle games evolved across more than a century of print and digital resets, this chapter establishes *how* they function as formal systems. Beneath wildly different visual veneers—neon USSR brackets, gleaming gemstones, smiling jelly blobs, medieval villages, rolling watermelons, daily newspaper grids, and factory conveyor belts—every successful title in the sixty-four-game canon can be decomposed into five orthogonal engineering layers: **(1) Piece/Tile Generator**, **(2) Spatial Topology**, **(3) Manipulation Verb**, **(4) Resolution & Cascade Grammar**, and **(5) Failure & Session Contract**.

Viewing mechanics through this five-layer matrix prevents two common product-management mistakes. First, teams frequently confuse *theme* or *meta-wrapper* with core variance; adding a narrative castle around a mediocre Match-3 loop rarely salvages Day-7 retention. Second, designers routinely underestimate **coupling sensitivity**: changing a single variable in one layer (such as swapping a 7-bag generator for memoryless randomness, allowing diagonal tile swaps in an 8×8 grid, or expanding a holding tray from `N=5` to `N=7` slots) cascades across difficulty curves, average session length, skill ceiling, colorblind accessibility, and monetization conversion.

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
    G --> G4["Unique-Solution CSP / Daily Shared Seed"]

    S --> S1["10x20 & 6x12 Gravity Wells"]
    S --> S2["6x6 / 8x8 / Notched Swap Grids"]
    S --> S3["Hex Lattice / Polar Launcher / Spline"]
    S --> S4["2D Rigid-Body Container"]
    S --> S5["Holding Tray (N=5-7) & FIFO Conveyor"]

    V --> V1["Fall + Rotate / Pull + Throw"]
    V --> V2["Adjacent Swap / Free Orb Drag / Row Wrap"]
    V --> V3["Tap-Blast / Drag-Polyomino / Aim-Launch"]
    V --> V4["Partition / Waypoint Trace / Unscrew"]

    R --> R1["Line Fill / N-Match / 2x2 Sweep"]
    R --> R2["Crash-Gem / Special-Combo Cascades"]
    R --> R3["Numeric & Physics Contact Merge"]
    R --> R4["CSP Satisfaction / Buffer 3-Match / Queue"]

    F --> F1["Ceiling Top-Out / Death Track"]
    F --> F2["Move-Limit Near-Miss Funnel"]
    F --> F3["HP Combat / Deck Depletion / Zen"]
    F --> F4["Daily Scarcity / Buffer Overflow / Timer"]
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
Static swap grids (*Bejeweled*, *Candy Crush Saga*, *Royal Match*) face two catastrophic failure modes: **accidental opening auto-matches** that rob players of agency on turn zero, and **zero-move deadlocks** that halt sessions artificially. Classic *Bejeweled* rejected illegal matches during initial board seeding and triggered automatic reshuffles—or offered a finite `SCRAMBLES` reserve in *Chuzzle* ([Wikipedia, 2026b](https://en.wikipedia.org/wiki/Chuzzle)). Modern F2P Match-3 backends go further, weighting replacement tile colors dynamically against level win-rate telemetry: preventing chaotic blowouts on easy onboarding stages while shaping scarcity on pinch-point levels to surface high-emotion `+5 Moves` moments (analyzed algorithmically in [Chapter 5](./25_board_algorithms_rng_solvability_and_dda.md)).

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
3. **Finite Move Limits (*Candy Crush*, *Two Dots*, *Royal Match*):** Trade clock panic for sunk-cost planning—peaking right at `+5 Moves` near-misses ([Ch. 11](./31_dual_ecosystem_monetization_and_unit_economics.md)).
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
| Infinite → 1/Day Seed | Layers 1 & 5 | Converts binge loop into social ritual | Spoiler-free shares; sub retention (*Wordle*, *NYT*) |
| Tray `N=7` → `N=5` | Layers 2 & 5 | Exponentially tightens overflow pinch | Sharper `+1 Slot` / undo conversion (*Match Factory!*) |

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
| **Daily CSP** | *Wordle*, *Connections*, *Queens*, *Hexcells* zero-guess proofs. | *Digits* (shut down Aug 2023) ([Wikipedia, 2026l](https://en.wikipedia.org/wiki/The_New_York_Times_Games)); ambiguous *Minesweeper* 50/50 guesses. | Unique-solution rigor protects solver trust. |
| **Buffer Tray** | *Match Factory!* & *Pixel Flow!* deterministic slot pressure. | Unreadable occluded screws / unfair hidden colors force uninstalls. | Tight buffers require honest visual look-ahead. |
| **Monetization** | *Candy Crush* move limits; \$14.99 cozy indies. | F2P lives inside *Peggle Blast* (52 Metascore) ([Metacritic, 2026a](https://www.metacritic.com/game/peggle-blast/)). | Paywalls poison celebratory-randomness brands. |
| **IAA Cadence** | *Block Blast!* hits 70M DAU via round-end ads. | 30s mid-flow interstitials trigger uninstalls. | Ads scale only at natural exhale points. |
| **Cozy Loops** | *Dorfromantik* quests & *Daily Tidy* stars. | Goal-less sandboxes bore strategy critics ([Wikipedia, 2026d](https://en.wikipedia.org/wiki/Dorfromantik)). | Cozy games still benefit from *optional* micro-goals. |

---

## 8. Constraint-Satisfaction Unique-Solution & Daily-Scarcity Grammars

While Chapters 1–2 originally emphasized falling-piece, swap-match, and ballistic action-puzzles, the **2021–2026 daily ritual surge**—built directly atop *Sudoku* (1892/1979/1984/2004), *Nonograms* (1987), *Shikaku* (1989), and *Hexcells* (2013)—represents a distinct, rigorously formalizable family governed by **Constraint-Satisfaction Problem (CSP) generation** and **deliberate daily scarcity** (deep-dived in [Case Study 18](./21_nyt_games_wordle_connections_pips.md), [Case Study 19](./22_linkedin_games_queens_tango_zip.md), and [Chapter 15](./35_daily_ritual_logic_grids_and_word_suites.md)).

### 8.1 Core CSP Structural Archetypes
Unlike arcade action-puzzles that manage streaming entropy, CSP puzzles publish a **static, complete initial state guaranteed to possess a single logically deducible solution**—zero guessing required:
- **Latin-Square & Region Placement (*Sudoku*, *Queens*, *Tango*, *Mini Sudoku*):** Players assign symbols so no row, column, or sub-region violates uniqueness or adjacency rules. *LinkedIn*'s ***Queens*** (May 2024) merges N-Queens non-touching diagonal constraints with irregular color regions—yielding brisk 60-second puzzles tailored to commuter coffee breaks—while ***Tango*** (Oct 2024) adapts binary *Takuzu/Binairo* balancing (`=` / `×` edge clues) ([Wikipedia, 2026m](https://en.wikipedia.org/wiki/LinkedIn)).
- **Rectangular Area Partitioning (*Shikaku*, *Patches*):** Invented by Yoshinao Anpuku in *Nikoli* vol. 27 (1989), ***Shikaku*** requires partitioning a grid into non-overlapping rectangles such that each contains exactly one digit equal to its cell area ([Wikipedia, 2026n](https://en.wikipedia.org/wiki/Shikaku)). Determining whether an arbitrary *Shikaku* instance has a valid solution is **NP-complete**—yet local factoring primes (`9`, `3`, `2`, `1`) yields intuitive human deduction chains.

![Nikoli 6x6 Shikaku logic grid showing partial black and grey rectangular partition borders around numbered area clues](../screenshots/shikaku_wiki_04.png)
*6×6 **Shikaku** (*Divide by Box*) diagram illustrating region-partitioning CSP notation. Thick black and grey divider segments begin carving rectangles around single-area clues (`9`, `2`, `4`, `3`, `3`, `3`, `2`, `3`, `1`, `4`, `2`) anchored by corner circle vertices—forcing every cell inside the grid to belong to one exact orthogonal box.*

- **Hamiltonian Waypoint Paths (*Zip*):** Players drag a single non-crossing path visiting **100% of grid cells** in strict numeric waypoint order (`1 → 2 → 3 ...`), blending *Flow Free*'s full-coverage constraint with sequence routing ([LinkedIn News, 2025](https://news.linkedin.com/topic/middle-east)).
- **Domino Region CSP (*Pips*):** Launched by *NYT Games* on August 18, 2025 as its first original logic game, *Pips* requires tiling a shaped board with a fixed inventory of dominoes so shaded regions satisfy equality, inequality (`<`, `>`), or exact pip-sum constraints ([Wikipedia, 2026l](https://en.wikipedia.org/wiki/The_New_York_Times_Games); [arXiv, 2025](https://arxiv.org/html/2509.10846v1)).
- **Zero-Guess Hexagonal Deduction (*Hexcells*):** Matthew Brown's ambient trilogy (*Hexcells*, *Plus*, *Infinite*, 2013–2014) rehabilitated *Minesweeper* by guaranteeing **100% pure deductive solvability** via three orthogonal clue channels: adjacent mine counts, line-axis counts (`4`, `5`, `6`, `7`), and contiguity brackets (`{n}` contiguous, `-n-` non-contiguous) ([Kotaku, 2026](https://kotaku.com/hexcells-logic-puzzle-game-matthew-brown-best-ever-steam-2000717605)).

![Hexcells level 6-4 ambient hexagonal deduction grid showing blue cells, orange unknowns, black clue hexes, and axis counts](../screenshots/hexcells_02.jpg)
*Steam capture of **Hexcells** (`6-4`, `REMAINING: 97`, `MISTAKES: 0`). Orange tiles await deduction; revealed blue hexes mark mines; dark clue hexes display adjacent totals (`0`) alongside bracketed contiguity modifiers (`{5}`, `{4}`, `{3}`, `{2}` for contiguous runs; `-2-`, `-3-` for separated clusters). Perimeter digits (`4`, `5`, `6`, `7`, `8`, `3`, `{2}`, `{3}`) project line constraints across diagonal and vertical axes—eliminating Minesweeper's infamous 50/50 guessing failures.*

- **Semantic Clustering & Editorial Deduction (*Connections*, *Pinpoint*, *Strands*):** *Connections* (June 2023) asks solvers to partition 16 words into four hidden categories with **four allowable mistakes**—deliberately seeding homonyms and red herrings so difficulty scales across Yellow → Green → Blue → Purple tiers ([Wikipedia, 2026l](https://en.wikipedia.org/wiki/The_New_York_Times_Games)). Because human polysemy replaces formal math, editorial curation (not SAT solvers) guards fairness.

### 8.2 Daily Scarcity & Spoiler-Free Share Loops
Across *Wordle*, *NYT Games*, *LinkedIn Games*, and *Puzzmo*, **Layer 5 (Session Contract) inverts F2P engagement orthodoxy**. Rather than maximizing session minutes via endless stamina funnels, daily puzzles enforce **artificial scarcity (1 shared seed per 24 hours)** plus a **lossless social artifact**:
- **Universal Shared Seed:** Every player worldwide solves the exact same board on date `D`, transforming isolated cognition into synchronous office/family conversation.
- **Spoiler-Free Emoji Telemetry:** Color-coded Unicode grids (grey/yellow/green in *Wordle*; four category colors in *Connections*; elapsed clock + percentile/rank in *LinkedIn*) signal competence, luck, and drama *without leaking the answer*, generating zero-CAC organic acquisition.
- **Streak-Preserving Mercy:** *LinkedIn Games* softens daily attrition with **two streak freezes per week** ([Wikipedia, 2026m](https://en.wikipedia.org/wiki/LinkedIn)), whereas *NYT Games* converts habit equity into recurring multi-game subscriptions (**11B+ puzzles solved annually**, ~**\$69M** estimated mobile app gross spend in 2025, *Third-Party Estimate*) ([PocketGamer.biz, 2026](https://www.pocketgamer.biz/the-top-50-mobile-game-makers-of-2026/)).

---

## 9. Buffer-Slot (`N=5`–`7` Holding Tray), Spatial-Unblock & Conveyor-Queue Grammars

Between 2023 and 2026, mobile hybrid-casual games solved hyper-casual's shallow LTV ceiling by grafting **hard capacity bottlenecks** onto immediately readable physical toys (examined fully in [Case Study 20](./23_match_factory_color_block_jam_and_pixel_flow.md) and [Chapter 16](./36_sorting_jam_screw_tray_match_and_card_hybrids.md)). Unlike classic *Candy Crush* boards where every legal swap triggers immediate feedback, buffer-slot games split every move into **Extract → Store in Bounded Buffer → Clear/Match**.

1. **3D Pile & Tray-Match (`N=7` Holding Tray — *Match Factory!*):** Players pick scattered 3D household objects from a physics-jumbled bin into a **7-slot FIFO/auto-grouped dock**; any three identical items vanish immediately. Because the player controls selection order, difficulty shifts from *pattern spotting* to **occlusion parsing, memory, and dock saturation** under a countdown clock. Leaving 1–2 empty dock slots triggers visceral panic and lucrative `+1 Slot` / `Undo` / `Time` revive offers.
2. **Timed Directional Unblock Exits (*Color Block Jam*):** Colored polyomino blocks slide orthogonally inside a fenced board toward **color-matched perimeter doors** before a strict timer expires. Unlike untimed *Rush Hour* classics, pairing **spatial sliding locks + layered ice/chain obstacles + aggressive timers** converts cerebral path-planning into high-ARPU near-miss tension—propelling Rollic/Zynga's *Color Block Jam* to **\$107M estimated 2025 IAP** (*Third-Party Estimate*) ([Business of Apps, 2026](https://www.businessofapps.com/data/top-grossing-games/)).
3. **3D Layered Screw Extraction (*Screwdom*):** Removing colored screws releases overlapping acrylic/wood plates governed by gravity, routing screws either into **matching top-rail color toolboxes** or a tightly capped **`N=5` spare-hole buffer**. Because underlying screw colors remain partially hidden until plates detach, *Screwdom* marries ASMR haptic disassembly with sharp buffer-risk management (**\$75M estimated 2025 IAP**, *Third-Party Estimate*) ([Business of Apps, 2026](https://www.businessofapps.com/data/top-grossing-games/)).
4. **FIFO Conveyor Ammo-Shooter Queues (*Pixel Flow!*):** Loom Games' breakout hit (Aug 2025; **>\$1B Scopely deal valuation**, Feb 2026) places color-coded pixel voxel targets inside a central frame encircled by a **moving conveyor loop holding finite shooter slots**. Tapping a queued shooter deploys it onto the conveyor to fire down matching outer voxels until its ammo empties or it lands in a **limited waiting slot**—creating a **fully deterministic sequencing puzzle** with high-skill *"slinging"* capacity exploits ([AppSamurai, 2026](https://appsamurai.com/blog/pixel-flow-an-analysis-of-its-rapid-rise/); [Game Developer, 2026](https://www.gamedeveloper.com/business/scopely-acquires-majority-stake-in-pixel-flow-developer-loom-games)).
5. **Tube & Hex Stack Sorting (*Water Sort Puzzle*, *Hexa Sort*):** *Water Sort* (June 2020) uses **spare empty vials (`K=2`)** to execute pure LIFO stack permutations until every liquid tube is monochromatic ([Mobvista, 2020](https://www.mobvista.com/en/community/case/how-we-helped-water-sport-puzzle-land-on-the-top-5-free-games-chart-in-china)). *Hexa Sort* (2024) upgrades linear tubes into **2D hex adjacency auto-cascades**: placing a multicolored stack adjacent to matching top hexes triggers crisp domino-flip transfers that vanish at height 10 ([Cost Center, 2024](https://www.costcenter.net/post/the-hexa-sort-competitor-analysis)).

### 9.1 Adjacent Casual Evergreens (Cross-Reference)
Three durable neighboring grammars share significant retention DNA with casual puzzles and are referenced in Part II & Chapter 16:
- **TriPeaks Solitaire Streaks (*Solitaire Grand Harvest*, 2017):** Sequential `±1` rank card clearing replaces match-3 swaps with streak-multiplier combos and casino-scaling `+5 Cards` revives (**\$571M–\$600M+ estimated IAP**) ([Naavik, 2023](https://naavik.co/deep-dives/solitaire-grand-harvest-deconstruction/)).
- **Mahjong / 3-Tile Layering (*Vita Mahjong*, *Tile Busters*):** Multi-layer tile occlusion (*free-edge* accessibility) feeding directly into `N=7` tray-match games.
- **Cozy Spatial Packing & Domestic Organizing (*Unpacking*, 2021; *A Little to the Left*, 2022):** Zero-loss constraint satisfaction guided by *environmental storytelling* and real-world semantic rules (kitchen tools in drawers, books on shelves) rather than numeric clues ([Wikipedia, 2026o](https://en.wikipedia.org/wiki/Unpacking_(video_game))).

### 9.2 Comparative Matrix: Emerging 2021–2026 Grammars

| Grammar Family | Exemplars | Primary Layer-1 Seed | Bottleneck / Pinched Resource | Monetization Fit | Key Failure Mode |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Daily CSP Grids** | *Sudoku*, *Queens*, *Tango*, *Pips* | Unique-solution CSP | Time / 1-per-day scarcity | Subscription / B2B DAU habit | Guessing forced by bad generator |
| **Daily Semantic/Word** | *Wordle*, *Connections*, *Strands* | Editor-curated lexicon | `4`–`6` guesses / 1/day seed | Subscription funnel + viral shares | Obscure cultural trivia spikes |
| **3D Tray-Match** | *Match Factory!* | Weighted 3D object bin | `N=7` dock + countdown timer | IAP boosters + `+1 Slot` revives | Visual clutter / unfair occlusion |
| **Directional Unblock** | *Color Block Jam* | Handcrafted grid jam | Perimeter doors + level clock | Hybrid IAP + rewarded timer | Impossible-feeling late wall churn |
| **Screw Extraction** | *Screwdom* | Layered 3D plate rig | `N=5` spare holes + gravity | Hybrid IAP + hole-unlock ads | Opaque hidden-layer RNG anger |
| **Conveyor Queue** | *Pixel Flow!* | Deterministic pixel art | Conveyor slots + ammo count | Blended ~60/40 IAP+IAA | Clone saturation / late complexity |
| **Stack / Tube Sort** | *Water Sort*, *Hexa Sort* | Solvable shuffled stacks | Empty vials (`K=2`) / hex space | IAA + rewarded extra tube/hammer | Monotonous visual repetition |

---

## References

- [AppSamurai (2026) — *Pixel Flow*: An Analysis of Its Rapid Rise](https://appsamurai.com/blog/pixel-flow-an-analysis-of-its-rapid-rise/)
- [arXiv (2025) — Man, these New York Times games are hard! A Computational Complexity Study](https://arxiv.org/html/2509.10846v1)
- [Block Blast Official (2026) — Reinforces Its Position Among the Free Mobile Games (70M DAU / 300M MAU)](https://www.blockblast.com/news/reinforces-free-mobile-games)
- [Business of Apps (2026) — Top Grossing Hypercasual & Puzzle Games 2025](https://www.businessofapps.com/data/top-grossing-games/)
- [Cost Center (2024) — The *Hexa Sort* Competitor Analysis](https://www.costcenter.net/post/the-hexa-sort-competitor-analysis)
- [Game Developer (2009) — Casual Game Design: PopCap's Jason Kapalka and *Bejeweled Twist*](https://www.gamedeveloper.com/design/casual-game-design-popcap-s-jason-kapalka-and-i-bejeweled-twist-i-)
- [Game Developer (2026) — Scopely Acquires Majority Stake in *Pixel Flow!* Developer Loom Games](https://www.gamedeveloper.com/business/scopely-acquires-majority-stake-in-pixel-flow-developer-loom-games)
- [Hard Drop Wiki (2017) — Random Generator (7-Bag)](https://harddrop.com/wiki/Random_Generator)
- [Hard Drop Wiki (2024) — Tetris Guideline](https://harddrop.com/wiki/Tetris_Guideline)
- [Kotaku (2026) — After 12 Years, *Hexcells* Is Still The Best Logic Puzzle Game Ever Made](https://kotaku.com/hexcells-logic-puzzle-game-matthew-brown-best-ever-steam-2000717605)
- [LepsLair (2026) — *Picross* Franchise Overview & Rewind Feature](https://lepslair.com/franchise/picross)
- [LinkedIn News (2025) — *Tango*, *Zip* & *Mini Sudoku* Launch Announcements](https://news.linkedin.com/topic/middle-east)
- [Metacritic (2026a) — *Peggle Blast* Reviews](https://www.metacritic.com/game/peggle-blast/)
- [Metacritic (2026b) — *Peglin* Reviews](https://www.metacritic.com/game/peglin/)
- [Metacritic (2026c) — *Drop Duchy: Complete Edition* Critic Reviews](https://www.metacritic.com/game/drop-duchy-complete-edition/)
- [Mobvista (2020) — *Water Sort Puzzle* Case Study](https://www.mobvista.com/en/community/case/how-we-helped-water-sport-puzzle-land-on-the-top-5-free-games-chart-in-china)
- [Naavik (2023) — *Solitaire Grand Harvest*: A Puzzle Game with a Casino Economy](https://naavik.co/deep-dives/solitaire-grand-harvest-deconstruction/)
- [Play Magical Drop (2026) — *Magical Drop III* Strategy Basics](https://www.playmagicaldrop.com/basic-strategy)
- [PocketGamer.biz (2026) — Top 50 Mobile Game Makers of 2026 (*NYT Games*)](https://www.pocketgamer.biz/the-top-50-mobile-game-makers-of-2026/)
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
- [Wikipedia (2026l) — *The New York Times Games*](https://en.wikipedia.org/wiki/The_New_York_Times_Games)
- [Wikipedia (2026m) — *LinkedIn* (Games Section)](https://en.wikipedia.org/wiki/LinkedIn)
- [Wikipedia (2026n) — *Shikaku*](https://en.wikipedia.org/wiki/Shikaku)
- [Wikipedia (2026o) — *Unpacking*](https://en.wikipedia.org/wiki/Unpacking_(video_game))

[← Topic Index](../README.md) | [← Previous](./01_history_of_genre.md) | [Next →](./03_critical_game_compendium.md)
