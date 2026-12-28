[← Topic Index](../README.md) | [← Previous](./20_cautionary_postmortems_what_goes_wrong.md) | [Next →](./22_synthesis_gtm_rubric_and_master_bibliography.md)

# Chapter 16: The Small Indie Team Playbook (1–5 Devs, \$0–\$50K Budget) — 24-Month Go-To-Market Roadmap, Weekly Time Budget & Launch Operations

> **Provenance & Epistemic Scope Note:** This chapter is designed as a tear-out operational manual for 1–5 person indie studios operating without a dedicated marketing hire. All external platform rules, review lead times, discount cooldowns, fee structures, and survey benchmarks are tagged **`Disclosed Actual`** (official Valve documentation, studio disclosures, or vendor published rate cards) or **`Third-Party Estimate`** (industry surveys and market-tracking analyses). All worked dollar budgets, weekly time allocations, breakeven projections, and scoring templates are explicitly tagged **`Illustrative Model`** so teams can swap in their own headcount, burn rate, and local contractor quotes without confusing planning assumptions with guaranteed market outcomes.

---

## Executive Operational Premise: Market Without Stopping Shipping

Most small-team marketing failures do not come from ignoring Twitter or skipping a booth at Gamescom. They come from **sequencing errors** and **bandwidth cannibalization**: spending 15 hours a week chasing low-intent social algorithms before a Steam page exists, shipping a "Coming Soon" page two weeks before launch with DIY capsule art, treating Steam Next Fest as a magical bailout for a soft demo, or burning half a year's cash on a single convention before proving median demo playtime.

Three realities define the 2025–2026 operating environment for small indie teams:

