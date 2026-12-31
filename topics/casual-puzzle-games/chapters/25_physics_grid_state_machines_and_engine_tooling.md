[← Topic Index](../README.md) | [← Previous](./24_ui_hud_onboarding_and_zero_text_tutorials.md) | [Next →](./26_meta_progression_roguelite_hybrids_and_live_ops_loops.md)

# Chapter 9: Core Puzzle Engineering — 2D Physics Determinism, Asynchronous Swipe Grids, Automated Bot Solvers & 2026 AI Governance

*Behind the soft pastel surface of a hit casual puzzle sits ruthless systems engineering. A single tunneling ball clipping through a *Peglin* bumper ruins a 40-minute roguelite run; an input-locked cascade state machine makes a match-3 feel "sticky" next to *Royal Match*; a bloated 90 MB engine binary silently taxes mobile paid-UA install conversion; and an unverified generative-AI art asset can trigger storefront compliance headaches or clone litigation. For Senior PMs, engineering architecture is not an invisible back-office detail—it is a **direct lever on CPI, retention, content velocity, and legal risk**.*

This chapter bridges product management and core engineering across five high-leverage pillars: **2026 engine selection and binary-size economics**, **2D physics determinism and anti-tunneling safeguards**, **non-blocking asynchronous grid state machines**, **headless automated bot solvers and level-editor pipelines**, and **2026 AI production governance & IP/cloning law**.

---

## 1. Engine Selection & Binary-Size Economics (2026 Snapshot)

