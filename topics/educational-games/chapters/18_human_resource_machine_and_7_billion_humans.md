[← Topic Index](../README.md) | [← Previous](./17_rocksmith_2014.md) | [Next →](./19_assassins_creed_discovery_tour.md)

# Case Study 15: Human Resource Machine (2015) & 7 Billion Humans (2018)

> **Thesis Statement:** Across a three-year diptych built by a **three-person team**—Tomorrow Corporation (**Kyle Gabler**, **Allan Blomquist**, and **Kyle Gray**)—**Human Resource Machine** (2015) and **7 Billion Humans** (2018) transformed two of the most intimidating topics in undergraduate computer science (**single-accumulator assembly language** and **parallel SIMD/multi-agent programming**) into tactile, darkly comedic office-satire puzzle games. By replacing text-editor syntax errors with drag-and-drop **inbox/outbox conveyors, physical floor RAM, hand-drawn doodle comments, time-reversible step debugging**, and **dual Size-vs.-Speed optimization challenges**, they proved that computational thinking scales seamlessly from **9-year-old beginners to senior systems engineers**—while exposing exactly where unguided difficulty cliffs and concurrency chaos lose mainstream learners.

---

## 1. Metadata & Critical Dossier

| Attribute | *Human Resource Machine* (2015) | *7 Billion Humans* (2018) |
| :--- | :--- | :--- |
| **Developer & Publisher** | **Tomorrow Corporation** (Experimental Gameplay Group co-published iOS) | **Tomorrow Corporation** (self-published) |
| **Core Team (3 Founders)** | **Design/Art:** Kyle Gabler & Kyle Gray · **Programming:** Allan Blomquist · **Music:** Kyle Gabler ([Wikipedia — HRM, 2026](https://en.wikipedia.org/wiki/Human_Resource_Machine)) | Same core trio (met at CMU Entertainment Technology Center; alumni of EA, *World of Goo*, *Little Inferno*) ([Wikipedia — Tomorrow Corp, 2026](https://en.wikipedia.org/wiki/Tomorrow_Corporation)) |
| **Production Scope** | Built in just **9 months** (vs. 2–3 years for *Little Inferno*) ([Tomorrow Corp Blog, 2015](https://tomorrowcorporation.com/posts/tag/human-resource-machine/page/6)) | Expanded campaign & bespoke parallel language released **~34 months** after *HRM* |
| **Release Dates** | **Win/OS X:** Oct 15, 2015 · **Wii U:** Oct 29 (NA) / Dec 3, 2015 (EU) · **Linux:** Mar 30, 2016 · **iOS:** Jun 1, 2016 · **Android:** Dec 1, 2016 · **Switch:** Mar 16 (NA) / Mar 23, 2017 (PAL) | **Win/macOS/Linux:** Aug 23, 2018 · **Switch:** Oct 25, 2018 · **iOS:** Dec 6, 2018 · **Android:** Jul 2021 (Wikipedia lists Jul 1; studio blog announced Jul 15) ([Wikipedia — 7BH, 2026](https://en.wikipedia.org/wiki/7_Billion_Humans); [TC Blog, 2021](https://tomorrowcorporation.com/page/8)) |
| **MSRP & Distribution** | **\$14.99 USD** (Steam/GOG/Switch; frequent −67% sales to \$4.94; bundled with *7BH* & soundtracks) ([Steam, 2026](https://store.steampowered.com/app/375820/Human_Resource_Machine/)) | **\$14.99 USD** (Steam/Switch; mobile lower-priced premium port) ([Steam, 2026](https://store.steampowered.com/app/792100/7_Billion_Humans/)) |
| **CS Architecture / Paradigm** | **Harvard-architecture, single-accumulator assembly** (1 worker, 11 opcodes, direct & `[indirect]` pointer addressing; inspired by **Little Man Computer**) | **SPMD / multi-agent parallel programming** (many simultaneous workers executing **one shared program** with independent instruction pointers, local registers `mem1`–`mem4`, spatial queries, and `tell`/`listenFor` messaging) |
| **Campaign Structure** | **42 numbered entries:** **36 playable puzzles** across 41 corporate "Years" + **5 coffee-break cutscenes** + Year 42 ending ([Steam Guide, 2017](https://steamcommunity.com/sharedfiles/filedetails/?id=1249677160)) | **68 numbered Years** featuring **60+ playable parallel puzzles** plus satirical cutscenes and optional advanced floors ([Steam Guide, 2018](https://steamcommunity.com/sharedfiles/filedetails/?id=1492607776)) |
| **Anti-Overfitting Verification** | Randomized secondary inbox test suites trigger supervisor rejection if hardcoded | **25 randomized post-clear simulations** stress-test edge cases (cube values, layouts, race timings) ([Wikipedia — 7BH, 2026](https://en.wikipedia.org/wiki/7_Billion_Humans)) |
| **Critical Reception** | **Metacritic:** **iOS 86/100** · **PC 78/100** · **Switch 77/100** · **Wii U 72/100** · TouchArcade **5/5**, Gamezebo **4.5/5**, NWR **8/10**, PC Gamer **75%**, Nintendo Life **7/10**, Destructoid **6/10** | **Metacritic:** **Switch 77/100** · Pocket Gamer **4.5/5**, Nintendo World Report **8.5/10**, *Stuff* **5/5**, 4Players **79%** ([Wikipedia — 7BH, 2026](https://en.wikipedia.org/wiki/7_Billion_Humans)) |
| **User Sentiment & Market Signal** | **Steam:** Very Positive (**93% of 1,475 English reviews**; 3,304+ total reviews) · *Third-party estimate (Steam Revenue Calculator):* **~118.9K Steam copies** *(note: non-authoritative estimate, excludes iOS/Switch/Wii U/GOG/Android)* ([Steam Rev Calc, 2026](https://steam-revenue-calculator.com/app/375820/human-resource-machine)) | **Steam:** Very Positive — praised for humor & clever parallel puzzles; minor critiques cite steeper solo-learning curve and mobile drag-drop fiddliness ([Pocket Gamer, 2018](https://www.pocketgamer.com/7-billion-humans/review/)) |

In his June 2015 *Game Developer* interview, co-founder **Kyle Gabler** situated *Human Resource Machine* squarely inside Tomorrow Corporation's thesis of "gamifying real-life things": *World of Goo* (co-developed under 2D Boy) turned Hooke's law into joyful structural engineering; *Little Inferno* interrogated the value of time; and *HRM* asked whether **a computer inside a computer** could become approachable enough that *"beginners and non-programmers [who] get really scared of the idea of programming"* would laugh their way into writing selection sort ([Game Developer, 2015](https://www.gamedeveloper.com/design/why-a-i-world-of-goo-i-dev-made-a-puzzle-game-about-programming-humans)). Three years later, *7 Billion Humans* flipped the corporate satire: robots had automated away the original office, leaving humanity begging for busywork—creating a narrative excuse to staff an entire floor with **dozens of simultaneous workers** executing your single shared script, which Gabler likened to *"little threads or separate processes in a parallel computer"* and the enchanted brooms in Disney's *Fantasia* ([Game Developer, 2018](https://www.gamedeveloper.com/design/catching-up-with-indie-studio-tomorrow-corporation)).

---

## 2. Walkthrough Video & Re-Read Primary Source Corpus

This comparative case study draws on oEmbed-verified full walkthroughs, developer interviews, complete floor-by-floor community optimization archives, official Steam listings, and press reviews:

| Source Type | Title / Reference | Author / Publisher | Role in Analysis |
| :--- | :--- | :--- | :--- |
| **YouTube Longplay (oEmbed Verified)** | *Human Resource Machine - Full Walkthrough - All Solutions* | Водолейка ([5nI-41lL-Fw](https://www.youtube.com/watch?v=5nI-41lL-Fw)) | End-to-end 41-year puzzle flow, command unlocks & cutscene rhythm |
| **YouTube Longplay (oEmbed Verified)** | *Human Resource Machine - Full Walkthrough (Silent, 4K 60FPS)* | MacoPlay ([muVyY5sTXts](https://www.youtube.com/watch?v=muVyY5sTXts)) | High-resolution inspection of UI animations, floor RAM & execution scrubbing |
| **YouTube Level Study (oEmbed Verified)** | *Human Resource Machine Walkthrough - Level 8 - Tripler Room* | Super Cool Dave's Walkthroughs ([9msXrgv_4To](https://www.youtube.com/watch?v=9msXrgv_4To)) | Exact `6 size / 24 speed` verification matching Screenshot `01` |
| **YouTube Longplay (oEmbed Verified)** | *7 Billion Humans (Switch) - Full Game Longplay* | Gaming Exhibit ([CVhfCN-IJZM](https://www.youtube.com/watch?v=CVhfCN-IJZM)) | Full campaign pacing, worker divergence & Switch UI layout |
| **YouTube Gameplay (oEmbed Verified)** | *7 Billion Humans Gameplay (No Commentary)* | No Commentary Casual Gaming ([h5Jl4t4qGVU](https://www.youtube.com/watch?v=h5Jl4t4qGVU)) | Live gutter instruction-pointer icons, `forEachDir`, and race-condition debugging |
| **Developer Interviews** | *Why a World of Goo dev made a puzzle game...* & *Catching up with... Tomorrow Corporation* | *Game Developer* ([2015](https://www.gamedeveloper.com/design/why-a-i-world-of-goo-i-dev-made-a-puzzle-game-about-programming-humans), [2018](https://www.gamedeveloper.com/design/catching-up-with-indie-studio-tomorrow-corporation)) | Design pillars, non-programmer intimidation, *Fantasia* parallelism metaphor, Dumont hardware CPU |
| **Studio Primary Blog** | *Questions about the Machine* & *HRM Tag Archive* | Tomorrow Corporation ([2015 Q&A](https://tomorrowcorporation.com/posts/questions-about-the-machine), [Archive](https://tomorrowcorporation.com/posts/tag/human-resource-machine/page/6)) | 9-month dev cycle, intentional "non-programmer solvable main / hard optional" design |
| **Encyclopedia & History** | *Human Resource Machine*, *7 Billion Humans*, *Tomorrow Corporation*, & *Little Man Computer* | Wikipedia ([HRM](https://en.wikipedia.org/wiki/Human_Resource_Machine), [7BH](https://en.wikipedia.org/wiki/7_Billion_Humans), [TC](https://en.wikipedia.org/wiki/Tomorrow_Corporation), [LMC](https://en.wikipedia.org/wiki/Little_Man_Computer)) | Platforms, dates, 25 randomized test cases, LMC conceptual lineage |
| **Complete Floor & Opcode Guides** | *Hints, Tips, and Solutions* & *Optimized Solutions (HRM / 7BH)* | Steam Community ([HRM Hints](https://steamcommunity.com/sharedfiles/filedetails/?id=1249677160), [HRM Opt](https://steamcommunity.com/sharedfiles/filedetails/?id=550015574), [7BH Opt](https://steamcommunity.com/sharedfiles/filedetails/?id=1492607776)) | Exact Year 1–42 (*HRM*) & Year 1–68 (*7BH*) names, opcodes, & Size/Speed pars |
| **GitHub Open-Source Archives** | *hrm-solutions*, *7bh*, & *human_resource_machine* emulator | Community ([atesgoral](https://atesgoral.github.io/hrm-solutions/), [clandrew](https://github.com/clandrew/7bh), [dbrady](https://github.com/dbrady/human_resource_machine)) | Exact plain-text clipboard format, error-message specs, & pareto trade-off tables |
| **Critical Press Reviews** | *Can Videogames Teach You Programming?*, *7BH Launch Preview*, *HRM/7BH Reviews* | RPS ([2015](https://www.rockpapershotgun.com/human-resource-machine-released), [2016](https://www.rockpapershotgun.com/can-video-games-teach-you-programming)), PC Gamer ([2018](https://www.pcgamer.com/world-of-goo-devs-new-game-launches-next-week/)), Nintendo Life ([HRM](https://www.nintendolife.com/reviews/switch-eshop/human_resource_machine), [7BH](https://www.nintendolife.com/reviews/switch-eshop/7_billion_humans)), Pocket Gamer ([7BH](https://www.pocketgamer.com/7-billion-humans/review/)) | Critical reception, pedagogy vs. abstraction caveats, mobile UX ergonomics |
| **Algorithmic Walkthroughs** | *Tripler Room*, *Countdown*, *Digit Exploder*, *Sorting Floor* | GameFAQs ([Tripler](https://gamefaqs.gamespot.com/iphone/191100-human-resource-machine/faqs/74788/tripler-room), [Countdown](https://gamefaqs.gamespot.com/iphone/191100-human-resource-machine/faqs/74788/countdown), [Digit](https://gamefaqs.gamespot.com/iphone/191100-human-resource-machine/faqs/74788/digit-exploder), [Sort](https://gamefaqs.gamespot.com/iphone/191100-human-resource-machine/faqs/74788/sorting-floor)) | Step-by-step code walkthroughs and exact Size/Speed challenge thresholds |

---

## 3. Macro-Structure, Learning Loop & Progression Topology

Both games map an **elevator-ascent corporate career** onto an escalating **computer-science curriculum**: each playable floor is called a **"Year,"** interspersed with bleakly funny cutscenes showing automation gradually replacing human workers. Crucially, both titles separate **completion** (passing correctness tests to advance up the skyscraper) from **mastery** (beating two independent, often mutually exclusive **Size** and **Speed** optimization badges—the green/blue/orange elevator floor lights).

```mermaid
flowchart TD
    A["Elevator Floor Briefing (Sassy Supervisor Prompt)"] --> B["Assemble Visual Drag-and-Drop Script"]
    B --> C["Execute Simulation (Speed Slider / Step Forward & Back)"]
    C --> D{"Primary Input Passes?"}
    D -- "Error / Wrong Output" --> E["Immediate Halt + Supervisor Callout"]
    E --> F["Step Backward Through Execution State to Debug"]
    F --> B
    D -- "Pass" --> G{"Randomized Edge-Case Suite"}
    G -- "Fails Case (e.g., 25 Random Runs in 7BH)" --> H["Replay Failing Seed So Learner Sees Exact Bug"]
    H --> B
    G -- "All Pass" --> I["Award Dual Optimization Telemetry"]
    I --> J["Size Badge (Command Count <= Par)"]
    I --> K["Speed Badge (Cycles / Seconds <= Par)"]
    J --> L["Optional: Loop-Tight Refactoring"]
    K --> M["Optional: Loop Unrolling / Parallel Shortcut"]
```

### Architectural Leap: Single-Worker *HRM* vs. Parallel Multi-Agent *7BH*

```mermaid
flowchart LR
    subgraph HRM["Human Resource Machine (2015) — Single-Core Assembly"]
        IN["INBOX Conveyor"] --> W1["1 Worker (Accumulator Register)"]
        W1 <--> RAM["Floor Tiles (Shared RAM + Pointers [addr])"]
        W1 --> OUT["OUTBOX Conveyor"]
        CODE1["1 Sequential Instruction Pointer (goto / JUMPZ / JUMPN)"] -.-> W1
    end
    subgraph BH7["7 Billion Humans (2018) — SPMD Parallel Office Grid"]
        CODE2["1 Shared Script (if / else / forEachDir / tell / listenFor)"] -. "IP #1" .-> A1["Worker A (mem1..4)"]
        CODE2 -. "IP #2" .-> A2["Worker B (mem1..4)"]
        CODE2 -. "IP #N" .-> AN["Worker N (mem1..4)"]
        A1 <--> GRID["2D Spatial Grid (Datacubes, Holes, Shredders, Printers)"]
        A2 <--> GRID
        AN <--> GRID
        A1 -- "tell / listenFor" --> A2
    end
```

That shift from **temporal data streams** (*HRM*) to **spatial multi-agent grids** (*7BH*) dramatically changes how players think. In *HRM*, your single worker walks back and forth executing pure von Neumann/Harvard fetch-decode-execute cycles (so faithful to real hardware that enthusiast **Alexandre Dumont** built a **physical CPU modeled on *HRM***, highlighted by Gabler in 2018!) ([Game Developer, 2018](https://www.gamedeveloper.com/design/catching-up-with-indie-studio-tomorrow-corporation)). In *7BH*, there is **no single inbox/outbox conveyor**: workers wake up on a 2D office floor scattered with datacubes, void pits, printers, shredders, and buttons, and **execute the same program concurrently**—meaning a bug might work on 19 workers and send worker #20 plunging into a pit!

---

## 4. Spatial / Interface Atlas, Cognitive Load & Readability Analysis

Both games share Tomorrow Corporation's unmistakable **minimalist split-screen IDE**: the **left ~65–70%** displays the diegetic physical room (state space + executing entities), and the **right ~30–35%** hosts a warm tan clipboard **code editor** paired with a bottom transport bar.

| Visual / UI Element | *Human Resource Machine* | *7 Billion Humans* | Cognitive Load Impact |
| :--- | :--- | :--- | :--- |
| **Diegetic Data State** | Bright lime-green numbered/lettered boxes on left `IN` conveyor, floor RAM tiles (`0`, `1`, `2`...), and right `OUT` conveyor | Datacubes scattered across checkered 2D grid tiles with pit holes, printers, and shredders | **Zero abstract mental state:** every variable value is physically visible at all times—replacing print-statement debugging |
| **Instruction Color Coding** | Green (`inbox`/`outbox`), Red/Salmon (`copyto`/`copyfrom`), Orange (`add`/`sub`/`bump`), Blue (`jump`/`jumpz`/`jumpn`) | Blue (`if`/`else`/`forEachDir`/`jump`), Green (`step`/`pickUp`/`drop`), Red/Orange (`mem = set`/`calc`/`nearest`) | Allows instant visual scanning of **control flow vs. mutation vs. I/O** without reading keywords |
| **Control-Flow Arc Arrows** | Curved blue arcs on the right margin connect `jump` blocks back to target labels | Indented structured blocks (`if ... end`, `forEachDir ... endfor`) *plus* curved `jump` arcs | Visually bridges **unstructured assembly spaghetti** (*HRM*) and **structured imperative programming** (*7BH*) |
| **Active Execution Pointer(s)** | **One** large bright-green triangle slides down the left gutter of the code list | **Clustered miniature worker-head portraits** track *every* worker's independent line number simultaneously! | **Genius concurrency UI:** lets players instantly spot **thread divergence, deadlocks, and stalled `listenFor` barriers** |
| **Transport & Time-Travel Bar** | Stop, **Step Backward**, Play/Pause, **Step Forward**, Speed Slider (`1x` to blazing fast) | Stop, Pause/Play, Step Forward, Speed Slider (no universal reverse on chaotic RNG grids; inspect single worker) | Time-reversible stepping in *HRM* eliminates fear of runtime crashes and clarifies pointer math visually |
| **Hand-Drawn Comments & Labels** | Players can doodle custom pictures/names directly onto **RAM floor tiles** (e.g., `zero`, `min`) and inline code comments | Inline **yellow-backed doodle comments** (famously introduced with a cat drawing!) | **Playful variable-naming pedagogy** without forcing typing friction on Switch or tablet touchscreens |

---

## 5. Mechanics, Tool / Problem-Set Roster & Scaffolding Ledger

### 5.1 *Human Resource Machine* — Complete 11-Command ISA

Every single puzzle in *HRM*—all the way through prime factorization and sorting zero-terminated strings—is solved using **only eleven instructions** introduced progressively across the campaign ([RPS, 2015](https://www.rockpapershotgun.com/human-resource-machine-released); [GitHub — dbrady](https://github.com/dbrady/human_resource_machine)):

| # | Visual Command | Text Export | Operands | Hardware / CS Analog | Key Error / Edge Case |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | `->inbox` | `INBOX` | — | Input stream read (`stdin`) | Overwrites hand register; terminates cleanly when empty |
| 2 | `outbox->` | `OUTBOX` | — | Output stream write (`stdout`) | Halts with supervisor error if output doesn't match spec |
| 3 | `copyfrom` | `COPYFROM` | `addr` or `[addr]` | Load from RAM (direct / **pointer**) | Crashes on empty tile or out-of-bounds pointer |
| 4 | `copyto` | `COPYTO` | `addr` or `[addr]` | Store to RAM (keeps copy in hand) | Crashes if hand register is empty |
| 5 | `add` | `ADD` | `addr` or `[addr]` | Accumulator addition | Value cap `±999` (overflow triggers achievement/error); cannot add letters |
| 6 | `sub` | `SUB` | `addr` or `[addr]` | Accumulator subtraction | Used for **all equality/inequality comparisons** & ASCII letter deltas |
| 7 | `bump+` | `BUMPUP` | `addr` or `[addr]` | Pre-increment + load (`++mem[i]`) | Mutates floor tile *and* copies result into worker hands |
| 8 | `bump-` | `BUMPDN` | `addr` or `[addr]` | Pre-decrement + load (`--mem[i]`) | Core loop-counter decrementer |
| 9 | `jump` | `JUMP` | label | Unconditional branch (`goto`) | Only way to build loops (no `for`/`while`!) |
| 10 | `jump if zero` | `JUMPZ` | label | Branch if accumulator == 0 | Crashes if hands are empty |
| 11 | `jump if negative` | `JUMPN` | label | Branch if accumulator < 0 | Combined with `SUB` to synthesize `<`, `>`, `<=`, `>=` |

*(Non-executable aids: custom jump labels, hand-drawn floor variable labels, inline comment doodles, clipboard plain-text copy/paste import/export, and the boss's **"Tell me more!"** hint dialogue.)*

### 5.2 *7 Billion Humans* — Bespoke Parallel Instruction Families

Rather than repeating *HRM*'s single-accumulator constraint, *7BH* ships a bespoke **structured multi-agent language** ([Steam Guide — 7BH](https://steamcommunity.com/sharedfiles/filedetails/?id=1492607776); [GitHub — clandrew](https://github.com/clandrew/7bh)):

- **Spatial Movement & Manipulation:** `step` (single cardinal/diagonal, multi-direction random walk like `nw,w,sw,n,s,ne,e,se`, or direction stored in memory), `pickUp`, `drop`, `takeFrom` (from printers/neighbors), `giveTo` (to shredders/neighbors), `write` (overwrite a held datacube's numeric value!).
- **Local Memory & Arithmetic:** Four per-worker registers **`mem1`–`mem4`** supporting `set` (assign direction, entity, or constant) and **`calc`** (`+`, `-`, `x`, `/` — notably lifting *HRM*'s infamous ban on multiplication/division!).
- **Spatial Perception & Iteration:** **`nearest`** (`datacube`, `hole`, `shredder`, `printer`, `worker`) returns a compass vector toward the closest matching object; **`forEachDir ... endfor`** iterates over any subset of the 8 surrounding Moore-neighborhood tiles (`nw,w,sw,n,s,ne,e,se`)—enabling cellular-automata gradient descent and local maxima checks (as seen in Screenshot `seven_billion_humans_02.jpg`).
- **Structured Control Flow:** `if`/`else`/`endif` with compound boolean logic (**`and`** / **`or`**), `jump` loops, and **`end`** (halt worker execution).
- **Inter-Worker Synchronization & Concurrency:** **`tell`** (directional or `everyone` broadcast message) and **`listenFor`** (blocking wait until message arrives)—directly modeling **mutex locks, message passing, producer-consumer pipelines, and deadlock risk**!
- **Explicit Onboarding Upgrades Over *HRM*:** *PC Gamer* highlighted two deliberate accessibility concessions missing from *HRM*: **progressive built-in hints** and the ability to **skip frustrating puzzles** to stay unstuck ([PC Gamer, 2018](https://www.pcgamer.com/world-of-goo-devs-new-game-launches-next-week/)).

### 5.3 The Dual Size-vs.-Speed Optimization Trade-Off

Tomorrow Corporation's most enduring mechanical signature—carried across both games—is the **diametrically opposed pair of post-clear badges** ([atesgoral/hrm-solutions](https://atesgoral.github.io/hrm-solutions/); [Medium — 7BH Analysis, 2025](https://medium.com/gaming-is-good/7-billion-humans-the-most-accessible-way-to-learn-programming-logic-01e10f198205)):

| *HRM* Benchmark Year | Size Par (Commands) | Speed Par (Steps) | Classic Space-Time Trade-Off Learned by Discovery |
| :--- | :---: | :---: | :--- |
| **Year 2: *Busy Mail Room*** | `3` | `25` | Size uses `INBOX -> OUTBOX -> JUMP`; Speed **unrolls the loop** (`5`+ commands) to eliminate redundant `JUMP` cycles |
| **Year 8: *Tripler Room*** | `6` | `24` | Screenshot `01` achieves **exact dual par** (`6/24`) via `COPYTO 0 -> ADD 0 -> ADD 0`! |
| **Year 19: *Countdown*** | `10` | `82` | Speed duplicates positive/negative loops to test sign *once* per input instead of every iteration |
| **Year 20: *Multiplication Workshop*** | `15` | `109` | Size uses nested subtraction/addition (`14/138`); Speed **unrolls addition ladders** (`38/74`) |
| **Year 38: *Digit Exploder*** | `30` (approx. base) | Brutal unroll target | Subtracting `300`/`30` chunks before `100`/`10` mirrors real compiler strength-reduction! |
| **Year 41: *Sorting Floor*** | `34` | `714` | Teaches quadratic **Selection / Insertion Sort** tradeoffs in constrained pointer RAM (community records: `20/648` size or `446` speed!) |

Players learn **compiler optimization organically without reading a single line of Big-O theory**—discovering that **tight loops shrink code size while loop unrolling cuts execution cycles**, and that **two separate programs** are often required to claim both stars!

---

## 6. Curriculum-to-Mechanic Taxonomy & Quantitative Breakdown

| CS Concept / Curriculum Pillar | *HRM* (2015) Coverage | *7BH* (2018) Coverage | Integration Type |
| :--- | :---: | :---: | :--- |
| **Sequential I/O & Execution Order** | **5 / 5** (Years 1–4) | **4 / 5** (Years 2–4) | Intrinsic |
| **Variables & RAM Storage** | **5 / 5** (Direct floor tiles) | **5 / 5** (`mem1`–`mem4` + mutable cubes) | Intrinsic |
| **Conditionals & Branching** | **4 / 5** (`JUMPZ`/`JUMPN` only) | **5 / 5** (`if`/`else` + `and`/`or`) | Intrinsic |
| **Loops & Iteration** | **4 / 5** (Raw `JUMP` gotos) | **5 / 5** (`forEachDir` + `jump`) | Intrinsic |
| **Pointers / Indirect Addressing** | **5 / 5** (`[tile]` robot-arm syntax, Years 29–41) | **2 / 5** (Replaced by `nearest` vectors) | Intrinsic |
| **Arithmetic & Algorithmic Thinking** | **5 / 5** (No `MUL`/`DIV` — build from `ADD`/`SUB`!) | **4 / 5** (`calc` built in; focus shifts to spatial algorithms) | Intrinsic |
| **Concurrency, Locks & Message Passing** | **0 / 5** (Single worker) | **5 / 5** (`tell` / `listenFor`, deadlocks, race conditions) | Intrinsic |
| **Spatial Pathfinding & Cellular Automata** | **1 / 5** (1D conveyors only) | **5 / 5** (Gradient descent, neighbor sweeps) | Intrinsic |
| **Edge-Case Testing & Anti-Overfitting** | **4 / 5** (Hidden secondary inputs) | **5 / 5** (25 randomized post-clear test runs) | Intrinsic |
| **Optimization (Space-Time Trade-Offs)** | **5 / 5** (Size vs. Speed pars) | **5 / 5** (Lines vs. Seconds pars) | Intrinsic |
| **Modern High-Level Abstractions (Functions/Types/OOP)** | **0 / 5** (Deliberately omitted) | **1 / 5** (Structured `if`/`forEachDir` blocks only) | Absent |

---

## 7. Walkthrough-Grounded Stage-by-Stage / Signature-Systems Analysis

### 7.1 *Human Resource Machine* — Four-Act Escalation Across 41 Years

1. **Act I — I/O, Loops & Memory (`Years 1–10`, e.g., *Mail Room*, *Busy Mail Room*, *Copy Floor*, *Rainy Summer*, *Zero Exterminator*, *Tripler Room*):** Starting with literally two commands (`INBOX`/`OUTBOX` in Year 1), *HRM* adds `JUMP` (Year 2), read-only memory (Year 3), writable `COPYTO` (Year 4), `ADD` (Year 6), and conditional `JUMPZ` (Year 7). By **Year 8: *Tripler Room*** (captured verbatim in Screenshot `human_resource_machine_01.jpg`), players naturally discover register caching: read input, `copyto 0`, `add 0`, `add 0`, `outbox`, `jump`—hitting both the `6` Size and `24` Speed pars simultaneously ([Super Cool Dave Walkthrough](https://www.youtube.com/watch?v=9msXrgv_4To)).
2. **Act II — Branching & Derived Arithmetic (`Years 11–26`, e.g., *Sub Hallway*, *Maximization Room*, *Absolute Positivity*, *Countdown*, *Multiplication Workshop*, *Fibonacci Visitor*, *Mod Module*, *Small Divide*):** With only `SUB`, `JUMPZ`, and `JUMPN`, players must **invent multiplication, modulo, integer division, and Fibonacci sequences from scratch**. Here, Tomorrow Corporation's pacing creates its first major filter: *Year 20 (Multiplication Workshop)* and *Year 24 (Mod Module)* routinely stall non-programmers who have never decomposed a math verb into a counter loop.
3. **Act III — Pointers & Data Structures (`Years 28–37`, e.g., *Three Sort*, *Storage Floor*, *String Storage Floor*, *String Reverse*, *Duplicate Removal*, *Alphabetizer*, *Scavenger Chain*):** Introducing **bracketed indirect addressing (`[addr]`)** unlocks arrays, zero-terminated strings, and linked lists (*Year 37: Scavenger Chain* literally walks a pointer-linked chain on the office floor until hitting a negative terminator!) ([Steam Guide — HRM](https://steamcommunity.com/sharedfiles/filedetails/?id=1249677160)).
4. **Act IV — Algorithmic Capstones (`Years 38–41`):** *Digit Exploder* (base-10 extraction suppressing leading zeros), *Re-Coordinator* (1D index to 2D grid coordinates), *Prime Factory* (prime factorization), and ***Year 41: Sorting Floor*** (in-place or outbox sorting of variable-length strings)—followed by the chilling **Year 42 finale** acknowledging the player's own "obsolescence."

### 7.2 *7 Billion Humans* — Signature Parallel Milestones Across 68 Years

1. **Early Divergence (`Years 2–10`, e.g., *Welcome, New Employees*, *An Important Decision*, *Collation Station*, *Emergency Escapades*):** Teaches the central mental shift immediately—**one script, many starting states**. Workers begin scattered near different cubes or holes; a single `if e == datacube` splits the workforce left and right in lockstep.
2. **Resource Pipelines & Memory (`Years 16–38`, e.g., *Budget Brigade 1 & 2*, *Fill the Floor*, *Checkerboard Organization*, *Data Backup Day*, *Seek and Destroy 1–3*):** Introduces **printers, shredders, `giveTo`/`takeFrom` handoffs**, and `mem1`–`mem4` registers. *Budget Brigade 2* acts as a physical **producer-consumer router** moving values `< 50` left and `>= 50` right without deadlocking neighbors!
3. **Inter-Agent Synchronization & Concurrency (`Years 46–67`, e.g., *Automated Pleasantries*, *Identify Yourselves*, *Data Flowers*, *Local Maximums*, *Glory Hole*, *The Sorting Floor*, *Decimal Counter*, *Decimal Doubler*):** In **Year 47 (*Automated Pleasantries*)**, workers must chain `listenFor morning` -> `tell e morning` so greetings propagate cleanly west-to-east. In **Year 59 (*Glory Hole*, Screenshot `seven_billion_humans_02.jpg`)**, workers initialize `mem1 = set 99`, run `forEachDir` over all 8 neighbors comparing adjacent datacube distance-field values (`1` through `11`), and step downhill until reaching `1`, then jump to `nearest hole`! Finally, **Year 66 (*Decimal Counter*)** and **Year 67 (*Decimal Doubler*)** turn a row of office workers into a **literal parallel carry-ripple decimal adder/multiplier** passing carry bits to their western neighbor!

---

## 8. Design Post-Mortem — Peak Pedagogical-Ludic Brilliance vs. Worst Friction Point

### Peak Pedagogical-Ludic Brilliance: *Embodied Visualization of Invisible Execution State*

Both games erase the single biggest barrier preventing novices from grasping assembly and concurrency: **invisible memory and invisible thread timing**. When a beginner watches a wide-eyed office worker physically hold `-6`, walk to tile `0`, lift `-6 + -6` overhead, and stamp `21` onto an `OUT` conveyor (*HRM*), the abstract concept of an **ALU accumulator register** clicks in seconds. When *7 Billion Humans* pins **seven miniature worker portraits directly into the code editor's left gutter**, showing three workers stalled on line `05` while four already march down line `01`, it renders **SPMD branch divergence and race conditions** more intuitively than any university textbook diagram.

### Worst Friction Point: *Unguided Mid-Game Difficulty Cliffs & Debug Fatigue*

Multiple critics—including Destructoid's Laura Kate Dale (`6/10` on *HRM*) and *PC Gamer*'s Angus Morrison (`75%`)—pinpointed the exact flaw that keeps these masterpieces from mainstream adoption: **Tomorrow Corporation under-scaffolds major conceptual leaps** ([Wikipedia — HRM, 2026](https://en.wikipedia.org/wiki/Human_Resource_Machine); [Metacritic — HRM, 2026](https://www.metacritic.com/game/human-resource-machine/)).
- In *HRM*, the transition from single-pass branching to **nested loops, indirect pointers (`[addr]`), and division without a `DIV` opcode** left non-programmers feeling *"like an infant thrown into water and expected to swim straight away"* (Destructoid, 2015). Experienced programmers, meanwhile, sometimes bristled at tedious `goto`-only boilerplate in late floors.
- In *7BH*, adding **hints, skip buttons, and `calc`** softened early pain—yet **late-game non-determinism and random-walk speed hacks** (where `step nw,w,sw,ne,se` passes 25 randomized trials probabilistically!) occasionally reward trial-and-error patience over clean engineering, and mobile touchscreens suffer fiddly drag-and-drop reordering on 30-line scripts ([Pocket Gamer, 2018](https://www.pocketgamer.com/7-billion-humans/review/)).

---

## 9. Visual & UI Evidence

![Human Resource Machine Year 8 Tripler Room active execution](../screenshots/human_resource_machine_01.jpg)

*Figure 1 (`human_resource_machine_01.jpg` — Steam Store Asset, App ID 375820): Live execution inside **Year 8: Tripler Room**. The worker carries `-6` overhead with a floating **`-6 + -6`** addition graphic directly above floor RAM slot `0` (already holding `-6`). On the left **`IN->`** conveyor sit pending inputs `7` and `0`; on the right **`OUT->`** conveyor rests `21` (the completed output for `7 × 3`). The right-hand code clipboard displays the exact **6-instruction, 24-step dual-optimal solution** (`inbox`, `copyto 0`, `add 0` [highlighted active by the green gutter arrow], `add 0`, `outbox`, `jump` looping back via curved blue arc). Below sits the signature **time-reversible transport bar** (Stop, Step-Back, Play, Step-Forward, green speed slider).*

![Human Resource Machine coffee-break cutscene with three office workers](../screenshots/human_resource_machine_02.jpg)

*Figure 2 (`human_resource_machine_02.jpg` — Steam Store Asset, App ID 375820): One of **five coffee-break narrative cutscenes** (*Years 5, 15, 18, 27, 33*) pacing the 36 playable puzzles. Three stylized thin-limbed coworkers holding coffee mugs gather in a dim beige break room overlooking a hazy city skyline. Zero UI chrome appears here: Tomorrow Corporation deliberately uses **bleak corporate satire and surreal humor** as emotional recovery beats after brain-burning assembly puzzles, keeping the tone warmly human rather than sterile classroom drillware.*

![7 Billion Humans early parallel puzzle introducing hand-drawn cat comment doodles](../screenshots/seven_billion_humans_01.jpg)

*Figure 3 (`seven_billion_humans_01.jpg` — Steam Store Asset, App ID 792100): Early **7 Billion Humans** parallel floor introducing **`COMMENTS`** (yellow sticky banner: *"Use them to help organize your programs. Or draw pictures of cats!"*), illustrated directly by a **hand-drawn cat doodle** embedded between lines `03` and `04`. Seven workers execute the **same 8-line script concurrently**: **clustered miniature head icons** in the left code gutter reveal three workers still scanning for datacubes (`line 01`) while others carry numbered green cubes (`23`, `80`, `14`, `5`) downward toward the floor chasm (`line 05`!). This real-time multi-PC visualization turns abstract thread divergence into immediate spatial comedy.*

![7 Billion Humans Year 59 Glory Hole gradient-descent pathfinding puzzle](../screenshots/seven_billion_humans_02.jpg)

*Figure 4 (`seven_billion_humans_02.jpg` — Steam Store Asset, App ID 792100): Late-game **Year 59: Glory Hole** (*"Seek out the glory hole, and dive in."*), showcasing the full expressive power of *7BH*'s structured parallel language. Workers navigate a labyrinth ringed by pitch-black void pits covered in a **distance-field gradient** of numbered datacubes (`1` near the exit hole up to `11` on an isolated right wing). The 10-line program combines **`mem 1 = set 99`**, **`forEachDir [grid] as mem 2`**, a compound **`if ... and ...`** comparison, **`nearest [hole]`**, and an explicit **`end`** block—while multiple worker head badges cluster on lines `07` and `09`, visually illustrating parallel branch divergence as dust-puffing workers converge on the exit.*

---

## 10. B2C Senior PM Product Takeaways (Adopt Today vs. Retire / Modernize)

| Verdict | Practice / Design Pattern | Strategic Rationale for Modern B2C CS / Logic Games (2026+) |
| :--- | :--- | :--- |
| **Adopt Today** | **Dual Orthogonal Mastery Badges (Size vs. Speed)** | Separating **"it works!" completion** from optional, often conflicting **Size** and **Speed** optimization stars dramatically extends retention across mixed-skill Steam buyers without blocking beginners. |
| **Adopt Today** | **Embodied State + Gutter Thread-Pointer Visualization** | Showing every register, memory cell, and **per-agent instruction pointer** directly in the workspace eliminates 90% of novice debugging blindness. Always expose concurrency state spatially! |
| **Adopt Today** | **Anti-Overfitting Randomized Post-Clear Tests** | Silently running **25 randomized edge-case seeds** after a green check (and replaying the *exact* failing seed!) teaches real software-engineering rigor without a single lecture. |
| **Adopt Today** | **Plain-Text Clipboard Import/Export** | Letting players copy-paste visual block programs as clean human-readable ASCII fuels GitHub solution repos, Reddit optimization communities, and massive organic long-tail discovery at near-zero engineering cost. |
| **Adopt Today** | **Satirical Narrative Breathing Beats + Hand-Drawn Comments** | Pacing hard logic puzzles with short surreal cutscenes (*coffee breaks*) and playful doodles defuses "I'm not a coder" math anxiety far more effectively than glossy mascots. |
| **Retire / Modernize** | **Unguided Mid-Game Conceptual Cliffs** | Never jump from `ADD`/`JUMP` to `MOD`, pointers, or multi-thread locks without **optional micro-sandboxes, worked stepping hints, and skip tickets**. (*7BH* fixed *HRM*'s missing skip button—go one step further with interactive step-through hints!) |
| **Retire / Modernize** | **Fiddly Mobile Drag-and-Drop on Long Scripts** | Long 30-line vertical scripts strain phone screens. Add **collapsible sub-blocks, undo/redo stacks, multi-select drag, and landscape tablet-first layouts** for mobile ports. |
| **Retire / Modernize** | **Probabilistic Random-Walk Exploits in Automated Tests** | When random-direction movement (`step nw,w,sw...`) can stumble past 25 randomized trials, optimization leaderboards reward luck over algorithmic grace. Pair deterministic worst-case seeds with bounded step budgets. |

---

## 11. References & Primary Sources

1. Wikipedia (2026). *Human Resource Machine*. [https://en.wikipedia.org/wiki/Human_Resource_Machine](https://en.wikipedia.org/wiki/Human_Resource_Machine)
2. Wikipedia (2026). *7 Billion Humans*. [https://en.wikipedia.org/wiki/7_Billion_Humans](https://en.wikipedia.org/wiki/7_Billion_Humans)
3. Wikipedia (2026). *Tomorrow Corporation*. [https://en.wikipedia.org/wiki/Tomorrow_Corporation](https://en.wikipedia.org/wiki/Tomorrow_Corporation)
4. Wikipedia (2026). *Little Man Computer*. [https://en.wikipedia.org/wiki/Little_Man_Computer](https://en.wikipedia.org/wiki/Little_Man_Computer)
5. Valve / Steam Store (2026). *Human Resource Machine (App ID 375820)* & *7 Billion Humans (App ID 792100)*. [HRM](https://store.steampowered.com/app/375820/Human_Resource_Machine/) & [7BH](https://store.steampowered.com/app/792100/7_Billion_Humans/)
6. Game Developer (Jun 11, 2015). *Why a World of Goo dev made a puzzle game about programming humans*. [https://www.gamedeveloper.com/design/why-a-i-world-of-goo-i-dev-made-a-puzzle-game-about-programming-humans](https://www.gamedeveloper.com/design/why-a-i-world-of-goo-i-dev-made-a-puzzle-game-about-programming-humans)
7. Game Developer (Dec 11, 2018). *Catching up with indie studio Tomorrow Corporation*. [https://www.gamedeveloper.com/design/catching-up-with-indie-studio-tomorrow-corporation](https://www.gamedeveloper.com/design/catching-up-with-indie-studio-tomorrow-corporation)
8. Tomorrow Corporation Blog (2015–2021). *Questions about the Machine*, *HRM Tag Archive*, & *Android Launch Announcement*. [Q&A](https://tomorrowcorporation.com/posts/questions-about-the-machine), [Archive](https://tomorrowcorporation.com/posts/tag/human-resource-machine/page/6), [Android Post](https://tomorrowcorporation.com/page/8)
9. Metacritic (2026). *Human Resource Machine Reviews*. [https://www.metacritic.com/game/human-resource-machine/](https://www.metacritic.com/game/human-resource-machine/)
10. Rock Paper Shotgun (Oct 16, 2015 & Oct 3, 2016). *Little Inferno Devs Crank Up Human Resource Machine* & *Can Videogames Teach You Programming?*. [2015](https://www.rockpapershotgun.com/human-resource-machine-released) & [2016](https://www.rockpapershotgun.com/can-video-games-teach-you-programming)
11. PC Gamer (Aug 16, 2018). *World of Goo dev's new game launches next week*. [https://www.pcgamer.com/world-of-goo-devs-new-game-launches-next-week/](https://www.pcgamer.com/world-of-goo-devs-new-game-launches-next-week/)
12. Nintendo Life (Mar 25, 2017 & Oct 31, 2018). *Human Resource Machine Review (Switch eShop)* & *7 Billion Humans Review (Switch eShop)*. [HRM](https://www.nintendolife.com/reviews/switch-eshop/human_resource_machine) & [7BH](https://www.nintendolife.com/reviews/switch-eshop/7_billion_humans)
13. Pocket Gamer (Dec 7, 2018). *7 Billion Humans review — "A brilliant game of workforce manipulation and coding"*. [https://www.pocketgamer.com/7-billion-humans/review/](https://www.pocketgamer.com/7-billion-humans/review/)
14. Steam Community Guides (2015–2018). *HRM Hints, Tips, and Solutions*, *HRM Optimized Solutions*, & *7BH Optimized Solutions for All Years*. [HRM Hints](https://steamcommunity.com/sharedfiles/filedetails/?id=1249677160), [HRM Opt](https://steamcommunity.com/sharedfiles/filedetails/?id=550015574), [7BH Opt](https://steamcommunity.com/sharedfiles/filedetails/?id=1492607776)
15. GitHub Open-Source Archives. *HRM Solutions* ([atesgoral](https://atesgoral.github.io/hrm-solutions/)), *7BH Solutions* ([clandrew](https://github.com/clandrew/7bh)), & *HRM Emulator* ([dbrady](https://github.com/dbrady/human_resource_machine))
16. GameFAQs (Apr 4, 2018). *HRM Walkthroughs: Tripler Room, Countdown, Digit Exploder, Sorting Floor*. [Tripler](https://gamefaqs.gamespot.com/iphone/191100-human-resource-machine/faqs/74788/tripler-room), [Countdown](https://gamefaqs.gamespot.com/iphone/191100-human-resource-machine/faqs/74788/countdown), [Digit](https://gamefaqs.gamespot.com/iphone/191100-human-resource-machine/faqs/74788/digit-exploder), [Sort](https://gamefaqs.gamespot.com/iphone/191100-human-resource-machine/faqs/74788/sorting-floor)
17. Steam Revenue Calculator (2026). *Human Resource Machine* (third-party estimate). [https://steam-revenue-calculator.com/app/375820/human-resource-machine](https://steam-revenue-calculator.com/app/375820/human-resource-machine)
18. Medium / Gaming Is Good (Dec 14, 2025). *7 Billion Humans: The Most Accessible Way to Learn Programming Logic*. [https://medium.com/gaming-is-good/7-billion-humans-the-most-accessible-way-to-learn-programming-logic-01e10f198205](https://medium.com/gaming-is-good/7-billion-humans-the-most-accessible-way-to-learn-programming-logic-01e10f198205)
19. YouTube oEmbed-Verified Video Sources: [5nI-41lL-Fw — HRM Full Walkthrough](https://www.youtube.com/watch?v=5nI-41lL-Fw), [muVyY5sTXts — HRM 4K Silent Walkthrough](https://www.youtube.com/watch?v=muVyY5sTXts), [9msXrgv_4To — HRM Tripler Room](https://www.youtube.com/watch?v=9msXrgv_4To), [CVhfCN-IJZM — 7BH Switch Longplay](https://www.youtube.com/watch?v=CVhfCN-IJZM), [h5Jl4t4qGVU — 7BH No-Commentary Gameplay](https://www.youtube.com/watch?v=h5Jl4t4qGVU).

---

[← Topic Index](../README.md) | [← Previous](./17_rocksmith_2014.md) | [Next →](./19_assassins_creed_discovery_tour.md)