1. **Valve's human review queue is no longer a 3-day formality.** Official Steamworks documentation still advises submitting store pages at least 7 business days ahead of going live ([Steamworks Coming Soon Docs, 2026](https://partner.steamgames.com/doc/store/coming_soon); [Steamworks Review Process Docs, 2026](https://partner.steamgames.com/doc/store/review_process)). However, late-2026 submission congestion forced Valve to cancel the February 2027 edition of Steam Next Fest on November 30, 2026—citing surging game, demo, DLC, and Steam Direct onboarding volumes ([Steamworks Next Fest Feb 2027 Cancellation, 2026](https://partner.steamgames.com/doc/marketing/upcoming_events/nextfest/feb_2027); [Theorycraft Marketing, 2026](https://www.theorycraftmarketing.com/steam-next-fest-february-2027-is-cancelled-why-it-happened-and-what-studios-should-do-now)). Crowd-tracked queue reports from November 2026 documented waits up to **47 days** for new Steamworks Verified accounts and **15 days** for build reviews (`Third-Party Estimate`, [HowToMarketAGame, 2026](https://howtomarketagame.com/2026/11/19/3-new-steam-tools/)), and in December 2026 Valve declined third-party demo-focused replacement events designed around the cancelled window ([TechPowerUp, 2026](https://www.techpowerup.com/356016/valve-blocks-third-party-steam-events-as-alternatives-to-next-fest-swamp-review-process)). Your operational roadmap must therefore carry **4–8 week submission buffers** and **never hinge solvency on a single scheduled Valve event**.
2. **Pre-launch momentum dominates post-launch rescue.** In an empirical snapshot comparing all 2024 Steam releases on January 1, 2025 versus February 1, 2026, only **28 games (0.156% of 2024 launches)** earned fewer than 150 reviews in Month 1 yet recovered to pass 500 lifetime reviews (`Third-Party Estimate`, [HowToMarketAGame, 2026](https://howtomarketagame.com/2026/02/12/only-28-games-recovered-from-a-bad-launch-in-2024-what-do-they-have-in-common/)). Almost all commercial breakouts earn early momentum through a 6+ month Coming Soon page, a tested public demo, targeted creator seeding, and Valve's built-in launch surfaces.
3. **Wishlists remain noisy—yet still predictive.** Even after accounting for "wishlist inflation" across 2020–2025 launch cohorts, log-log regressions show total launch wishlists (`R^2 = 0.72` in 2023–2025, `0.77` in 2020–2022) and trailing 30-day wishlist adds (`R^2 = 0.70`–`0.72`; combined `R^2 = 0.75`) remain the strongest pre-launch indicator of commercial traction (`Third-Party Estimate`, [HowToMarketAGame, 2026](https://howtomarketagame.com/2026/10/13/wishlist-inflation-is-real-but-they-are-still-important/)). At the same time, raw Week-1 sales-to-wishlist ratios vary by **10×–20×** across titles, with median >10K-wishlist games converting around **0.17×** (`Third-Party Estimate`, [GameDiscoverCo, 2025](https://newsletter.gamediscover.co/p/the-state-of-steam-wishlist-conversions)), and broader monthly launch cohorts posting a **10.5%** Week-1 median (25th percentile: 4.8%; 10th percentile: 1.9%) ([GameDiscoverCo, 2024](https://newsletter.gamediscover.co/p/revealed-new-data-on-steam-wishlist)).

The goal of this playbook is simple: give a 1–5 person team **exactly** where every dollar goes, **exactly** what to do during 4–6 hours per week while still shipping code, **exactly** when to pass or fail a go/no-go gate, and **ready-to-copy templates** that eliminate blank-page paralysis.

---

## 1. Team Archetypes & Three Worked Budget Tiers (\$0–\$50K)

Before assigning a dollar to marketing, identify your **team archetype** and **risk ceiling**. Small studios destroy morale by copying a \$40,000 funded micro-indie plan onto a \$1,500 side-hustle bankroll—or conversely, hoarding \$40,000 in savings while shipping a \$0 DIY capsule that cuts click-through rate in half.

### 1.1 Team Archetypes (1–5 People)

| Archetype | Typical Size | Dev Cadence | Primary Constraint | Marketing Owner Assignment | Core Strategic Goal |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **A. Solo Bootstrap / Side-Hustle** | 1 dev | 10–20 hrs/wk evenings & weekends | Calendar stamina & personal cash | Solo dev (4 hrs/wk hard cap) | Ship a tight, high-craft game in 9–18 months; protect Steam page conversion and earn "Game #2" runway |
| **B. Lean Commercial Duo / Trio** | 2–3 devs | Full-time (savings or freelance bridge) | Cash runway (12–24 months) | 1 rotating "Biz/GTM Lead" (5–6 hrs/wk; no dev role on launch week) | Break even on development outlay, build repeatable genre community + creator CRM |
| **C. Funded Micro-Indie** | 3–5 devs | Full-time (grant, angel, micro-fund, or Game #1 tail) | Opportunity cost & quality bar | Designated Producer/Co-founder (6 hrs/wk pre-launch, 15+ hrs/wk T-60 to T+14) | Scale into Gold/Diamond visibility tiers (`50K+` wishlists), multi-language launch, and platform/port leverage |

*Provenance:* Operational taxonomy (`Illustrative Model`) synthesized from indie postmortem and publishing-resource frameworks ([Raw Fury Developer Resources, 2026](https://rawfury.com/developer-resources/); [HowToMarketAGame, 2026](https://howtomarketagame.com/benchmarks/)).

### 1.2 Real-World Vendor Rate Card (Market Reference Inputs)

Every budget allocation below is anchored in published 2024–2026 platform fees and third-party vendor ranges rather than arbitrary guesses:

- **Steam Direct Fee (`Disclosed Actual`):** **\$100 USD** per base app (non-refundable; recoupable in the payout after reaching \$1,000 in Adjusted Gross Revenue; cannot be paid with Steam Wallet funds) ([Steamworks Steam Direct Docs, 2026](https://partner.steamgames.com/doc/gettingstarted/appfee)). Valve's standard revenue share is **30%** on the first \$10M qualifying revenue per app, **25%** between \$10M and \$50M, and **20%** above \$50M ([Steamworks Revenue Share Announcement, 2018](https://steamcommunity.com/groups/steamworks/announcements/detail/1697191267930157838)).
- **Steam Capsule & Key Art (`Third-Party Estimate` / Published Rate Card):** Industry consultant Chris Zukowski treats **\$250** as a bare minimum floor for commissioned capsule art and advises against DIY capsules for non-illustrators ([SteamPageAnalyzer Budget Compilation, 2026](https://www.steampageanalyzer.com/blog/indie-game-marketing-budget)). Specialist European studio Krass Kollektiv's December 2026 public rate guide prices a full small-indie Steam capsule painting plus every derived crop (roughly 10 work days) at **€3,000 (~ \$3,300 USD)**, with growing-studio packages at €4,500 (~ \$4,950 USD) ([Krass Kollektiv, 2026](https://www.krasskollektiv.com/blog/steam-capsule-art-cost)).
- **Game Trailer Editing (`Third-Party Estimate`):** Derived from trailer editor Derek Lieu's published market tiers (originally drafted 2020–2022; treat as floors in 2026): **\$500–\$1,000** newcomer editor, **\$3,000–\$6,000** solo professional, **\$10,000–\$20,000** indie editor plus contractors, and **\$40,000–\$100,000+** AAA trailer house ([SteamPageAnalyzer Budget Compilation, 2026](https://www.steampageanalyzer.com/blog/indie-game-marketing-budget)).
- **Localization & LQA (`Third-Party Estimate` / Published Rate Cards):** Vendor published rates sit around **\$0.07–\$0.20 per source word per language** (or **€0.06–€0.17/word** from Allcorrect's 2026 EUR table—Russian lowest at €0.06–€0.09, Simplified Chinese at €0.09–€0.12, core European languages & Japanese at €0.10–€0.14), plus **\$30–\$60/hr** (€27–€53/hr) for native Linguistic QA ([GameDevOutsourcing, 2026](https://www.gamedevoutsourcing.com/blog/game-localization-cost-guide); [IndieGuild, 2026](https://indieguild.dev/guides/how-much-does-game-localization-cost/)). Real indie word counts illustrate why scope discipline matters: *Thronefall* (~18,000 words), *The Last Spell* (~30,000 words), *DREDGE* (~52,000 words), and *Ghost of a Tale* (~80,000 words) ([IndieGuild, 2026](https://indieguild.dev/guides/how-much-does-game-localization-cost/)). Full-year 2024 Valve account data presented at GDC 2025 showed **Simplified Chinese at 33.7%** vs. **English at 33.5%** and **Russian at 8.2%**, while the November 2026 Hardware Survey snapshot (less volatile than Lunar New Year February spikes) showed English at 39.50%, Simplified Chinese at 21.90%, and Russian at 10.22% ([SteamPageAnalyzer Localization Guide, 2026](https://www.steampageanalyzer.com/blog/steam-page-localization-guide); [IndiePump, 2026](https://indiepump.com/steam-localization-languages/)).
- **Press/Key Tooling & PR (`Disclosed Actual` / `Third-Party Estimate`):** `presskit()` and `presskit.gg` (free WordPress plugin syncing Steam assets) cost **\$0** beyond existing web hosting ([dopresskit.com](https://dopresskit.com/); [presskit.gg, 2026](https://presskit.gg/blog/indie-game-press-kit-guide)). Lurkit's Indie tier has been publicly documented starting around **\$89/month** (with first-year indie program discounts reported up to 70%) ([Cloutboost, 2024](https://www.cloutboost.com/blog/keymailer-vs-lurkit-vs-terminals-vs-woovit-whats-the-best-key-distribution-service-for-game-publishers)), while Keymailer offers a free-to-start inbound tier with paid campaign packages ([Keymailer Pricing](https://keymailer.co/pricing/); [Lurkit for Indie](https://www.lurkit.gg/indie)). Scoped indie PR campaigns run around **~\$5,000** per Zukowski, versus €2,000–€6,000/month for retained agencies ([SteamPageAnalyzer Budget Compilation, 2026](https://www.steampageanalyzer.com/blog/indie-game-marketing-budget)).
- **Digital Showcases, Expos & Paid Creator Seeding (`Disclosed Actual` / `Third-Party Estimate`):** Online showcase entry fees typically range **\$100–\$1,000** (e.g., The MIX ~\$500; Zukowski suggests capping total annual online fest fees around \$3,000 and **only paying if Steam featuring is guaranteed**) ([SteamPageAnalyzer Budget Compilation, 2026](https://www.steampageanalyzer.com/blog/indie-game-marketing-budget)). Physical indie booths run **€3,337** (small) to **€5,337** (big) at Gamescom's Indie Arena Booth (2026 pricing), **€1,999–€11,499** at Home of Indies, **€299** (subsidized selected indie booth) at gamescom dev Indie Expo, and **€299 demo table / €1,995 demo station** plus pass at Nordic Game—before flights, lodging, shipping, and lost dev weeks ([Trapster Festival Guide, 2026](https://www.trapster.gg/blog/indie-game-festivals-2027); [FirstLook Gamescom Guide, 2026](https://firstlook.gg/blog/gamescom-2026-indie-dev-guide/)). Pay-per-view short-form creator platforms like Trapster publish a **\$3,000 minimum campaign budget** plus a **20% service fee** (reporting a platform-claimed \$0.25 median cost per Steam wishlist pre-fee across 29 campaigns) ([BountyBoard, 2026](https://www.bountyboard.gg/blog/best-gaming-influencer-platforms-for-indie-studios)).
- **Legal Review (`Third-Party Estimate`):** Marketplace data across US attorneys puts the **average flat fee to review a publishing contract at \$520** (broad general publishing contracts, not exclusively video game agreements), while full custom drafting or studio startup packages typically run **\$1,000–\$5,000** ([ContractsCounsel Review Cost, 2026](https://www.contractscounsel.com/b/publishing-contract-review-cost); [ContractsCounsel Drafting Cost, 2026](https://www.contractscounsel.com/b/publishing-contract-cost); [Legal Moves Law Firm, 2026](https://legalmoveslawfirm.com/packages/)).

### 1.3 Three Line-by-Line Marketing Budget Allocations (`Illustrative Model`)

> **Important Label — `Illustrative Model`:** These three columns represent disciplined *external marketing & GTM cash budgets* excluding founder living expenses, engine licenses, and core production art/audio. If your budget sits at **\$0**, treat the \$2,000 column as a trade-off ladder: borrow/barter capsule art first, raise \$100 for Steam Direct via freelance hours, and keep every other row at \$0 until the demo validates traction.

| Line Item | Tier 1: Bootstrap / Side-Hustle (\$0–\$2K) — Worked \$2,000 | Tier 2: Lean Commercial Self-Pub (\$5K–\$15K) — Worked \$12,000 | Tier 3: Funded Micro-Indie (\$25K–\$50K) — Worked \$40,000 | Primary Purpose & Hard Rule |
| :--- | :---: | :---: | :---: | :--- |
| **1. Capsule Artist & Logo** | **\$1,000** (50.0%) | **\$2,500** (20.8%) | **\$4,500** (11.25%) | Single highest-ROI spend. Full set of 4 store capsules + 3 library assets; Tier 3 adds a 1.0/seasonal override variant. |
| **2. Trailer Editor** | **\$0** (0.0%) | **\$3,000** (25.0%) | **\$8,000** (20.0%) | Tier 1: self-edit raw gameplay. Tier 2: entry solo pro (reveal + launch cutdowns). Tier 3: multi-trailer package (reveal, Next Fest, launch, vertical shorts). |
| **3. Localization Tier** | **\$200** (10.0%) | **\$2,000** (16.7%) | **\$8,500** (21.25%) | Tier 1: **store page only** (ZH-CN + RU + PT-BR/ES). Tier 2: store pages + ~5K–10K UI/text into top 2–3 wishlist languages. Tier 3: 10K–18K words across 4–6 core languages + hourly LQA. |
| **4. Press / Key Tooling & PR** | **\$100** (5.0%) | **\$600** (5.0%) | **\$5,500** (13.75%) | Always includes Steam Direct (\$100). Tier 1: free `presskit.gg`/`dopresskit` + SullyGnome. Tier 2: + domain, mailer, short-run Lurkit/Keymailer. Tier 3: + scoped ~\$4,800 launch PR push. |
| **5. Events / Optional B2B Pass** | **\$200** (10.0%) | **\$1,200** (10.0%) | **\$4,500** (11.25%) | Zero flights in Tier 1. Tier 2: 1–2 Steam-featuring online showcases (e.g., The MIX ~\$500) + local pass. Tier 3: 1 targeted shared booth / B2B pass *only* if scorecard ≥ 70/100. |
| **6. Creator / Paid Seeding** | **\$0** (0.0%) | **\$1,000** (8.3%) | **\$4,000** (10.0%) | Never pay for generic PR blasts. Tier 2: controlled A/B ad creative test or 1–2 micro-creators. Tier 3: Trapster-scale vertical campaign (~\$3,600 w/ fee) or targeted YouTube integrations. |
| **7. Contingency Reserve** | **\$200** (10.0%) | **\$900** (7.5%) | **\$3,000** (7.5%) | Locked until post-demo or launch. Funds emergency capsule refresh, extra trailer re-cut, font licensing, or a post-launch v1.1 push. |
| **8. Legal Review (Entity/IP)** | **\$300** (15.0%) | **\$800** (6.7%) | **\$2,000** (5.0%) | Tier 1: basic entity/filing hygiene & free Raw Fury templates. Tier 2: flat-fee contract/contractor IP review. Tier 3: LLC, trademark search/filing, IP assignments, or publisher contract review. |
| **TOTAL (`Illustrative Model`)** | **\$2,000** (100.0%) | **\$12,000** (100.0%) | **\$40,000** (100.0%) | **Rule:** Never reallocate Line 1 (Capsule) or Line 7 (Reserve) into physical travel or unproven ad networks. |

```mermaid
xychart-beta
    title "Illustrative Marketing Budget Allocation by Tier (USD)"
    x-axis ["Capsule", "Trailer", "Loc", "Tools/PR", "Events", "Creators", "Reserve", "Legal"]
    y-axis "Allocation (USD)" 0 --> 9500
    bar [1000, 0, 200, 100, 200, 0, 200, 300]
    bar [2500, 3000, 2000, 600, 1200, 1000, 900, 800]
    bar [4500, 8000, 8500, 5500, 4500, 4000, 3000, 2000]
```

*Chart note (`Illustrative Model`):* Left bar = **\$2,000 Bootstrap**, middle bar = **\$12,000 Lean Commercial Self-Pub**, right bar = **\$40,000 Funded Micro-Indie**. Notice the **structural inversion** across scale: at \$2,000, **50% goes to the capsule artist** because every future impression multiplies through that single image; at \$40,000, **localization (\$8,500) and multi-trailer production (\$8,000)** overtake the capsule once non-English audiences and multi-beat launches become commercially decisive.

---

## 2. The 4–6 Hour Weekly Marketing Operating Rhythm

Full-time coding plus unstructured "marketing guilt" creates the worst possible outcome: 12 scattered hours of doom-scrolling Reddit, tweeting devlogs to other indie developers, and tweaking button shaders while missing a festival submission deadline by 48 hours.

The antidote is a **strictly timeboxed 5-hour weekly operating cadence** (adjustable to 4 hours for solo side-hustles, or 6 hours for a duo/trio GTM lead). Marketing happens in the **same fixed block every weekday**, ending when the timer rings—except during launch window (T-30 to T+14), when code freezes and the GTM lead expands to launch operations.

```mermaid
flowchart LR
    Mon["Mon (60m): Metrics & Deadlines"] --> Tue["Tue (60m): Creator CRM & Research"]
    Tue --> Wed["Wed (60m): Capture & Asset Factory"]
    Wed --> Thu["Thu (60m): Store, Demo & Playtest Loop"]
    Thu --> Fri["Fri (60m): Community, Outreach & Log"]
    Fri --> Gate{"Monthly 90m Review"}
    Gate -->|"Signal Strong"| Scale["Double Down on Top Beat"]
    Gate -->|"Signal Weak"| Fix["Rework Hook, Capsule, or Demo"]
    Scale --> Mon
    Fix --> Mon
```

### 2.1 The Exact Mon–Fri 5-Hour Micro-Task Schedule (`Illustrative Model`)

| Day & Timebox | Exact Actions (No Improvisation) | Concrete Output Artifact | Target Tooling (Free / Low-Cost) |
| :--- | :--- | :--- | :--- |
| **Monday — 60 min**<br>*Telemetry, Calendar & Deadlines* | 15m: Check Steamworks wishlist adds, deletes, median demo playtime, top regions, and store-page visits (`UTM` tags only for logged-in web clicks).<br>20m: Audit upcoming festival/showcase deadlines (next 60 days) and Valve review-queue windows.<br>25m: Draft 1 sentence summarizing last week's single win and pick **one** marketing deliverable for Friday. | Updated 1-row weekly KPI log + calendar alerts set 14 days before every deadline. | Steamworks Sales & Traffic Reports; [UTM Analytics](https://partner.steamgames.com/doc/marketing/utm_analytics); [HTMAG Festivals Directory](https://howtomarketagame.com/festivals/) |
| **Tuesday — 60 min**<br>*Creator CRM Curation* | 40m: Pick 1 comparable Steam game; inspect Twitch `Channels` tab (past 90–365 days, 50–2,000 avg viewers) and YouTube `first look` uploads (10K–500K subs) for channels covering that exact subgenre.<br>20m: Add **10–15 verified creators** (name, platform, email, recent comp video covered, 1-line personalization hook) to your master spreadsheet. Over 12 months, that passively yields **500–750 targeted contacts**. | +10–15 qualified rows in Creator CRM (never scrape unvetted megastars). | [SullyGnome](https://www.steampageanalyzer.com/blog/how-to-get-streamers-to-play-your-game); TwitchTracker; YouTube search; Google Sheets |
| **Wednesday — 60 min**<br>*Gameplay Capture & GIF/Clip Factory* | 30m: Capture 3 clean 10-second clips straight from the latest dev build (HUD toggled cleanly, crisp mechanic payoff, zero 5-second logo intros).<br>20m: Cut 1 GIF for Steam store description / pitch emails + 1 vertical clip (15–30s) *only if your genre fits short video*.<br>10m: Drop raw B-roll into your press kit's `b-roll/` cloud folder so creators can grab clips effortlessly. | 1 usable GIF + 1 vertical clip + updated B-roll folder (also feeds future trailers). | OBS Studio; DaVinci Resolve (free); `presskit.gg` / Google Drive |
| **Thursday — 60 min**<br>*Product-as-Marketing & Store Hygiene* | 30m: Review **one** real friction point from playtester footage, demo drop-off, or Steamworks tags/screenshots; file a concrete bug/UX ticket for the dev sprint.<br>30m: Execute **one** conversion upgrade (e.g., rewrite first 2 lines of short description, add localized store blurb, verify Steam Deck readability, update FAQ, or prepare next festival pitch paragraph). | 1 shipped player-facing store/onboarding improvement or festival submission draft. | Steamworks Store Editor; [Steam Playtest](https://partner.steamgames.com/doc/features/playtest); Steam Page Checker |
| **Friday — 60 min**<br>*Outbound Outreach, Batching & Inbox Zero* | 25m: Send **10 personalized creator/press pitches** (or festival submissions / peer-bundle inquiries)—never mass BCC.<br>20m: Reply to Steam Discussion posts, Discord playtester feedback, and mailing-list questions.<br>15m: Close all marketing tabs and write Monday's next priority so weekend/next-week coding stays uninterrupted. | 10 sent outreach emails + answered player threads + clean desk for coding. | Plain Gmail/business email; MailerLite/Buttondown; Discord; Steam Discussions |

*Weekly total: **300 minutes (5.0 hours)**. For a **4-hour** solo side-hustle, trim Wednesday to 30m (only capture once every two weeks) and Thursday to 30m. For a **6-hour** GTM lead on a 4–5 dev team, add 60m on Tuesday for publisher/grant/porting correspondence and cross-studio Complete-the-Set bundle networking.*

### 2.2 High-ROI Work vs. Cargo-Cult Distractions (Ruthless Filter)

| High-ROI Work (Do First — Compounds Forever) | Low-ROI / Situational (Cap Strictly) | Cargo-Cult Busywork (Cut Immediately) |
| :--- | :--- | :--- |
| Polishing the **first 15 minutes** of the demo so median playtime climbs from 12m to 40m+ | Posting weekly TikToks/Shorts (high variance; batch from Wednesday clips only) | Arguing in X/Twitter `#indiedev` threads where buyers are mostly other developers |
| Building a **300–600+ row comp-matched creator CRM** ([HTMAG, 2026](https://howtomarketagame.com/2026/02/12/only-28-games-recovered-from-a-bad-launch-in-2024-what-do-they-have-in-common/) flags `<300` creators as under-reached) | Devlog YouTube videos (worthwhile *only* if you already enjoy editing and hook players outside gamedev) | Spending 2 months writing a custom press-kit website from scratch instead of using `presskit.gg` |
| Hitting **free curated showcase deadlines** & **Steam themed fests** (e.g., RTS, Racing, Turn-Based, Couch Co-op) | Discord server events (great for core playtesters; awful top-of-funnel acquisition) | Paying for X/Twitter ads, generic Fiverr "50K promo blasts," or uncurated festival badges without Steam featuring |
| Localizing **store page metadata + top-wishlist languages** (starting with Simplified Chinese) | Paid Meta/Reddit/TikTok ads *only* after organic store conversion proves strong | Redesigning the studio logo or launching merchandise before hitting 5,000 wishlists |
| Reaching out to **adjacent indie peers** for Complete-the-Set Steam bundles pre-launch | Running a Kickstarter (only if you already bring an email list and spare 3 months of fulfillment ops) | Going dark in stealth until launch day ("shadowdrop" without an existing huge audience) |

---

## 3. Master 24-Month Pre-Launch to Year-2 Post-Launch Roadmap

Treat **24 months** as the benchmark cycle for a focused 1–5 person commercial indie project. Shorter games (e.g., 3–6 month co-op horror or "friendslop" prototypes) compress Phases 1–4 proportionally while **still protecting a minimum 6-month Coming Soon runway** wherever possible—because Zukowski's 2026 recovery study found virtually every "failed then viral" title skipped that 180-day window ([HowToMarketAGame, 2026](https://howtomarketagame.com/2026/02/12/only-28-games-recovered-from-a-bad-launch-in-2024-what-do-they-have-in-common/)). Longer 3-year strategy/narrative builds simply stretch Phase 1 and Phase 3 while locking the same final 12-month launch funnel.

```mermaid
flowchart TD
    P1["M-24 to M-18: Concept & Genre-Tag Stress Test"] --> G0{"Gate 0: Comps & Core Hook Clear?"}
    G0 -->|"No: Crowded/Unclear"| Pivot["Pivot Hook, Scope, or Genre"]
    Pivot --> P1
    G0 -->|"Yes"| P2["M-18 to M-12: Vertical Slice, Capsule Art, Queue & Reveal"]
    P2 --> G1{"Gate 1: Page Live, CTR & WL/wk Healthy?"}
    G1 -->|"Below Tier"| FixPage["Re-cut Capsule/Tags/GIFs"]
    FixPage --> P2
    G1 -->|"Pass"| P3["M-12 to M-6: Tiered Playtests, Demo v1 & Fest Apps"]
    P3 --> G2{"Gate 2: Demo Median Playtime >= 18-38m?"}
    G2 -->|"No: < 12m"| FixDemo["Fix First 15 Mins Before Outreach"]
    FixDemo --> P3
    G2 -->|"Pass"| P4["M-6 to M-3: Standalone Demo Launch & Creator Seeding"]
    P4 --> P5["M-3 to M-1: Next Fest / Backup Fest, Price & Embargo"]
    P5 --> G3{"Gate 3: T-30 WL & Velocity Check"}
    G3 -->|"< 7K w/ Easy Upside"| Delay["Delay 60-90d & Push Demo/Creators"]
    Delay --> P4
    G3 -->|"Go"| Launch["T-7 to T+14: Launch Week War Room"]
    Launch --> Post["M+1 to M+24: Discounts, Updates, Bundles & Ports"]
```

### 3.1 Phase 1: Month -24 to Month -18 — Concept, Comps & Genre-Tag Stress Test

Before writing production code beyond a greybox prototype, prove the game lives in an addressable Steam "neighborhood."

- **Build your 5-comp matrix:** Pick 5 released Steam games sharing your core tags, price band, visual ambition, and realistic team size (not *Hades* or *Hollow Knight* if you are 2 people with \$12K). Record each comp's launch year, price, review count, top tags, visual framing, demo existence, and top Twitch/YouTube creators.
- **Run the "Clone-Proof & Hook" check:** Evaluate whether your premise is an easily replicated surface gimmick (e.g., shallow single-joke simulator) or a deep, emergent hook with distinctive art direction. Late-2026 AI cloning anxieties make one rule clear: if your genre is *both* trendy and easily copied from screenshots, stay quieter early and **keep a polished playable demo loaded and ready to ship** if a clone appears ([HowToMarketAGame, 2026](https://howtomarketagame.com/2026/11/11/how-clone-proof-is-your-game-4-signs-to-check/)).
- **Check jank tolerance & buyer appetite:** Match your production budget to the genre's buyer psychology. Strategy, city-builder, roguelike deckbuilder, and horror/co-op buyers buy multiple titles a year; fighting-game and high-polish Souls-like audiences punish jank mercilessly ([HowToMarketAGame, 2026](https://howtomarketagame.com/2026/07/30/is-friendslop-saturated/)).
- **Lock core entity, Steamworks onboarding & name clearance:** Run basic trademark/Steam search collisions early so you do not rename after collecting 10,000 wishlists. **Start Steamworks onboarding and tax/bank verification early** (and pay the \$100 Steam Direct fee per app): remember the **3-week post-AppID wait** required before first-time Steamworks developers can request Steam keys ([Steamworks Keys Docs, 2026](https://partner.steamgames.com/doc/features/keys)), *plus* potential **4–7 week verification backlogs** observed in late 2026 ([HowToMarketAGame, 2026](https://howtomarketagame.com/2026/11/19/3-new-steam-tools/)).
- **Internationalize code strings from Day 1:** Keep every UI label, dialog line, and tooltip in external localization tables (CSV/JSON/PO) with CJK-compatible font fallbacks—avoiding \$50–\$90/hr post-hoc localization engineering rework ([GameDevOutsourcing, 2026](https://www.gamedevoutsourcing.com/blog/game-localization-cost-guide)).
- **Funding / Publisher Fork (M-18 Decision):** If pursuing external funding, grants, or a publisher, assemble a crisp pitch deck, MNDA, and scenario P&L using open-source industry templates such as [Raw Fury's Developer Resources](https://rawfury.com/developer-resources/). Decide firmly by M-15 whether you are pitching or self-publishing so pitch meetings do not consume demo production.

### 3.2 Phase 2: Month -18 to Month -12 — Vertical Slice, Capsule Art, Reveal & Steam Page Live

Your Steam page should go live **at least 6–12 months before launch**—and Valve notes there is no strong downside to having a page up even two years ahead as long as art direction and core features remain consistent ([Steamworks Coming Soon Docs, 2026](https://partner.steamgames.com/doc/store/coming_soon)).

- **Commission Capsule Art & Logo (M-16):** Deliver a concise creative brief (3 comp capsules you want to sit beside, core mood, single clear focal silhouette that reads at small thumbnail size, transparent vector logo). Confirm exact Valve dimensions before export:
  - **Store Capsules:** Header `920 × 430 px`, Small `462 × 174 px`, Main `1232 × 706 px`, Vertical `748 × 896 px` ([Steamworks Store Graphical Assets](https://partner.steamgames.com/doc/store/assets/standard); [Krass Kollektiv Sizes Guide, 2026](https://www.krasskollektiv.com/blog/steam-capsule-art-sizes)).
  - **Library Assets:** Library Capsule `600 × 900 px`, Library Hero `3840 × 1240 px` (no embedded text), plus transparent PNG Library Logo ([Steamworks Library Assets](https://partner.steamgames.com/doc/store/assets/libraryassets)).
  - **Compliance rule:** Artwork and game name **only**—Valve rejects review scores, award laurels, discounts, or promotional slogans baked into capsules ([Steamworks Review Process Docs](https://partner.steamgames.com/doc/store/review_process)).
- **Cut your 60–90 second Gameplay Reveal Trailer (M-15):** Show raw gameplay in **seconds 0–3** (skip studio logos), establish genre + player fantasy by second 10, escalate tension/synergy in the middle, end on title + "Wishlist on Steam" slate. Export a clean 16:9 master plus a 30s loopable cutdown.
- **Stage Press Kit & Mailing List (M-14):** Launch a fast single-page press kit (`presskit.gg` or `dopresskit`) with factsheet, 6–12 watermark-free `1920×1080+` screenshots, transparent logos, trailer download, B-roll clip, and contact email ([presskit.gg, 2026](https://presskit.gg/blog/indie-game-press-kit-guide)). Add a low-friction email opt-in widget on your site/demo footer.
- **Submit Steam Page with Buffer (M-13):** Mark "Ready for Review" **4–6 weeks before your planned announcement date**—not 7 days—to absorb both Valve's baseline 7-business-day guidance and 2026 queue congestion ([Steamworks Coming Soon Docs](https://partner.steamgames.com/doc/store/coming_soon); [HowToMarketAGame, 2026](https://howtomarketagame.com/2026/11/19/3-new-steam-tools/)). Click **Post as Coming Soon** quietly 48 hours *before* your announcement beat to verify tags, regional pages, mobile rendering, and wishlist buttons live.
- **Execute Reveal Beat (M-12):** Publish Reveal Trailer + press kit + **UTM-tagged** links (`utm_source`, `utm_medium`, `utm_campaign`) across Reddit genre subreddits, newsletter, Discord, and a focused 25–50 outlet/creator pitch wave. Remember: Steam UTM reports only track logged-in web browser sessions (and respect cookie opt-outs), so treat UTM wishlist counts as a **relative channel ranking**, not absolute totals ([Steamworks UTM Analytics Docs](https://partner.steamgames.com/doc/marketing/utm_analytics)).
- **Post-Reveal Audit:** Wait 14 days, then record your Coming Soon Launch wishlists against Zukowski's September 2026 benchmarks (see Section 6).

### 3.3 Phase 3: Month -12 to Month -6 — Tiered Playtests, First Public Demo & Festival Applications

This is where **product-market fit** is either earned or exposed cheaply while you still have runway to fix it.

- **Tier 1 Private Playtest (M-11, 10–25 testers):** Record screen + mic sessions over Discord/Watch-Parties *without guiding players*. Fix every spot where 2+ testers stall, quit, or misread a UI affordance.
- **Tier 2 Gated Steam Playtest (M-9 to M-8, 100–500 testers):** Create a **Steam Playtest child AppID** from *Associated Packages & DLC* rather than handing out main-app keys—keeping playtest playtime, wishlists, and reviews cleanly isolated from your base game ([Steamworks Playtest Docs](https://partner.steamgames.com/doc/features/playtest)). Enable *Limited Signup* on your Coming Soon page so players can click "Request Access" while you admit waves (e.g., 50 → 200 → 500) and gather structured exit-survey feedback.
- **Festival & Showcase Application Blitz (M-12 to M-6):** Map every deadline 6–9 months out using [HowToMarketAGame's Festivals tracker](https://howtomarketagame.com/festivals/) and official Steamworks themed fest announcements (Couch Co-op, Racing, RTS, Rhythm, Medieval, Turn-Based, etc.). Prioritize **free curated digital showcases** (Day of the Devs, Wholesome Direct, Steam themed fests) and **free-booth juried awards** (e.g., Tokyo Game Show's *Selected Indie 80*, PAX Rising) before considering paid booths ([Trapster Festival Guide, 2026](https://www.trapster.gg/blog/indie-game-festivals-2027)).
- **Verify Demo Scope & Save Carry-Over (M-7):** Build a vertical slice **25–45 minutes long** (or 1–2 replayable runs for roguelikes/tactics) that hits one thrilling climax, ends cleanly with an oversized **"Wishlist Full Game"** CTA button (plus optional short feedback survey), and preserves save progress into the full game where applicable. Never release an unpolished tutorial crawl; Valve itself cautions that shoppers judge purchase intent directly from demo quality ([Steamworks Demos Update, 2024](https://store.steampowered.com/news/group/4145017/view/4155211502162971562)).
- **Localize Store Page First (M-7):** Spend \$150–\$300 translating *just your store page* (short/long description, feature bullets, screenshot captions) into Simplified Chinese, Russian, Spanish, PT-BR, German, French, Japanese, and Korean—measuring regional wishlist share over the next 90 days to decide which languages deserve full in-game translation ([IndiePump, 2026](https://indiepump.com/steam-localization-languages/)).

### 3.4 Phase 4: Month -6 to Month -3 — Standalone Demo Launch, Localization Lock & Early Creator Seeding

Valve's July 2024 "Great Steam Demo Update" fundamentally changed demo strategy by letting demos operate like free standalone releases ([Steamworks Demos Update, 2024](https://store.steampowered.com/news/group/4145017/view/4155211502162971562)).

- **Decide: Standalone Demo Store Page vs. Button-Only:**
  - *Enable a separate Demo Store Page* **only if** your Playtest median playtime is already Silver/Gold+ (18–38+ minutes) and crash-free—because enabling the page unlocks **public demo user reviews** (which help strong games convert in charts like *New & Trending*, but hurt buggy demos) ([Steamworks Demos Update, 2024](https://store.steampowered.com/news/group/4145017/view/4155211502162971562)).
  - *Keep button-only initially* if your build is experimental or early, then flip the standalone store page checkbox on once review-safe.
- **Submit Demo Build 4–5 Weeks Early (M-6):** Buffer for review queues. Plan your **wishlister/follower email notification**—Valve allows timing this free email blast when launching the demo (hold it if launching quietly before a showcase or Steam Next Fest Press Preview) ([Steamworks Demos Update, 2024](https://store.steampowered.com/news/group/4145017/view/4155211502162971562)).
- **Early Creator Seeding Wave 1 (M-5 to M-4):** Before touching mega-streamers, email **100–150 small/mid-tier subgenre creators** (50–1,000 Twitch avg viewers; 5K–100K YT subs) from your Tuesday CRM. Why seed *before* Next Fest? Real-world case studies show demos jump dramatically (e.g., 7,000 → 42,000 wishlists when combining a strong demo launch, Next Fest, and a creator pickup like Real Civil Engineer) ([HowToMarketAGame, 2025](https://howtomarketagame.com/2025/08/26/the-demo-effect-from-7000-wishlists-to-42000/)), *and* creators often discover bugs or pacing dull spots you can fix before launch.
- **Content & Localization Lock (M-4 to M-3):** Freeze all narrative/UI source strings in your highest-return languages (guided by actual country-by-country wishlist telemetry rather than guesswork). Reserve 10–25 native LQA tester hours per language to catch font clipping, overflow buttons, and broken variables ([GameDevOutsourcing, 2026](https://www.gamedevoutsourcing.com/blog/game-localization-cost-guide)).
- **Register for Your Single Steam Next Fest Slot (M-4):** Every game gets **ONE** Steam Next Fest lifetime appearance ([Steamworks Next Fest Docs](https://partner.steamgames.com/doc/marketing/upcoming_events/nextfest)). Verify registration deadlines *and* maintain a **Plan B** showcase calendar (themed fests, creator festivals, independent demo showcases)—essential after Valve's cancellation of February 2027 Next Fest displaced hundreds of launch schedules ([Steamworks Next Fest Feb 2027 Cancellation](https://partner.steamgames.com/doc/marketing/upcoming_events/nextfest/feb_2027)).

### 3.5 Phase 5: Month -3 to Month -1 — Steam Next Fest Execution, Pricing Lock & Press Embargo Outreach

- **Steam Next Fest Operational Workback** (grounded in [Steamworks Next Fest Workback Timeline](https://partner.steamgames.com/doc/marketing/upcoming_events/nextfest) + 2026 queue buffer):
  - **T-6 to T-5 weeks:** Check **Developer Preview Page** to verify your 1–2 chosen categories and tags place you in the right genre rails; submit demo build for review if targeting Press Preview (Valve states **5 weeks prior** for Press Preview, **3 weeks prior** absolute minimum—build in 1 extra week during high-volume cycles).
  - **T-11 days (Press Preview):** Have your demo live and stable for Valve's press list; email **200–350 targeted creators & press** with a direct link, 2-sentence hook, and short GIF—do **not** gate a public demo behind keys.
  - **Day 1–2 (Randomized Window):** First days of Next Fest are randomized across most hubs before shifting to personalized behavioral recommendations ([Steamworks Next Fest Docs](https://partner.steamgames.com/doc/marketing/upcoming_events/nextfest)). Do *not* panic if Day 1 traffic looks flat; actively post a Steam Event announcing your Next Fest update and run scheduled developer livestreams.
  - **Post-Fest Decision:** Valve notes many players download demos intending to play *after* Next Fest ends; state clearly on your demo home screen if/when you will deactivate it ([Steamworks Next Fest Tips](https://partner.steamgames.com/doc/marketing/upcoming_events/nextfest/tips)). Strong consensus favors keeping a polished demo live post-fest unless it cannibalizes short narrative playtimes (e.g., <2-hour horror/adventure games).
- **Early Access vs. 1.0 & Pricing Lock (T-45 days):**
  - Lock **Early Access** status before release—Steam **cannot** convert a "Released" product backward into Early Access ([Steamworks Early Access Docs](https://partner.steamgames.com/doc/store/earlyaccess)). Note that EA launches typically show slightly lower Month-1 wishlist conversion (~20% median vs. ~30% for 1.0 in one 2024 analysis) because players hold back waiting for 1.0 ([GameDiscoverCo, 2024](https://newsletter.gamediscover.co/p/how-user-reviews-affect-your-games)).
  - **Avoid EA price increases inside the 30-day launch window:** Any base-price increase in *any* currency triggers a **30-day cooldown** blocking discounts—even Seasonal Sales ([Steamworks Discounting Docs](https://partner.steamgames.com/doc/marketing/discounts)). If raising price at 1.0, either increase **31+ days before launch** or **31+ days after the launch discount ends**.
  - **Launch Discount Rule:** Optional, must be configured *before* release, runs **7–14 days**, **10%–40% max** (Valve suggests **10%–15%**; note **20%+** automatically triggers wishlist notification emails!) ([Steamworks Discounting Docs](https://partner.steamgames.com/doc/marketing/discounts)). Setting a **10%–15%** launch discount preserves margin while your *release* notification already emails wishlisters—check Valve's Seasonal Sales calendar so a 7-day launch discount + 30-day release cooldown clears your target Steam Summer/Winter/Autumn/Spring Sale if desired ([Steamworks Seasonal Sales Docs](https://partner.steamgames.com/doc/marketing/discounts/seasonalsales)).
- **Submit Final Release Build Early (T-30 to T-21 days):** Submit the **full release build** (not the demo!) on the default branch after testing a fresh Steam-library install on a clean machine, verifying menu-exit doesn't crash, matching Unity/engine data folder names, and checking all Valve checklists ([Steamworks Review Process Docs](https://partner.steamgames.com/doc/store/review_process); [Steamworks Release Process Docs](https://partner.steamgames.com/doc/store/releasing)). Remember Steam's mandatory **14-day Coming Soon minimum** is already satisfied.
- **Launch-Date Collision Check & Press Embargo (T-21 days):** Inspect SteamDB upcoming releases and Valve's Personal Calendar window to avoid launching the exact hour as a mega-AAA or major genre rival ([Steamworks Personal Calendar Docs](https://partner.steamgames.com/doc/marketing/visibility/personalcalendar)). Send **Release State Override** keys (capped generally at **2,500 total beta/press keys**, never sold!) to embargoed press and trusted creators (`100–250+` launch wave) with a clear lift time ([Steamworks Keys Docs](https://partner.steamgames.com/doc/features/keys)). Remind reviewers politely that Steam key activations **do not count** toward the store page's main user-review percentage score ([Steamworks User Reviews Docs](https://partner.steamgames.com/doc/store/reviews)).
- **Lock Complete-the-Set Peer Bundles (T-14 days):** Reach out to 1–2 friendly, already-released peer games in your exact subgenre to launch a **Complete the Set** collaborative bundle (max 3 bundles display directly under your Buy button; bundle price should stay impulse-friendly and above Valve's \$0.49 currency minimum per package) ([Steamworks Bundles Docs](https://partner.steamgames.com/doc/store/application/bundles); [Collaborative Bundles Docs](https://partner.steamgames.com/doc/store/application/bundles/collaborative)). Zukowski calls this "peloton aerodynamics": *Peglin* reported **\$150,000** in bundle-attributed revenue from collaborative launch bundles, and *Nomad Survival* saw a **15× launch-window spike** settling to **2× daily baseline** over the next 30 days (`Disclosed Actual` via developer interviews, [HowToMarketAGame, 2022](https://howtomarketagame.com/2022/12/14/bundling-is-giving/)). Note: every collaborator must re-approve changes whenever items or discount percentages change.

### 3.6 Phase 6: Launch Week Day-by-Day War Room (`T-7 to T+14`)

Zero major code refactors after **T-7**. Assign one person solely to player triage, reviews, and creator responses; everyone else handles hotfixes only.

| Day | Primary Objective | Exact Operational Checklist |
| :--- | :--- | :--- |
| **T-7** | Final Lock & Release Candidate | Verify approved build & store checklist green. Test clean-PC download, cloud saves, achievements, Steam Deck text legibility, and default language detection. Lock Launch Discount % (7–14 days). |
| **T-5** | Embargo Wave 2 & Assets | Follow up *once* with non-responsive Tier-1/2 creators (short 2-line bump + key if requested). Stage launch-day trailer on YouTube (`Unlisted`), Steam launch announcement draft, and Discord `@everyone` text. |
| **T-3** | Social Proof & Community Prep | Pin "Known Issues / Launch FAQ / Bug Report Form" thread in Steam Discussions & Discord. Confirm Complete-the-Set peer bundle collaborators have approved final bundle state. |
| **T-1** | Go-Live Rehearsal | Double-check launch date/time (avoid Friday late afternoon; **Tuesday–Thursday morning PT** gives you full weekday hotfix & press coverage). Verify Steam store assets match launch trailer thumbnail. Confirm backup contact & crash-log alerts work. |
| **T-0 (Launch Day)** | Clean Execution & Rapid Triage | Press **Release App** during business hours with team online. Flip YouTube trailer public; publish Steam Launch Announcement; send mailing-list blast + Discord ping; send final creator reminder ("Out now, embargo lifted"). Refresh Steam Discussions, Discord, and *Newest* reviews every 90 minutes. **Ship zero cosmetic patches—hotfix crashes/softlocks only.** |
| **T+1** | First 24-Hour Review & Crash Sweep | Push **Hotfix 1.0.1** fixing top 3 crash/save/control blockers; post transparent patch notes thanking early reporters. Thank every streamer playing live in chat (quietly—never hijack their chat with sales pitches!). |
| **T+2 to T+3** | Momentum & Review Velocity | Monitor review count approaching 10 → 50 → 100+ threshold (organic trust unlocks sharply once Positive/Very Positive badge displays). Email any creator who jumped on *T-0/T+1* clips with a genuine thank-you + 2 extra keys for co-op/giveaways if appropriate. |
| **T+4 to T+7** | Second Creator Wave & Data Check | Send launch-week "We're Live + Early Reviews" note to Tier-2/3 creators who ignored pre-launch keys. Export Week-1 sales, refund rate, median playtime, and country revenue breakdown. Fix localization bugs surfaced by top non-English regions (often China, Russia, Germany, Japan). |
| **T+8 to T+10** | Discovery Queue & Discount End Prep | Track post-launch Discovery Queue wave (Zukowski's Feb 2025 study showed Discovery Queue driving 32%–54% of 10-day post-launch traffic across tiers: Bronze 22K impressions, Silver 126K, Gold 250K, Diamond 665K — [HTMAG Benchmarks](https://howtomarketagame.com/benchmarks/)). Post "Week 1 Thank You + Upcoming Fixes" news event. |
| **T+11 to T+14** | Launch Discount Close & Retro | Watch the final 48h bump before your 7–14 day Launch Discount expires (`10am Pacific`). Log full postmortem metrics (spend, WL conversion, refund %, top countries, creator ROI). Give the team **3–5 mandatory rest days** to prevent burnout before Month +1. |

### 3.7 Phase 7: Month +1 to Month +24 — Long-Tail Operations, Discount Ladder & Platform Expansion

Steam's 30-day **Release Cooldown** locks custom discounts for 30 days after launch (and 30 days after a launch discount *ends* for Seasonal Sales if overlapping) ([Steamworks Discounting Docs](https://partner.steamgames.com/doc/marketing/discounts); [Seasonal Sales Docs](https://partner.steamgames.com/doc/marketing/discounts/seasonalsales)). After Day 30, manage your catalog systematically across 24 months:

- **Disciplined Discount Stairstep (`Illustrative Model` aligned to Valve rules):** Valve explicitly advises easing into discounts slowly rather than slashing 50%–75% weeks post-launch ([Steamworks Discounting Docs](https://partner.steamgames.com/doc/marketing/discounts)). Every custom discount requires a **30-day cooldown** before the next discount (Steam's 4 major Seasonal Sales—Spring, Summer, Autumn, Winter—are **exempt** from 30-day *discount* cooldowns, though not from release or price-increase cooldowns). Always hit **≥20%** when you want automatic **wishlist email notifications** triggered ([Steamworks Discounting Docs](https://partner.steamgames.com/doc/marketing/discounts)):
  - **M+2 to M+4:** First post-launch custom or Seasonal Sale: **20%** off (first email blast to remaining wishlisters!).
  - **M+5 to M+8:** **25%–30%** off paired with a content update or Steam themed fest.
  - **M+9 to M+12:** **33%–40%** off (1-year anniversary beat + new Complete-the-Set bundle wave).
  - **M+13 to M+18:** **50%** off (unlocks budget-conscious wishlist cohorts & bundle "order bump" buyers).
  - **M+19 to M+24:** **60%–66%** off (reserve 75%–90% for Year 3+ or right before announcing Game #2!).
- **Spend Your 5 Update Visibility Rounds Wisely:** Every base game starts with **5 Update Visibility Rounds** (shared across Early Access and 1.0—do *not* burn them on minor bugfix patches!). Each round stays active on the Steam front page (shown to owners and wishlisters) for **up to 30 days**, requires a community announcement posted within the past 30 days, and **typically does not display during major seasonal sales** ([Steamworks Update Visibility Rounds Docs](https://partner.steamgames.com/doc/marketing/visibility/update_rounds)). Save Rounds 1–5 strictly for major content drops, 1.0 exits, language additions, or DLC launches—ideally timed outside Summer/Winter Sales.
- **Add New Complete-the-Set Bundles Every Quarter:** Whenever an indie peer in your genre approaches *their* launch, offer to join their launch bundle so you draft behind their New & Trending wave ([HowToMarketAGame, 2022](https://howtomarketagame.com/2022/12/14/bundling-is-giving/)).
- **Console, Mobile & Subscription Evaluation (M+6 Gate):** Do **not** self-fund console devkits/porting or negotiate subscription buyouts on faith. Evaluate porting *only* when Steam passes commercial proof (typically `>= 10,000–25,000 units` or `>= 500 Positive/Very Positive reviews`, plus clear controller/Deck affinity). Evaluate three paths:
  1. **PC Game Pass / Apple Arcade / Netflix / PS Plus pitch** — Best for high-review, genre-distinct games seeking guaranteed non-recoupable licensing cash to fund Game #2.
  2. **External Porting Partner (Rev-Share or Co-funded)** — Preserves dev focus while capturing Switch / PS5 / Xbox / iOS long tail (watch QA certification costs and patch-parity obligations).
  3. **Direct DLC / Soundtrack / Supporter Pack** — Cheapest margin expansion if your base game has strong engagement (note Zukowski's March 2026 DLC benchmark reports high dispersion: Bronze 1.5% / \$80, Gold 3.3% / \$8.6K, Silver outlier 40% / \$11.6K, Diamond 18% / \$1.07M median DLC revenue — [HTMAG Benchmarks](https://howtomarketagame.com/benchmarks/)).

---

## 4. Genre-Specific Playbook Adjustments Matrix

Generic marketing advice collapses when applied blindly across genres. A 3-hour hand-drawn detective adventure, a physics couch-party racer, and a 40-hour colony sim convert players via completely different funnels. Cross-reference the sibling research monographs linked below for deep mechanical and commercial genre context.

| Genre & Sibling Monograph Link | Demo Length & Leave-Live Rule | Top Acquisition Channel | Trailer Hook (Sec 0–5) | Launch Pricing & Sale Sensitivity (`Illustrative Model`) | Steam Languages Priority | Core Pitfall to Avoid |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Point-and-Click / Narrative Adventure**<br>*(See [Point-and-Click Monograph](../../point-and-click/README.md))* | **20–40 min** (Act 1 cliffhanger; **consider removing or shrinking** if total game < 3–4 hrs to avoid spoiler saturation) | Curated showcases (Day of the Devs, LudoNarraCon), adventure press, cozy/narrative YouTubers, IGF | Expressive character portrait + witty dialogue hook + atmospheric zoom into clickable scene | **\$12.99–\$19.99**; relies on crisp reviews & deep M+12+ discounts (no replay loop) | EN, DE (historic adventure stronghold), ZH-CN, FR, ES, RU (high text count—budget carefully!) | Shipping 40K+ unedited words → prohibitive localization bill, or showing the puzzle twist in the trailer |
| **Top-Down / Arcade Racing**<br>*(See [Top-Down Racing Monograph](../../top-down-racing/README.md))* | **10–25 min** (2–3 tracks + time-trial leaderboard ghost; **keep live**, or ship split-screen/Remote Play slice) | Racing/simcade YouTubers, Steam Deck community, Steam Racing Fest, GIF-ready drifts & crashes | Mid-drift apex slide + spark shower + tight pack photo-finish or track-trap chaos in 3 seconds | **\$9.99–\$19.99** (solo simcade higher; couch-party lower with 4-pack/Remote Play appeal) | EN, ZH-CN, DE, FR, ES, PT-BR, JA, RU (ultra-low word count = cheap full 8–10 language loc!) | Building online multiplayer netcode before proving solo drift feel; ignoring controller/Deck defaults |
| **Squad Tactics / Strategy / City-Builder**<br>*(See [Squad Tactics & Shmup Monograph](../../squad-tactics-shmup/README.md))* | **45–90+ min** (unlimited sandbox turn limit or 3 tactical missions; **MUST keep live**—fans obsess over depth) | Strategy YouTubers (long-form 45m+ runs!), Turn-Based/RTS/City-Builder fests, modding/Workshop hooks | Zoomed-out battlefield/settlement morphing cleanly to tactical pause, line-of-sight cones, and crisp victory payoff | **\$14.99–\$29.99** (deep value/hour tolerance; **best genre for Early Access** with roadmaps) | EN, ZH-CN (massive strategy share!), RU, DE, FR, ES, PL, JA, KO | Under-scoping UX/tooltips in demo; burning all 5 Update Visibility Rounds on tiny EA balance patches |
| **Co-op Horror / "Friendslop"**<br>*(See [HTMAG Friendslop Analysis, 2026](https://howtomarketagame.com/2026/07/30/is-friendslop-saturated/))* | **1–2 chaotic rounds** (works seamlessly with proximity voice chat; **keep live**—multi-creator replayability fuels contagion) | Twitch/TikTok/Shorts clips, proximity-chat funny moments, **300–600+ mid-tier variety streamers**, Steam Scream Fest | 1 calm task immediately shattered by grotesque monster scream + ragdoll panic in <4 seconds | **\$4.99–\$9.99** (impulse "buy 4 copies for the Discord squad" friction threshold; note *Mage Arena* sold 624K copies in a week at ~\$3.7M net — [HTMAG, 2026](https://howtomarketagame.com/2026/07/30/is-friendslop-saturated/)) | EN, ZH-CN, RU, ES, PT-BR, JA, KO (very low word count; audio/mic cues carry comedy) | Over-engineering photoreal assets for 2 years instead of shipping chaotic social hooks in 3–9 months; launching pure horror in overcrowded October slots |
| **Roguelike / Deckbuilder**<br>*(See [HTMAG Bundling & Demo Benchmarks](https://howtomarketagame.com/2022/12/14/bundling-is-giving/))* | **1 complete biome / Act 1** (~30–60m, repeatable; **MUST keep live**—creators do 5–20 demo videos!) | Dedicated roguelike YouTubers (seed sharing!), Turn-Based Thursday Fest, **Complete-the-Set peer bundles** | Absurd combo trigger (numbers exploding, crisp card/relic synergy chain, juicy hit-stop/SFX) | **\$12.99–\$19.99** (high replayability supports strong Day-1 conversion & bundle order bumps) | EN, ZH-CN, JA, KO, DE, FR, ES, PT-BR, RU (moderate UI/keyword strings—lock templates early!) | Unclear card/icon readability at 1080p stream compression; refusing to nerf/buff broken fun combos fast in beta |

*Note on Genre Risk:* In Zukowski's 2026 comeback dataset (28 games recovering from <150 Month-1 reviews to 500+), **21% were Horror**, **14% were Friendslop** (with overlap into horror), and **11% were Adult**—underscoring that voracious, novelty-hungry subgenres forgive late discovery far more than prestige narrative or arcade niches ([HowToMarketAGame, 2026](https://howtomarketagame.com/2026/02/12/only-28-games-recovered-from-a-bad-launch-in-2024-what-do-they-have-in-common/)).

---

## 5. Launch-Day Runbook & Emergency Triage Playbook

Bad launches rarely fail all at once; they fracture in the first **6–72 hours** when exhausted developers freeze or argue in Discord. Pre-agree on the **exact trigger → response protocol** *before* pressing Release App.

```mermaid
flowchart TD
    T0["Launch T+0 to T+14 Telemetry"] --> Check{"Primary Crisis Trigger?"}
    Check -->|"Crash / Softlock / Save Wipe"| Bug["Code Freeze Broken: Ship Hotfix in 4-12h + Pinned Apology"]
    Check -->|"Reviews Dip Mixed (<70%)"| Rev["Categorize Top 20 Negatives: Bug vs Balance vs Expectation"]
    Check -->|"Streamer Blows Up (>10x Spike)"| Viral["Surge Mode: Live Chat Thanks, Fix Streamer Pain, Fast Clip Pin"]
    Check -->|"Misses WL / <150 Revs @ Day 30"| Low{"Check Brigador / Rescue Criteria"}
    Rev --> Fixable{"Technical / Onboarding Fixable in 14d?"}
    Fixable -->|"Yes"| Patch["Patch + Reply Calmly + Invite Re-Review Update"]
    Fixable -->|"No: Core Hook"| Low
    Low -->|"Meets 3+ Rescue Triggers"| Relaunch["60-90d Overhaul: Intro, Loc, Historic Low & Update Round"]
    Low -->|"No: Exposed & Soft"| Next["Ship Clean v1.1 + Sunset Ops -> Start Game #2"]
```

### 5.1 Scenario A — Game-Breaking Bug, Crash-on-Launch, or Save Wipe
- **Hour 0–1:** Confirm repro steps immediately. Post a **short, non-defensive pinned Steam Announcement** + Discussion sticky: *"We see [issue], repro confirmed, testing hotfix, ETA [X hours]. Workaround: [steps]."* Never delete negative threads or argue about "your PC specs."
- **Hour 1–8:** Reproduce on a fresh Steam build, revert any risky last-minute change, push to a `beta_hotfix` branch for 3–5 Discord volunteers to verify, then promote to `default`.
- **Hour 8–24:** Post concise patch notes (`v1.0.1`), reply **politely and specifically** to the affected negative Steam reviews noting the exact patch that fixed their crash (*"Fixed in v1.0.1 — thank you for flagging this"*). Players frequently flip negative launch reviews when addressed within 24 hours.

### 5.2 Scenario B — Launch-Day Reviews Dip to "Mixed" (`40%–69%` Positive)
Do **not** push random content. Export and tally your first 20–50 negative reviews into four buckets:
1. **Technical / Performance / Controls** (crashes, resolution, unbindable keys, missing Steam Deck font scaling) → **Emergency sprint (Days 1–7).**
2. **Onboarding / Balance / Difficulty Wall** (first 30 minutes unfair, cryptic UI, soft-locked quest) → **High-priority tuning patch (Days 3–14).**
3. **Expectation Mismatch** (players thought it was co-op, 30 hours long, or deckbuilder vs. linear) → **Immediate store-page rewrite** (tags, first 2 lines, trailer opening) + clear Steam FAQ so refunds slow immediately.
4. **Core Concept Rejection** (*"boring loop," "not fun"*) → Accept honestly. Do **not** spend 6 months rewriting a rejected core; ship clean maintenance fixes, learn why Playtest/Demo missed it, and apply to Game #2.

### 5.3 Scenario C — A Big Streamer or Clip Unexpectedly Blows Up (`5×–50×` CCU/Sales Spike)
- **Within 2 hours:** Verify server capacity (if multiplayer/leaderboards), pause planned social promos so your team watches the broadcast quietly for **live UX bugs**, and **prepare a 4-hour hotfix** only if the streamer hits a show-stopping crash.
- **Same day:** Leave **one** brief, humble thank-you note in business email/X (never spam chat or beg for links). Check whether players are searching a misspelling or asking "how to play with friends" and pin the answer in Steam Discussions.
- **Days 2–5:** Harvest momentum **ethically**—email 50–100 adjacent mid-tier creators noting *"Players of [Genre] jumped on this week ([Current Review %] across [X] reviews)—here's a key if you want to test it."* Do **not** drop a surprise discount during an active organic peak! Let full-price demand clear first.

### 5.4 Scenario D — Launch Misses Wishlist Expectations (`<150 Reviews` at Day 30)

Remember the empirical baseline: only **28 of 2024's Steam releases (0.156%)** climbed from `<150` Month-1 reviews to `500+` lifetime reviews ([HowToMarketAGame, 2026](https://howtomarketagame.com/2026/02/12/only-28-games-recovered-from-a-bad-launch-in-2024-what-do-they-have-in-common/)). Distinguish sharply between a **true *Brigador*-style rescue candidate** and a **sunk-cost trap**.

**The *Brigador: Up-Armored Edition* Relaunch Benchmark (`Disclosed Actual`):** Stellar Jockeys shipped *Brigador* out of Early Access on June 2, 2016 to weak commercial awareness and mixed accessibility reception, then executed a disciplined 12-month overhaul relaunched on June 2, 2017 as ***Brigador: Up-Armored Edition***—adding a **brand-new introductory campaign**, **difficulty rebalancing** to ease new players in, **achievements**, visual/explosion upgrades, **full multi-language localization** (German, Russian, Japanese, French, Spanish, Brazilian Portuguese, plus Chinese/Korean cited on Wikipedia), a new music EP, and a **30% relaunch discount** ([Rock Paper Shotgun, Apr 2017](https://www.rockpapershotgun.com/brigador-new-vehicles-and-sale); [Rock Paper Shotgun, Jun 2017](https://www.rockpapershotgun.com/brigador-up-armored-edition-relaunches-the-mech-combat-game); [Wikipedia — Brigador](https://en.wikipedia.org/wiki/Brigador)). Crucially, *Brigador* had genuine critical admirers (e.g., Rock Paper Shotgun praising its tabletop destruction spectacle) and a fixable onboarding/localization gap—not an unfixable core loop.

**Mandatory Rescue vs. Move-On Criteria (Check at Day 30–45):**

| Test Criterion | **Attempt 1 Bounded Relaunch Push** (Needs **3+ YES**) | **Ship v1.1 & Start Game #2** (Any **2+ NO** on Core Signal) |
| :--- | :--- | :--- |
| **Pre-Launch Exposure** | Coming Soon page was live `<180 days`, *no* demo ever shipped, **OR** `<300` creators emailed ([HTMAG, 2026](https://howtomarketagame.com/2026/02/12/only-28-games-recovered-from-a-bad-launch-in-2024-what-do-they-have-in-common/)) | Already ran 6–12 mo Coming Soon, Next Fest, demo, Discovery Queue, and 300+ creator outreach—and shoppers still passed |
| **Core Engagement** | **Full-game median playtime > 2.5 hours**, AND repeat multi-stream creator behavior exists | Median playtime `< 45–60 min` (outside intentionally short horror/narrative) and zero repeat creator play |
| **Genre Tailwind** | Horror, Co-op/Friendslop, deep Strategy, or cult-accessible niche with strong regional upside (e.g., missing ZH-CN/RU!) | Crowded commodity niche (generic 2D puzzle-platformer / unremarkable twin-stick) with no differentiated visual hook |
| **Runway Cost** | Team can execute a scoped **4–8 week** patch + beta outreach + historic-low discount + 1 Update Visibility Round without debt | Relaunch requires 9–12 months of unpaid crunch with zero new cash buffer |

*Operational Execution for a Bounded 30-Day Rescue (per [HTMAG, 2026](https://howtomarketagame.com/2026/02/12/only-28-games-recovered-from-a-bad-launch-in-2024-what-do-they-have-in-common/)):* Bugfix + add one tangible free content/onboarding feature on a **beta branch** → spend **30 days pitching 300+ fresh creators** before shipping → launch the update alongside a **new historic-low discount (≥10% deeper than prior low, ≥20% for wishlist email)** + **1 Update Visibility Round** → **avoid "free-to-keep" desperation giveaways** (Zukowski's 2026 data found free-to-keep reviews *excluded* from paid counts, cratered historic lows, and yielded <50 paid reviews afterward). If **nothing moves after 30 days**, honor your agreement: **ship v1.1 clean, maintain basic bugfixes, carry your mailing list + creator CRM + peer relationships forward, and start Game #2.**

---

## 6. Go / No-Go Gate Thresholds

Never evaluate your project with vibes ("people on Discord said it looks cool!"). Evaluate every phase transition against **observable Steamworks telemetry** calibrated to published Zukowski (2022–2026) and GameDiscoverCo (2024–2025) tiers. Remember Goodhart's Law: **never buy bot wishlists, fake reviews, or low-intent giveaways to hit a number**—that poisons algorithmic comparables without adding real buyers.

> **Benchmark Provenance:** Tier figures below are `Third-Party Estimate` survey medians compiled by [HowToMarketAGame Benchmarks](https://howtomarketagame.com/benchmarks/), [Demo Median Playtime Study (2022)](https://howtomarketagame.com/2022/10/26/what-is-a-good-median-play-time-for-a-demo-benchmark/), [Wishlist Velocity Guide (2024)](https://howtomarketagame.com/2024/06/04/what-is-wishlist-velocity-and-is-it-a-better-indicator-of-success/), [Game Launch / Personalized Calendar Update (June 2026)](https://howtomarketagame.com/2022/09/26/how-many-wishlists-should-i-have-when-i-launch-my-game/), and [GameDiscoverCo (2024–2025)](https://newsletter.gamediscover.co/p/the-state-of-steam-wishlist-conversions). Zukowski's lifetime gross revenue tiers are: **Bronze** \$0–\$10K · **Silver** \$10K–\$249K · **Gold** \$250K–\$999K · **Diamond** \$1M+. CTR and demo-to-wishlist targets are `Illustrative Model` diagnostic heuristics because raw CTR naturally *falls* as low-intent impression volume scales ([HTMAG CTR Note, 2022](https://howtomarketagame.com/2022/09/14/what-is-a-normal-click-through-rate-or-wishlist-rate-on-steam/)).

| Gate Milestone | Metric | Red (Stop / Fix Before Scaling) | Yellow (Conditional / Iterate) | Green (Strong Go — Scale Outreach) | Exact Action When Below Threshold |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Gate 1: Steam Page Live (Day 14 + Steady State)** | Launch Wishlists (First 14 days, Sept 2026 tiers) | `< 79` (Bronze: 23–68) | `79–441` (Silver) | `442–1,575+` (Gold/Diamond) | Do **not** buy ads. Re-check capsule thumbnail contrast at `184×69` / small-capsule scale, verify top 5 Steam tags match top-selling comps, replace cinematic screenshots with readable mid-action frames, re-cut trailer first 5s. |
| **Gate 1 (cont.)** | Weekly Organic Wishlists (non-event baseline) | `< 15 / wk` (Bronze: 0–40) | `15–120 / wk` (Silver) | `120–300+ / wk` (Gold/Diamond: 100–3,000) | Verify storefront impression share & tag neighborhood; test new capsule concept against comp grid; check if you actually announced outside gamedev bubbles. |
| **Gate 1 (cont.)** | Store-to-Wishlist Click Conversion *(heuristic)* & Wishlist Deletes | High CTR absent / Deletes `> 16%` | CTR varies by source; Deletes `9%–13%` (normal band!) | Steady adds outpacing deletes by `5×+` | Expect **9%–12.7% deletes** normally across all revenue tiers—do *not* panic over normal churn! Focus on *net* velocity. |
| **Gate 2: Public Demo Launch (Day 14)** | **Demo Median Playtime** *(anti-BS metric!)* | `< 10 min` (Bronze: `7m`) | `15–30 min` (Silver: `18m`) | `38–65+ min` (Gold: `38m`; Diamond: `65m`) | **Freeze external PR/Next Fest plans.** Watch 5 live Twitch/Discord sessions silently. Cut walls of tutorial text, move core mechanic thrill into Minute 1, check frame rate/controls/crash logs. |
| **Gate 2 (cont.)** | Demo-to-Wishlist Rate (`Illustrative Model` check) | `< 5%` of demo players | `8%–15%` | `20%+` (high-intent genres higher) | Put an explicit, unmissable **end-of-demo "Wishlist Full Game" button** + teaser montage right after the climax. Never let the demo crash to desktop at completion. |
| **Gate 3: Steam Next Fest Close** | Wishlists Earned During Fest (Feb 2026 study) | `< 1,000` (Bronze: 0–999) | `1,000–6,999` (Silver) | `7,000–10,000+` (Gold/Diamond) | If `< 1,000` despite a 30m+ demo, diagnose **discovery vs. appeal**: low impressions = tag/category mismatch or skipped Press Preview; high impressions + low WL = weak capsule or hook. Test one new showcase + creator wave before setting launch date. |
| **Gate 4: T-30 Days Go / No-Go** | Total Wishlists (Post-June 2026 Personal Calendar reality) | `< 5,000` *(rare PU/Top-250)* | `5,000–10,000` *(Bronze/Silver entry into Top 100–250 Personal Calendar)* | `10,000–50,000+` *(Gold/Diamond: 50K–90K+)* | **If 5,500–6,500 with rising velocity:** consider a **60–90 day delay** to cross ~7K–10K via a fresh demo update + festival + creator wave. **If stuck at 2,000–3,000 after 6+ mo of full effort:** do *not* burn savings on ads—launch cleanly, scope-cap post-launch, preserve capital for Game #2 ([HTMAG Launch WL Note](https://howtomarketagame.com/2022/09/25/archive-how-many-wishlists-should-i-have-when-i-launch-my-game/)). |
| **Gate 4 (cont.)** | Week-1 / Month-1 Sales Planning Multiplier | Assume **0.05×–0.10×** (25th–40th pct downside case!) | Base plan: **0.15×–0.20×** (GDCo Week-1 median `0.17×` >10K; `0.105×` all) | Upside only: **0.30×–0.50×+** (top breakout / 1.0 outliers) | **Always stress-test cash survival on the `0.05×–0.10×` downside column**, never on an internet outlier story. |

*Note on Next Fest Wishlist Totals vs. Velocity:* If you hit 8,000 wishlists two years ago and now earn 10/week, your *resting velocity* signals a cooling list. Prioritize **trailing 30-day wishlist adds** alongside lifetime totals before committing to launch spend or port budgets.

---

## 7. Four Ready-to-Use Copyable Templates

Copy these directly into Google Docs / Notion / Sheets. Bracketed tags `[...]` indicate fields you replace before sending or scoring.

### Template A: 1-Page Press / Content Creator Cold Email (`<130 words`)

Designed around how high-volume indie creators (e.g., Wanderbots' triage advice) actually scan inboxes in under 10 seconds: genre + comp + GIF/trailer + key/demo link above the fold ([GameOutreach Creator Template Guide, 2026](https://gameoutreach.co/blog/youtuber-outreach-email-template/); [HTMAG, 2025](https://howtomarketagame.com/2025/09/16/10-reasons-why-you-shouldnt-hold-back-on-contacting-content-creators/)). **Never attach large MP4s, never write a 4-paragraph origin story, and never send blind BCC blasts.**

```text
Subject: [Steam Key / Demo]: [Game Name] — [2–4 word genre] like [Comp A] meets [Comp B]

Hi [Creator Name],

Saw your video on [Specific Comparable Game + 1 brief genuine detail] and thought [Game Name] might fit your channel.

[Game Name] is a [subgenre] where you [1 sentence describing the playable hook & player fantasy]. It [launches on Date / has a free demo live now] for [USD Price] on Steam.

• Trailer (60s): [Link to YouTube Trailer]
• Steam Page: [Link to Steam Page]
• Press Kit (GIFs, screenshots, logos, B-roll): [Link to Press Kit]
• Playable Access: [Direct Steam Key here: XXXX-XXXX-XXXX  OR  Free Public Demo — link above]
• Embargo / Details: [No embargo — cover anytime / Embargo lifts Month Day at 10am PT]

Quick specs: [Team Size]-person indie team · ~[X]-hour campaign / endless runs · [Single-player / Co-op] · [Languages] · [Steam Deck playable/tested].

No pressure at all—happy to send extra keys for friends/mods if you'd like them!

Best,
[Your Name], [Role] — [Studio Name]
[Direct Reply Email] | [Discord Handle (optional)]
```

*Operational sending rules:*
- Send **1 follow-up max** 5–7 days later (2 lines, threaded reply: *"Quick bump in case this got buried—[Game Name] launches Thursday / demo leaves Next Fest Monday. Key above is still active!"*).
- For **public demos**, link straight to Steam instead of mailing keys (zero friction, instant wishlists, no key-reseller leakage).
- For **full-game review keys** (`Release State Override`), send keys directly inside the email *only* to vetted creators from your SullyGnome/YouTube CRM; for inbound stranger requests, verify their channel email directly on their YouTube "About" page before sending a single code.

---

### Template B: Steam Store Page Pre-Flight Checklist

Complete every item **48 hours before clicking "Mark As Ready For Review"** and re-audit **48 hours before launch**. Zero unverified assumptions.

```markdown
## Steam Store Page Pre-Flight Checklist — [Game Name] (Target Date: [YYYY-MM-DD])

### 1. Legal, Admin & Queue Buffers
- [ ] Steamworks onboarding, bank/tax forms, and $100 Steam Direct fee verified (NOT paid via Wallet).
- [ ] AppID age >= 21 days if first-time developer (required before requesting Steam Keys).
- [ ] Store page submitted 4–6 weeks ahead of reveal; final full build submitted 3–4 weeks ahead of launch.
- [ ] Mandatory German/global age rating questionnaire + AI disclosure section completed accurately.
- [ ] Planned release date visible & Early Access checkbox correctly set (cannot toggle EA ON post-release).

### 2. Capsules, Logo & Asset Compliance
- [ ] Header Capsule (920 × 430 px) legible when shrunk to 25% width on dark Steam background.
- [ ] Small Capsule (462 × 174 px) readable in search dropdowns and top-sellers rail.
- [ ] Main Capsule (1232 × 706 px) and Vertical Capsule (748 × 896 px) match visual tone of screenshots.
- [ ] Library Capsule (600 × 900 px), Library Hero (3840 × 1240 px, NO text), transparent Library Logo aligned.
- [ ] Zero review scores, award laurels, "DEMO NOW", or discount percentages baked into any capsule image.
- [ ] Game title spelling matches EXACTLY across logo, capsules, store metadata, and executable.

### 3. Trailer, Screenshots & Above-the-Fold Conversion
- [ ] Trailer #1 opens on raw gameplay inside seconds 0–3 (NO black screen, studio logo, or slow lore fade).
- [ ] Trailer #1 has clean, punchy audio AND communicates core loop when muted (auto-play thumbnail hover).
- [ ] First 4 screenshots represent 4 DISTINCT core mechanics/biomes, NOT 4 empty vistas or pause menus.
- [ ] Zero cinematic mockups, fake HUD overlays, or dark unlit frames indistinguishable on mobile brightness.
- [ ] Short description (top right, ~300 chars) clearly states: genre + player verb + core hook + tone.

### 4. "About This Game" & Tags
- [ ] Formatted with scannable bold headers, 2–3 crisp looping GIFs (< 5 MB each if fast-load targeted), max 40% text density.
- [ ] Dedicated Accolades / Awards field used instead of cramming quotes into top of description.
- [ ] Top 5 Store Tags audited directly against the 3 closest commercial comp games on Steam ("More Like This" sanity check).
- [ ] Store page localized at minimum into Simplified Chinese + top 2–4 regional wishlist languages.
- [ ] External links (Discord, Newsletter, Press Kit) resolve cleanly with zero broken redirects.

### 5. Build, Review & Launch Technical Check
- [ ] Fresh download/install through Steam client tested on a clean PC with zero local dev runtimes.
- [ ] Launch, 10-minute core loop, save/reload, resolution switch, ALT+TAB, and clean Quit-to-Desktop verified.
- [ ] Controller glyphs, Steam Cloud sync, Achievements, and Steam Deck 1280×800 font readability checked.
- [ ] Launch Discount staged (10%–15% standard; 20%+ triggers wishlist emails; 7–14 days, max 40%).
- [ ] Collaborative Complete-the-Set peer bundles locked and approved by ALL participating developers.
- [ ] UTM-tagged links generated for launch newsletter, Discord, Reddit, and press kit announcements.
```

---

### Template C: Convention / Showcase Decision Gate Scorecard (`0–100 Points`)

Use this **before spending a single dollar or dev week** on any physical expo (PAX, Gamescom, GDC, BitSummit, regional shows) or paid digital showcase. Total cost must include **fully loaded travel, lodging, meals, booth/drayage, shipping, badge fees, AND opportunity cost of lost dev weeks**.

```markdown
## Event Decision Gate Scorecard — [Event Name] ([Month Year])

### Hard Veto Checks (If ANY = NO for Paid Events -> Automatic SKIP)
- [ ] Does the event guarantee direct Steam front-page featuring (for paid digital showcases)?
- [ ] Is total all-in cost <= 15% of remaining marketing budget (or subsidized >= 70% by grant/partner)?
- [ ] Is our playable build already validated at Gate 2 (crash-free, >= 18m median playtime, controller/kiosk-safe)?

### Weighted Scoring (Score 0–5 per item, multiply by weight)
| Criterion | Weight | Raw Score (0–5) | Weighted Score | Scoring Guide |
| :--- | :---: | :---: | :---: | :--- |
| 1. **Audience / Buyer Fit** | ×5 (max 25) | [ ] | [ ] | 5 = Exact Steam PC core/genre niche; 1 = General pop-culture crowd |
| 2. **Guaranteed Steam / Stream Reach** | ×5 (max 25) | [ ] | [ ] | 5 = Official Valve page/major showcase; 1 = Foot-traffic flyers only |
| 3. **B2B / Press / Creator Density** | ×4 (max 20) | [ ] | [ ] | 5 = 10+ pre-booked publisher/creator meetings; 1 = Cold walk-bys |
| 4. **All-In Cost Efficiency (Wishlists/$)** | ×3 (max 15) | [ ] | [ ] | 5 = Free/grant-funded or < $1,500; 1 = > $8,000 unsubsidized booth |
| 5. **Schedule & Dev-Time Cost** | ×3 (max 15) | [ ] | [ ] | 5 = Remote/digital or 1 local day; 1 = 2+ weeks lost in T-60 crunch |
| **TOTAL SCORE** | **max 100** | — | **[ ] / 100** | — |

### Decision Rules (`Illustrative Model`)
- **75–100 (GO):** Commit immediately. Pre-book >= 80% of meetings 3 weeks prior; capture B-roll & QR-code Steam links at kiosk.
- **55–74 (CONDITIONAL):** Attend *only* without a booth (e.g., walking floor/B2B meetings only, or free digital submission).
- **0–54 (HARD PASS):** Decline politely, bank the cash + 10–14 dev days, and redirect into Localization, Demo Polish, or Capsule Art.

### Post-Event ROI Reality Check (Fill Out 14 Days After Event)
- All-in USD spent (receipts + flights + hotel + booth + gear): $________
- Dev person-days lost (travel + floor + kiosk build prep): ________ days
- Net incremental wishlists during event window (vs. 14-day baseline): ________
- Effective Cost per Wishlist = Total USD / Incremental Wishlists: $________ (Benchmark: paid Meta/Reddit ≈ $1/WL; strong free/featured showcase << $0.25/WL)
- Meaningful B2B/creator leads converted to follow-up coverage/deals: ________
```

---

### Template D: Quarterly Cash-Burn, Net-Receipt & Breakeven Check (`Illustrative Model`)

Run on the **last Friday of every quarter**. Do *not* confuse **gross Steam store price** with cash deposited into your studio bank account.

First, compute **estimated net cash per full-price Steam unit** using your own actual region/tax mix. Valve's disclosed base revenue share is **30%** on the first \$10M qualifying revenue per app ([Steamworks Revenue Share, 2018](https://steamcommunity.com/groups/steamworks/announcements/detail/1697191267930157838)); after VAT/sales taxes, refunds (~5%–10%), regional pricing parity (lower USD-equivalent prices in China/LATAM/CIS), and average launch/seasonal discount mix, small studios routinely model an `Illustrative Model` net receipt near **50%–55% of US list price** (use **50%** for conservative survival checks, or plug your live Steamworks *Adjusted Gross* ratio once launched):

$$\text{Net Cash per Unit} = P_{\text{US}} \times (1 - r_{\text{discount}}) \times (1 - r_{\text{tax+reg+refund}}) \times 0.70$$

$$\text{Breakeven Units (Total)} = \frac{\text{Total Dev Cash Outlay} + \text{Marketing Cash Outlay} + \text{Post-Launch Support Buffer}}{\text{Net Cash per Unit}}$$

$$\text{Required Launch Wishlists (Conservative } 0.10\times \text{ to } 0.17\times \text{)} = \frac{\text{Breakeven Units}}{m_{\text{conv}}}$$

*Worked Quick-Reference Table (`Illustrative Model`, assuming US list price \$14.99, `10%` launch discount, ~`18%` blended VAT/regional/refund deduction, and `30%` Valve share → \$14.99 × 0.90 × 0.82 × 0.70 ≈ \$7.74 net per unit before income tax/publisher recoup):*

| Budget Scenario | Cash Outlay (Mktg Only / Illustrative Total*) | Breakeven Units @ \$7.74 Net | Mktg-Recoup WL Needed @ `0.10×` Conv. (Downside) | Mktg-Recoup WL Needed @ `0.17×` Conv. (GDCo >10K Med.) | All-In Total WL Needed @ `0.17×` Conv. |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Tier 1: Bootstrap** | \$2,000 mktg *(+ unpaid nights/wknds)* | **259 units** | 2,590 WL | **1,524 WL** | *1,524 WL (cash mktg only)* |
| **Tier 2: Lean Self-Pub** | \$12,000 mktg *(+ e.g. \$60K living)* | **1,551** *(mktg)* / **9,303** *(total)* | 15,510 WL | **9,124 WL** | **~54,724 WL** |
| **Tier 3: Funded Micro** | \$40,000 mktg *(+ e.g. \$200K dev)* | **5,168** *(mktg)* / **31,008** *(total)* | 51,680 WL | **30,400 WL** | **~182,400 WL** |

*\*Note: Illustrative living/dev totals shown solely to highlight the gulf between recouping a \$40K marketing line vs. recouping a full multi-person studio burn; long-tail Year 1–3 sales typically lift lifetime revenue ~2×–4× above Month 1 depending on reviews, DLC, bundles, and ports.*

```markdown
## Quarterly Cash-Burn & Breakeven Snapshot — [Quarter / Year]

1. Cash & Runway
   - Cash on hand (business account, excluding personal emergency fund): $________
   - Committed future marketing lines (signed artists/loc/festivals):   $________
   - Monthly fixed burn (salaries/stipends + SaaS + rent + insurance):   $________
   - Months to planned launch (+ 2-month Valve payout/tax lag buffer!):  ________ months
   - Effective Runway = (Cash - Committed Mktg) / Monthly Burn:          ________ months
   - Runway Status: [ ] GREEN (>= launch + 5 mo)  [ ] YELLOW (+2–4 mo)  [ ] RED (< +2 mo — cut scope NOW!)

2. Unit Economics Check
   - Planned US Base Price: $________   | Launch Discount: ____%
   - Estimated Net Cash / Unit (conservative 50% of US list): $________
   - Total Marketing Spend Remaining to Protect: $________
   - Total All-In Cash to Recoup (Dev + Mktg): $________
   - Current Wishlists: ________  | Trailing 30-Day WL Adds: ________
   - Projected Month-1 Revenue (Conservative = Current WL × 0.10 × Net/Unit): $________
   - Gap to All-In Breakeven (must close via WL growth, Year 1–2 tail, port, or grant): $________

3. Quarterly Discipline Decisions (Write 3 Concrete Cuts or Reallocations)
   - Keep doing (highest WL / hour): ____________________________________________
   - Stop doing (lowest ROI or stalled): ________________________________________
   - Single risk requiring a backup plan next quarter (e.g., review queue, fest): ___________________
```

---

## Final Operational Rule: Protect Your Studio for Game #2

No single indie game should be financed in a way that turns a median commercial outcome into personal ruin. The highest-performing 1–5 person teams treat every title as one rung on a multi-game compounding ladder: keep burn lean, buy world-class capsule art before buying plane tickets, respect Valve's 2026 review queues and single Next Fest rule, listen relentlessly to **demo median playtime** instead of vanity impressions, lock peer bundles with generosity, and finish every release cleanly with **your mailing list, creator CRM, localization pipeline, and team energy intact** for the next game.

---

## References

1. Valve Corporation (2026). *Steam Direct Fee — Steamworks Documentation.* https://partner.steamgames.com/doc/gettingstarted/appfee
2. Valve Corporation (2026). *Coming Soon — Steamworks Documentation.* https://partner.steamgames.com/doc/store/coming_soon
3. Valve Corporation (2026). *Review Process — Steamworks Documentation.* https://partner.steamgames.com/doc/store/review_process
4. Valve Corporation (2026). *Release Process — Steamworks Documentation.* https://partner.steamgames.com/doc/store/releasing
5. Valve Corporation (2026). *Graphical Assets — Overview — Steamworks Documentation.* https://partner.steamgames.com/doc/store/assets
6. Valve Corporation (2026). *Store Graphical Assets — Steamworks Documentation.* https://partner.steamgames.com/doc/store/assets/standard
7. Valve Corporation (2026). *Library Assets — Steamworks Documentation.* https://partner.steamgames.com/doc/store/assets/libraryassets
8. Valve Corporation (2026). *Steam Playtest — Steamworks Documentation.* https://partner.steamgames.com/doc/features/playtest
9. Valve Corporation (2026). *Steam Keys — Steamworks Documentation.* https://partner.steamgames.com/doc/features/keys
10. Valve Corporation (2026). *Early Access — Steamworks Documentation.* https://partner.steamgames.com/doc/store/earlyaccess
11. Valve Corporation (2026). *User Reviews — Steamworks Documentation.* https://partner.steamgames.com/doc/store/reviews
12. Valve Corporation (2026). *UTM Analytics — Steamworks Documentation.* https://partner.steamgames.com/doc/marketing/utm_analytics
13. Valve Corporation (2026). *Visibility on Steam — Steamworks Documentation.* https://partner.steamgames.com/doc/marketing/visibility
14. Valve Corporation (2026). *Update Visibility Rounds — Steamworks Documentation.* https://partner.steamgames.com/doc/marketing/visibility/update_rounds
15. Valve Corporation (2026). *Steam Personal Calendar — Steamworks Documentation.* https://partner.steamgames.com/doc/marketing/visibility/personalcalendar
16. Valve Corporation (2026). *Discounting — Steamworks Documentation.* https://partner.steamgames.com/doc/marketing/discounts
17. Valve Corporation (2026). *Seasonal Sales — Steamworks Documentation.* https://partner.steamgames.com/doc/marketing/discounts/seasonalsales
18. Valve Corporation (2026). *Bundles — Steamworks Documentation.* https://partner.steamgames.com/doc/store/application/bundles
19. Valve Corporation (2026). *Creating Bundles Across Multiple Developers/Publishers — Steamworks Documentation.* https://partner.steamgames.com/doc/store/application/bundles/collaborative
20. Valve Corporation (2026). *Steam Next Fest — Steamworks Documentation.* https://partner.steamgames.com/doc/marketing/upcoming_events/nextfest
21. Valve Corporation (2026). *Steam Next Fest — Tips — Steamworks Documentation.* https://partner.steamgames.com/doc/marketing/upcoming_events/nextfest/tips
22. Valve Corporation (2026). *Steam Next Fest: February 2027 — CANCELLED — Steamworks Documentation.* https://partner.steamgames.com/doc/marketing/upcoming_events/nextfest/feb_2027
23. Valve Corporation (2026). *Steam Next Fest: June 2027 — Steamworks Documentation.* https://partner.steamgames.com/doc/marketing/upcoming_events/nextfest/june_2027
24. Valve Corporation (2024). *Steamworks Development — The Great Steam Demo Update, 2024.* https://store.steampowered.com/news/group/4145017/view/4155211502162971562
25. Valve Corporation (2018). *Steamworks Development — New Revenue Share Tiers and other updates.* https://steamcommunity.com/groups/steamworks/announcements/detail/1697191267930157838
26. Zukowski, C. (2022–2026). *Benchmarks — How To Market A Game.* https://howtomarketagame.com/benchmarks/
27. Zukowski, C. (2026, Nov 19). *3 New Tools: The Steam Queue, A Steam Page Checker, and how to make A Steam Page.* How To Market A Game. https://howtomarketagame.com/2026/11/19/3-new-steam-tools/
28. Zukowski, C. (2026, Oct 13). *Wishlist inflation is real, but you still need them.* How To Market A Game. https://howtomarketagame.com/2026/10/13/wishlist-inflation-is-real-but-they-are-still-important/
29. Zukowski, C. (2022 / updated June 2026). *How many wishlists should I have when I launch my game?* How To Market A Game. https://howtomarketagame.com/2022/09/26/how-many-wishlists-should-i-have-when-i-launch-my-game/
30. Zukowski, C. (2022 / archived June 2026). *(ARCHIVE) How many wishlists should I have when I launch my game?* How To Market A Game. https://howtomarketagame.com/2022/09/25/archive-how-many-wishlists-should-i-have-when-i-launch-my-game/
31. Zukowski, C. (2022, Sep 14). *What is a normal click-through rate or wishlist rate on Steam?* How To Market A Game. https://howtomarketagame.com/2022/09/14/what-is-a-normal-click-through-rate-or-wishlist-rate-on-steam/
32. Zukowski, C. (2022, Oct 26). *What is a good median play time for a demo? [Benchmark].* How To Market A Game. https://howtomarketagame.com/2022/10/26/what-is-a-good-median-play-time-for-a-demo-benchmark/
33. Zukowski, C. (2024, Jun 4). *What is Wishlist Velocity and is it a better indicator of success?* How To Market A Game. https://howtomarketagame.com/2024/06/04/what-is-wishlist-velocity-and-is-it-a-better-indicator-of-success/
34. Zukowski, C. (2025, Aug 26). *The demo effect: From 7000 wishlists to 42000.* How To Market A Game. https://howtomarketagame.com/2025/08/26/the-demo-effect-from-7000-wishlists-to-42000/
35. Zukowski, C. (2025, Sep 16). *10 Reasons why you shouldn't delay contacting content creators.* How To Market A Game. https://howtomarketagame.com/2025/09/16/10-reasons-why-you-shouldnt-hold-back-on-contacting-content-creators/
36. Zukowski, C. (2026, Feb 12). *Only 28 games recovered from a bad launch in 2024, what do they have in common?* How To Market A Game. https://howtomarketagame.com/2026/02/12/only-28-games-recovered-from-a-bad-launch-in-2024-what-do-they-have-in-common/
37. Zukowski, C. (2022, Dec 14). *Bundling is giving.* How To Market A Game. https://howtomarketagame.com/2022/12/14/bundling-is-giving/
38. Zukowski, C. (2026, Jul 30). *Is Friendslop saturated?* How To Market A Game. https://howtomarketagame.com/2026/07/30/is-friendslop-saturated/
39. Zukowski, C. (2026, Nov 11). *How Clone-Proof Is Your Game? 4 Signs to Check.* How To Market A Game. https://howtomarketagame.com/2026/11/11/how-clone-proof-is-your-game-4-signs-to-check/
40. Zukowski, C. (2026). *Festivals Directory.* How To Market A Game. https://howtomarketagame.com/festivals/
41. Carless, S. (2025, Oct 17). *The state of Steam wishlist 'conversions': 2024–2025.* GameDiscoverCo. https://newsletter.gamediscover.co/p/the-state-of-steam-wishlist-conversions
42. Carless, S. (2024, Dec 3). *New data on Steam 'wishlist conversions' & the hit-driven market.* GameDiscoverCo. https://newsletter.gamediscover.co/p/revealed-new-data-on-steam-wishlist
43. Carless, S. (2024, May 1). *How user reviews affect your game's Month 1 sales.* GameDiscoverCo. https://newsletter.gamediscover.co/p/how-user-reviews-affect-your-games
44. Theorycraft Marketing (2026, Dec 3). *Steam Next Fest February 2027 Is Cancelled: Why It Happened and What Studios Should Do Now.* https://www.theorycraftmarketing.com/steam-next-fest-february-2027-is-cancelled-why-it-happened-and-what-studios-should-do-now
45. TechPowerUp (2026, Dec 21). *Valve Blocks Third-Party Steam Events As Alternatives to Next Fest Swamp Review Process.* https://www.techpowerup.com/356016/valve-blocks-third-party-steam-events-as-alternatives-to-next-fest-swamp-review-process
46. Raw Fury (2026, Oct 15). *Developer Resources (Publishing Agreement, Pitch Deck, MNDA & Financial Templates).* https://rawfury.com/developer-resources/
47. presskit.gg (2026, Jan 15). *The Complete Guide to Indie Game Press Kits [2026].* https://presskit.gg/blog/indie-game-press-kit-guide
48. Vlambeer / Rami Ismail. *presskit() — Open-source press kit generator.* https://dopresskit.com/
49. Krass Kollektiv (2026, Dec 11). *Steam Capsule Art Cost: Prices, Key Art & What's Included.* https://www.krasskollektiv.com/blog/steam-capsule-art-cost
50. Krass Kollektiv (2026, Dec 2). *Steam capsule art sizes and rules: every format in one place.* https://www.krasskollektiv.com/blog/steam-capsule-art-sizes
51. SteamPageAnalyzer (2026, Jun 10). *Indie Game Marketing Budget: What to Spend* (compiling Derek Lieu trailer tiers & Chris Zukowski benchmarks). https://www.steampageanalyzer.com/blog/indie-game-marketing-budget
52. SteamPageAnalyzer (2026, Jun 10). *Steam Store Page Localization: Which Languages Are Worth It.* https://www.steampageanalyzer.com/blog/steam-page-localization-guide
53. SteamPageAnalyzer (2026, Aug 17). *How to Get Streamers to Play Your Steam Game (2026).* https://www.steampageanalyzer.com/blog/how-to-get-streamers-to-play-your-game
54. GameDevOutsourcing (2026, Jun 24 / Nov 2). *How Much Does It Cost to Localize a Game? 2026 Price Guide.* https://www.gamedevoutsourcing.com/blog/game-localization-cost-guide
55. IndieGuild (2026, Oct 24). *How much does game localization cost?* https://indieguild.dev/guides/how-much-does-game-localization-cost/
56. IndiePump (2026, Dec 20). *Steam Localization: Which Languages to Add First.* https://indiepump.com/steam-localization-languages/
57. Keymailer. *Pricing for Every Stage of Development.* https://keymailer.co/pricing/
58. Lurkit. *Lurkit for Indie Game Studios.* https://www.lurkit.gg/indie
59. Cloutboost (2024, Jun 4). *What's the Best Key Distribution Service for Game Publishers?* https://www.cloutboost.com/blog/keymailer-vs-lurkit-vs-terminals-vs-woovit-whats-the-best-key-distribution-service-for-game-publishers
60. Trapster.gg (2026, Nov 12). *Indie Game Festivals 2027: Dates, Deadlines and Costs.* https://www.trapster.gg/blog/indie-game-festivals-2027
61. FirstLook (2026, Jul 27). *The Indie Dev's Guide to Gamescom 2026.* https://firstlook.gg/blog/gamescom-2026-indie-dev-guide/
62. BountyBoard (2026, Dec 14). *The best gaming influencer platforms for indie studios in 2026.* https://www.bountyboard.gg/blog/best-gaming-influencer-platforms-for-indie-studios
63. ContractsCounsel (2026). *Publishing Contract Review Cost (2026).* https://www.contractscounsel.com/b/publishing-contract-review-cost
64. ContractsCounsel (2026). *Publishing Contract Cost: What You Need to Know (2026).* https://www.contractscounsel.com/b/publishing-contract-cost
65. Legal Moves Law Firm (2026). *Packages & Pricing.* https://legalmoveslawfirm.com/packages/
66. GameOutreach (2026, Jun 10). *YouTuber & Streamer Outreach Email Template for Indie Games.* https://gameoutreach.co/blog/youtuber-outreach-email-template/
67. O'Connor, A. (2017, Apr 3). *New vehicles stomp, roll, and hover into Brigador.* Rock Paper Shotgun. https://www.rockpapershotgun.com/brigador-new-vehicles-and-sale
68. Horti, S. (2017, Jun 4). *Brigador: Up-Armored Edition 'relaunches' the mech combat game.* Rock Paper Shotgun. https://www.rockpapershotgun.com/brigador-up-armored-edition-relaunches-the-mech-combat-game
69. Wikipedia. *Brigador.* https://en.wikipedia.org/wiki/Brigador

---

[← Topic Index](../README.md) | [← Previous](./20_cautionary_postmortems_what_goes_wrong.md) | [Next →](./22_synthesis_gtm_rubric_and_master_bibliography.md)
