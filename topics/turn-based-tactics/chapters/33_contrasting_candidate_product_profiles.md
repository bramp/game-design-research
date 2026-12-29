[← Topic Index](../README.md) | [← Previous](./32_engines_ai_utility_solvers_tooling_and_2026_ai_governance.md) | [Next →](./34_small_indie_profile_execution_playbooks.md)

# Chapter 13: Contrasting Candidate Product Profiles — Five Strategic Blueprints Across Micro, Lean Boutique & AA Budgets

> **Core Thesis:** Selecting a turn-based squad tactics concept is primarily a **capital-allocation and unit-economics decision**, not merely a creative preference. Moving from a deterministic `8×8` micro-grid roguelite (\$50K–\$150K) to a 3D destructible combined-arms campaign (\$1.8M–\$5.0M) expands headline MSRP by **~2.8×**, yet multiplies breakeven unit requirements by **~12×** and content cost per target hour by **~8.5×**. Comparing five concrete product profiles side by side under a standardized **~\$0.365 net developer cash yield per \$1.00 gross Steam MSRP** exposes which archetypes compound into evergreen indie annuities—and which traps burn out studios before 1.0.

> **Evidence Tagging Convention:** Throughout this chapter, every commercial figure is strictly tagged as **`Disclosed Actual`** (directly announced by the developer/publisher or audited public filing), **`Third-Party Estimate`** (external Steam tracker or Boxleiter-derived estimate such as Gamalytic, PlayTracker, VGI, or Steam Revenue Calculator), or **`Illustrative Model`** (explicit planning assumptions built for cross-profile comparison). For full platform waterfall mechanics, publisher recoup structures, Early Access pacing, and global regional pricing strategy, see the companion cross-genre playbook: [**The Indie Game Marketing, Conventions & Publishing Playbook (2016–2026)**](../../indie-marketing-publishing/README.md).

---

## 1. The Standardized Steam Gross-to-Net Cash Waterfall (`Illustrative Model`)

Headline Steam MSRP multiplies poorly against real studio bank accounts. A naive business plan claiming *"at \$19.99, selling 15,000 copies yields \$300,000"* silently misses five cascading deductions—**lifecycle discounting, regional purchasing-power parity (PPP), VAT/GST/sales taxes, refunds/chargebacks, and Valve's platform share**.

As GameDiscoverCo's Simon Carless observes, developers routinely pocket only **30% to 50% of headline gross list value** across a multi-year lifecycle *before* publisher splits, income taxes, or engine royalties ([Trapster, 2026](https://www.trapster.gg/blog/how-much-do-indie-games-make)). To prevent optimistic distortion across all five product profiles below, this chapter standardizes on a conservative **~\$0.365 net developer cash yield per \$1.00 of headline US gross Steam MSRP** (self-published baseline, prior to publisher revenue share, engine royalties, and corporate tax):

