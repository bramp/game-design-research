[← Topic Index](../README.md) | [← Previous](./31_procedural_vs_authored_mysteries_and_hybrid_replayability.md) | [Next →](./33_contrasting_candidate_product_profiles.md)

# Chapter 12: Engine & Tooling Stack, Automated Clue-Graph Solvers, Blind Playtest Ops & 2026 AI Governance

> **Scope & Epistemic Hygiene:** Building a deduction game or Metroidbrainia carries an unusual technical risk profile: **low peak frame-rate pressure, extreme UI/typography/data-modeling demands, mathematically fragile clue dependencies, a one-shot human playtest budget, and sharp 2026 consumer sensitivity around generative AI.** This chapter grounds every tooling, solver, playtesting, and AI-policy recommendation in **verified developer postmortems** (*Obra Dinn*, *Golden Idol*, *The Roottrees are Dead*, *Chants of Sennaar*, *Blue Prince*, *Heaven's Vault*, *Overboard!*), **formal-methods papers**, and **Valve's 2024–2026 Steam disclosure rules**.

---

## 12.1 Engine & Narrative Middleware Fit Matrix (Grounded in Shipped Hits)

Deduction games rarely bottleneck on PBR shading, skeletal animation, or 120-player rollback netcode. They bottleneck on **rich text rendering, cross-linked evidence databases, save-state serialization, localization pipelines, console UI scaling, and rapid designer iteration**. Choosing the wrong stack slows *mystery tuning*—the single highest-leverage activity in the genre.

### Shipped Deduction & Metroidbrainia Tech Stacks (2018–2025)

| Game (Year) | Core Engine / Stack | Notable Engineering Signature | Why the Stack Fit |
| :--- | :--- | :--- | :--- |
| ***Return of the Obra Dinn*** *(2018)* | **Unity** *(custom 1-bit shaders)* | Renders 8-bit grayscale → **1-bit dither post-process** (8×8 Bayer + 128×128 blue noise). Lucas Pope spent **~100 hours** solving fullscreen "swimming dither" via **2× supersampled spherical world-space mapping** (plus `DitherOffset = ScreenSize * CameraRotation / CameraFov` Digital mode) ([Pope, 2017](https://dukope.com/devlogs/obra-dinn/tig-32/); [Alan Zucconi, 2018](https://www.alanzucconi.com/2018/10/24/shader-showcase-saturday-11/)) | Unity's flexible post-processing pipeline enabled bespoke shader R&D alongside rapid cross-platform console porting |
| ***The Case of the Golden Idol*** *(2022)* | **Construct** *(prototype)* → **Godot** *(production)* + Aseprite | Brothers Andrejs & Ernests Kļaviņš validated core Cloze flows in Construct, then shipped in **Godot**—now an official Godot Engine showcase title ([Godot Showcase, 2022](https://godotengine.org/showcase/case-of-the-golden-idol/); [Game Developer, 2023](https://www.gamedeveloper.com/business/-the-case-of-the-golden-idol-i-used-frequent-testing-to-improve-its-mystery-solving)) | Zero royalties, ultra-light 2D GUI (`RichTextLabel`, `Control` containers), fast export iteration ([YuriSizov Tutorial, 2026](https://github.com/YuriSizov/tutorial-gui-of-golden-idol/blob/main/TUTORIAL.md)) |
| ***The Roottrees are Dead*** *(2023 Jam / 2025 Steam)* | GGJ 2023: **Unity** → 2025 Steam: **100% Godot Rewrite** (~20K lines GDScript) + Blender/Substance | Robin Ward stored **~90,000 words** in a shared Google Sheet → Python preprocessor → custom Godot `ImportPlugin` → `Resource` DB; wrote a **custom BBCode AST parser** for bidirectional highlights; added **GUT unit tests** for BBCode & family-tree locking logic; built a 2-day standalone Godot portrait-cropper tool! ([Ward, 2025](https://eviltrout.com/blog/2025-01-27-building-the-roottrees/)) | No account/EULA friction, Godot `SubViewport` on-demand rendering for the 3D PC monitor, and first-class GUI-tool authoring |
| ***Chants of Sennaar*** *(2023)* | **Unity** + **Wwise** + **Rewired** *(custom shaders)* | Julien Moya & Thomas Panuel combined Unity with Wwise audio, Rewired controller input, and **massive Excel translation/corpus tables** enforcing glyph consistency ([Game Developer, 2024](https://www.gamedeveloper.com/design/immersing-players-in-the-culture-of-a-people-with-language-puzzler-chants-of-sennaar)) | Standard battle-tested toolchain for simultaneous PC/Switch/PS4/Xbox One console release |
| ***Blue Prince*** *(2025)* | **Unity** | Eight-year solo-directed 3D architectural puzzle-roguelike blending cel-shaded/hand-inked rooms with 5×9 weighted drafting state ([Ch. 14 Cross-Ref](../../point-and-click/chapters/40_roguelike_and_procedural_adventure_hybrids.md)) | Mature Unity ecosystem for 3D lighting, console certification (PS5/XSX/Switch 2), and Game Pass/PS+ shipping |
| ***Heaven's Vault*** *(2019)* & ***Overboard!*** *(2021)* | **Unity** + **`ink`** *(inkle's open-source DSL)* | *Heaven's Vault* stretched `ink` beyond branching trees into a dynamic, procedural **"interactive film script"** responding to player dictionary guesses; *Overboard!* paired `ink` with compact 15–45 min ocean-liner timelines ([Game Developer, 2019](https://www.gamedeveloper.com/design/how-inkle-developed-its-own-ancient-language-for-i-heaven-s-vault-i-); [inkle, 2021](https://inkle.itch.io/overboard)) | `ink` excels at weaving, tracking visit counts, and dynamically pruning dialogue options across reactive state |

### Comparative Selection Guide: Base Engines vs. Narrative DSLs

| Stack Layer | Option | Best Deduction Fit | Key Risk / Friction Point |
| :--- | :--- | :--- | :--- |
| **Game Engine** | **Godot 4.x** | 2D/UI/OS/archival/Cloze games (*Golden Idol*, *Roottrees*), micro-teams (\$50K–\$250K), custom editor tools | Console porting requires third-party partners (e.g., W4/Lone Wolf) or extra middleware; CJK Han-unification requires explicit locale-bound font assets |
| **Game Engine** | **Unity** | 3D spatial Metroidbrainias (*Obra Dinn*, *Outer Wilds*, *Blue Prince*, *Chants of Sennaar*), mature console/Deck/Game Pass pipelines, `Step` C# DLL compatibility | Runtime fee history & heavier editor iteration; asset-store bloat |
| **Game Engine** | **Unreal Engine 5** | Photoreal AA first-person crime-scene sims (**\$1.5M–\$4M+** envelope) needing Nanite/Lumen forensic lighting | Massive overkill & slow compile/UI cycles for 2D notebooks, Cloze text UI, or 1–3 person teams |
| **Game Engine** | **Web / HTML / Electron / Custom** | Ultra-lean database/OS mysteries (*Hypnospace*-like, itch.io jam prototypes) | Steam Deck controller navigation, shader effects, and audio-ducking require manual polish |
| **Narrative DSL** | **Twine** | **Week-1 paper/browser prototyping** of branching interrogation trees & suspect alibis before touching engine code ([LoreHub, 2026](https://lorehub.app/best-narrative-design-tools); [NarrativeFlow, 2025](https://narrativeflow.dev/blog/twine-vs-yarn-spinner-vs-ink-vs-narrativeflow-which-branching-dialogue-tool-is-right-for-your-game/)) | Poor large-team version control and engine localization pipelines |
| **Narrative DSL** | **`ink` + Inky** | Narrative-driven mysteries with heavy **branch-and-rejoin** weaving (*Overboard!*, *Heaven's Vault*), exports directly to Unity & Godot ([Mythstead, 2026](https://mythstead.com/blog/yarn-spinner-vs-twine-vs-ink)) | Built-in localization ID workflow requires community tooling/scripts (less opinionated out-of-box than Yarn Spinner) |
| **Narrative DSL** | **Yarn Spinner** | Spatial walk-up NPC conversations (*Night in the Woods*-style) inside Unity/Godot with screenplay syntax and line-ID localization built in ([LoreHub, 2026](https://lorehub.app/best-narrative-design-tools); [Mythstead, 2026](https://mythstead.com/blog/yarn-spinner-vs-twine-vs-ink)) | Less expressive than `ink` for procedural weave-back or complex nested conditional prose |

### Don't Neglect Robin Ward's "Pre-Processed Static Data" Insight

Robin Ward (*The Roottrees are Dead*, 20 years in web dev) caught a subtle mindset trap that slows engineers transitioning into deduction games: *"In the web world, your database is usually growing all the time... In a game, an embarrassing amount of data never changes"* ([Ward, 2025](https://eviltrout.com/blog/2025-01-27-building-the-roottrees/)). Using a collaborative **Google Sheet or Airtable/JSON schema + Python validator + Engine Importer** lets non-technical writers and editors iterate safely without installing Unity/Godot or breaking Git—**provided** you invest in automated validation scripts! Ward himself noted in hindsight that *"part of me wishes I'd... done much more validation in the Python scripts that imported the data"* to catch copy-paste errors early ([Ward, 2025](https://eviltrout.com/blog/2025-01-27-building-the-roottrees/)).

---

## 12.2 Automated Clue-Graph Reachability, Epistemic Logic & SAT/SMT/ASP Solvers

A single missing cross-reference or broken door flag in a 90,000-word mystery can soft-lock players 9 hours in—producing instant negative Steam reviews and refund spikes. **Automated graph and logic solvers** let even a solo indie verify *every* dependency, *every* randomized seed, and *every* unintended shortcut inside CI in seconds.

### Three Formal Verification Layers for Deduction Games

1. **Directed Hypergraph Reachability (Soft-Lock & Dead-End Check):**
   Model rooms, items, clues, and player deductions as propositions (`Know(C_TONIC_SAFE)`, `Has(KEY_COPY)`). Rules are **hyperedges** (`(Know(A) ∧ Know(B)) → Reach(C)`). Running a monotonic fixpoint BFS computes the exact reachable closure in *O*(V + E) milliseconds—catching:
   - Unreachable truth nodes (cycles where Clue A needs Room B which needs Clue A).
   - **Three-Clue violations:** conclusions supported by fewer than 3 independent evidence channels.
   - **Single-point-of-failure rooms:** critical deductions lost if one optional drawer is missed.

2. **Minimum Clue Sets & Unintended-Shortcut Detection (SAT / SMT / ASP):**
   In classic FDG/AIIDE scholarship, Adam Smith and colleagues showed how **Answer Set Programming (`Clingo` / Potassco)** and **quantifying over play** automatically discover **unintended solution shortcuts** that bypass authored design beats ([Smith & Mateas, 2011](https://adamsmith.as/papers/tciaig-asp4pcg.pdf); [Smith et al., 2013](https://adamsmith.as/papers/fdg2013_shortcuts.pdf); [Smith et al., 2012](https://grail.cs.washington.edu/wp-content/uploads/2015/08/smith2012acs.pdf)). Recent **CP/SAT reachability encodings** (*clasp* conflict-driven nogood learning) solve complex multi-step grid and puzzle state spaces even faster ([arXiv:2310.01378, 2023](https://arxiv.org/abs/2310.01378); [arXiv:2109.08293, 2021](https://arxiv.org/html/2109.08293v1)).

   Think of `Clingo` checking an *Obra Dinn* or *Golden Idol* scenario like an adversarial detective who *tries* to cheat your case:
   - **Query 1 (Minimum Hitting Set / Cut-Set):** *"What is the smallest subset of clues needed to deduce `killer = Ada Baker`?"* If the solver answers `{NOTE_SLIP}` (size 1!), you just discovered an accidental shortcut—exactly what Color Gray Games had to prune manually during *Intoxicating Dinner Party* playtests ([Game Developer, 2023](https://www.gamedeveloper.com/business/-the-case-of-the-golden-idol-i-used-frequent-testing-to-improve-its-mystery-solving))!
   - **Query 2 (Uniqueness Proof / Anti-Ambiguity):** *"Given all reachable clues `K`, does there exist a *second* suspect assignment `M' ≠ M_true` satisfying every witness statement and physical invariant?"* **If SAT/ASP finds a second model, your mystery is mathematically ambiguous**—two suspects fit the evidence equally well!

```prolog
% Illustrative Clingo (ASP) Uniqueness & Fair-Play Audit Snippet
% Assign exactly 1 killer among 4 suspects
1 { killer(S) : suspect(S) } 1.

% Encode authored clues as hard integrity constraints
:- killer(S), not has_safe_key(S).      % Clue 1: safe key required for tonic
:- killer(S), alibi_verified(S, 2015).   % Clue 2: 20:15 verified alibi clears S
:- killer(S), not motive_debt(S).        % Clue 3: encoded cipher proves debt

% Ask Clingo for ALL valid models (clingo case05.lp 0):
%   0 models => CONTRADICTION (unsolvable bug!)
%   1 model  => UNIQUE FAIR-PLAY DEDUCTION (PASS)
%   >=2 models => AMBIGUOUS (players will scream "unfair guessing"!)
```

3. **Unit-Testing Validation Logic & Multi-Seed Fuzzing:**
   Decouple **deduction logic from rendering code**! Robin Ward ran **GUT (Godot Unit Testing)** against *The Roottrees are Dead*'s isolated family-tree lock-in validator and custom BBCode AST parser—reporting **zero post-launch bugs in the core tree validation logic** despite numerous minor UI reports elsewhere ([Ward, 2025](https://eviltrout.com/blog/2025-01-27-building-the-roottrees/)). For procedural or variable-seed games (*Lorelei*, *Shadows of Doubt*, *Blue Prince* drafting decks), run **10,000-seed headless CI fuzzers** (see [Ch. 14](../../point-and-click/chapters/40_roguelike_and_procedural_adventure_hybrids.md)) logging reachability, uniqueness, and shortest-path histograms on every PR merge!

---

## 12.3 Blind Playtest Operations: "One Test Per Human Brain"

In a platformer, one tester can run Level 3 fifty times to dial in jump arcs. **In a deduction game, you can only test a mystery *once* per human brain.** Once a playtester solves the twist or learns that the maid hides the safe key, they are **epistemically burned** for that puzzle forever. Managing **fresh-brain inventory** is therefore an executive production discipline, not an informal QA afterthought.

### Disclosed Playtest Lessons From Modern Landmarks

- ***Return of the Obra Dinn* (May 2017 Alpha Crisis):** Lucas Pope hit alpha after three years—only to watch *"an experienced game designer friend play through the alpha build"* and discover *"the game not only doesn't hold your hand, it breaks both arms at the wrist and zip-ties your pinkies together"* ([Pope, 2017](https://dukope.com/devlogs/obra-dinn/tig-30/)). Even worse: at PAX Aus, Pope threw up popup hint boxes explaining how to pull corpses inside flashbacks—and *"nobody read the hints and so most people got stuck"* ([Pope, 2017](https://dukope.com/devlogs/obra-dinn/tig-30/)). That single catastrophic blind test forced the creation of **The Book** (replacing the missable loose manifest) and the unmistakable **wobbly-outline Corpse Hunt mode** ([Pope, 2017](https://dukope.com/devlogs/obra-dinn/tig-30/)).
- ***The Case of the Golden Idol* (Iterative Micro-Cohorts + Qualitative Interviews):** Color Gray Games avoided spreadsheet telemetry in favor of **live think-aloud playtest interviews** with a core group of **4–5 gamer friends**, relatives (Andrejs's wife tested raw placeholder/Excel prototypes early!), and later Playstack's QA/marketing team ([Game Developer, 2023](https://www.gamedeveloper.com/business/-the-case-of-the-golden-idol-i-used-frequent-testing-to-improve-its-mystery-solving)). Key diagnostic rule: *"if a player understands the main mystery immediately and then is stuck for thirty minutes on some technicality, that's bad"*—plus catching tiny pixel-art legibility flaws (e.g., an unrecognized apple sprite) ([Game Developer, 2023](https://www.gamedeveloper.com/business/-the-case-of-the-golden-idol-i-used-frequent-testing-to-improve-its-mystery-solving)). **Watch out for the "Isolated Scenario Effect":** testers handed only Case 7 forgot narrative context carried from Cases 1–6, making isolated builds test artificially harder than continuous play ([Game Developer, 2023](https://www.gamedeveloper.com/business/-the-case-of-the-golden-idol-i-used-frequent-testing-to-improve-its-mystery-solving)).
- ***Outer Wilds* (Design-Centric Prototype Loops & 4D Pacing):** Alex Beachum, Loan Verneau, and Kelsey Beachum ran continuous blind tests from USC thesis prototypes onward—explicitly tuning **curiosity loops, Ship's Log wording, and the 4D physics-clock pacing** strictly from watching where testers wandered, stalled, or misread Nomai clues ([Webby Awards, 2020](https://www.webbyawards.com/collaborate-monday/outer-wilds/); [GDConf, 2019](https://gdconf.com/article/see-the-4d-level-design-of-outer-wilds-deconstructed-at-gdc-2020/); [Kelsey Beachum GDC 2021 PDF](https://media.gdcvault.com/GDC+2021/beachum_gdc_2021(1).pdf); [Medium Interview, 2025](https://medium.com/@cordialkobold/interview-with-alex-beachum-creative-director-of-outer-wilds-a01bb9631e20)).
- ***Blue Prince* (High-Variance Playtest Ops):** Because drafting RNG means *no two testers even see the same sequence of rooms*, Dogubomb's Tonda Ros dedicated an entire November 2025 developer seminar to the *"unorthodox tools, and wildly impractical strategies"* required to playtest a title built on extreme variance—combining long-horizon Discord tester cohorts (dating back to **2022**, 3 years pre-launch!) with run-log tracking ([r/BluePrince, 2025](https://www.reddit.com/r/BluePrince/comments/1op9efa/dogubomb_developer_tonda_ros_holds_a_seminar_on/)).

### Blind-Playtest Wave Planning & Fresh-Brain Ratios *(Illustrative Production Model)*

Never burn all your testers on v0.1! **Reserve fresh cohorts per milestone** so your v1.0 launch candidate gets *zero-prior-knowledge* eyes:

| Milestone Wave | Build State | Cohort Size *(Per Case / Slice)* | Profile Mix | What You Measure |
| :--- | :--- | :---: | :--- | :--- |
| **Wave 1: Paper / Excel / Twine** | Zero art; raw clue table | **2–3 testers** | Friends / partner / sibling (high patience) | **Core logic validity** & glaring unsolvable leaps before paying for art ([Golden Idol](https://www.gamedeveloper.com/business/-the-case-of-the-golden-idol-i-used-frequent-testing-to-improve-its-mystery-solving)) |
| **Wave 2: Greybox Vertical Slice** | 1–2 playable cases in engine | **5–6 *fresh* testers** | 50% genre fans, 50% non-detective gamers | **Onboarding friction**, "UI blindness" (missed buttons/manifest), time-to-first-epiphany |
| **Wave 3: Mid-Production Feature Complete** | All cases/zones linked end-to-end | **8–12 *fresh* testers** *(staggered)* | Include **Steam Deck / controller** + **colorblind / HoH** testers! | **Pacing curves**, cross-case memory load, *Thought Path* bypasses, clue fatigue |
| **Wave 4: Localization & LQA** | Final text lock + CJK/EU builds | **2 native LQA testers *per language*** | Native readers who love mysteries (never machine-only check!) | **Gender/register leaks**, Cloze grammar bugs, CJK font clarity |
| **Wave 5: Launch-Candidate Cold Run** | Zero-patch Gold Master candidate | **4–5 *completely fresh* external testers** | Recruited cold via publisher/Discord/Press | **Silent screen-share only** (zero dev intervention): verify 100% completion rate with zero soft-locks |

**Operational Best Practices (The Silent-Observer Protocol):**
- **Record video + live mouse/room heatmaps + timestamped hypotheses:** Log *every* wrong verification submission (exact tuples submitted!) so you immediately spot **systematic false theories** (e.g., 5 of 6 testers submit `BUTLER` instead of `MAID` → a red herring or sprite reads ambiguously!).
- **Ban verbal hints during live observation:** If a tester hits a 20-minute wall, mark it as a **design failure**, offer a scripted *Tier-1/2 hint* strictly to observe *later* content, and note the exact time and cause of stall.
- **Expect 25–35 total unique fresh brains** across a 6–10 hour authored mystery—and budget modest gift-card/honorarium incentives (\$25–\$75/session, *Illustrative*) or key-swap indie peer circles rather than spamming public demos too early and burning your target Steam audience.

---

## 12.4 2026 Generative AI Governance: LLM Interrogation Failures, Steam Policy & Human-Art Remakes

Few genres provoke sharper debate around generative AI than detective games—precisely because **deduction depends on deliberate human authorship, forensic truth guarantees, and verifiable visual integrity**. By late 2026, market evidence, platform policy, and player sentiment have converged onto **three clear governance rules**.

### 1. Runtime LLM-NPC Interrogation: Why Freeform Chat Breaks Fair Play (*Vaudeville*)

On paper, letting players *speak or type anything* to murder suspects using an LLM looks like the holy grail of detective games. In practice, experimental releases like Bumblebee Studios' ***Vaudeville*** (real-time AI-generated suspect dialogue + AI voices + mic/text input, priced around \$20) exposed the **core structural incompatibility between probabilistic text generation and fair-play deduction** ([Fyros AI, 2026](https://fyrosgamesstudio.com/ai/vaudeville-ai-detective-game-review); [Opium Pulses, 2023](https://www.opiumpulses.com/article/791/vaudeville-review); [Steam, 2026](https://store.steampowered.com/app/2240920/Vaudeville/)):

- **Hallucination Destroys the Fair-Play Contract:** When an NPC invents an unauthored detail, contradicts their own alibi two turns later, or hallucinates a fake murder weapon, the player cannot distinguish *intentional suspect lie* from *stochastic model drift*! Deduction instantly degenerates into prompt-engineering comedy (*"Making A.I. Confess to Murder"*) rather than forensic reasoning ([Fyros AI, 2026](https://fyrosgamesstudio.com/ai/vaudeville-ai-detective-game-review); [Opium Pulses, 2023](https://www.opiumpulses.com/article/791/vaudeville-review)).
- **Uncanny Audio & Latency Friction:** Pairing AI-synthesized voices with stiff lip-sync pulled players straight into uncanny valley, driving *Mixed* Steam reception ([Opium Pulses, 2023](https://www.opiumpulses.com/article/791/vaudeville-review); [Fyros AI, 2026](https://fyrosgamesstudio.com/ai/vaudeville-ai-detective-game-review)).
- **API Cost & Service-Decay Risk:** Runtime cloud LLM/TTS games inherit ongoing per-player token costs, latency spikes, and **unplayable sunset risk** the day an upstream API model deprecates—turning a single-purchase \$20 indie game into a ticking liability.

**Engineering Consensus (If Ever Experimenting With LLMs):** Separate the **authoritative fact database** (deterministic SQL/ASP ground truth) completely from **surface phrasing**—treat the LLM strictly as a *read-only natural-language parser/rephraser* that can **never** mint canonical clues, **never** alter alibis, and must emit structured JSON citations verified against the truth graph *before* displaying text to the player ([Fyros AI, 2026](https://fyrosgamesstudio.com/ai/vaudeville-ai-detective-game-review)). Even then, **deterministic authored trees** (*Ace Attorney*, *Overboard!*, *Golden Idol*) outperform LLMs on wit, reliability, localization, and player trust today.

### 2. Valve's Steam AI Disclosure Policy (2024 Launch → January 2026 Rewrite)

Since **January 2024**, Valve has required Steamworks developers to complete a **Generative AI Content Disclosure** survey displayed publicly on every store page ([Steamworks, 2024](https://store.steampowered.com/news/group/4145017/view/3862463747997849618); [Legal Moves Law Firm, 2026](https://legalmoveslawfirm.com/steam-ai-policy/)). On **January 16–17, 2026**, Valve *significantly rewrote* those guidelines ([VGC, 2026](https://www.videogameschronicle.com/news/valve-has-significantly-rewritten-steams-rules-for-how-developers-much-disclose-ai-use/); [Steamworks Docs, 2026](https://partner.steamgames.com/doc/gettingstarted/contentsurvey); [ai-game.dev, 2026](https://ai-game.dev/blog/steam-ai-generated-content-disclosure)):

- **Exempt (No Store-Page Badge Required):** *"AI-powered tools"* used solely for backend development efficiency—such as IDE code assistants, debugging helpers, or non-shipping research/brainstorming—*"is not the focus"* of Valve's disclosure requirement ([VGC, 2026](https://www.videogameschronicle.com/news/valve-has-significantly-rewritten-steams-rules-for-how-developers-much-disclose-ai-use/); [ai-game.dev, 2026](https://ai-game.dev/blog/steam-ai-generated-content-disclosure)).
- **Mandatory Disclosure Category 1 — Pre-Generated Shipped Content:** Any AI-generated **art, portraits, textures, audio, voice, story text, translations, store-page capsules, or marketing assets** that players see, hear, or read ([VGC, 2026](https://www.videogameschronicle.com/news/valve-has-significantly-rewritten-steams-rules-for-how-developers-much-disclose-ai-use/); [ai-game.dev, 2026](https://ai-game.dev/blog/steam-ai-generated-content-disclosure)).
- **Mandatory Disclosure Category 2 — Live / Runtime-Generated Content:** Anything generated during gameplay (e.g., live LLM interrogation dialogue), *plus* documentation of the **guardrails preventing illegal content** ([VGC, 2026](https://www.videogameschronicle.com/news/valve-has-significantly-rewritten-steams-rules-for-how-developers-much-disclose-ai-use/); [ai-game.dev, 2026](https://ai-game.dev/blog/steam-ai-generated-content-disclosure)).

**Market Volume vs. Sentiment Divergence (Disclosed Survey/Market Data):**
By July 2025, analyses showed **nearly 8,000 Steam releases in H1 2025** carried AI disclosures (up sharply from **~1,000 across all of 2024**; [VGC, 2026](https://www.videogameschronicle.com/news/valve-has-significantly-rewritten-steams-rules-for-how-developers-much-disclose-ai-use/)), with third-party tracking reporting AI-flagged shares climbing from **10.9% (2024) → 19.9% (2025) → 30.8% (2026)** ([GameDevAIHub, 2026](https://gamedevaihub.com/steam-ai-disclosure-guide/)). Yet *developer and enthusiast skepticism intensified simultaneously*: GDC's annual survey noted **52%** worked at firms utilizing GenAI tools while **"no interest" jumped 9 points to 27%** ([VGC, 2026](https://www.videogameschronicle.com/news/valve-has-significantly-rewritten-steams-rules-for-how-developers-much-disclose-ai-use/)).

### 3. The Commercial Case Study: *The Roottrees are Dead* (2023 Midjourney → 2025 Human Art)

No single release proves the commercial upside of **replacing AI art with human craftsmanship** in a deduction game more dramatically than ***The Roottrees are Dead***:

1. **Jam Origins (2023):** Jeremy Johnston created the original genealogical mystery in under a week for **Global Game Jam 2023** using **Midjourney** AI art, then spent 11 months expanding it in Unity into a free browser game on itch.io ([Wikipedia, 2026](https://en.wikipedia.org/wiki/The_Roottrees_are_Dead); [jjohnstongames itch.io, 2025](https://jjohnstongames.itch.io/the-roottrees-are-dead)). Crucially, Johnston **refused to charge for it** specifically because of the AI art—earning only **\$2,000–\$3,000 in optional donations from over 10,000 players** ([Wikipedia, 2026](https://en.wikipedia.org/wiki/The_Roottrees_are_Dead)).
2. **Commercial Remake & Human Artist Replacement (Jan 15, 2025):** Both Johnston and remaster developer Robin Ward (Evil Trout Inc.) opposed selling a game with AI artwork (and Steam initially forbade it when planning began). Ward completely rewrote the game in Godot and commissioned acclaimed board-game illustrator **Henning Ludvigsen** to paint **~70 original multi-character era-researched illustrations**—plus added the *Roottreemania* sequel expansion ([Wikipedia, 2026](https://en.wikipedia.org/wiki/The_Roottrees_are_Dead); [Ludvigsen Portfolio, 2025](https://www.henningludvigsen.com/index.php/project/the-roottrees-are-dead/); [Steam, 2025](https://store.steampowered.com/app/2754380/The_Roottrees_are_Dead/)).
3. **Commercial Payoff & Forensic Trust Lesson:** Released January 15, 2025, the human-illustrated Steam edition **crossed 500 reviews at "Overwhelmingly Positive" in just over a week**, earning glowing coverage from Jason Schreier and funding Ward's next studio project ([Ward, 2025](https://eviltrout.com/blog/2025-01-27-building-the-roottrees/)). **Bonus forensic-era warning:** Even with 100% human art, Ward still had to defend a water-damaged hand angle on Steam forums from hyper-suspicious players seeing *"AI 'tells' where there are none"*—offering original layered Photoshop PSDs as provenance ([Steam Community, 2025](https://steamcommunity.com/app/2754380/discussions/0/597405077977825531/))!

**2026 Studio AI Governance Policy (Recommended Standard for Deduction Games):**
- **Zero Shipped AI Art or Portraits:** In forensic/photo mysteries (*Roottrees*, *Golden Idol*, *Obra Dinn*), players **zoom into every pixel** looking for telltale clues (ring fingers, jacket lapels, era signage). Accidental AI artifacts *literally fabricate false clues*—and trigger public store-page backlash on the exact indie-enthusiast audience that drives word-of-mouth!
- **Zero Machine-Only Localization:** Use human native mystery readers for LQA (avoiding the *Golden Idol* Japanese pronoun leak covered in [Ch. 9](./29_writing_red_herrings_linguistic_puzzles_and_localization.md)).
- **Preserve Human Provenance Files:** Archive layered `.psd`/`.aseprite`/`.blend` WIP commits and artist credits—protecting your launch against false-positive AI accusations during Steam Next Fest and press reviews ([Steam Community, 2025](https://steamcommunity.com/app/2754380/discussions/0/597405077977825531/)).
- **Appropriate Internal-Only Uses:** Automated CI scripts, solver authoring, boilerplate UI code assistance (exempt under Valve's Jan 2026 guidelines), and throwaway Wave-1 placeholder mockups **strictly replaced before public demo or store-page screenshots**.

---

## References & Primary Sources

- [ai-game.dev (2026). *Steam AI Disclosure Rules (2026): Do You Have to Disclose AI?*.](https://ai-game.dev/blog/steam-ai-generated-content-disclosure)
- [arXiv:2109.08293 (2021). *Modeling and Solving Graph Synthesis Problems Using SAT/CP*.](https://arxiv.org/html/2109.08293v1)
- [arXiv:2310.01378 (2023). *On Grid Graph Reachability and Puzzle Games*.](https://arxiv.org/abs/2310.01378)
- [Beachum, K. (2021). *Sparking Curiosity-Driven Exploration Through Narrative in Outer Wilds*. GDC 2021 Slides.](https://media.gdcvault.com/GDC+2021/beachum_gdc_2021(1).pdf)
- [Fyros Games Studio (2026). *Vaudeville: Lessons From an AI-Powered Detective Game*.](https://fyrosgamesstudio.com/ai/vaudeville-ai-detective-game-review)
- [Game Developer (2019). *How Inkle developed its own ancient language for Heaven's Vault*.](https://www.gamedeveloper.com/design/how-inkle-developed-its-own-ancient-language-for-i-heaven-s-vault-i-)
- [Game Developer / Couture, J. (2023). *The Case of the Golden Idol used frequent testing to sharpen its mystery-solving*.](https://www.gamedeveloper.com/business/-the-case-of-the-golden-idol-i-used-frequent-testing-to-improve-its-mystery-solving)
- [Game Developer / Couture, J. (2024). *Immersing players in the culture of a people with language puzzler Chants of Sennaar*.](https://www.gamedeveloper.com/design/immersing-players-in-the-culture-of-a-people-with-language-puzzler-chants-of-sennaar)
- [GameDevAIHub (2026). *Steam AI Disclosure 2026: What to Declare and What It Costs*.](https://gamedevaihub.com/steam-ai-disclosure-guide/)
- [GDConf (2019). *See the 4D level design of Outer Wilds deconstructed at GDC 2020!*.](https://gdconf.com/article/see-the-4d-level-design-of-outer-wilds-deconstructed-at-gdc-2020/)
- [Godot Engine Showcase (2022). *The Case of the Golden Idol*.](https://godotengine.org/showcase/case-of-the-golden-idol/)
- [inkle (2021). *Overboard!* on itch.io.](https://inkle.itch.io/overboard)
- [jjohnstongames (2025). *The Roottrees are Dead (Global Game Jam 2023 version)*. itch.io.](https://jjohnstongames.itch.io/the-roottrees-are-dead)
- [Legal Moves Law Firm (2026). *Steam AI Policy: What Every Game Developer Needs to Know*.](https://legalmoveslawfirm.com/steam-ai-policy/)
- [LoreHub (2026). *Best Narrative Design Tools in 2026*.](https://lorehub.app/best-narrative-design-tools)
- [Ludvigsen, H. (2025). *The Roottrees are Dead — Illustration Portfolio*.](https://www.henningludvigsen.com/index.php/project/the-roottrees-are-dead/)
- [Medium / Cordial Kobold (2025). *Interview with Alex Beachum, creative director of Outer Wilds*.](https://medium.com/@cordialkobold/interview-with-alex-beachum-creative-director-of-outer-wilds-a01bb9631e20)
- [Mythstead (2026). *Ink vs Yarn Spinner: Same Scene, Engines and Localization*.](https://mythstead.com/blog/yarn-spinner-vs-twine-vs-ink)
- [NarrativeFlow (2025). *Twine vs Yarn Spinner vs Ink vs NarrativeFlow*.](https://narrativeflow.dev/blog/twine-vs-yarn-spinner-vs-ink-vs-narrativeflow-which-branching-dialogue-tool-is-right-for-your-game/)
- [Opium Pulses (2023). *Vaudeville Review*.](https://www.opiumpulses.com/article/791/vaudeville-review)
- [Pope, L. (2017a). *Return of the Obra Dinn — TIGSource Devlog (August 2017)*.](https://dukope.com/devlogs/obra-dinn/tig-30/)
- [Pope, L. (2017b). *Return of the Obra Dinn — TIGSource Devlog (November 2017): Fullscreen Dithering*.](https://dukope.com/devlogs/obra-dinn/tig-32/)
- [r/BluePrince (2025). *Dogubomb developer Tonda Ros seminar on playtesting Blue Prince*.](https://www.reddit.com/r/BluePrince/comments/1op9efa/dogubomb_developer_tonda_ros_holds_a_seminar_on/)
- [Sizov, Y. (2026). *tutorial-gui-of-golden-idol (Godot 4 GUI Recreation)*. GitHub.](https://github.com/YuriSizov/tutorial-gui-of-golden-idol/blob/main/TUTORIAL.md)
- [Smith, A. M., & Mateas, M. (2011). *Answer Set Programming for Procedural Content Generation*. IEEE TCIAIG.](https://adamsmith.as/papers/tciaig-asp4pcg.pdf)
- [Smith, A. M., Andersen, E., Mateas, M., & Popović, Z. (2012). *A Case Study of Expressively Constrainable Level Design Automation*.](https://grail.cs.washington.edu/wp-content/uploads/2015/08/smith2012acs.pdf)
- [Smith, A. M., Butler, E., & Popović, Z. (2013). *Quantifying over Play: Constraining Undesirable Solutions in Puzzle Design*. FDG.](https://adamsmith.as/papers/fdg2013_shortcuts.pdf)
- [Steam (2025). *The Roottrees are Dead Store Page*.](https://store.steampowered.com/app/2754380/The_Roottrees_are_Dead/)
- [Steam (2026). *Vaudeville Store Page*.](https://store.steampowered.com/app/2240920/Vaudeville/)
- [Steam Community (2025). *Does the game still have AI art? — The Roottrees are Dead*.](https://steamcommunity.com/app/2754380/discussions/0/597405077977825531/)
- [Steamworks (2024). *AI Content on Steam*.](https://store.steampowered.com/news/group/4145017/view/3862463747997849618)
- [Steamworks Documentation (2026). *Content Survey*.](https://partner.steamgames.com/doc/gettingstarted/contentsurvey)
- [Video Games Chronicle / Robinson, A. (2026). *Valve has "significantly" rewritten Steam's rules for how developers must disclose AI use*.](https://www.videogameschronicle.com/news/valve-has-significantly-rewritten-steams-rules-for-how-developers-much-disclose-ai-use/)
- [Ward, R. (2025). *Building The Roottrees are Dead*. Evil Trout Inc.](https://eviltrout.com/blog/2025-01-27-building-the-roottrees/)
- [Webby Awards (2020). *Outer Wilds — Collaborate Monday*.](https://www.webbyawards.com/collaborate-monday/outer-wilds/)
- [Wikipedia (2026). *The Roottrees are Dead*.](https://en.wikipedia.org/wiki/The_Roottrees_are_Dead)
- [Zucconi, A. (2018). *Shader Showcase Saturday #11: Return of the Obra Dinn*.](https://www.alanzucconi.com/2018/10/24/shader-showcase-saturday-11/)

---

[← Topic Index](../README.md) | [← Previous](./31_procedural_vs_authored_mysteries_and_hybrid_replayability.md) | [Next →](./33_contrasting_candidate_product_profiles.md)