In mobile F2P and web-demo discovery, **download size directly governs conversion**. As **Defold** documents in its optimization manual, incremental APK bloat measurably depresses Google Play install rates—especially in emerging Android markets where users routinely abandon downloads exceeding **50 MB** ([Defold Manual](https://defold.com/manuals/optimization-size/); [VectorViral, 2026](https://www.vectorviral.com/blog-details?slug=unity-vs-godot-mobile-game-startups-2026)). On Steam, conversely, binary size matters far less than **Steam Deck compatibility**, **Switch/console export maturity**, and **team hiring speed**.

| Engine / Runtime | Primary Language(s) | Typical Empty Mobile Binary (*Est.*) | Empty Web / WASM Export (*Brotli / Gzip*) | 2026 Licensing & Pricing (*Disclosed*) | Switch / Console Export | Best Casual Puzzle Fit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Unity 6** (incl. 6.3 LTS) | C# (.NET) | **~25–50 MB** (IL2CPP stripped; higher w/ SDKs) | **~7.7 MB** 2D / **~10.7 MB** 3D Brotli (~2 MB heavily stripped) ([Cinevva, 2026](https://app.cinevva.com/guides/godot-vs-unity-web-games)) | Runtime Fee **cancelled Sep 2024**. Personal free <\$200K/yr rev; **Pro ~\$2,310/seat/yr** (Jan 2026 increase); 0% royalty ([GeneralistProgrammer, 2026](https://generalistprogrammer.com/tutorials/game-development-engines-2025); [ScrumLaunch, 2026](https://www.scrumlaunch.com/blog/most-popular-game-engines)) | **Native & mature** (requires Pro; powers ~70%+ top mobile games) | AA F2P Live-Ops (*Royal Match*, *Candy* peers), 3D/diorama hybrids, heavy ad-mediation stacks |
| **Godot 4.6 / 4.7** | GDScript, C#, C++ | **~18–25 MB** barebones 2D | **~5 MB** Brotli / **~9 MB** gzip *(GDScript only; C# Web not yet supported)* ([Cinevva, 2026](https://app.cinevva.com/guides/godot-vs-unity-web-games); [Godot Docs](https://docs.godotengine.org/en/4.6/engine_details/development/compiling/optimizing_for_size.html)) | **100% Free, MIT license**, zero royalties/seat fees; Jolt 3D default in 4.6; Asset Store live in 4.7 ([Wikipedia](https://en.wikipedia.org/wiki/Godot_(game_engine))) | Via **Foundation / W4 Games** middleware tooling (free software tier for approved devs; paid support) ([Udonis, 2026](https://www.blog.udonis.co/mobile-marketing/mobile-games/unity-alternatives)) | Micro & Lean indie Steam/Deck/mobile 2D puzzlers avoiding license risk |
| **Defold** | Lua (LuaJIT), C/C++ | **~4–6 MB** ([GeneralistProgrammer, 2025](https://generalistprogrammer.com/tutorials/defold-2d-game-complete-cross-platform-tutorial)) | Tiny (sub-2 MB class typical) | Free, source-available; zero royalty | Native Switch & PS4 tooling at no engine fee for approved devs ([Egmatic, 2026](https://egmatic.com/blog/7-best-cross-platform-engine-reviews-indie-devs)) | Ultra-lean mobile F2P, HTML5/instant playable ads, Poki/CrazyGames portals |
| **Phaser** (v3/v4) | TypeScript / JavaScript | Web-native (wrapper needed for app stores) | **`~345–401 KB` gzipped** (`phaser.min.js`, 2026 NPM builds!) ([NPM — phaser](https://www.npmjs.com/package/phaser); [Phaser World3D](https://phaser.io/tutorials/world3d/introducing-world3d)) | **Free, MIT license** | None natively (PC via Electron/Tauri; web portals primary) | Viral browser puzzles (*2048*-style), daily word/grid games, fast prototypes & playable ads |
| **GameMaker** | GML, Visual | Lean 2D export | Lightweight HTML5 export | Free non-commercial; **\$99.99 one-time Pro**; **\$79.99/mo / \$799.99/yr Enterprise** for consoles ([ScrumLaunch, 2026](https://www.scrumlaunch.com/blog/most-popular-game-engines)) | Included in Enterprise tier | Solo/duo 2D pixel or crisp sprite arcade puzzlers |
| **Custom C++ / Rust** | C++ / Rust + SDL/BGFX | Ultra-lean (**<5–10 MB**) | Custom WASM possible | Zero external royalty; **high eng cost** | Manual cert/SDK porting | High-frequency competitive clients (*Tetris*, custom deterministic lockstep sims) |

**Strategic Rule on Mobile SDK Bloat:** Even a 4 MB engine balloons quickly once a mobile F2P team bolts on Firebase, mediation SDKs (AppLovin MAX / Unity LevelPlay), attribution (Adjust/AppsFlyer), and high-resolution localization fonts. *Defold* and *Godot* preserve precious headroom inside the **150–200 MB cellular app-download comfort band**, while *Unity 6* remains unrivaled when third-party live-ops/ad SDK stability is mission-critical (indeed, Dream Games ships [*Royal Match*](./16_royal_match.md) on Unity; [Wikipedia — Royal Match](https://en.wikipedia.org/wiki/Royal_Match)).

---

## 2. 2D Physics Determinism, Tunneling & Infinite-Loop Guardrails

Physics-driven casual puzzles (*Peggle*, *Suika Game*, *Peglin*, *Ballionaire*) hand emotional drama directly to **2D rigid-body solvers**—most commonly **Box2D** (written by Erin Catto) or Unity's Box2D-derived `Physics2D`.

### 2.1 Fixed Timesteps & Solver Architecture (`Box2D v2.4` vs `v3`)

As **Glenn Fiedler** established in *"Fix Your Timestep!"* (2004), feeding raw variable render `dt` into a physics engine **destroys reproducibility**: one `1/30 s` tick never matches two `1/60 s` ticks numerically ([Gaffer On Games, 2004](https://gafferongames.com/post/fix_your_timestep/)). Every physics puzzle must decouple rendering from simulation via a **fixed-timestep accumulator** (e.g., `fixed_dt = 1/60 s` or `1/120 s` with visual interpolation between states) and **clamp maximum catch-up steps** to survive OS sleep/resume pauses cleanly.

Under the hood, **Box2D v2.4** uses a dynamic AABB tree broad-phase, SAT/GJK narrow-phase, and a sequential-impulse solver with warm starting (default guidance: 8 velocity iterations / 3 position iterations), whereas **Box2D v3 (2024)** replaced iteration counts with **substepping and soft constraints** to hold stacks rock-steady ([Mighty Professional Tutorials](https://mightyprofessionalgaming.com/tutorials/physics-from-scratch.html)).

**The Cross-Platform Determinism Myth:** Even with a fixed `dt`, floating-point rounding (`x86` vs `ARM` NEON, fast-math compiler flags), **hash-map iteration order**, and **unsorted collision callback queues** cause identical seeds to diverge across devices ([PracHub, 2026](https://prachub.com/resources/game-developer-interview-questions-spatial-reasoning-collision-tests-and-deterministic-simulation)). If your game requires **exact cross-platform lockstep** (async PvP *Peggle* duels or verified *Suika* replays), either simulate authoritatively on one server, run deterministic **fixed-point arithmetic** for discrete grid/board logic, or strictly enforce **single-threaded sorted entity/pair orders** under verified compiler flags—and treat replay tests across Windows/macOS/ARM/Android as a mandatory CI step.

### 2.2 Tunneling Bugs & Infinite-Bounce Safety Timeouts

Three recurring physics failures ship routinely in indie pachinko/merge games (observe *Peglin*'s own mobile patch history resolving *"inconsistencies occurring on pegboards"* and boss softlocks; [Apple App Store — Peglin](https://apps.apple.com/nl/app/peglin/id6446336622?l=en-GB&platform=ipad)):

1. **Fast-Ball Tunneling:** A ball moving 5 units per tick passes cleanly from `[0,1]` to `[5,6]` without ever overlapping a thin wall at `[3,4]` ([PracHub, 2026](https://prachub.com/resources/game-developer-interview-questions-spatial-reasoning-collision-tests-and-deterministic-simulation)). *Fix:* Enable **Continuous Collision Detection (`CCD` / Bullet mode)** using swept Time-of-Impact (`TOI`) or speculative contacts on high-speed orbs—and enforce minimum wall thicknesses inside physics containers (*Suika Game* jar walls!).
2. **Low-Energy Micro-Jitter & Infinite Bounce Traps:** In *Peggle*, *Peglin*, and *Ballionaire*, a ball trapped gently rolling atop a flat bumper or ricocheting horizontally between two perfectly vertical pegs can hang the turn **indefinitely**. *Fix:* Build a **three-layer un-stick circuit breaker**:
   - After `T_stuck` (e.g., 3 s) with net displacement `< r`, emit a tiny deterministic nudge or **auto-pop** the obstructing blue/non-essential peg (*Peggle*'s classic anti-hang rule—blue pegs vaporize with a sparkling puff if a ball balances on them too long!).
   - Cap total active bounces / shot duration (e.g., `15–20 s` auto-fade + fast-forward ramp in *Peglin* / *Ballionaire* so chaotic synergy builds *never* softlock).
   - Clamp maximum **ball velocity** and **maximum spawned sub-ball count** (e.g., pooling at 100–250 live orbs) so recursive *Ballionaire* spawners never crash mobile RAM.
3. **Merge-Overlap Pop-Outs (*Suika Game*):** When two medium fruits touch deep inside a packed bowl and instantly replace themselves with a **larger-radius** circle, the solver violently ejects neighboring fruits upward past the overflow line! *Fix:* Spawn merged circles at **50%–70% scaled radius**, interpolating outward over `0.10–0.15 s` while damping sudden depenetration impulse caps—and require a **grace timer** (e.g., 2–3 seconds continuously above the red line) before triggering Game Over so transient bounces never kill the player unfairly.

---

## 3. Non-Blocking Asynchronous Grid State Machines (*Royal Match* Secret Weapon)

Why does [*Royal Match*](./16_royal_match.md) feel markedly snappier than rival match-3 games running nearly identical rules? Naavik's frame-by-frame side-by-side comparison against Playrix-adjacent *Aqua Match* shows that sluggishness isn't just tween length—it is **blocking cascade computation and input-locked architecture** ([Naavik, 2025](https://naavik.co/digest/why-dream-games-success-is-a-challenge-to-replicate/)).

Legacy match-3 games implement a brittle global FSM: `IDLE → SWAP → CHECK → CLEAR → GRAVITY → REFILL → CHECK → ... → IDLE`, **blocking every player touch** until the *last* distant corner particle finishes landing. Modern best-in-class engines replace that single global lock with **per-cell asynchronous state ownership**:

```mermaid
stateDiagram-v2
    [*] --> Stable
    Stable --> Swapping: Player Swap (Only Locks Affected 2+ Cells)
    Swapping --> Resolving: Valid Match Found
    Swapping --> Rebound: Invalid Match (120 ms Snap Back)
    Rebound --> Stable
    Resolving --> Clearing: Spawn Particles / Queue Target Delta
    Clearing --> Falling: Mark Empty; Columns Refill Immediately
    Falling --> Stable: Land + Trigger Local Match Check
    note right of Falling: Disjoint stable regions STILL accept queued player swaps!
```

Implementing **regional locking** (or decoupled logic + view queues) unlocks two massive UX wins:
1. **Zero Dead Air Between Combos:** Players can swap a *fresh pair on the left side* of the board while a rocket finishes clearing dust on the *right side*—delivering the electric flow velocity that fueled *Bejeweled 3* Zen/Lightning and *Royal Match*.
2. **Deterministic Headless Logic Separation:** Keeping the authoritative board array (`int8[,] grid`) **100% decoupled** from Unity/Godot `GameObject` animations means the logical state resolves instantaneously in `<0.1 ms`—letting visual tweens, smart propeller mid-flight retargeting, and sound queues merely *subscribe* to ordered event streams. *That exact decoupling also powers automated bot simulation below!*

---

## 4. Headless Automated Bot Solvers & Level-Factory Tooling

No studio running 500+ handcrafted stages—or 10,000+ live-ops saga boards—can balance difficulty through human QA playtesting alone. **Decoupling game logic from rendering** enables a **headless CI solver farm** running 10,000+ simulated attempts per level in seconds:

```mermaid
flowchart LR
    A["Author Level JSON (Layout, Moves, Colors, Blockers)"] --> B["Headless C++/C# Board Engine (Zero Rendering)"]
    B --> C["10,000-Run Monte Carlo / Heuristic Bot Suite"]
    C --> D["Pass-Rate Dist. + Move Histogram + Deadlock % + Near-Miss %"]
    D --> E{"Within Target Sawtooth Band?"}
    E -->|"No (Too Hard / Too Easy / High Shuffle)"| F["Editor Heatmap Flags Bottleneck -> Human Designer Tunes"]
    F --> A
    E -->|"Yes"| G["Human Playtest Pass (Clarity, Fun, Juice) -> Ship to Live-Ops"]
```

### 4.1 Industry Benchmarks: King's `BAIT` & Academic Pass-Rate Prediction

- **King (*Candy Crush Saga*):** As senior testing lead **Alexander Andelkovic** documented on *InfoQ* (2019), King built **`BAIT` (Bot for AI Testing)**—using computer vision (OpenCV, Mask R-CNN) and OCR to traverse **4,500+ levels** automatically, catching missing textures, localization overflows, and overlapping UI layers ([InfoQ, 2019](https://www.infoq.com/articles/candy-crush-QA-AI-saga/)). Separately, Activision Blizzard King AI Labs confirmed using **Monte Carlo Tree Search (MCTS) / RL playtesting agents** to evaluate level difficulty and shuffle sensitivity *before* launch—while emphasizing that **human designers retain creative ownership** over what feels "fun" ([The Gradient / ABK AI Labs, 2024](https://thegradientpub.substack.com/p/update-78-accelerating-candy-crush)).
- **Academic Validation (*Angry Birds Dream Blast*):** Aalto University researchers (**Roohi et al.**) paired RL playtesting bots with simulated player populations to predict real per-level pass and churn rates—validated against **95,266 real players across 168 levels** ([Tookii AI Playtesting Overview, 2026](https://www.tookii.ai/blog/ai-playtesting-2026)).
- **Why Indie Teams Should Build Simple Bots *First*:** You do **not** need a PhD-grade neural network. Even a 200-line greedy **heuristic bot** (preferring `objective_clear > special_combo > bottom_of_board > random_legal`) plus a **random-baseline bot** catches 90% of fatal design bugs: *impossible zero-solution openings*, *excessive reshuffle rates*, *unbalanced blocker HP*, and *surprise difficulty walls*.

### 4.2 Designing Automated Level Editors for Speed

Follow King's public GDC design-tool mantra: *"Scalable content needs a data representation, fast editor, repeatable simulation, and visible history—not thousands of one-off scenes"* ([Elseland, 2026](https://www.elseland.ai/blog/candy-crush-level-design)). Minimum spec for any lean studio building ≥50 levels:
- **Human-readable JSON / ScriptableObject schemas** diffable in Git (enabling code review & safe live-ops hotfixes without full app resubmission!).
- **One-Click "Play From Editor" + "Simulate 1,000 Seeds":** Designers must see predicted pass-rate % inside the exact window where they drag blockers—never wait 10 minutes for a build export.
- **Seed-Replay Bug Captures:** Include a compact `"Copy Seed / Move Log"` button in QA builds so any deadlock, physics hang, or unfair loss replays frame-for-frame on an engineer's machine.

---

## 5. 2026 AI Production Governance & IP / Cloning Boundaries

Between 2024 and 2026, generative AI and clone-detection norms crystallized into hard platform compliance rules that Senior PMs cannot treat casually.

### 5.1 Valve's January 16, 2026 Steamworks AI Disclosure Overhaul

Following Valve's original January 2024 Steam AI disclosure launch ([Steamworks News, 2024](https://store.steampowered.com/news/group/4145017/view/3862463747997849618)), Valve **substantially rewrote and clarified its AI disclosure form on January 16, 2026** (reported by *Game Developer* and *GamesIndustry.biz*; [Game Developer, Jan 16 2026](https://www.gamedeveloper.com/business/valve-tweaks-and-clarifies-ai-disclosure-rules-for-steam); [GamesIndustry.biz, Jan 19 2026](https://www.gamesindustry.biz/valve-slightly-relaxes-ai-disclosure-guidelines-on-steam)):

- **EXEMPT — "AI-Powered Tools" (Efficiency):** Code-completion assistants, IDE debuggers, and internal productivity tools used purely for workflow efficiency **no longer require storefront disclosure**.
- **DISCLOSURE REQUIRED — Pre-Generated Content:** Any AI-generated art, audio, writing, localization, **store-page capsules, or marketing assets** shipping with or promoting the game requires a **written disclosure detailing tool usage**.
- **DISCLOSURE REQUIRED — Live-Generated Content:** Any game generating AI images, text, or content **dynamically during gameplay** must check the dedicated box and demonstrate guardrails preventing illegal/infringing output.
- **Legal Attestation Exposure:** Checking Steamworks disclosure boxes constitutes a **formal attestation** shifting copyright-clearance and contractor-chain liability squarely onto the publisher ([Legal Moves Law Firm, 2026](https://legalmoveslawfirm.com/steam-ai-policy/)). Require written AI-provenance clauses in *every* freelance artist, audio, and localization contract, and archive PSD/layer/source history as proof of human authorship!

### 5.2 Why Human-Tuned Rules Beat Runtime LLMs for Puzzle Fairness

Despite vendor hype around "infinite LLM-generated puzzle levels," runtime LLMs remain **fundamentally ill-suited** to core casual-puzzle gameplay in 2026:
1. **Latency & Determinism:** Players expect `0–16 ms` deterministic board validation and exact reproducible fairness—not 800 ms cloud API calls that hallucinate invalid tile states or vary wildly between runs.
2. **Unit-Economics Collapse:** Per-token cloud inference destroys thin F2P margins (`ARPU` pennies/month on non-payers) and breaks offline subway/airplane play.
3. **Rule Verification Cannot Be Probabilistic:** A puzzle level *must* pass exact solvability invariants verified by deterministic solvers; LLMs may help brainstorm *theme copy* or *rapid offline editor drafts*, but **deterministic rulesets + Monte Carlo bots + human designers** always own live level generation and balance.

### 5.3 Copyright, Trade Dress & Cloning Boundaries

Senior PMs greenlighting a genre-adjacent game (*"our Peggle meets Slay the Spire"* or *"a new Suika-like"*) must respect the legal line separating **unprotected mechanics ("idea")** from **protected look-and-feel ("expression")**:
- ***Tetris Holding, LLC v. Xio Interactive, Inc.*, 863 F.Supp.2d 394 (D.N.J. 2012):** Judge Freda Wolfson applied the Abstraction-Filtration-Comparison test to hold that while falling-block rules are not copyrightable, Xio's clone *Mino* infringed **copyright and trade dress** by copying *Tetris*'s exact `10×20` dimensions, piece shapes, bright color palette, ghost piece, and overall audiovisual expression ([Wikipedia — Tetris v. Xio](https://en.wikipedia.org/wiki/Tetris_Holding,_LLC_v._Xio_Interactive,_Inc.)).
- ***Spry Fox, LLC v. Lolapps, Inc.* (2012):** Similarly secured a preliminary injunction against *Yeti Town* for cloning *Triple Town*'s visual hierarchy and look-and-feel, leading to settlement ([Wikipedia — Tetris v. Xio](https://en.wikipedia.org/wiki/Tetris_Holding,_LLC_v._Xio_Interactive,_Inc.)).
- **Mechanical Patents Exist—Check Before Cloning:** PopCap notably secured **US Patent 8,128,476** (2012) and continuation **US 8,678,904 B1** (2014) covering *Peggle*'s specific peg-removal mechanics ([Justia — PopCap Patents](https://patents.justia.com/assignee/popcap-games-inc)). Innovate boldly in theme, layout, visual expression, and hybrid verbs (*Peglin* transformed pachinko into RPG deckbuilding; *Ballionaire* transformed it into custom-board autobonking)—never trace a competitor's exact board grid, color palette, or iconography!

---

## 6. What Worked vs. What Failed & Why

| Engineering Pillar | What Worked | What Failed | Why It Matters Commercially |
| :--- | :--- | :--- | :--- |
| **Engine & Binary Size** | *Defold* (4–6 MB) / *Phaser* (~345–401 KB gzip) for web/lightweight mobile; *Unity 6* for deep live-ops SDKs | Bloated unstripped 90+ MB 2D APKs driving emerging-market drop-off | Lean builds cut mobile CPI waste & instant-load web demos double play-through rates |
| **Physics Safeguards** | Fixed `dt` accumulator + CCD + *Peggle* stuck-peg auto-pop + *Suika* scaled merge spawn | Variable `dt` physics, thin walls letting balls tunnel, infinite-bounce softlocks | One reproducible boss softlock triggers refund waves & 1-star Steam/App Store reviews |
| **Grid Concurrency** | *Royal Match* decoupled logic + async per-cell locks | Global FSM locking the entire board during every minor particle tween | Instantaneous responsiveness is the #1 hidden moat separating top-grossers from clones |
| **Automated QA / Tuning** | Decoupled headless engine + 10,000-run Monte Carlo bots + King `BAIT` regression | Balancing 200+ move-limited levels purely via spreadsheets and manual play | Prevents churn-inducing impossible spikes before soft launch & accelerates content velocity |
| **2026 AI & IP Hygiene** | Human-authored art with archived layers + AI restricted to exempt efficiency tools | Unverified AI contractor art / runtime LLM lag / look-and-feel clone tracing | Protects Steam storefront reputation, copyright registrability, and injunction immunity |

---

## 7. Senior PM Decision Guidelines

1. **Choose Engines by Distribution Bottleneck, Not Hype:** Web/instant-ad prototypes → **Phaser** or **Defold**; Micro/Lean Steam+Deck 2D indies → **Godot 4.6+** or **GameMaker**; AA mobile F2P with heavy mediation/live-ops or console-first 3D dioramas → **Unity 6**. Confirm console porting path on Day 1.
2. **Enforce Headless Simulation Separation in Sprint 1:** Mandate that core board state and rule resolution run **with zero scene/node rendering dependencies** inside a unit-testable module. If your engineers object it "slows down prototyping," remind them it saves 10× that time during bot-balancing, multiplayer determinism, and bug replay.
3. **Mandate a Physics Chaos Torture Test:** For any physics puzzle, run an automated overnight build firing 50,000 edge-case shots (corner grazing, max-velocity orbs, 100 simultaneous spawns) asserting `0` tunnels, `0` NaN positions, and `100%` turn resolution inside `< 20 s`.
4. **Adopt a Written 2026 AI & IP Provenance Policy:** Ban undisclosed generative-AI final art/store capsules/VO unless leadership explicitly accepts the Steamworks disclosure badge and audience risk; require contractor AI warranties; and run an **Abstraction-Filtration-Comparison check** (dimensions, palette, UI layout, silhouettes, terminology) with IP counsel whenever building within an established subgenre.
5. **Ship a Replayable Seed Debugger:** Never launch a random-generation puzzle without displaying a compact seed ID in the pause menu or crash log—cutting QA reproduction hours from days to seconds.

---

## References

- Apple App Store. *Peglin — Version History & Bugfixes (Red Nexus Games)*. [apps.apple.com/nl/app/peglin/id6446336622](https://apps.apple.com/nl/app/peglin/id6446336622?l=en-GB&platform=ipad)
- Cinevva. (2026). *Godot vs Unity for Web Games (2026)*. [app.cinevva.com/guides/godot-vs-unity-web-games](https://app.cinevva.com/guides/godot-vs-unity-web-games)
- Defold Documentation. *Optimizing Size of a Defold Game*. [defold.com/manuals/optimization-size/](https://defold.com/manuals/optimization-size/)
- Egmatic. (2026). *7 Best Cross-Platform Game Engines 2026*. [egmatic.com/blog/7-best-cross-platform-engine-reviews-indie-devs](https://egmatic.com/blog/7-best-cross-platform-engine-reviews-indie-devs)
- Elseland. (2026). *Candy Crush Match-3 Level Design Lessons*. [elseland.ai/blog/candy-crush-level-design](https://www.elseland.ai/blog/candy-crush-level-design)
- Fiedler, G. (2004). *Fix Your Timestep!* Gaffer On Games. [gafferongames.com/post/fix_your_timestep/](https://gafferongames.com/post/fix_your_timestep/)
- Game Developer. (Jan 16, 2026). *Valve tweaks and clarifies AI disclosure rules for Steam*. [gamedeveloper.com/business/valve-tweaks-and-clarifies-ai-disclosure-rules-for-steam](https://www.gamedeveloper.com/business/valve-tweaks-and-clarifies-ai-disclosure-rules-for-steam)
- GamesIndustry.biz. (Jan 19, 2026). *Valve slightly relaxes AI disclosure guidelines on Steam*. [gamesindustry.biz/valve-slightly-relaxes-ai-disclosure-guidelines-on-steam](https://www.gamesindustry.biz/valve-slightly-relaxes-ai-disclosure-guidelines-on-steam)
- GeneralistProgrammer. (2025). *Defold 2D vs Unity Comparison*. [generalistprogrammer.com/tutorials/defold-2d-game-complete-cross-platform-tutorial](https://generalistprogrammer.com/tutorials/defold-2d-game-complete-cross-platform-tutorial)
- GeneralistProgrammer. (2026). *Best Game Engines 2026: Unity vs Unreal vs Godot*. [generalistprogrammer.com/tutorials/game-development-engines-2025](https://generalistprogrammer.com/tutorials/game-development-engines-2025)
- Godot Engine Docs. *Optimizing a Build for Size (4.6)*. [docs.godotengine.org/en/4.6/.../optimizing_for_size.html](https://docs.godotengine.org/en/4.6/engine_details/development/compiling/optimizing_for_size.html)
- InfoQ / Andelkovic, A. (2019). *How King uses AI to test Candy Crush Saga*. [infoq.com/articles/candy-crush-QA-AI-saga/](https://www.infoq.com/articles/candy-crush-QA-AI-saga/)
- Justia Patents. *Patents Assigned to PopCap Games, Inc. (US8128476 / US8678904B1)*. [patents.justia.com/assignee/popcap-games-inc](https://patents.justia.com/assignee/popcap-games-inc)
- Karvande, H. / Naavik. (2025). *The Royal Blueprint: Easy to Copy … Or Not?* [naavik.co/digest/why-dream-games-success-is-a-challenge-to-replicate/](https://naavik.co/digest/why-dream-games-success-is-a-challenge-to-replicate/)
- Legal Moves Law Firm. (2026). *Steam AI Policy: What Every Game Developer Needs to Know*. [legalmoveslawfirm.com/steam-ai-policy/](https://legalmoveslawfirm.com/steam-ai-policy/)
- Mighty Professional Tutorials. *Physics Simulation (Box2D v2.4 vs v3)*. [mightyprofessionalgaming.com/tutorials/physics-from-scratch.html](https://mightyprofessionalgaming.com/tutorials/physics-from-scratch.html)
- NPM. (2026). *phaser — Package Info & Bundle Size*. [npmjs.com/package/phaser](https://www.npmjs.com/package/phaser)
- Phaser Tutorials. *Introducing World3D*. [phaser.io/tutorials/world3d/introducing-world3d](https://phaser.io/tutorials/world3d/introducing-world3d)
- PracHub. (2026). *Spatial Reasoning, Collision Tests, and Deterministic Simulation*. [prachub.com/resources/game-developer-interview-questions-spatial-reasoning-collision-tests-and-deterministic-simulation](https://prachub.com/resources/game-developer-interview-questions-spatial-reasoning-collision-tests-and-deterministic-simulation)
- ScrumLaunch. (2026). *Best Game Engines in 2026*. [scrumlaunch.com/blog/most-popular-game-engines](https://www.scrumlaunch.com/blog/most-popular-game-engines)
- Steamworks Development. (2024). *AI Content on Steam*. [store.steampowered.com/news/group/4145017/view/3862463747997849618](https://store.steampowered.com/news/group/4145017/view/3862463747997849618)
- The Gradient. (2024). *Update #78: Accelerating Candy Crush Development*. [thegradientpub.substack.com/p/update-78-accelerating-candy-crush](https://thegradientpub.substack.com/p/update-78-accelerating-candy-crush)
- Tookii. (2026). *AI Playtesting in 2026 (citing Roohi et al. / Aalto University)*. [tookii.ai/blog/ai-playtesting-2026](https://www.tookii.ai/blog/ai-playtesting-2026)
- Udonis. (2026). *Best Unity Alternatives for Game Development [2026]*. [blog.udonis.co/mobile-marketing/mobile-games/unity-alternatives](https://www.blog.udonis.co/mobile-marketing/mobile-games/unity-alternatives)
- VectorViral. (2026). *Godot vs Unity for Mobile Games in 2026*. [vectorviral.com/blog-details?slug=unity-vs-godot-mobile-game-startups-2026](https://www.vectorviral.com/blog-details?slug=unity-vs-godot-mobile-game-startups-2026)
- Wikipedia. *Godot (game engine)* ([en.wikipedia.org/wiki/Godot_(game_engine)](https://en.wikipedia.org/wiki/Godot_(game_engine))), *Royal Match* ([en.wikipedia.org/wiki/Royal_Match](https://en.wikipedia.org/wiki/Royal_Match)), *Tetris Holding, LLC v. Xio Interactive, Inc.* ([en.wikipedia.org/wiki/Tetris_Holding,_LLC_v._Xio_Interactive,_Inc.](https://en.wikipedia.org/wiki/Tetris_Holding,_LLC_v._Xio_Interactive,_Inc.)).

[← Topic Index](../README.md) | [← Previous](./24_ui_hud_onboarding_and_zero_text_tutorials.md) | [Next →](./26_meta_progression_roguelite_hybrids_and_live_ops_loops.md)