| Waterfall Step (`Illustrative Model` — Self-Published 24–36 Mo Lifecycle) | Deduction / Assumption | Multiplier | Remaining Value per \$1.00 US MSRP | Source / Empirical Anchor |
| :--- | :--- | :---: | :---: | :--- |
| **1. Headline US Gross MSRP** | Baseline sticker price | `1.000` | **\$1.000** | Storefront list price |
| **2. Blended Lifecycle Discount Dilution** | `-23.0%` avg across full-price launch, 10–15% launch promo, and 20–50% seasonal sales | `× 0.770` | **\$0.770** | Typical 24–36 mo tactics discount ladder |
| **3. Regional PPP Mix Adjustment** | `-15.0%` global sales basket below nominal USD (China, LATAM, SEA, Eastern Europe) | `× 0.850` | **\$0.655** | Steam global regional pricing mix |
| **4. Blended VAT / GST / Sales Tax** | `-12.0%` effective tax-inclusive remittance collected before Valve share | `× 0.880` | **\$0.576** | Valve Tax FAQ ([Trapster, 2026](https://www.trapster.gg/blog/how-much-do-indie-games-make)) |
| **5. Refunds & Chargebacks** | `-9.5%` blended refund rate (GameDiscoverCo 2025 median: ~8% 1.0, ~12.4% EA) | `× 0.905` | **\$0.521** | GameDiscoverCo 2025 survey ([Indie Wolverine, 2026](https://indiewolverine.com/steam-wishlists-guide/)) |
| **6. Valve Platform Revenue Share** | `-30.0%` tier up to \$10M gross (`25%` up to \$50M; `20%` beyond \$50M) | `× 0.700` | **\$0.365** (`0.3649`) | Steamworks rev-share tiers ([Trapster, 2026](https://www.trapster.gg/blog/how-much-do-indie-games-make)) |

> **Important Nuance on Publisher Splits & Sensitivity:**
> - **Self-Published Year-1 Low-Discount Launch:** When a hit launches strongly at full price or `-10%` launch discount with low refunds (8%), early cash yield temporarily lands closer to **\$0.45–\$0.50** per \$1.00 MSRP. Conversely, deep `-60%` to `-75%` tail discounting drags marginal units down toward **\$0.20–\$0.30**.
> - **Publisher-Backed Recoup (`Profile E` and funded `Profiles C/D`):** A publisher typically collects the same ~\$0.365 gross-receipts pool during recoup until its advance (and marketing spend) is repaid, after which a **50/50 split** leaves the developer earning ~\$0.1825 per \$1.00 gross MSRP on post-recoup units (excluding DLC/sequel tails). See [**Indie Marketing & Publishing Playbook — Chapters 11–13**](../../indie-marketing-publishing/README.md) for contract waterfall audits.
> - **Market Base-Rate Reality Check:** Across *all* paid Steam releases, the median lifetime gross revenue sits at just **\$1,136 to \$3,482** (`Third-Party Estimate` — [Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/indie-game-revenue-data)). Every tactics profile below must earn out **10× to 2,500×** the platform median simply to break even!

---

## 2. Portfolio Overview: The Five Shared Candidate Product Profiles

The table below anchors **all five standardized product profiles** evaluated across this chapter (and carried forward into Chapter 14's execution playbooks):

| Dimension | **Profile A** (Micro Puzzle-Tactics) | **Profile B** (Deckbuilder / Arena Hybrid) | **Profile C** (Authored Rewind Campaign) | **Profile D** (Systemic Merc Sandbox) | **Profile E** (AA 3D Combined-Arms) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Core Concept** | Deterministic `8×8`–`10×10` roguelite grid tactics, 100% telegraphed intent, push/env combos, single-turn reset | Compact arenas + card-driven movement/actions removing raw hit-% whiffs; roguelike deckbuilder crossover | Handcrafted single-room breach encounters, infinite free rewind, sharp comedy/drama, Straight-to-1.0 | 2D bust-token / papercraft merc company, procedural contract map, injuries/morale, DLC + Workshop tail | 3D rigged squads + tanks/mechs, ballistic raycasting & destructible cover, multi-mission Geoscape |
| **Team Size** | `1–3` Devs | `2–4` Devs | `3–6` Devs | `3–6` Devs | `12–25` Devs |
| **Dev Budget Range** | \$50K–\$150K (Mid: \$100K) | \$120K–\$300K (Mid: \$210K) | \$250K–\$650K (Mid: \$450K) | \$300K–\$750K (Mid: \$525K) | \$1.8M–\$5.0M (Mid: \$3.4M) |
| **Schedule** | `12–18` months | `18–24` months | `24–30` months (1.0) | `24–36` mos (incl. `12–18` mo EA) | `30–42` months (EA or Publisher 1.0) |
| **Target MSRP** | \$14.99 | \$19.99 | \$19.99–\$24.99 (Mid: \$22.49) | \$24.99–\$29.99 (Mid: \$27.49) | \$34.99–\$49.99 (Mid: \$42.49) |
| **Net Yield / Unit (\$0.365)** | \$5.47 | \$7.30 | \$7.30–\$9.12 (Mid: \$8.21) | \$9.12–\$10.95 (Mid: \$10.03) | \$12.77–\$18.25 (Mid: \$15.51) |
| **Breakeven Units (Low / Mid / High)** | `9,139` / **`18,277`** / `27,416` | `16,447` / **`28,782`** / `41,116` | `30,455` / **`54,819`** / `79,183` | `29,899` / **`52,323`** / `74,747` | `116,063` / **`219,230`** / `322,397` |
| **Target Playtime** | `10–20` hrs (Mid: `15h`) | `25–45` hrs (Mid: `35h`) | `14–18` hrs (Mid: `16h`) | `60–120` hrs (Mid: `90h`) | `40–80` hrs (Mid: `60h`) |
| **Dev Cost / Target Hour (Mid)** | \$6,667/hr | \$6,000/hr | **\$28,125/hr** | **\$5,833/hr** | **\$56,667/hr** |
| **Primary Anchors** | *Into the Breach*, *Hoplite* | *Fights in Tight Spaces*, *Trials of Fire*, indie *Midnight Suns* | *Tactical Breach Wizards*, *Invisible, Inc.*, *SteamWorld Heist* | *Battle Brothers*, *Wildermyth*, *Wartales*-lite | *XCOM 2*, *MENACE*, *Jagged Alliance 3*, *Chaos Gate* |

*Note on extreme price/budget corners (`Illustrative Model`):* At maximum budget paired with minimum MSRP, Profile C's breakeven spikes to **`89,086` units**, Profile D's to **`82,225` units**, and Profile E's to **`391,501` units** (prior to publisher marketing recoup).

```mermaid
xychart-beta
    title "Mid-Budget Breakeven Units at USD 0.365 Net Yield per USD 1.00 MSRP"
    x-axis ["A (USD 14.99)", "B (USD 19.99)", "C (USD 22.49)", "D (USD 27.49)", "E (USD 42.49)"]
    y-axis "Breakeven Units (Thousands)" 0 --> 240
    bar [18.3, 28.8, 54.8, 52.3, 219.2]
```

Two striking structural anomalies jump straight out of this chart:

1. **Profile D beats Profile C on *both* unit breakeven AND cost per hour.** Despite carrying a \$75K larger mid-budget (\$525K vs. \$450K), Profile D breaks even in **2,496 fewer units** (`52,323` vs. `54,819`) because its sandbox scope justifies a \$27.49 mid MSRP—*while delivering 5.6× more target playtime per dev dollar* (\$5,833/hr vs. \$28,125/hr).
2. **Profile E requires AA distribution velocity to survive.** At `219,230` mid-budget breakeven units (before factoring publisher recoup markup, IP licensing, or external QA/marketing), Profile E cannot live on word-of-mouth alone; it requires **top-tier publisher wishlists, established franchise pedigree, or breakout media spectacles**.

---

## 3. Empirical Sales Benchmarks & Reference Comps

Before modeling hypothetical P&Ls, every profile must be anchored against verifiable market outcomes—distinguishing confirmed announcements from third-party estimates:

| Anchor Title | Mapped Profile | Commercial Performance | Evidence Tag & Primary Source |
| :--- | :---: | :--- | :--- |
| ***Into the Breach*** (2018) | **A** | `~943.9K` Steam copies estimated (`~19,264` reviews at \$14.99, ~\$14.1M gross / ~\$4.2M est. net prior to Switch/mobile/Epic/Netflix) | `Third-Party Estimate` ([Steam Revenue Calculator, 2026](https://steam-revenue-calculator.com/app/590380/into-the-breach)) |
| ***Fights in Tight Spaces*** (2021) | **B** | Ground Shatter cumulative Steam sales `~395K` copies (led by *FiTS*); *FiTS* est. `~222.7K` owners (`4,007` reviews, 90% positive, 41.5h median) | `Third-Party Estimate` ([InvestGame, 2026](https://investgame.net/news/reforged-studios-mep-capital-backs-30m-platform-build-in-independent-gaming/); [GameMarketer, 2026](https://gamemarketer.gg/game/1265820-fights-in-tight-spaces)) |
| ***Tactical Breach Wizards*** (2024) | **C** | **>100,000 copies sold in weeks** (284,002 launch wishlists, 9.6% D1 / 16% D7 WL conv., 4,700 peak CCU); later passed `10k` reviews (98% positive) and **"sold twice as well" by revenue** as prior Suspicious Developments games | `Disclosed Actual` ([GameDiscoverCo, 2024](https://newsletter.gamediscover.co/p/tactical-breach-wizards-how-this); [PC Gamer, 2026](https://www.pcgamer.com/games/strategy/tactical-breach-wizards-sold-twice-as-well-as-suspicious-developments-previous-games-but-more-importantly-it-failed-catastrophically-to-lose-an-igf-award-all-we-can-say-is-were-sorry-and-well-try-to-do-worse/); [Pentadact, 2024](https://www.pentadact.com/)) |
| ***Battle Brothers*** (2017) | **D** | `~885.2K` (Gamalytic) to `~1.28M` (PlayTracker) Steam owners; `29,668` reviews (88.0% positive); **1,421 concurrent players live in late 2026** (8,060 all-time peak) + multiple DLCs | `Third-Party Estimate` / live telemetry ([SteamDB, 2026](https://steamdb.info/app/365360/charts/)) |
| ***Wildermyth*** (2021) | **D** | `~804.7K` Steam copies estimated (`16,423` reviews at \$24.99); studio entered voluntary hibernation after shipping Console Edition because *"we did what we set out to do"* | `Third-Party Estimate` ([Steam Revenue Calculator, 2026](https://steam-revenue-calculator.com/app/763890/wildermyth)); `Disclosed Status` ([PC Gamer, 2024](https://www.pcgamer.com/games/rpg/wildermyth-developer-worldwalker-games-is-going-into-hibernation-not-because-it-has-to-but-because-it-wants-to-we-did-what-we-set-out-to-do/)) |
| ***Wartales*** (2023) | **D/E** | **1,000,000+ copies sold on Steam** (announced Nov 22, 2024, up from 600K in EA by Apr 2023) | `Disclosed Actual` ([GamesPress, 2024](https://www.gamespress.com/Wartales-Surpasses-Million-Units-Sold-Lays-Siege-in-The-Skelmar-Invasi); [GameDiscoverCo, 2023](https://newsletter.gamediscover.co/p/wartales-how-did-it-sell-600k-copies)) |
| ***Chaos Gate – Daemonhunters*** (2022) | **E** | `~451K` paid Steam units / ~\$14M gross premium revenue (`76.4%` positive, 22.3h avg / 7.6h median playtime) | `Third-Party Estimate` ([Sensor Tower / VGI, 2026](https://app.sensortower.com/vgi/game/warhammer-40-000-chaos-gate-daemonhunters)) |
| ***Jagged Alliance 3*** (2023) | **E** | Embracer Q1 FY23/24 reported launch performance **"in line with management expectations"** | `Disclosed Qualitative` ([Game World Observer, 2023](https://gameworldobserver.com/2023/08/17/embracer-group-almost-1-billion-revenue-q1-profit)) |
| ***XCOM: Enemy Unknown*** (2012) | **E** | Highlighted by Take-Two alongside *Borderlands 2* as a major driver of strong Q3 FY13 results; franchise established AAA tactics ceiling | `Disclosed Qualitative` ([GamesBeat, 2013](https://gamesbeat.com/xcom-enemy-unknown-leads-publisher-take-two-to-strong-fiscal-third-quarter/)) |
| ***Marvel's Midnight Suns*** (2022) | **B/E** | Critical acclaim yet **commercial disappointment** per Take-Two CEO Strauss Zelnick (high AA + Marvel IP burn outstripped niche card-tactics launch window) | `Disclosed Qualitative` ([GamingBolt, 2023](https://gamingbolt.com/marvels-midnight-suns-didnt-sell-well-despite-critical-success-take-two-ceo)) |

*Warning on Survivorship Bias:* Notice *Into the Breach* (`~944K`), *Battle Brothers* (`~0.9M–1.3M`), and *Wartales* (`1M+`) represent the **top 0.5% outliers** of their profiles. Sound PM underwriting tests whether a profile survives at **35K–100K units**, not at outlier breakout scale!

---

## 4. Deep-Dive Breakdown of Each Candidate Product Profile

### 4.1 Profile A: Deterministic Micro-Grid Roguelite Puzzle-Tactics (\$50K–\$150K, \$14.99)

- **Core Hook & Differentiation:** Compact `8×8` to `10×10` dioramas where **every enemy attack is 100% telegraphed**, displacement (push/pull/swap/throw) turns enemy damage into environmental combos, and a single-turn reset replaces save-scumming. Runs take 30–60 minutes, unlocking wildly asymmetric 3-unit squads.
- **TAM & Competition Positioning:** Bridges **turn-based tactics + grid roguelites + chess-like puzzle solvers** (*Into the Breach*, *Hoplite*). Highest **Steam Deck & mobile portability fit** in the entire genre. *Crowding alert:* Steam has absorbed dozens of *Into the Breach*-inspired micro-grids since 2019, meaning a generic "push bugs into pits" clone suffers brutal click-through compression unless paired with a *strikingly novel* verb or visual hook.
- **Team Skill-Mix (`1–3` Devs):** 1 systems/tools programmer-designer, 1 versatile 2D/isometric pixel or low-poly artist/UI designer, plus contracted dynamic composer/SFX (~\$5K–\$10K) and light localization.
- **Content Cost & Localization:** `~8,000` words (UI tooltips, terse ability tags, short pilot quips). Across 6 languages at vendor published rates (\$0.07–\$0.20/word, [GameDevOutsourcing, 2026](https://www.gamedevoutsourcing.com/blog/game-localization-cost-guide)), full localization runs only **\$3,360–\$9,600** (mid **\$5,760**)—less than 6% of mid-budget!
- **Key Risks:**
  1. *High "Clone" Ceiling:* Reviewers judge every `8×8` push-tactics title directly against Subset Games' perfection.
  2. *Solver Fatigue:* Pure deterministic math can feel cold or stressful when difficulty spikes abruptly (as Justin Ma noted, *"a single additional enemy turns a fun challenge into completely impossible"*).
  3. *Thin DLC Tail:* Compact puzzle grids sell modest DLC compared to sandboxes; Subset gave *Advanced Edition* away **free** to reignite base-game sales and mobile/Netflix deals.
- **Ideal Studio Match:** First-time solo/duo founders self-funding from savings who prioritize **shipping speed, minimal art risk, and a clean 18,300-unit breakeven**.

### 4.2 Profile B: Tactical Deckbuilder / Grid-Arena Hybrid (\$120K–\$300K, \$19.99)

- **Core Hook & Differentiation:** Compact combat arenas (*Fights in Tight Spaces* hallways, *Trials of Fire* hex clearings) paired with **card-drawn movement, strikes, shoves, and blocks**. Cards replace `65%` hit-chance rolls with *deck-variance RNG*—eliminating the dreaded "point-blank miss" frustration while letting every turn play like a kinetic martial-arts or superhero puzzle.
- **TAM & Competition Positioning:** **Highest crossover TAM per dev dollar** of all five profiles. Roguelike deckbuilder players (*Slay the Spire*, *Monster Train*, *Balatro* adjacents) vastly outnumber traditional hex-wargamers on Steam, AND deckbuilding thrives on **Twitch/YouTube discovery** because draft picks spark lively chat debate. *Midnight Suns* proved the mechanic delights critics—and its AA commercial miss proved **it belongs at a lean \$19.99 indie budget, NOT a AAA Marvel license cost structure** ([GamingBolt, 2023](https://gamingbolt.com/marvels-midnight-suns-didnt-sell-well-despite-critical-success-take-two-ceo)).
- **Team Skill-Mix (`2–4` Devs):** 1 combat/simulation engineer, 1 deckbuilder systems & balance designer, 1 stylized 2D/3D animator-artist (animation *feel* sells *FiTS*!), plus part-time UI/audio contractor.
- **Content Cost & Localization:** `~18,000` words (cards, keywords, relics, concise encounters). Across 8 languages: **\$10,080–\$28,800** (mid **\$17,280**). Low localization cost unlocks **China/Japan/Korea** deckbuilder revenue early!
- **Key Risks:**
  1. *Balance Combinatorial Explosion:* 120+ cards × spatial knockback rules spawn infinite loops unless caught by headless Monte Carlo fuzzing (see Chapter 12).
  2. *Two-Audience Friction:* Pure card gamers sometimes resent slow grid positioning; pure tactics fans sometimes resent bad card draws locking out movement.
  3. *Crowded Deckbuilder Storefront:* Store capsule and demo must showcase the **grid + card synergy** within the first 5 seconds of gameplay GIFs.
- **Ideal Studio Match:** Small `2–4` person teams seeking the **best risk-adjusted commercial ceiling under \$300K** (28,800-unit breakeven at mid-budget).

### 4.3 Profile C: Authored Character-Driven Rewind Tactics Campaign (\$250K–\$650K, \$19.99–\$24.99)

- **Core Hook & Differentiation:** Handcrafted single-room tactical breach encounters, **infinite free turn rewind** (previewing chains cleanly before committing), asymmetrical puzzle-fighter kits, optional flair challenges, and **memorable writing/characters** delivered Straight-to-1.0 (*Tactical Breach Wizards*, *Invisible, Inc.*, *SteamWorld Heist*—recall Image & Form confirmed *Heist* outperformed *SteamWorld Dig* [Nintendo Life, 2016](https://www.nintendolife.com/news/2016/09/interview_image_and_form_discusses_development_challenges_and_continual_steamworld_growth)).
- **TAM & Competition Positioning:** Dramatically **broadens tactics accessibility** to players who normally bounce off XCOM permadeath and spreadsheets. Earns unusually high review positivity (*TBW*: 98% on 10K+ reviews!) and strong press prestige—making it a magnet for showcase trailers (*PC Gaming Show*, *Day of the Devs*, Steam Next Fest #5).
- **Team Skill-Mix (`3–6` Devs):** 1 lead designer-writer-programmer (rare unicorn role—Tom Francis!), 1–2 gameplay/tools engineers, 1 character/portrait artist + 1 environment/VFX artist, plus part-time composer/SFX/producer.
- **Content Cost & Localization:** **The Hidden Cost Trap!** `~14–18` handcrafted hours require **\$28,125 dev cost per target hour** (mid-budget)—nearly **5× higher than Profile D**—plus `~90,000` words of idiom-heavy dialogue. Across 8 languages: **\$50,400–\$144,000** (mid **\$86,400**, nearly **19% of mid-budget!**). Transcreating comedy into Japanese, Simplified Chinese, or German demands senior literary translators—not cheap literal passes.
- **Key Risks:**
  1. *Binary Writing Risk:* If the humor or characters fail to charm critics, the game has zero systemic sandbox replayability to fall back on.
  2. *Weak Long-Tail Curve:* Tom Francis explicitly noted on GameDiscoverCo that *TBW* saw a sharper post-launch drop-off than sandbox *Heat Signature* because it is *"a game you just finish"* ([GameDiscoverCo, 2024](https://newsletter.gamediscover.co/p/tactical-breach-wizards-how-this)).
  3. *No Early Access Buffer:* Spoiling a linear narrative in EA cannibalizes launch excitement; you must bet the entire budget on a Straight-to-1.0 debut.
- **Ideal Studio Match:** Experienced narrative-minded teams with a **proven writer/designer lead**, strong existing wishlist audience (or standout high-concept hook + killer Next Fest demo), aiming for prestige breakout and console ports.

### 4.4 Profile D: Systemic Mercenary Company & Open-World Sandbox (\$300K–\$750K, \$24.99–\$29.99)

- **Core Hook & Differentiation:** Deliberate **2D bust-token or layered papercraft art economy** (completely skipping expensive 3D skeletal humanoid animation rigs!), paired with a procedural contract world map, brutal armor/injury/fatigue/morale cascades, permanent scars & Obituaries (*Battle Brothers*) or generational Legacy aging (*Wildermyth*), **12–18 months of Early Access**, multi-DLC expansion packs, and Steam Workshop modding.
- **TAM & Competition Positioning:** Targets Steam's **highest-LTV, highest-review-engagement core strategy audience** (median playtimes of 40–150+ hours drive massive word-of-mouth, Discord guides, Twitch/YouTube "Ironman Campaign Episode 47" series, and multi-year DLC attach!). Look at *Battle Brothers* still pulling **1,421 live concurrent players** nearly a decade post-release ([SteamDB, 2026](https://steamdb.info/app/365360/charts/)).
- **Team Skill-Mix (`3–6` Devs):** 2 strong systems/AI/simulation programmers, 1 2D illustrator/UI artist (paper-doll armor/portrait layers), 1 systemic writer/worldbuilder, plus audio contractor and community/EA manager.
- **Content Cost & Localization:** **Lowest dev cost per target hour of all five profiles (\$5,833/hr)!** However, modular event pools grow huge (`~140,000` words). Across 6 languages: **\$58,800–\$168,000** (mid **\$100,800**). *Crucial Smart Move:* Stage localization **during late EA / at 1.0** (never during early EA when scripts churn weekly!), and design English templates cleanly for gendered-language substitution.
- **Key Risks:**
  1. *Spreadsheet Aesthetic Barrier:* Bust-tokens repel casual buyers expecting *XCOM* cinematics; the game *must* win on depth, crunchy combat SFX, and crisp illustrated mood (*Battle Brothers*' gritty oil-painting aesthetic or *Wildermyth*'s vibrant storybook papercraft).
  2. *EA Review Decay & Burnout:* Maintaining a living 18-month EA roadmap burns out micro teams unless the core loop ships rock-solid on Day 1.
  3. *Economy / Snowball Bugs:* Unchecked mercenary contract curves break late-game pacing—requiring automated headless balancing and relentless community playtesting.
- **Ideal Studio Match:** Systems-first boutique teams willing to invest **3 years + 5+ years of DLC tail** to build a durable, studio-defining indie annuity (52,300-unit breakeven + massive DLC upside!).

### 4.5 Profile E: 3D Destructible Combined-Arms Geoscape/Operations Tactics (\$1.8M–\$5.0M, \$34.99–\$49.99)

- **Core Hook & Differentiation:** Full 3D rigged infantry squads alongside armored vehicles/walkers/mechs, true ballistic raycasting and **destructible multi-story cover**, multi-mission Supply/Geoscape operational layers, targeted officer VO, mocap/explosion spectacle, and modding SDK (*XCOM 2*, *MENACE*, *Jagged Alliance 3*, *Chaos Gate – Daemonhunters*).
- **TAM & Competition Positioning:** Commands the **highest absolute unit price (\$34.99–\$49.99) and largest mainstream media ceiling**—every Steam buyer understands *"It's XCOM meets MechWarrior"* or *"It's Jagged Alliance 3"* immediately. However, **expectations are brutal**: buyers compare camera polish, load times, animation transitions, and Steam Deck performance directly against Firaxis's *XCOM 2*.
- **Team Skill-Mix (`12–25` Devs):** Technical director, AI/simulation/tools programmers, 3D environment/character/vehicle artists, riggers & technical animators, VFX artist, UI/UX engineer, audio lead, dedicated QA testers, narrative designer, and producer—*typically funded by a specialized strategy publisher* (e.g., Hooded Horse, THQ Nordic, Frontier Foundry).
- **Content Cost & Localization:** **\$56,667 dev cost per target hour** (mid-budget)—almost **10× Profile D!** `~180,000` words across 10 launch languages: **\$126,000–\$360,000** (mid **\$216,000**), *excluding* optional multi-language voice-acting budgets!
- **Key Risks:**
  1. *3D Pipeline Multiplier:* *MENACE*'s own evolution from a 2018 prototype to a Feb 2026 Early Access release—growing Overhype to 10 developers while shifting from custom 2D to full 3D Unity—illustrates how aggressively 3D scope expands schedules ([Steam News, 2024](https://store.steampowered.com/news/app/2432860/view/524203331331031065); [Gamecity Hamburg, 2026](https://gamecity-hamburg.de/news/hamburg-based-overhype-studios-release-menace-in-early-access/)).
  2. *Publisher Recoup Cliff:* At \$3.4M dev budget plus \$500K–\$1.5M publisher marketing/QA/IP licensing, **breakeven climbs toward 250K–350K+ units**—explaining why mid-AA failures shutter studios even when Metacritic sits in the high 70s/80s.
  3. *Launch-State Tech Debt:* Destructible 3D cover creates severe LOS/ragdoll/camera bugs and Steam Deck performance bottlenecks that tank Day-1 review percentages below the crucial 80% "Very Positive" line (*Chaos Gate*: 76.4% positive).
- **Ideal Studio Match:** Proven veteran teams with **a prior shipped tactics hit** (like Overhype following *Battle Brothers* into *MENACE*) or seasoned AA studios backed by **patient strategy publishers** (no-recoup or fair-recoup multi-year deals).

---

## 5. Comparative Financial Scenarios & Sensitivity Analysis (`Illustrative Model`)

### 5.1 Three-Year Base-Game Net Outcome Matrix (Mid Budget, Mid MSRP, \$0.365 Yield, Excl. DLC)

| Profile | Mid Budget | Mid MSRP | **Downside Units** → Net Cash (ROI) | **Base-Case Units** → Net Cash (ROI) | **Hit Units** → Net Cash (ROI) |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **A (Micro Grid)** | \$100K | \$14.99 | `10K` → \$54.7K (`0.55×`, -\$45.3K) | `35K` → \$191.5K (`1.91×`, +\$91.5K) | `120K` → \$656.6K (`6.57×`, +\$556.6K) |
| **B (Deck Arena)** | \$210K | \$19.99 | `15K` → \$109.4K (`0.52×`, -\$100.6K) | `60K` → \$437.8K (`2.08×`, +\$227.8K) | `200K` → \$1.46M (`6.95×`, +\$1.25M) |
| **C (Rewind Camp.)** | \$450K | \$22.49 | `25K` → \$205.2K (`0.46×`, -\$244.8K) | `85K` → \$697.8K (`1.55×`, +\$247.8K) | `220K` → \$1.81M (`4.01×`, +\$1.36M) |
| **D (Merc Sandbox)** | \$525K | \$27.49 | `25K` → \$250.8K (`0.48×`, -\$274.2K) | `100K` → \$1.00M (`1.91×`, +\$478.4K) | `350K` → \$3.51M (`6.69×`, +\$2.99M) |
| **E (AA 3D Ops)** | \$3.40M | \$42.49 | `100K` → \$1.55M (`0.46×`, -\$1.85M) | `280K` → \$4.34M (`1.28×`, +\$942.5K) | `750K` → \$11.63M (`3.42×`, +\$8.23M) |

*Critical Addendum on DLC Annuity:* Above figures **exclude DLC revenue**. For **Profile C**, DLC attach is typically modest (one standalone mini-expansion at best). For **Profile D** (*Battle Brothers* with *Beasts & Exploration*, *Warriors of the North*, *Blazing Deserts*, *Of Flesh and Faith*), 2–3 high-margin DLC expansions over Years 2–4 routinely add **+30% to +75% incremental net revenue** on top of base-game sales without rebuilding the engine!

### 5.2 Net-Yield Sensitivity Table (Mid-Budget Breakeven Units)

| Profile | Heavy Discounting / Tail Mix (\$0.300 / \$1.00) | **Baseline Conservative (\$0.365 / \$1.00)** | Strong Year-1 Low-Discount Launch (\$0.450 / \$1.00) |
| :--- | :---: | :---: | :---: |
| **Profile A** (\$100K / \$14.99) | `22,237` | **`18,277`** | `14,825` |
| **Profile B** (\$210K / \$19.99) | `35,018` | **`28,782`** | `23,345` |
| **Profile C** (\$450K / \$22.49) | `66,696` | **`54,819`** | `44,464` |
| **Profile D** (\$525K / \$27.49) | `63,660` | **`52,323`** | `42,440` |
| **Profile E** (\$3.40M / \$42.49) | `266,729` | **`219,230`** | `177,820` |

*Localization Cost Summary (`Illustrative Model` using vendor published rates \$0.07–\$0.20/word, mid \$0.12/word, [GameDevOutsourcing, 2026](https://www.gamedevoutsourcing.com/blog/game-localization-cost-guide); [Alconost, 2026](https://alconost.com/en/blog/localization-cost)):*

| Profile | Est. Source Words | Launch Languages | Localization Low (\$0.07/w) | Mid (\$0.12/w) | High Literary/LQA (\$0.20/w) | % of Mid Dev Budget |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **A** | `8,000` | `6` | \$3,360 | \$5,760 | \$9,600 | `5.8%` |
| **B** | `18,000` | `8` | \$10,080 | \$17,280 | \$28,800 | `8.2%` |
| **C** | `90,000` | `8` | \$50,400 | \$86,400 | \$144,000 | **`19.2%`** |
| **D** | `140,000` | `6` (staged post-EA) | \$58,800 | \$100,800 | \$168,000 | **`19.2%`** |
| **E** | 180,000 | 10 (+ VO extra!) | \$126,000 | \$216,000 | \$360,000 | 6.4% *(+ heavy VO)* |

### 5.3 Capital Allocation & Team Skill-Mix Breakdown (Illustrative Mid-Budget %)

Budgeting a tactics title solely by total headcount conceals where money actually vanishes. The allocation model below contrasts how **100% of development capital** (excluding post-launch marketing campaigns or console ports) distributes across disciplines for each standardized profile:

| Cost Category (Illustrative Model % of Mid Dev Budget) | **Profile A** (\$100K) | **Profile B** (\$210K) | **Profile C** (\$450K) | **Profile D** (\$525K) | **Profile E** (\$3.40M) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Engineering, AI & Tools** | 42% (\$42K) | 38% (\$80K) | 32% (\$144K) | 36% (\$189K) | 28% (\$952K) |
| **Art, UI, Rigging & VFX** | 28% (\$28K) | 30% (\$63K) | 24% (\$108K) | 20% (\$105K) | 34% (\$1.16M) |
| **Design, Writing & Content** | 12% (\$12K) | 12% (\$25K) | 12% (\$54K) | 14% (\$74K) | 11% (\$374K) |
| **Audio, OST & Voice Acting** | 6% (\$6K) | 6% (\$13K) | 6% (\$27K) | 5% (\$26K) | 10% (\$340K) |
| **Localization & LQA** | 6% (\$6K) | 8% (\$17K) | **19% (\$86K)** | **19% (\$100K)** | 6% (\$204K) *(+ VO)* |
| **QA, Compatibility & Contingency** | 6% (\$6K) | 6% (\$13K) | 7% (\$31K) | 6% (\$31K) | 11% (\$374K) |

Notice the two dominant structural cost shifts across the table. First, **3D rigged squads, vehicles, destructible environments, mocap, and VFX push Profile E's Art line to 34% (\$1.16M)**—almost **eleven times Profile D's 2D bust-token/papercraft art spend (\$105K)**—while demanding 11% QA contingency solely to tame 3D camera, LOS, and destruction bugs. Second, **Profile C and Profile D allocate nearly one-fifth of their entire budgets (19%) to localization**, though Profile D preserves liquidity by deferring non-English localization until late Early Access rather than burning cash during alpha iteration.

*Anchor References Mapped in Section 4:* For live storefront scope and player-facing tags across anchors referenced above, see *Trials of Fire* ([Steam Store, 2026a](https://store.steampowered.com/app/1038370/Trials_of_Fire/)), *Invisible, Inc.* and *Contingency Plan* ([GOG.com, 2026](https://www.gog.com/en/game/invisible_inc)), and *MENACE* Early Access ([Steam Store, 2026b](https://store.steampowered.com/app/2432860/MENACE/)).

### 5.4 Comparative Risk Matrix (Probability × Severity × Primary Mitigation)

| Profile | Top Structural Risk | Prob. | Severity | Early-Warning Metric | Concrete Pre-Production Mitigation |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **A (Micro Grid)** | Storefront dismissal as generic *Into the Breach* clone | High | High | Demo CTR < 2%; Next Fest peak < 50 CCU | Ship one non-push core verb + unmistakable visual style within first 3 seconds of trailer GIF |
| **B (Deck Arena)** | Card-grid balance infinites or two-genre mismatch | Med | High | Automated fuzz win-rate outliers > ±15% | Headless Monte Carlo 10,000-battle CI runner + public Steam Prologue demo (following *FiTS* pattern) |
| **C (Rewind Camp.)** | Writing misses or sharp finish-and-churn tail curve | Med | Critical | Playtest skip-dialogue rate > 15% | Cold-read comedic/dramatic pilot chapter with non-fans before full room authoring; add optional flair challenges |
| **D (Merc Sandbox)** | 18-mo EA burnout or unfixable late-game economy snowball | High | High | EA review dip < 80%; post-Hour-20 retention cliff | Lock Day-1 tactical core before EA; stage localization at 1.0; keep beta branches for modded saves |
| **E (AA 3D Ops)** | 3D pipeline overrun + publisher recoup cliff (> 250K units) | High | Critical | Milestone slip > 2 mos; Steam Deck < 30 fps | Prototype one vertical-slice destructible block with 5-person pod before greenlighting 20-person burn |

---

## 6. Strategic Decision Tree & Senior PM Verdict

```mermaid
flowchart TD
    Q0["Available Runway and Headcount?"] -->|USD 50K-150K, 1-3 devs| PA["Profile A: Micro-Grid Roguelite (USD 14.99)"]
    Q0 -->|USD 120K-300K, 2-4 devs| QB{"Strong Animation / Card Systems vs Prose?"}
    QB -->|Card + Kinetic Combat| PB["Profile B: Deckbuilder Arena Hybrid (USD 19.99)"]
    Q0 -->|USD 250K-750K, 3-6 devs| QC{"Team Superpower?"}
    QC -->|Elite Writer + Handcrafted Puzzles| PC["Profile C: Rewind Character Campaign (USD 19.99-24.99)"]
    QC -->|Deep Systems + 2D Art + EA Appetite| PD["Profile D: Systemic Merc Sandbox (USD 24.99-29.99)"]
    Q0 -->|USD 1.8M-5.0M, 12-25 devs + Publisher| PE["Profile E: AA 3D Combined-Arms Ops (USD 34.99-49.99)"]
```

### Final Risk-Adjusted Strategic Verdict

1. **Best First-Project Entry Point (`Micro Team`):** **Profile B (*Tactical Deckbuilder / Grid-Arena Hybrid*)** edges out Profile A on risk-adjusted upside. While Profile A breaks even 10,500 units lower (`18.3K` vs. `28.8K`), **Profile B taps Steam's much larger roguelike deckbuilder crossover audience, dominates creator/YouTube drafts, and keeps localization under \$18K**, generating roughly **2× higher base-case net profit** (+\$228K vs. +\$91.5K).
2. **Best Evergreen Studio-Builder (`Lean Boutique`):** **Profile D (*Systemic Mercenary Sandbox*)** is the single strongest multi-year capital engine in turn-based tactics. By refusing to burn millions on 3D rigged skeletons, shipping an authentic Early Access core, supporting Steam Workshop mods, and layering \$10–\$15 expansion DLCs, a 4–5 person studio achieves **52.3K breakeven**, **\$5,833/hr content efficiency**, and a **5–10 year catalog tail**.
3. **Best Prestige Breakout Bet (`If You Have the Unicorn Writer`):** **Profile C (*Authored Rewind Campaign*)** excels *only* when a team holds genuine comedic/dramatic writing firepower (the Tom Francis edge) *and* builds a tight visual hook capable of generating 150K–250K+ wishlists before launch. Without that narrative edge, its \$28K/hr content burn and 19% localization load create asymmetric downside.
4. **Proceed Only With Publisher Backing & Prior Track Record:** **Profile E (*AA 3D Combined-Arms*)** delivers the franchise ceiling (*XCOM 2*, *MENACE*, *Jagged Alliance 3*), yet represents existential studio risk for unproven indies. **Never self-fund a Profile E debut from personal capital**—ship a Profile A, B, or D hit first, earn audience trust and balance-sheet reserves, and *then* scale into 3D combined arms with a patient strategy publisher.

For step-by-step milestone schedules, staffing plans, Next Fest wishlist funnels, and Early Access vs. 1.0 execution playbooks tailored specifically to Profiles A–D, continue directly to [**Chapter 14: Small Indie Profile Execution Playbooks**](./34_small_indie_profile_execution_playbooks.md).

---

## References

1. Alconost (2026). *How Much Does Translation and Localization Cost in 2026?*. [https://alconost.com/en/blog/localization-cost](https://alconost.com/en/blog/localization-cost)
2. Game World Observer (2023). *Embracer Group reports almost \$1B in Q1 revenue (Jagged Alliance 3 performance)*. [https://gameworldobserver.com/2023/08/17/embracer-group-almost-1-billion-revenue-q1-profit](https://gameworldobserver.com/2023/08/17/embracer-group-almost-1-billion-revenue-q1-profit)
3. Gamecity Hamburg (2026). *Hamburg-based Overhype Studios release MENACE in Early Access (Feb 5, 2026)*. [https://gamecity-hamburg.de/news/hamburg-based-overhype-studios-release-menace-in-early-access/](https://gamecity-hamburg.de/news/hamburg-based-overhype-studios-release-menace-in-early-access/)
4. GameDevOutsourcing (2026). *How Much Does It Cost to Localize a Game? 2026 Price Guide*. [https://www.gamedevoutsourcing.com/blog/game-localization-cost-guide](https://www.gamedevoutsourcing.com/blog/game-localization-cost-guide)
5. GameDiscoverCo (2023). *Wartales: how did it sell 600k copies on Steam?*. [https://newsletter.gamediscover.co/p/wartales-how-did-it-sell-600k-copies](https://newsletter.gamediscover.co/p/wartales-how-did-it-sell-600k-copies)
6. GameDiscoverCo (2024). *Tactical Breach Wizards: how this tiny team sold >100k in weeks*. [https://newsletter.gamediscover.co/p/tactical-breach-wizards-how-this](https://newsletter.gamediscover.co/p/tactical-breach-wizards-how-this)
7. GameMarketer (2026). *Fights in Tight Spaces — Steam Stats & Estimates*. [https://gamemarketer.gg/game/1265820-fights-in-tight-spaces](https://gamemarketer.gg/game/1265820-fights-in-tight-spaces)
8. GamesBeat (2013). *XCOM: Enemy Unknown leads publisher Take-Two to strong fiscal third quarter*. [https://gamesbeat.com/xcom-enemy-unknown-leads-publisher-take-two-to-strong-fiscal-third-quarter/](https://gamesbeat.com/xcom-enemy-unknown-leads-publisher-take-two-to-strong-fiscal-third-quarter/)
9. GamesPress / Shiro Games (2024). *Wartales Surpasses Million Units Sold, Lays Siege in The Skelmar Invasion*. [https://www.gamespress.com/Wartales-Surpasses-Million-Units-Sold-Lays-Siege-in-The-Skelmar-Invasi](https://www.gamespress.com/Wartales-Surpasses-Million-Units-Sold-Lays-Siege-in-The-Skelmar-Invasi)
10. GamingBolt (2023). *Marvel's Midnight Suns Didn't Sell Well Despite Critical Success*. [https://gamingbolt.com/marvels-midnight-suns-didnt-sell-well-despite-critical-success-take-two-ceo](https://gamingbolt.com/marvels-midnight-suns-didnt-sell-well-despite-critical-success-take-two-ceo)
11. Indie Wolverine (2026). *The Definitive Guide to Steam Wishlists (GameDiscoverCo 2025 Refund Survey cited)*. [https://indiewolverine.com/steam-wishlists-guide/](https://indiewolverine.com/steam-wishlists-guide/)
12. InvestGame (2026). *Reforged Studios: MEP Capital Backs \$30m Platform Build (Ground Shatter 395K copies)*. [https://investgame.net/news/reforged-studios-mep-capital-backs-30m-platform-build-in-independent-gaming/](https://investgame.net/news/reforged-studios-mep-capital-backs-30m-platform-build-in-independent-gaming/)
13. Nintendo Life (2016). *Interview: Image & Form Discusses SteamWorld Heist & Continual Growth*. [https://www.nintendolife.com/news/2016/09/interview_image_and_form_discusses_development_challenges_and_continual_steamworld_growth](https://www.nintendolife.com/news/2016/09/interview_image_and_form_discusses_development_challenges_and_continual_steamworld_growth)
14. PC Gamer (2024). *Wildermyth developer Worldwalker Games is going into hibernation by choice*. [https://www.pcgamer.com/games/rpg/wildermyth-developer-worldwalker-games-is-going-into-hibernation-not-because-it-has-to-but-because-it-wants-to-we-did-what-we-set-out-to-do/](https://www.pcgamer.com/games/rpg/wildermyth-developer-worldwalker-games-is-going-into-hibernation-not-because-it-has-to-but-because-it-wants-to-we-did-what-we-set-out-to-do/)
15. PC Gamer (2026). *Tactical Breach Wizards sold twice as well as Suspicious Developments' previous games*. [https://www.pcgamer.com/games/strategy/tactical-breach-wizards-sold-twice-as-well-as-suspicious-developments-previous-games-but-more-importantly-it-failed-catastrophically-to-lose-an-igf-award-all-we-can-say-is-were-sorry-and-well-try-to-do-worse/](https://www.pcgamer.com/games/strategy/tactical-breach-wizards-sold-twice-as-well-as-suspicious-developments-previous-games-but-more-importantly-it-failed-catastrophically-to-lose-an-igf-award-all-we-can-say-is-were-sorry-and-well-try-to-do-worse/)
16. Pentadact / Tom Francis (2024). *Portfolio & Tactical Breach Wizards 10k Reviews / 98% Positive*. [https://www.pentadact.com/](https://www.pentadact.com/)
17. Sensor Tower / Video Game Insights (2026). *Warhammer 40,000: Chaos Gate – Daemonhunters Steam Stats*. [https://app.sensortower.com/vgi/game/warhammer-40-000-chaos-gate-daemonhunters](https://app.sensortower.com/vgi/game/warhammer-40-000-chaos-gate-daemonhunters)
18. Steam News / Overhype Studios (2024). *MENACE — Dev Diary #1: Breaking the Silence*. [https://store.steampowered.com/news/app/2432860/view/524203331331031065](https://store.steampowered.com/news/app/2432860/view/524203331331031065)
19. Steam Page Analyzer (2026). *Indie Game Revenue: Median \$1,100 to \$3,500 (2026 Data)*. [https://www.steampageanalyzer.com/blog/indie-game-revenue-data](https://www.steampageanalyzer.com/blog/indie-game-revenue-data)
20. Steam Revenue Calculator (2026a). *Into the Breach — Third-Party Steam Estimate*. [https://steam-revenue-calculator.com/app/590380/into-the-breach](https://steam-revenue-calculator.com/app/590380/into-the-breach)
21. Steam Revenue Calculator (2026b). *Wildermyth — Third-Party Steam Estimate*. [https://steam-revenue-calculator.com/app/763890/wildermyth](https://steam-revenue-calculator.com/app/763890/wildermyth)
22. SteamDB (2026). *Battle Brothers — Charts, Review Ratio & Owner Estimates*. [https://steamdb.info/app/365360/charts/](https://steamdb.info/app/365360/charts/)
23. Trapster (2026). *How Much Do Indie Games Make on Steam? Gross-to-Net Waterfall*. [https://www.trapster.gg/blog/how-much-do-indie-games-make](https://www.trapster.gg/blog/how-much-do-indie-games-make)
24. GOG.com (2026). *Invisible, Inc. & Contingency Plan DLC* (Profile C anchor). [https://www.gog.com/en/game/invisible_inc](https://www.gog.com/en/game/invisible_inc)
25. Steam Store (2026a). *Trials of Fire* (Profile B anchor). [https://store.steampowered.com/app/1038370/Trials_of_Fire/](https://store.steampowered.com/app/1038370/Trials_of_Fire/)
26. Steam Store (2026b). *MENACE Early Access* (Profile E anchor). [https://store.steampowered.com/app/2432860/MENACE/](https://store.steampowered.com/app/2432860/MENACE/)

---

[← Topic Index](../README.md) | [← Previous](./32_engines_ai_utility_solvers_tooling_and_2026_ai_governance.md) | [Next →](./34_small_indie_profile_execution_playbooks.md)
