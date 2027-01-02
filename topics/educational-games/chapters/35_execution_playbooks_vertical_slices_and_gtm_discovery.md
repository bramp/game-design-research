# Chapter 15: B2C Execution Playbooks & Go-To-Market Strategy — 90-Day Comprehension Slices, Overcoming Steam "Edutainment Stigma" & Parent/Learner UA

[← Topic Index](../README.md) | [← Previous](./34_contrasting_candidate_product_profiles.md) | [Next →](./36_comparative_game_evaluation_scorecard.md)

---

## Executive Summary

A brilliant pedagogical thesis and a healthy unit-economics spreadsheet still collapse if a studio builds for eighteen months before testing whether players **both understand more and voluntarily ask for one more turn**—or if it launches on Steam plastered with clip-art chalkboards and *"Learn Algebra Today!"* banner copy that sends core gamers scrolling past in 0.4 seconds.

This chapter translates Chapters 13 and 14 into an executable **day-by-day B2C production and go-to-market playbook**:

1. **The Dual-Track 90-Day Comprehension + Fun Vertical Slice:** De-risking *both* skill transfer (inspired by Valerie Shute's **Stealth Assessment** and IES **What Works Clearinghouse** rigor) and unprompted intrinsic replay *before* spending full production capital.
2. **Quantitative Soft-Launch KPI Kill-Gates:** Objective **Green / Amber / Red** pivot-or-kill thresholds across **Track 1 (Mobile Learning Subscriptions)** via RevenueCat SOSA 2026 data and **Track 2 (Steam/PC Demos)** via Chris Zukowski's empirical demo playtime tiers.
3. **Overcoming Steam's "Edutainment Stigma":** Dissecting the exact storefront framing, tag hygiene, trailer hooks, and copy discipline used by *Kerbal Space Program*, *Turing Complete*, *Terra Nil*, *Human Resource Machine*, *SHENZHEN I/O*, and *Wagotabi*.
4. **Parent vs. Learner Paid UA, Creator Seeding & Grassroots Channels:** Contrasting `#MomTok` / `#Homeschool` / `#GentleParenting` buyer funnels against `#STEMTok` / `#CodeTok` / YouTube educator flywheels (*3Blue1Brown*, *Real Civil Engineer*, *Computerphile*, *Scott Manley*), realistic 2025–2026 mobile **CPI payback math**, **US homeschool/micro-school grassroots seeding (3.408M students + State ESA funds)**, and **Apple Design Award / Google Play Teacher Approved** curation pitches.

For general cross-genre Steam Next Fest rules, physical convention booth ROI math (PAX, GDC, gamescom, TGS), creator key hygiene, and press kit templates, cross-reference [The Indie Game Marketing, Conventions & Publishing Playbook (2016–2026)](../../indie-marketing-publishing/README.md). Throughout this chapter, figures are explicitly tagged **`Disclosed Actual`**, **`Third-Party Estimate`**, or **`Illustrative Model`**.

---

## 1. The Dual-Track 90-Day Comprehension + Fun Vertical Slice

Standard entertainment studios validate one question in pre-production: *"Is it fun?"* Traditional EdTech startups validate one question: *"Can students answer the worksheet afterward?"* Educational games fail whenever teams validate only half of the equation. If it's fun without skill transfer, you built an arcade toy parents eventually cancel. If it teaches without voluntary replay, you built homework kids abandon the moment the parent looks away.

```mermaid
flowchart TD
    D1["Days 1-30: Core Verb & Diagnostic Spec"] --> D1A["Build 1 Greybox Toy / 5-Level Arc (Zero Polish Art)"]
    D1 --> D1B["Author 8-Item Unplugged Pre/Post Transfer Quiz (Near + Far Transfer)"]
    D1A --> D2["Days 31-60: Stealth Assessment & Diegetic Hints"]
    D1B --> D2
    D2 --> D2A["Instrument Telemetry (Latency, Retry Loops, Hint Tiers, Quit Nodes)"]
    D2 --> D2B["Embed 3-Tier Productive-Failure Hint Ladder (Zero Red WRONG Text)"]
    D2A --> D3["Days 61-90: Blind Dual-Gate Playtest (N = 20-40 Target Players)"]
    D2B --> D3
    D3 --> Gate{"Dual Kill-Gate Check"}
    Gate -->|"Pass Learning AND Pass Fun"| Scale["GREEN: Enter Full Production + Build Public Demo / Store Page"]
    Gate -->|"Pass Learning, Fail Fun"| RedoVerb["AMBER: Rebuild Core Verb, Juice & Pacing (Do NOT Buy Art Yet)"]
    Gate -->|"Pass Fun, Fail Learning"| RedoMap["AMBER: Tighten Intrinsic Mechanic Alignment (Cut Broccoli)"]
    Gate -->|"Fail Both"| Kill["RED: Archive Concept & Save Remaining Runway"]
```

### 1.1 Sprint Cadence & Deliverables (`Illustrative Model` Operational Template)

| Phase | Core Engineering & Design Tasks | Learning-Science & Efficacy Tasks | Exit Deliverable |
| :--- | :--- | :--- | :--- |
| **Days 1–30: Core Verb & Diagnostic Spec** | Prototype the **single core interaction loop** (slicing, wiring, orbital thrust, phonetic dragging, party catch-up) with placeholder geometric shapes and satisfying foley. | Write **1–2 concrete behavioral learning objectives** (*"Distinguish equivalent fractions 2/4 and 3/6 without numeric labels"*). Draft a **5-minute unplugged pre-test & post-test** including one *far-transfer* problem visually unlike the game. | Playable 10-minute greybox + printed diagnostic instrument. |
| **Days 31–60: Stealth Telemetry & Productive Failure** | Wire local/anonymized event logging (COPPA-safe!) tracking **time-to-first-action, error clusters, hint requests, abandonment screen, and voluntary replay count**. Build the **3-tier diegetic hint ladder**. | Apply **Valerie Shute's Stealth Assessment** framing (Evidence-Centered Design): map observable gameplay actions directly to latent competency variables so the game adapts difficulty invisibly *without* halting flow for pop-up quizzes ([MIT Press: Stealth Assessment](https://direct.mit.edu/books/oa-monograph/3700/Stealth-AssessmentMeasuring-and-Supporting)). | Instrumented 20-minute slice with zero placeholder blockers. |
| **Days 61–90: Blind Dual-Gate Playtest** | Recruit **20–40 target-age players** *outside* friends-and-family (local library, homeschool co-op, Discord beta). Enforce **silent observation** (never explain UI aloud—if testers need verbal rescue, the onboarding failed!). | Administer pre-test → 25–35 min unassisted play → **5-minute "snack/free-choice" voluntary replay window** (*"You can stop now or keep playing while we pack up"*) → post-test + 1-min parent/learner debrief. | Dual-Gate Greenlight Dossier (**Learning Delta + Voluntary Replay Rate**). |

### 1.2 Dual-Gate Pass Criteria & Legal Claim Guardrail

- **Fun Gate (Minimum Viable Delight):** ≥ **60% of testers** complete the core arc unassisted, **≥ 50% choose to continue playing** during the optional free-choice window (or spontaneously say *"Wait, let me finish this one!"*), and ≤ 10% trigger rage-quits or parent frustration.
- **Comprehension Gate (Minimum Viable Transfer):** Statistically meaningful positive shift from pre-test to post-test on **near-transfer** items (illustrative heuristic: **≥ +20 percentage points or ≥ +0.4σ pilot effect**, recognizing small *N*=20–40 slices are directional discovery tools, *not* confirmatory RCTs!) ([IES WWC ESSA Evidence Guide](https://ies.ed.gov/ncee/wwc/essa); [IES REL Central, Jan 2025](https://ies.ed.gov/rel-central/2025/01/module-3-chapter-3-requirements-evidence-effectiveness-and-design-standards)).
- **FTC Claim Guardrail (*Lumosity* Precedent):** Never translate a small internal 90-day playtest into public medical, IQ, or *"proven school grade boost"* advertising. In January 2016, **Lumos Labs (*Lumosity*) paid \$2 million to settle FTC deceptive-advertising charges** (with a \$50M suspended judgment) for making unsubstantiated claims about improving school, work, and cognitive health ([FTC Press Release, Jan 2016](https://www.ftc.gov/news-events/news/press-releases/2016/01/lumosity-pay-2-million-settle-ftc-deceptive-advertising-charges-its-brain-training-program); [Revision Legal Summary, Jan 2016](https://revisionlegal.com/corporate/revision-legal/lumosity-deceives-the-public-result-is-a-2-million-settlement/)). Market *observable curriculum alignment* and *play-tested engagement* honestly until an independent WWC-standard study is published.

### 1.3 Silent Playtest Observation Log & Transfer Diagnostic Matrix (`Illustrative Model`)

Internal playtests routinely produce false positives when a proud designer hovers behind a child nodding, pointing at glowing buttons, or translating metaphors aloud. Run **strictly silent protocols** using a standardized observation sheet that separates *UI friction*, *pedagogical misconception*, and *genuine emotional delight*:

| Behavioral Event Observed | Naive Misinterpretation | Actual Root Cause & Ticket Action | Telemetry Counter to Pair |
| :--- | :--- | :--- | :--- |
| **Child drags randomly across canvas within 10s** | *"They aren't paying attention."* | Missing visual affordance or overly cluttered HUD competing for working memory. Strip secondary chrome; animate primary draggable piece once. | `time_to_first_valid_action` (`>15s` = Red) |
| **Repeats exact failed input 4+ times** | *"The puzzle is too hard; add a tutorial paragraph."* | Feedback loop fails to communicate *why* the input failed (no diegetic physics recoil, sound pitch shift, or visual contrast). | `identical_error_repeat_count` |
| **Solves in-game level, misses paper post-test** | *"They're bad at standardized tests."* | **Over-scaffolding / pattern-matching exploit.** Player learned a visual shortcut (e.g., *"drag the blue box left"*) without mapping the underlying concept. Add varied visual skins before abstracting. | `near_transfer_delta` vs. `far_transfer_delta` |
| **Laughs, narrates failure aloud, clicks Retry <2s** | *(Often misread as confusion)* | **Productive Failure Gold.** The failure state is emotionally safe, legible, and darkly/slapstick funny—exactly the *Kerbal Space Program* / *Endless Alphabet* hook. Preserve it! | `post_fail_retry_latency` (`<3s` = Green) |
| **Unprompted "Can I show my sister / mom?"** | *"Cute anecdote."* | **Highest-value viral signal in kids/family B2C.** Log exact moment of pride; build a shareable end-of-level artifact (screenshot, badge card, or weekly parent digest blurb) directly there. | `voluntary_free_choice_replay_rate` |

Remember the **two-layer diagnostic rule** when drafting unplugged pre/post tests: pair **four near-transfer items** (using similar visuals/constraints to confirm the core loop taught what you intended) with **two far-transfer items** (completely stripped of game art—plain pencil-and-paper fractions, written truth tables, or verbal Japanese phrases) and **two foil items** (measuring domain skills *not* taught in the slice, proving gains are not mere test-retest familiarity!).

---

## 2. Quantitative Soft-Launch KPI Kill-Gates

Once a vertical slice graduates into soft-launch (Track 1 mobile) or public demo (Track 2 Steam), emotion must yield to empirical cohort gates. Below are operational **Red (Kill/Rework) · Amber (Iterate) · Green (Scale)** benchmarks grounded in **`Disclosed Actual`** datasets.

### 2.1 Track 1: Mobile / Cross-Platform Learning Subscriptions (RevenueCat SOSA 2026 Anchored)

| KPI Metric | RED (Kill / Re-Architect) | AMBER (Iterate Onboarding/Paywall) | GREEN (Scale UA & Content) | Empirical Anchor Source |
| :--- | :---: | :---: | :---: | :--- |
| **D35 Download-to-Paid (Hard Paywall)** | `< 4.0%` | `4.0% – 8.9%` | **`≥ 10.0%`** | RevenueCat SOSA 2026 median **10.7%** ([SOSA 2026 Brief](https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026)) |
| **D35 Download-to-Paid (Freemium)** | `< 1.0%` | `1.0% – 2.0%` | **`≥ 3.0%`** | RevenueCat SOSA 2026 median **2.1%** ([SOSA 2026](https://www.revenuecat.com/state-of-subscription-apps)) |
| **Trial-to-Paid Conversion (7–14d Trial)** | `< 22%` | `22% – 36%` | **`≥ 38% – 43%`** | `<4d` median **25.5%** vs. `17–32d` **42.5%** ([RevenueCat, Sep 2026](https://www.revenuecat.com/blog/growth/free-trial-length)) |
| **Day 0 Cancellation Rate (3-Day Trials)** | `> 60%` | `45% – 60%` | **`< 40%`** | SOSA 2026 median **55.4%** on Day 0 ([SOSA 2026 Brief](https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026)) |
| **Android Involuntary Billing Failures** | `> 30%` of cancels | `18% – 30%` | **`< 15%`** | Play median **31%** vs. iOS **14%** ([SOSA 2026 Brief](https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026)) |
| **Year-1 RLTV per Payer (North America)** | `< \$20` | `\$20 – \$43` | **`≥ \$45+`** | NA median **\$32**; global top quartile **\$44+** ([SOSA 2026](https://www.revenuecat.com/state-of-subscription-apps)) |
| **D60 RPI vs. Blended Paid CPI** | `RPI < 0.4× CPI` | `0.4× – 0.85× CPI` | **`RPI ≥ 1.0× CPI`** (≤6 mo payback) | Hard paywall D60 RPI median **\$3.09** vs. freemium **\$0.38** ([SOSA 2026 Brief](https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026)) |

### 2.2 Track 2: Steam / PC Premium Demos & Wishlist Velocity (*How to Market a Game* Anchored)

Chris Zukowski's empirical Steam Next Fest and standalone demo surveys classify games into lifetime revenue tiers by **median demo playtime**—*not average playtime*, which gets skewed by AFK overnight windows ([How to Market a Game, Oct 2022](https://howtomarketagame.com/2022/10/26/what-is-a-good-median-play-time-for-a-demo-benchmark/); [Wishlist Velocity, Jun 2024](https://howtomarketagame.com/2024/06/04/what-is-wishlist-velocity-and-is-it-a-better-indicator-of-success/)).

```mermaid
xychart-beta
    title "Steam Demo Median Playtime by Lifetime Revenue Tier (Minutes, Zukowski Surveys)"
    x-axis ["Bronze Tier", "Linear Median", "Silver Tier", "Replayable Median", "Gold Tier", "Diamond Tier"]
    y-axis "Median Minutes Played" 0 --> 75
    bar [7, 14, 18, 18.5, 38, 65]
```

| Track 2 Steam KPI Gate | RED (Delay / Redesign Demo) | AMBER (Optimize Hook & Pacing) | GREEN (Commit to Launch Window) | Reference / Cautionary Case |
| :--- | :---: | :---: | :---: | :--- |
| **Demo Median Playtime** | `< 14 min` | `14 – 37 min` | **`≥ 38 min` (Gold) · `≥ 65 min` (Diamond)** | *Forge Industry* (automation builder, sub-10m demo, 2.5K WLs → 104 Week-1 units, **\$1,824 gross**) ([HTMAG Postmortem, Oct 2023](https://howtomarketagame.com/2023/10/31/deconstructing-the-underwhelming-launch-of-a-automation-builder-game/)) |
| **Pre-Launch Wishlist Velocity** | `< 50 / wk` steady | `50 – 250 / wk` | **`≥ 500+ / wk`** (spikes 2K–10K+ w/ creators) | Launch baseline arithmetic: `<5K` WLs ≈ `<\$9.5K` mo-1 gross vs. `50K+` WLs ≈ **`\$95K+`** mo-1 gross ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/indie-game-revenue-data)) |
| **Steam Review Sentiment (First 100)** | `< 75%` (*Mixed*) | `75% – 84%` | **`≥ 85%–95%+`** (*Very / Overwhelmingly Positive*) | Compare *Wagotabi* (**98% / 1,708 rev.**) & *Terra Nil* (**87% / 8,789 rev.**) |

> [!TIP]
> **The "Difficulty Cliff" Quick Fix:** Zukowski cites indie studio *Tower Escape*, whose Steam demo sat at **15 minutes median playtime**—until they shifted the default difficulty to *"Easy,"* immediately jumping median playtime to **42 minutes** ([HTMAG, Oct 2022](https://howtomarketagame.com/2022/10/26/what-is-a-good-median-play-time-for-a-demo-benchmark/)). For educational and systems games, **front-loading early mastery victories** in the first 10 minutes prevents players from feeling "stupid" and quitting before the magic hook lands.

---

## 3. Overcoming Steam's "Edutainment Stigma"

On iOS and Google Play, the word **`Education`** signals safety, guilt-free screen time, and higher willingness-to-pay to parents. On **Steam and Nintendo eShop**, the word **`Edutainment`** (or a headline screaming *"Learn Physics!"*) is **commercial poison**—conjuring memories of clunky 1998 quiz CD-ROMs, condescending narrator voices, and mandatory school assignments ([r/gamedev Thread Analysis, Jul 2024](https://www.reddit.com/r/gamedev/comments/1dtjdb6/why_do_educational_games_suck/)).

### 3.1 How Top-Selling "Stealth Learning" Games Frame Their Store Pages

| Game Title | Real Subject Taught | Actual Storefront Lead Fantasy / Hook | Primary Tags to Emulate | Result Signal |
| :--- | :--- | :--- | :--- | :--- |
| ***Kerbal Space Program*** | Orbital mechanics, rocket staging, Δv | *"Take charge of the space program for the alien race known as the Kerbals... build spacecraft that fly (or don't)."* ([Steam](https://store.steampowered.com/app/220200/Kerbal_Space_Program/)) | `Space`, `Sandbox`, `Simulation`, `Physics`, `Building` | **3.5M+–5M+ copies** (`Disclosed Actual` FY20 / industry cited) |
| ***Human Resource Machine*** | Assembly language, registers, loops | *"Program little office workers to solve puzzles. Be a good employee! The machines are coming... for your job."* ([Steam](https://store.steampowered.com/app/375820/Human_Resource_Machine/)) | `Puzzle`, `Programming`, `Automation`, `Comedy`, `Indie` | Evergreen cult hit; zero "CS curriculum" copy |
| ***SHENZHEN I/O*** | Embedded hardware, circuit I/O, assembly | *"Build circuits. Write code. RTFM."* — Framed as a dark-humor Shenzhen electronics job ([Steam](https://store.steampowered.com/app/504210/SHENZHEN_IO/)) | `Programming`, `Puzzle`, `Simulation`, `Logic`, `Automation` | Benchmark Zachtronics optimization cult classic |
| ***Terra Nil*** | Ecological succession, biome restoration | *"A reverse city builder about ecosystem reconstruction. Turn a barren wasteland into an ecological paradise."* ([Terra Nil](https://www.terranil.com/)) | `City Builder`, `Relaxing`, `Strategy`, `Nature`, `Puzzle` | **8,789 reviews (87%)** + Netflix Games mobile buyout |
| ***Turing Complete*** | Boolean logic, ALU, 8-bit CPU architecture | Leads with **"build a working computer from scratch"** challenge & engineering pride ([Steam](https://store.steampowered.com/app/1444480/Turing_Complete/)) | `Programming`, `Logic`, `Puzzle`, `Automation`, `Sandbox` | **5,915+ reviews** (~213K est. copies at \$19.99) |
| ***Wagotabi*** | Japanese kana, kanji, grammar (JLPT) | **"A Japanese Journey"** — Adventure RPG that *gradually replaces English with Japanese as you explore real towns* ([Steam](https://store.steampowered.com/app/2701720/Wagotabi_A_Japanese_Journey/)) | `RPG`, `Adventure`, `Singleplayer`, `Education` *(secondary!)* | **1,708 reviews (98% Overwhelmingly Positive)** |

### 3.2 Five Tactical Storefront Rules to Kill the Stigma
1. **Never Put "Educational" in the Top 3 Steam Tags:** Steam's *"More Like This"* algorithm matches buyers by the top 3–5 user tags. Placing `Education` at slot #1 matches you against low-budget flashcard apps instead of `Automation`, `City Builder`, `Physics`, or `RPG` buyers.
2. **Sell the Verb + Fantasy in Trailer Seconds 0–5:** Show a rocket wobbling and exploding in KSP, a barren canyon flooding into emerald greenery in *Terra Nil*, or an NPC seamlessly switching speech bubbles from English to Japanese in *Wagotabi*—**zero logo slates, zero textbook bullet lists**.
3. **Reframe "Difficulty" as "Intellectual Flex":** Players reject being *"taught"* like schoolchildren; they *love* mastering an intimidating real-world craft (*"Can you beat the orbital transfer window?"*, *"Build an ALU in fewer NAND gates than your friends"*).
4. **Replace Teacher Narration with Satire, Wonder, or Calm Foley:** Condescending cheerful *"Great job, buddy!"* voiceover triggers instant refund impulses past age 7. Follow *Human Resource Machine*'s deadpan corporate satire or *Terra Nil*'s meditative watercolor soundscape.
5. **Tuck Curriculum / Learning Proof Into the Lower Description & Parent FAQ:** Keep the top fold pure game fantasy, then add a tasteful *"For Educators & Self-Learners"* collapsible note or linked website page detailing concepts covered—letting homeschool parents and curious adults verify depth *without* turning off core gamers.

### 3.3 Before-vs.-After Steam Store Copy Makeover (`Illustrative Model`)

Observe how the exact same **Profile C digital-electronics & assembly game** either dies in Steam's algorithmic graveyard or converts core strategy/puzzle buyers based purely on headline framing:

| Storefront Element | "Edutainment-Poisoned" Version (Avoid!) | "Stealth Learning" Rewrite (High-Converting) |
| :--- | :--- | :--- |
| **Title & Subtitle** | *LogicLab: Learn Boolean Algebra & CPU Design!* | *SILICON FOUNDRY: Wire It Until It Boots* |
| **Short Description (300 chars)** | *"An interactive educational computer science simulator designed for students and beginners to master AND/OR/XOR logic gates and assembly programming at their own pace with quizzes."* | *"Salvage dead microchips, wire raw NAND gates into living processors, and optimize your clock cycles to beat rival fab engineers—before the power grid melts."* |
| **Top 5 Steam Tags** | `Education`, `Software`, `Tutorial`, `Coding`, `Indie` *( algorithmic death! )* | `Automation`, `Puzzle`, `Programming`, `Logic`, `Sandbox` |
| **Screenshot #1** | Clean textbook truth-table diagram with floating teacher mascot | Glowing dark-room blueprint lit by arcing sparks, live signal pulses, and a crisp percentile histogram overlay |
| **Demo Cliffhanger** | Ends after *"Congratulations! You completed Module 1: Binary Addition!"* | Ends right as your custom 8-bit ALU successfully decodes a corrupted distress signal—leaving Module 2's mystery hanging |

---

## 4. Parent vs. Learner Paid UA & Creator Channels

A critical GTM split separates **buyer-directed campaigns** (reaching parents paying for ages 2–12) from **learner-directed campaigns** (reaching teens and adults buying for themselves). Mixing both messages inside one creative guarantees high Cost-Per-Click and dismal conversion.

```mermaid
flowchart LR
    subgraph Parent["Track 1: Parent-Payer Funnel (Ages 2-12)"]
        P1["TikTok / Reels: #MomTok #Homeschool #GentleParenting"] --> P2["Trust Proof: Calm Audio, Zero Ads, Apple/Teacher Badges"]
        P2 --> P3["7-14d Trial + Weekly Digest"]
        P4["Homeschool Co-Ops, Micro-Schools & State ESA Portals"] --> P3
    end
    subgraph Learner["Track 2: Self-Learner / Gamer Funnel (Ages 13-Adult)"]
        L1["YouTube STEM/Eng. Creators & #STEMTok / #CodeTok"] --> L2["Spectacle Proof: Fails, Builds & 'Aha!' Moments"]
        L2 --> L3["45-Min Steam Demo / Free Intro Lesson"]
        L3 --> L4["Wishlist / Buy / D2C Web Sub"]
    end
```

### 4.1 High-Leverage YouTube Educator & Engineering Creators (Profile C & D Goldmine)

Sponsoring or simply gifting clean, non-demanding press keys to **domain-obsessed YouTube creators** outperforms generic variety streamers 5×–20× on wishlist conversion for intellectual games. Verified anchor archetypes:

| Creator Channel | Subscriber / Niche Fit | Best Game Profile Fit | Why Their Audience Converts |
| :--- | :--- | :--- | :--- |
| **[Real Civil Engineer](https://www.youtube.com/@RealCivilEngineerGaming/videos)** | **2.92M+ subscribers**; bridges, dams, physics & logistics (*Poly Bridge 3*, *Timberborn*, *KSP*) ([Playlists](https://www.youtube.com/@RealCivilEngineerGaming/playlists)) | **Profile C** (Physics, Structural, Fluid, Factory Sims) | Tests games *like an actual engineer*, turning structural failure into 300K–1.5M-view comedy gold. |
| **[Scott Manley](https://www.youtube.com/@scottmanley/videos)** | Orbital mechanics, rocket science & spaceflight sims (*KSP* legend) ([Channel](https://www.youtube.com/channel/UCxzC4EngIsMrPmbm6Nxvb-A/about)) | **Profile C** (Aerospace, Physics, Sci-Fi Hard-Sim) | Directly taught millions of players orbital transfers; enormous technical trust halo. |
| **[3Blue1Brown](https://www.youtube.com/c/3blue1brown/videos)** | Visual math, linear algebra, Fourier transforms & ML intuition ([Playlists](https://www.youtube.com/@3blue1brown/playlists)) | **Profile B / D** (Math Visualization, CS/AI Intuition) | Ultra-high-intent self-learner demographic (ideal for *Brilliant*-style high-LTV web subscriptions). |
| **[Computerphile](https://www.youtube.com/watch?v=1rQEGKjcVEM)** | Cryptography, CPUs, algorithms & CS history | **Profile C / D** (Assembly, Hardware, Security, *Turing Complete*) | Core CS students & software engineers actively looking for weekend tinkering games. |

*(Pitching rule: Email creators with a **1-sentence technical hook + 15-second raw GIF + working key directly in the email body**—never ask them to read a 4-page curriculum PDF. For #MomTok / #Homeschool / #GentleParenting micro-creators [5K–50K followers], trade free annual family codes + authentic "quiet car-ride screen time" UGC video briefs.)*

### 4.2 Mobile Paid UA Reality Check (2025–2026 CPI Benchmarks)

Before greenlighting a \$200K paid Meta/TikTok/Apple Search Ads budget, verify **CPI vs. RevenueCat RLTV payback**:
- Across iOS apps tracked by AppsFlyer and summarized by Business of Apps (Nov 2026), **Gaming iOS CPI averaged \$3.20 on ad networks and \$4.80 on social/search in 2026** (vs. \$2.60 / \$6.50 in 2025), while high-intent verticals like Shopping ran **\$7.70–\$8.00** ([Business of Apps CPI, Nov 2026](https://www.businessofapps.com/marketplace/user-acquisition/research/cost-per-install/)).
- Compare that against RevenueCat's **D60 RPI medians**: **\$3.09 (hard paywall)** and **\$0.38 (freemium)** ([SOSA 2026 Brief](https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026)).
- **The Brutal Indie Arithmetic (`Illustrative Model`):** Buying **\$4.80 installs** on a freemium kids app returning **\$0.38 at D60** loses **\$4.42 per install**! Even on a **10% hard-paywall trial conversion** yielding **\$56 net/yr**, blended D60 net cash ≈ \$5.60/install—leaving barely \$0.80 margin before creative production costs. **Therefore, Micro and Lean Indie kids studios MUST prioritize organic channels (Store Editorial, creator UGC, SLP/homeschool word-of-mouth) and only scale paid UA on *adult/parent D2C web funnels* where post-*Epic v. Apple* margins reach 96%+ and annual ARPU clears \$80–\$200/yr.**

### 4.3 Dual-Channel Outreach Playbooks & Short-Form Creative Hook Matrix (`Illustrative Model`)

Generic agency ads fail in educational B2C because **the visual proof that stops a parent's thumb differs completely from what stops a teen or engineer's thumb**:

| Audience & Hashtags | Winning 3-Second Video Hook | Body Proof (Seconds 4–22) | Call-to-Action & Landing Page |
| :--- | :--- | :--- | :--- |
| **Parent Payer** (`#MomTok`, `#Homeschool`, `#GentleParenting`, `#LowStimulation`) | Quiet overhead shot of a toddler playing calmly in a sunny room while mom drinks coffee undisturbed: *"The only screen time I don't feel guilty about..."* | Close-up of hand-drawn wooden-toy physics, **zero flashing timers, zero ads**, calm analog foley, and one sentence showing what skill is exercised (*spatial logic / early phonics*). | Link to **7–14 day Parent Trial + plain privacy summary** (zero hype, clear renewal reminder promise). |
| **Adult / Teen Learner** (`#STEMTok`, `#CodeTok`, `#LearnJapanese`, `#SpaceTok`) | Split-screen dramatic mistake → instant visual *"aha!"*: *"I tried building an 8-bit adder from raw NAND gates and set my testbench on fire."* | Rapid time-lapse of circuit pulses / orbital burn / Japanese sentence unlocking in real-time RPG dialogue without English subtitles. | Direct link to **Steam Demo** (Profile C) or **Web-First Interactive Quiz / App2Web** (Profile D). |

**Cold Outreach Email Blueprint (Steam STEM YouTubers — Max 75 Words):**
1. *Subject:* `[Game Name] — [Concrete Engineering Challenge] (Steam Key Inside)`
2. *Line 1 (Personal Hook):* Reference one specific video they loved (*"Saw your dam-failure build in Timberborn—thought you might enjoy breaking our fluid-pressure solver."*).
3. *Line 2 (Raw GIF + Key):* Embed a 4–6 second exploding/succeeding GIF (`<3 MB`) and paste a **plaintext Steam key right inside the email** (no "reply to request access" friction!).
4. *Line 3 (Zero Pressure):* State embargo date (or *"No embargo, no strings, share or roast as you see fit"*).

---

## 5. Homeschool Co-Ops, Micro-Schools & State ESA Funds (Direct B2C Grassroots)

While institutional K–12 *district RFP sales* are excluded from this B2C playbook, a booming **hybrid consumer-funded education ecosystem** lets lean studios acquire high-retention households directly—bypassing both App Store ad auctions and 18-month school procurement cycles:

1. **Scale of the US Homeschool Market (`Disclosed Actual` / NHERI Synthesis):** According to the **National Home Education Research Institute (NHERI)** (Feb/May 2026), roughly **3.408 million K–12 students** were homeschooled in the United States during the 2024–2025 school year (~6% of school-age children), up from 1.69M in 2016 and 3.135M in 2022 ([NHERI Fast Facts, May 2026](https://nheri.org/research-facts-on-homeschooling/); [NHERI 2024–25 Study, Feb 2026](https://nheri.org/how-many-homeschool-students-are-there-in-the-united-states/)). Homeschool parents actively hunt **ad-free, high-rigor math, coding, language, and history games** and share trusted recommendations aggressively in regional Facebook groups and co-ops.
2. **State Education Savings Accounts (ESAs) — Tax-Advantaged Consumer Wallets:** By 2025–2026, universal-eligibility ESAs became standard across multiple states ([EdChoice, Jan 2026](https://www.edchoice.org/2026-from-universal-eligibility-to-universal-access-the-next-phase-of-school-choice/)). **Texas launched its first ESA program for fall 2026**, projected to serve **~100,000 students at roughly \$10,500/student** ([EdChoice Texas](https://www.edchoice.org/school-choice/programs/texas-education-savings-account-program/); [NavEd Guide](https://nav.education/blog/esa-funds-microschool-state-guide/)), while **Florida's PEP scholarship** averages **~\$8,000/student** (capped at 100K students in 2025–26, uncapping in 2027–28) ([Prenda Florida Guide, Feb 2025](https://www.prenda.com/post/what-is-a-microschool-and-how-do-i-start-one-in-florida)). **Major Benchmark:** **`Brilliant.org` explicitly accepts State ESA / scholarship funds** on its consumer billing page ([Brilliant Ways to Pay](https://brilliant.org/help/pricing-and-plans/ways-to-pay-for-brilliant/)). Offering an **annual D2C web invoice receipt + printable syllabus PDF** makes \$79–\$240/yr subscriptions *effectively free out-of-pocket* for ESA-funded households!
3. **Micro-School Networks (Low-Friction B2B2C Seeding):** Networks like **[Acton Academy](https://actonacademy.org/)** (**300+ learner-driven campuses in 30 countries**), **[Prenda](https://www.prenda.com/post/what-is-a-microschool-and-how-do-i-start-one-in-florida)**, and **[Primer](https://primer.com/)** run agile 8–30 student pods whose guides *choose software directly* without district IT lock-in. Gifting 50 micro-school founders free 1-year *Host / Family* keys seeds word-of-mouth to hundreds of affluent, engaged parents.

### 5.2 ESA Reimbursement Invoice Checklist & Micro-School Seeding Kit

Parents submitting digital-game subscriptions to state ESA portals (such as Florida's Step Up For Students / PEP or Texas's Education Freedom Accounts portal) are frequently **rejected for vague App Store receipts** that say *"In-App Purchase."* Build an automated Stripe D2C **ESA-Ready Receipt PDF** and free **1-Page Co-Op Guide** containing:

- **Itemized Educational Line Item:** Explicit product name, subject domain (*"Interactive Mathematics & Logic Curriculum Software"*), grade/age band, and exact license term (e.g., *12-Month Household Access, Sept 2026 – Aug 2027*).
- **Vendor Identity & Payment Proof:** Legal LLC/Inc. name, mailing address, support email, invoice number, paid status, and **\$0.00 balance due** (no recurring ambiguity!).
- **Scope-and-Sequence Companion PDF (Free Download):** A crisp 2-page PDF mapping game worlds to recognizable topics (*equivalent fractions, logical deduction, Boolean gates, Hiragana/JLPT N5*) plus 3 unplugged dinner-table discussion questions—making homeschool parents feel effortlessly organized and proud to recommend your title in co-op threads.

---

## 6. Storefront Curation, Awards & Trust Signals

For **Profiles A, B, and E**, a single **Apple App Store Editorial feature** or **Google Play Teacher Approved** badge often delivers more high-trust installs than \$100K of paid ads:

| Program / Badge | Submission Mechanism | Core Selection Rubric | Lead Time & Pro Tip |
| :--- | :--- | :--- | :--- |
| **Apple App Store Featuring** | **App Store Connect → Featuring Nominations** ([Apple Help](https://developer.apple.com/help/app-store-connect/manage-featuring-nominations/nominate-your-app-for-featuring/); [Getting Featured](https://developer.apple.com/app-store/getting-featured/)) | Fresh craft, inclusive design, native Apple tech (iPad Split View, Family Sharing, Swift/Metal, VoiceOver, **Kids Category purity**) | Submit **6–8 weeks before launch or major seasonal update** (*Mega Train* drops!). |
| **Apple Design Awards / App Store Awards** | Merit-selected from store catalog; finalists featured globally ([Apple Design Awards 2026](https://developer.apple.com/design/awards/); [App Store Awards 2026](https://developer.apple.com/app-store/app-store-awards-2026/)) | *Delight & Fun*, *Inclusivity*, *Innovation*, *Cultural Impact* (*Pok Pok* won 2021 ADA + 2023 Cultural Impact!) | Never treat awards as luck: obsess over **zero-friction tactile polish, analog audio, accessibility, and inclusive characters**. |
| **Google Play Teacher Approved** | Target age declaration + **Google Play Families** review ([Teacher Approved](https://google.play/business/programs/teacherapproved/); [Families Policies](https://support.google.com/googleplay/android-developer/answer/9893335?hl=en)) | Independent teachers & specialists rate **Design, Appeal, Enrichment, Age Appropriateness, Ad/IAP Appropriateness** | Eliminate all manipulative upsells & keep ads zero/certified; badge appears visibly on Kids tab. |

---

## 7. 12-Month Dual-Track GTM Execution Calendar (`Illustrative Model`)

| Window | Track 1: Mobile Parent/Learner Sub (*Profiles A, B, D, E*) | Track 2: Steam/Switch Premium "Stealth Learning" (*Profile C*) |
| :--- | :--- | :--- |
| **Months 1–3 (Pre-Prod)** | Complete **90-Day Comprehension + Fun Slice**; draft COPPA written security program & zero-3P-SDK build. | Complete **90-Day Core Verb Slice**; test Steam capsule art (zero "education" copy!) & top-5 tag mix. |
| **Months 4–6 (Store Prep)** | Build TestFlight / beta parent panel (30–50 families); launch simple landing page + ESA/homeschool email waitlist. | Publish **Coming Soon Steam page**; begin short-form engineering devlog clips (`#CodeTok` / `#SpaceTok` / GIFs). |
| **Months 7–8 (Soft Launch / Demo)** | Soft-launch in CA/NZ/AU to measure **D0 trial cancel, D35 conv. & Play billing failures**; submit **Apple Featuring Nomination** 8 wks pre-global. | Ship **public Steam Demo** targeting **≥38 min median playtime**; enter **Steam Next Fest** or themed puzzle/automation fest; seed 50–150 STEM YouTubers. |
| **Months 9–10 (Global 1.0)** | Global launch w/ **7–14 day trial + Lifetime anchor**; activate `#MomTok`/`#Homeschool` micro-creator kits & micro-school keys. | Launch **1.0 at full MSRP** (10%–15% launch discount); track first-100 review threshold (`≥85%+`); submit Switch/Netflix port pitches if applicable. |
| **Months 11–12 (Compounding)** | Ship first 2 seasonal toy/content drops; launch **weekly parent progress digest** & Month-1 annual win-back; prepare **US D2C Web-Billing + ESA invoices** once ARR scales. | Release free QoL/community update + Workshop showcase; run first 20%–25% seasonal sale; scope DLC pack or cross-platform mobile port (*Wagotabi* model). |

---

## References

- Acton Academy (2026). *Global Learner-Driven Microschool Network (300+ Campuses)*. [actonacademy.org](https://actonacademy.org/)
- Apple Developer (2026). *Getting Featured, Featuring Nominations, Apple Design Awards 2026 & App Store Awards 2026*. [Getting Featured](https://developer.apple.com/app-store/getting-featured/) · [Nominations Help](https://developer.apple.com/help/app-store-connect/manage-featuring-nominations/nominate-your-app-for-featuring/) · [ADA 2026](https://developer.apple.com/design/awards/) · [App Store Awards 2026](https://developer.apple.com/app-store/app-store-awards-2026/)
- Brilliant.org (Dec 2026). *Ways to Pay (State ESA / Scholarship Funds)*. [brilliant.org](https://brilliant.org/help/pricing-and-plans/ways-to-pay-for-brilliant/)
- Business of Apps (Nov 26, 2026). *Cost per Install (CPI) Rates (AppsFlyer 2025–2026 Data)*. [businessofapps.com](https://www.businessofapps.com/marketplace/user-acquisition/research/cost-per-install/)
- EdChoice (2026). *From Universal Eligibility to Universal Access & Texas ESA Program*. [2026 Trend](https://www.edchoice.org/2026-from-universal-eligibility-to-universal-access-the-next-phase-of-school-choice/) · [Texas ESA](https://www.edchoice.org/school-choice/programs/texas-education-savings-account-program/)
- Federal Trade Commission (Jan 5, 2016). *Lumosity to Pay \$2 Million to Settle FTC Deceptive Advertising Charges*. [ftc.gov](https://www.ftc.gov/news-events/news/press-releases/2016/01/lumosity-pay-2-million-settle-ftc-deceptive-advertising-charges-its-brain-training-program)
- Google Play Console (2026). *Teacher Approved Program & Families Policies*. [Teacher Approved](https://google.play/business/programs/teacherapproved/) · [Families Policies](https://support.google.com/googleplay/android-developer/answer/9893335?hl=en)
- IES / What Works Clearinghouse. *ESSA Tiers of Evidence & REL Central Study Design Standards*. [WWC ESSA](https://ies.ed.gov/ncee/wwc/essa) · [REL Central, Jan 2025](https://ies.ed.gov/rel-central/2025/01/module-3-chapter-3-requirements-evidence-effectiveness-and-design-standards)
- Revision Legal (Jan 8, 2016). *Lumosity's \$2M FTC Settlement: Key Lessons*. [revisionlegal.com](https://revisionlegal.com/corporate/revision-legal/lumosity-deceives-the-public-result-is-a-2-million-settlement/)
- National Home Education Research Institute (Feb & May 2026). *Fast Facts & 2024–2025 US Homeschool Enrollment (3.408M)*. [Fast Facts](https://nheri.org/research-facts-on-homeschooling/) · [2024–25 Study](https://nheri.org/how-many-homeschool-students-are-there-in-the-united-states/)
- NavEd Blog (2026). *ESA Funds for Microschools — Texas Education Freedom Accounts*. [nav.education](https://nav.education/blog/esa-funds-microschool-state-guide/)
- Prenda (Feb 26, 2025). *How to Start a Microschool in Florida (PEP & FES-UA Scholarships)*. [prenda.com](https://www.prenda.com/post/what-is-a-microschool-and-how-do-i-start-one-in-florida)
- Primer (2026). *K–8 Microschool Network Overview*. [primer.com](https://primer.com/)
- RevenueCat (Mar & Sep 2026). *State of Subscription Apps 2026, Brief & Free Trial Length Analysis*. [SOSA 2026](https://www.revenuecat.com/state-of-subscription-apps) · [10-Min Brief](https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026) · [Trial Length](https://www.revenuecat.com/blog/growth/free-trial-length)
- Shute, V., & Ventura, M. (2013). *Stealth Assessment: Measuring and Supporting Learning in Video Games*. MIT Press. [direct.mit.edu](https://direct.mit.edu/books/oa-monograph/3700/Stealth-AssessmentMeasuring-and-Supporting)
- Steam Page Analyzer (Feb 2026). *Indie Game Revenue Data & Wishlist Math*. [steampageanalyzer.com](https://www.steampageanalyzer.com/blog/indie-game-revenue-data)
- Steam Store & Terra Nil Official. *KSP*, *Human Resource Machine*, *SHENZHEN I/O*, *Turing Complete*, *Wagotabi*, *Terra Nil*. [KSP](https://store.steampowered.com/app/220200/Kerbal_Space_Program/) · [HRM](https://store.steampowered.com/app/375820/Human_Resource_Machine/) · [SHENZHEN I/O](https://store.steampowered.com/app/504210/SHENZHEN_IO/) · [Turing Complete](https://store.steampowered.com/app/1444480/Turing_Complete/) · [Wagotabi](https://store.steampowered.com/app/2701720/Wagotabi_A_Japanese_Journey/) · [Terra Nil](https://www.terranil.com/)
- YouTube Educator & Engineering Creators. *3Blue1Brown*, *Real Civil Engineer*, *Scott Manley*, *Computerphile*. [3Blue1Brown](https://www.youtube.com/c/3blue1brown/videos) · [Real Civil Engineer](https://www.youtube.com/@RealCivilEngineerGaming/videos) · [Scott Manley](https://www.youtube.com/@scottmanley/videos) · [Computerphile](https://www.youtube.com/watch?v=1rQEGKjcVEM)
- Zukowski, C. (*How to Market a Game*, 2022–2024). *Demo Median Playtime Benchmarks, Forge Industry Postmortem & Wishlist Velocity*. [Demo Playtime](https://howtomarketagame.com/2022/10/26/what-is-a-good-median-play-time-for-a-demo-benchmark/) · [Forge Industry](https://howtomarketagame.com/2023/10/31/deconstructing-the-underwhelming-launch-of-a-automation-builder-game/) · [Wishlist Velocity](https://howtomarketagame.com/2024/06/04/what-is-wishlist-velocity-and-is-it-a-better-indicator-of-success/)

---

[← Topic Index](../README.md) | [← Previous](./34_contrasting_candidate_product_profiles.md) | [Next →](./36_comparative_game_evaluation_scorecard.md)
