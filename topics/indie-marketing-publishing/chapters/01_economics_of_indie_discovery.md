[← Topic Index](../README.md) | [Next →](./02_storefront_algorithms_and_steam_funnel.md)

# Chapter 1: The Empirical Economics of Indie Game Discovery (2016–2026) — Power Laws, Storefront Crowding & Product-Market Fit

Between 2016 and 2026, Steam evolved from a curated-adjacent digital storefront into an open-market distribution engine processing roughly **\$16 billion to \$20 billion** in annual gross player spending (`Third-Party Estimate`—[Alinea Analytics, 2026](https://alineaanalytics.substack.com/p/steam-is-having-another-record-year); [GameDev Reports / Alinea Analytics, 2026](https://gamedevreports.substack.com/p/alinea-analytics-steam-earned-15)) while simultaneously absorbing more than **20,000 new game releases per year** by 2025 and accelerating toward **25,000 to 29,000+ titles** in 2026 ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/how-many-games-release-on-steam); [SteamDB, 2026](https://steamdb.info/stats/releases/)). Yet the commercial paradox defining independent game development throughout this decade is brutally simple: **Steam's aggregate revenue pie expanded every year, while the median release earned scarcely enough to pay a single month of rent.**

Understanding that paradox requires replacing anecdote and survivorship bias with empirical distributions. Indie developers routinely anchor financial plans on "average" revenue figures skewed upward by multi-million-selling outliers, or treat marketing campaigns as magic rescue ladders capable of dragging any finished build into profitability. The actual telemetry from SteamDB, Valve's Steamworks documentation, Video Game Insights (VG Insights), Gamalytic, Alinea Analytics, GameDiscoverCo, and Chris Zukowski's annual *How To Market A Game* cohorts proves the opposite: **Steam operates as an extreme Pareto power law where genre selection, product-market fit (PMF), and store-level conversion mechanics govern 80%–90% of commercial variance—and marketing acts strictly as a multiplier on existing appeal rather than a substitute for it.**

This chapter establishes the empirical baseline for the entire monograph: the ten-year Steam release curve, the chasm between median and hit-tier revenue, the mechanics and drift of the Boxleiter review-to-sales multiplier, tag-level survivorship bias across 21 genres, the gross-to-net revenue waterfall from player checkout to studio bank account, and why breakout low-budget hits such as *Vampire Survivors* and *Brotato* reflect structural PMF dynamics rather than repeatable lottery tickets.

---

## 1.1 The Steam Release Volume Explosion (2016–2026)

Valve's transition from **Steam Greenlight** (retired in June 2017) to **Steam Direct**—a self-service publishing pipeline requiring only basic partner verification and a **\$100 recoupable app fee** per title—permanently removed gatekeeping friction on PC ([Trapster / Steamworks Docs, 2026](https://www.trapster.gg/blog/steam-fees-for-developers)). Within a decade, annual release volume nearly quintupled, turning Steam into the largest software catalog in gaming history.

Careful analysts must note **tracker methodology divergence** before citing any annual release figure. Trackers disagree by 4%–6% in settled years—and much more mid-year—depending on whether they count delisted titles, adult-only apps, non-game software, playtest shells, or retroactively indexed release dates ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/how-many-games-release-on-steam)). For 2025 alone, Chris Zukowski's tally using VG Insights data counted **20,282 releases** (`Third-Party Estimate`—[How To Market A Game, 2026](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/)), Gamalytic recorded **20,353**, GameDiscoverCo recorded **20,558**, and SteamDB's live counter—which stood at 19,008 on December 12, 2025—climbed to **21,406** by mid-2026 (and **21,134** after later deduplication/reclassification on the live year-end summary) ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/how-many-games-release-on-steam); [SteamDB, 2026](https://steamdb.info/stats/releases/)).

| Year | SteamDB Releases Count | Daily Avg. (Implied) | Notable Industry / Platform Inflection | Data Provenance |
| --- | ---: | ---: | --- | --- |
| **2015** | 2,821 | 7.7 | Final full peak era of Steam Greenlight curation | `Third-Party Estimate` (SteamDB via [SPA, 2026](https://www.steampageanalyzer.com/blog/how-many-games-release-on-steam)) |
| **2016** | 4,651 | 12.7 | Greenlight backlog swells; +64.9% YoY growth | `Third-Party Estimate` (SteamDB via [SPA, 2026](https://www.steampageanalyzer.com/blog/how-many-games-release-on-steam)) |
| **2017** | 6,927 | 19.0 | **Steam Direct** replaces Greenlight (June 2017; \$100 fee) | `Third-Party Estimate` (SteamDB via [SPA, 2026](https://www.steampageanalyzer.com/blog/how-many-games-release-on-steam)) |
| **2018** | 8,866 | 24.3 | Valve adds 25%/20% rev-share tiers; SteamSpy privacy shift | `Third-Party Estimate` (SteamDB via [SPA, 2026](https://www.steampageanalyzer.com/blog/how-many-games-release-on-steam)) |
| **2019** | 8,067 | 22.1 | Only YoY contraction (-9.0%) after stricter fake-game purging | `Third-Party Estimate` (SteamDB via [SPA, 2026](https://www.steampageanalyzer.com/blog/how-many-games-release-on-steam)) |
| **2020** | 9,642 | 26.4 | COVID-19 stay-at-home demand surge; first Steam Game Festivals | `Third-Party Estimate` (SteamDB via [SPA, 2026](https://www.steampageanalyzer.com/blog/how-many-games-release-on-steam)) |
| **2021** | 11,224 | 30.8 | First full year above 10,000 releases; Steam Next Fest branded | `Third-Party Estimate` (SteamDB via [SPA, 2026](https://www.steampageanalyzer.com/blog/how-many-games-release-on-steam)) |
| **2022** | 12,252 | 33.6 | Steam Deck ships; *Vampire Survivors* spawns "survivors-like" wave | `Third-Party Estimate` (SteamDB via [SPA, 2026](https://www.steampageanalyzer.com/blog/how-many-games-release-on-steam)) |
| **2023** | 14,041 | 38.5 | Post-pandemic indie crunch; co-op viral breakout (*Lethal Company*) | `Third-Party Estimate` (SteamDB via [SPA, 2026](https://www.steampageanalyzer.com/blog/how-many-games-release-on-steam)) |
| **2024** | 18,516 | 50.7 | Massive +31.9% jump; standalone demo overhaul (July 2024) | `Third-Party Estimate` (SteamDB via [SPA, 2026](https://www.steampageanalyzer.com/blog/how-many-games-release-on-steam)) |
| **2025** | 21,406 | 58.6 | First settled year past 20,000 across all trackers (VGI: 20,282) | `Third-Party Estimate` (SteamDB via [SPA, 2026](https://www.steampageanalyzer.com/blog/how-many-games-release-on-steam)) |
| **2026 (H1)** | 11,979 | 66.2 | Jan: 1,643 vs. Mar: 2,467; record week of 720 games (Aug 24–30) | `Third-Party Estimate` (SteamDB via [SPA, 2026](https://www.steampageanalyzer.com/blog/how-many-games-release-on-steam)) |
| **2026 (Full-Yr Pace / Live)** | ~25,000–29,300 proj. | 68.5–80.3 | Live SteamDB summary counts 35,730 apps (incl. broader catalog entries); AI-tool output accelerates queue | `Third-Party Estimate` ([SteamDB, 2026](https://steamdb.info/stats/releases/); [HTMAG, 2026](https://howtomarketagame.com/2026/10/21/how-sloppy-is-the-october-2026-steam-next-fest/)) |

The 2026 inflection merits special scrutiny. By August 20, 2026, SteamDB had already tallied **16,115 releases** (~69.5 games/day), and GameDiscoverCo recorded **2,875 new releases in September 2026 alone**—a 76% year-over-year surge ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/how-many-games-release-on-steam); [GameGeniusLab / GameDiscoverCo, 2026](https://www.gamegeniuslab.com/steam-next-fest-october-2026/)). Chris Zukowski's October 2026 projection put full-year 2026 near **29,300 games** (`Third-Party Estimate`—[How To Market A Game, 2026](https://howtomarketagame.com/2026/10/21/how-sloppy-is-the-october-2026-steam-next-fest/)), while SteamDB's broader automated year-end counter logged **35,730** released titles/entries cumulatively out of **158,048** total apps ([SteamDB, 2026](https://steamdb.info/stats/releases/)). Crucially, that flood overwhelmed Valve's human submission pipeline to the point that on November 30, 2026, Valve took the unprecedented step of cancelling the February 2027 Steam Next Fest to overhaul build-review tooling and hire additional reviewers ([Game Developer, 2026](https://www.gamedeveloper.com/pc/valve-cancels-february-2027-steam-next-fest-to-make-improvements)).

```mermaid
xychart-beta
    title "Annual Steam Game Releases (2015-2026, SteamDB Curated Series)"
    x-axis ["2015", "2016", "2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024", "2025", "2026P"]
    y-axis "Games Released" 0 --> 32000
    bar [2821, 4651, 6927, 8866, 8067, 9642, 11224, 12252, 14041, 18516, 21406, 29300]
    line [2821, 4651, 6927, 8866, 8067, 9642, 11224, 12252, 14041, 18516, 21406, 29300]
```

> **Methodological Note on "55–80 Games Per Day":** Raw daily release averages exaggerate competitive pressure at the top of the funnel while obscuring it in the middle. Steam does **not** serve shoppers a chronological feed of every daily launch. As Valve's visibility documentation explicitly states, placement on algorithmic surfaces is driven by **purchases, playtime, tags, and language** rather than submission order ([Steamworks Visibility Docs, 2026](https://partner.steamgames.com/doc/marketing/visibility)). A commercial indie launching with 20,000 wishlists and a hobbyist build launching with 40 wishlists are effectively competing on two separate storefronts. Conversely, within the **commercial cohort**—teams shipping polished games with 5,000+ wishlists—crowding concentrates sharply around post-Next Fest windows (e.g., 2,467 releases in March 2026 vs. 1,643 in January 2026, a 50% intra-quarter spike) ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/how-many-games-release-on-steam)).

---

## 1.2 Power-Law Economics: Median Earnings vs. The Top 3% Hit Cohort

While total Steam gross revenue hit **\$16.2 billion through November 2025** (heading to \$17.7B–\$19.9B depending on tracker scope) and set a half-year record of **\$11.1 billion in H1 2026** (+14.5% YoY) (`Third-Party Estimate`—[GamesIndustry.biz / Alinea Analytics, 2026](https://www.gamesindustry.biz/alinea-steam-revenue-reaches-111bn-marking-highest-half-year-on-record); [Alinea Analytics, 2026](https://alineaanalytics.substack.com/p/steam-has-already-generated-15b-in)), earnings inside the indie catalog obey a razor-thin Pareto distribution.

Definitions of "indie" dramatically distort headline shares. Under VG Insights' tag-based definition—which swept in titles like *Black Myth: Wukong* and *Palworld*—indie-tagged releases represented **48% of Steam full-game revenue** in January–September 2024 (`Third-Party Estimate`—[Sensor Tower / VG Insights, 2024](https://app.sensortower.com/vgi/assets/reports/VGI_Global_Indie_Games_Market_Report_2024.pdf); [Beacon Digital PR, 2026](https://beacondigitalpr.com/indie-game-statistics-2026)). Under Alinea Analytics' stricter commercial definition (excluding major AA/AAA publisher-backed releases and massive Tencent/outlier classifications), true indie titles accounted for **roughly 25% of Steam revenue in 2025 (~\$4.4–\$4.5 billion)**—with the **top five indie releases alone generating over \$500 million** combined ([Beacon Digital PR / Alinea Analytics, 2026](https://beacondigitalpr.com/indie-game-statistics-2026); [Fungies / Alinea Analytics, 2026](https://fungies.io/indie-developer-market-analysis/)).

### Cross-Tracker Distribution of Steam Outcomes

| Metric / Threshold | Sample & Period | Measured Value | Provenance / Tracker |
| --- | --- | --- | --- |
| **Lifetime gross median (all paid games)** | 41,000+ paid games (2020–2023) | **Under \$700** (76.5% under \$5,000; 5.6% over \$200,000) | `Third-Party Estimate` ([Gamalytic via Flockbay, 2026](https://flockbay.com/blog/average-indie-game-revenue-steam/)) |
| **Lifetime gross median (priced \$5+)** | Same 2020–2023 cohort | **~\$4,000** | `Third-Party Estimate` ([Gamalytic via Flockbay, 2026](https://flockbay.com/blog/average-indie-game-revenue-steam/)) |
| **Lifetime gross median (priced \$10+)** | Same 2020–2023 cohort | **~\$17,000** | `Third-Party Estimate` ([Gamalytic via Flockbay, 2026](https://flockbay.com/blog/average-indie-game-revenue-steam/)) |
| **Lifetime gross percentiles (2019 paid cohort)** | Full 2019 cohort through 2022 | P50 **\$1,136** · P68 **\$10,000** · P80 **~\$34,000** · P90 **~\$198,000** | `Third-Party Estimate` (VG Insights via [SPA, 2026](https://www.steampageanalyzer.com/blog/median-steam-game-2026)) |
| **Lifetime gross median (games w/ ≥1 review)** | 104,054 paid games (Nov 2026 model) | **\$3,482** (excludes zero-review games; 35x mult.) | `Third-Party Estimate` (WeLoveIt/VaporLens via [SPA, 2026](https://www.steampageanalyzer.com/blog/median-steam-game-2026)) |
| **Share finishing below 10 reviews** | 19,008 counted 2025 releases (Dec 12, 2025) | **48.7%** (no public Steam review label displayed) | `Third-Party Estimate` (SteamDB via [SPA, 2026](https://www.steampageanalyzer.com/blog/median-steam-game-2026)) |
| **Share failing to peak above 10 CCU** | New Steam releases (Dec 2021–Nov 2026 window) | **83%** | `Third-Party Estimate` ([Inven Global / Alinea Analytics, 2026](https://www.invenglobal.com/articles/29499/83-of-new-steam-releases-failed-to-peak-above-10-concurrent-players-as-discoverability-crisis-deepens)) |
| **Odds of grossing \$1M+ (launch year cohort)** | ~20,000 releases in 2025 | **~1.5%** (just over 300 titles) | `Third-Party Estimate` (Alinea Analytics via [SPA, 2026](https://www.steampageanalyzer.com/blog/median-steam-game-2026)) |
| **Odds of reaching 1,000+ reviews (~\$150K+)** | 20,282 releases in 2025 (snapshot Jan 4, 2026) | **2.99%** (608 titles total; 579 AA & indie) | `Third-Party Estimate` (VG Insights via [HTMAG, 2026](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/)) |
| **Median launch price (all priced releases)** | 2025 vs. Jan–Nov 2026 | **\$4.99** (2025) → **\$5.99** (2026) | `Third-Party Estimate` (WeLoveIt/VaporLens via [SPA, 2026](https://www.steampageanalyzer.com/blog/median-steam-game-2026)) |
| **Units-weighted median top-50 new game price** | Oct 2025 vs. Feb 2023 | **\$15.64** (down from \$19.50 in Feb 2023) | `Third-Party Estimate` (GameDiscoverCo via [SPA, 2026](https://www.steampageanalyzer.com/blog/median-steam-game-2026)) |

Chris Zukowski's annual **1,000-review cohort** is the industry's cleanest proxy for crossing into what he calls "Real Steam"—typically correlating with **\$150,000+ in gross revenue**, meaningful algorithmic amplification, and (historically, prior to Valve's September 2026 announcement retiring curated slots) eligibility for Daily Deals ([How To Market A Game, 2026](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/)). Crucially, despite rising release counts, the **percentage** of games crossing 1,000 reviews stayed remarkably stable—even rising slightly in 2025:

- **2022:** 337 of 12,304 releases (**2.74%**)
- **2023:** 354 of 13,834 releases (**2.56%**)
- **2024:** 445 of 18,239 releases (**2.44%**)
- **2025:** 608 of 20,282 releases (**2.99%**; 579 AA & indie; 520 after removing licensed IP and single-non-English-language games)

That 2.99% stability—combined with a **\$15.64** units-weighted median price among top-50 sellers versus **\$4.99–\$5.99** across the full catalog—exposes a critical selection artifact: most sub-\$5 hobbyist uploads never meaningfully contest the commercial tier. Yet **even among commercial titles priced \$10+**, the median lifetime gross (~**\$17,000**) still falls dramatically short of funding even a two-person, one-year indie team in Western Europe or North America. Commercial sustainability lives exclusively in Zukowski's **Gold (\$250K–\$999K)** and **Diamond (\$1M+)** tiers—roughly the top 1.5%–3.5% of annual releases ([presskit.gg, 2025](https://presskit.gg/field-guides/how-many-wishlists-to-launch)).

```mermaid
flowchart TD
    A["Annual Steam Releases (2025: ~20,282 to 21,406 titles)"] --> B["Below 10 Reviews: ~48.7% (~9,800+ titles, no Steam label, <USD 1K-3K gross)"]
    A --> C["10 to 99 Reviews: ~38% (~7,700 titles, Bronze/Low Silver, USD 3K-50K gross)"]
    A --> D["100 to 499 Reviews: ~8% (~1,600 titles, Silver Tier, USD 30K-250K gross)"]
    A --> E["500 to 999 Reviews: ~2.3% (~465 titles, High Silver / Entry Gold, USD 100K-400K gross)"]
    A --> F["1,000+ Reviews: ~2.99% (608 titles, Real Steam / Gold+, USD 150K+ to USD 1M+ gross)"]
    F --> G["USD 1M+ Gross Breakout: ~1.5% (~300+ titles, Diamond Tier / Alinea Analytics)"]
    G --> H["Top 5 Indie Hits Alone: USD 500M+ Combined Gross (2025 Pareto Apex)"]
```

*(Note: Tier shares between 10 and 999 reviews in the diagram above are `Illustrative Model` interpolations anchored to verified endpoints: 48.7% below 10 reviews [SteamDB], 68th percentile at \$10K [VG Insights], 608 / 2.99% at 1,000+ reviews [HTMAG/VGI], and ~300+ / 1.5% at \$1M+ [Alinea Analytics].)*

---

## 1.3 Estimating Competitors: The Boxleiter Review-to-Sales Multiplier & Its Drift

Because Valve treats unit sales and revenue as strictly confidential partner data, studios performing pre-production market sizing rely on the **Boxleiter method**—multiplying public Steam user review counts by an empirical review-to-sales ratio (`NB` number) ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/boxleiter-method-explained); [Gamalytic, 2023](https://gamalytic.com/blog/a-deep-dive-into-the-steam-review-ratio)).

$$
\text{Estimated Gross Revenue} = \text{Review Count} \times M_{\text{Boxleiter}} \times \text{Effective Avg. Sale Price}
$$

The single most expensive analytical mistake junior producers make is treating the Boxleiter multiplier (`M`) as a fixed law of physics. Longitudinal studies prove **the multiplier has fallen steadily for nearly a decade** as Steam's post-purchase review prompt, user habit formation, and streamlined UI turned more buyers into reviewers:

| Study / Dataset | Year | Sample Size | Measured Multiplier (Sales per Review) | Notes / Caveats |
| --- | --- | --- | --- | --- |
| **Jake Birkett Developer Survey** (Game Developer) | 2018 | Undisclosed indie panel | **Mean 82x · Median 77x** (65x median for 2017 launches) | Older cohorts reviewed at far lower rates ([SPA, 2026](https://www.steampageanalyzer.com/blog/boxleiter-method-explained)) |
| **Simon Carless "NB Number"** (GameDiscoverCo) | 2020 | 237 games w/ disclosed actuals | **Lifetime median 58x · 2020 launches 38x** | Recommended planning range: **20x–60x** ([SPA, 2026](https://www.steampageanalyzer.com/blog/boxleiter-method-explained)) |
| **VG Insights Analysis** (Game Developer) | 2021 | ~10,000 games | **~30x for 2020 launches** (20x–55x modern band) | >90% correlation between review count and units ([SPA, 2026](https://www.steampageanalyzer.com/blog/boxleiter-method-explained)) |
| **Gamalytic Ongoing Ratio Study** | 2023–2026 | Gamalytic proprietary panel | Continuously drifting downward YoY | Integrates playtime, followers, CCU, & age ([Gamalytic, 2023](https://gamalytic.com/blog/a-deep-dive-into-the-steam-review-ratio)) |
| **2026 Working Indie Benchmark** | 2026 | Projection calibrated to disclosures | **~30x midpoint (20x–40x working range)** | Not a raw census; pair w/ CCU (`8x–14x` peak CCU) ([SPA, 2026](https://www.steampageanalyzer.com/blog/boxleiter-method-explained)) |

### Why Multipliers Break (Extreme Variance Beyond 20x–60x)

Individual games routinely diverge far outside the textbook **20x–60x** corridor—stretching from **below 15x** up past **77x** in legacy or anomalous cases:

1. **Genre Engagement & Review Propensity (Low Multipliers: 20x–28x):** Hardcore strategy, simulation, wargame, and \$19.99+ PC-first titles attract vocal, Steam-native buyers who write reviews at higher rates (`~3.6%–5.0%` of buyers). Note that **free Steam keys and off-Steam activations are excluded** from Valve's official percentage badge, though they appear in raw written review lists unless filtered ([Steam Review Score Thresholds / SPA, 2026](https://www.steampageanalyzer.com/blog/steam-review-score-thresholds)).
2. **Casual, Sub-\$5, and High-Volume Non-English Audiences (High Multipliers: 40x–60x+):** Low-priced impulse buys (\$2.99–\$4.99), mobile-adjacent casual genres, and titles heavily skewed toward regions or demographics with lower Western-style review habits push sales-per-review sharply upward. Free weekends, deep historical discounts (`75%–90% off`), and charity bundles further distort lifetime averages.
3. **Regional Pricing & Discount Inflation:** Plugging a US sticker price (\$19.99) into `Reviews × M × Price` routinely **overstates actual gross revenue by 20%–30%**, because 35%–40%+ of unit volume often clears in lower-PPP territories (Brazil, China, Southeast Asia, LATAM) or during 20%–50% off seasonal sales ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/boxleiter-method-explained)).
4. **DLC, Cross-Platform & Early-Week Instability:** Review counts measure *base game Steam buyers* only. A game with 50%–100% DLC attach revenue (like *Vampire Survivors* or *Brotato*) or console/mobile ports hides massive revenue outside its Steam review count. Meanwhile, games below ~50 reviews—or in their first 7–14 days—produce wildly noisy multipliers because day-one superfans review far faster than casual tail buyers.

> **Best Practice — Triangulation Over Single Multipliers:** Never greenlight a production budget off one Boxleiter calculation. Triangulate across (a) **10–15 scope-matched comparables** using genre-adjusted multipliers (`20x–40x` for recent 2023–2026 launches), (b) **SteamDB peak concurrent players (CCU)** (`~8x–14x` rough owner check early post-launch for standard sessions), and (c) multi-factor trackers like VG Insights or Gamalytic ([SPA, 2026](https://www.steampageanalyzer.com/blog/steamdb-vs-steamspy-vs-vginsights)). Always calibrate against **developer-disclosed actuals** from GDC postmortems and press releases whenever available.

---

## 1.4 Genre Saturation, Steam Tag Hit Rates & The "Great Conjunction"

Not all indie genres face equal odds on Steam—in fact, the gap between the highest- and lowest-performing genres exceeds **100×**. Chris Zukowski's January 2026 census of 2025 Steam releases (snapshot January 4, 2026, VG Insights data) paired absolute hit counts (games reaching 1,000+ reviews) against total tag-filtered genre releases to expose severe **survivorship bias** ([How To Market A Game, 2026](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/)).

| Genre (Tag-Filtered Cohort) | 2025 Hits (1,000+ Rev.) | Total 2025 Releases | 2025 Hit Rate | 2024 Hit Rate | Structural Demand Profile |
| --- | ---: | ---: | ---: | ---: | --- |
| **Open World Survival Craft** | 15 | 72 | **20.80%** | 24.47% | High barrier to build, ravenous omnivorous buyers |
| **Farming Sim** | 5 | 60 | **8.30%** | 20.83% | Low supply relative to cozy/sim demand; sharp YoY normalization |
| **Roguelike Deckbuilder** | 11 | 212 | **5.10%** | 6.71% | High replayability, streamer-native, moderate supply |
| **Simulation** (`Sim + Mgmt`) | 43 | 1,048 | **4.10%** | 3.76% | Core "job/hobby sim" engine; #2 by raw hit volume |
| **Management** (`Mgmt + Econ`) | 19 | 549 | **3.40%** | 5.43% | Deep Steam-native audience; strong DLC/price resilience |
| **Horror** (`Horror + Dark`) | 39 | 1,208 | **3.20%** | 1.81% | YouTube/Twitch catalyst; low budget ceiling possible |
| **Idle / Incremental** | 27 | 965 | **2.79%** | 3.05% | Surging micro-scope breakout tier (2024–2026) |
| **RPG** (`RPG + Story Rich`) | 28 | 1,158 | **2.40%** | 1.46% | High production floor, loyal long-tail buyers |
| **Racing** | 14 | 654 | **2.10%** | 1.34% | Niche underserved enthusiasts (sim & arcade) |
| **Tower Defense** | 9 | 511 | **1.76%** | 1.44% | Hybrid roguelite/TD resurgence |
| **Automation** | 5 | 420 | **1.19%** | 1.57% | Smaller hit count, massive per-hit revenue tail |
| **Metroidvania** | 3 | 269 | **1.10%** | 2.21% | Extremely high art/feel bar to clear audience |
| **Sexual Content (NSFW)** | 21 | 1,846 | **1.10%** | 1.26% | Stable ~9.1% of Steam catalog; *not* "flooding" |
| **Colony Sim** | 2 | 193 | **1.00%** | 0.63% | High variance, huge playtime/ARPPU when hits land |
| **RTS** | 4 | 442 | **0.90%** | 0.82% | Demanding legacy expectations, nostalgia spikes |
| **Souls-like** | 3 | 340 | **0.80%** | 0.83% | AAA/AA quality expectations crush low-budget indies |
| **City Builder** | 2 | 397 | **0.50%** | 2.70% | 2024 mega-year (*Manor Lords*) pulled supply up; fewer 2025 hits |
| **Puzzle** | 14 | 4,022 | **0.34%** | 0.36% | Extreme oversupply (4,022 releases!); hard to stream |
| **VR** | 1 | 368 | **0.27%** | 0.43% | Constrained hardware TAM |
| **2D Platformer** | 3 | 1,658 | **0.18%** | 0.25% | **115× harder** than Survival Craft; classic "first-game trap" |
| **Point & Click Adventure** | 3 | 1,658 | **0.18%** | 0.13% | Low algorithmic tailwind; nostalgia/story bottleneck |

*Source: `Third-Party Estimate` — Chris Zukowski / VG Insights snapshot dated January 4, 2026 ([How To Market A Game, 2026](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/)). Note: Zukowski explicitly warns that tag-combination proxies under- or over-count some mis-tagged titles, and his headline **2D Platformer** denominator (1,658) matches Point & Click Adventure (1,658) due to tag export reporting; directional magnitude across genres remains robust.*

### Three Structural Lessons from 2022–2026 Genre Shifts

1. **Steam Tastes Are Remarkably Sticky:** Comparing the Top 10 genres by *raw* 1,000-review hit count across four years reveals **9 of the top 10 genres in 2025 matched 2024**, and **8 of 10 in 2023 matched 2022** ([How To Market A Game, 2026](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/)). In 2025, the Top 10 were: **Narrative (51—driven by 19 English-translated Chinese FMV visual novels plus 32 traditional narrative titles)**, **Simulation (43)**, **Horror (39)**, **RPG (28)**, **Idle/Incremental (27)**, **Roguelike (22)**, **Sexual Content (21)**, **Multiplayer Shooter (21)**, **Shooter (21)**, and **Management (19)**. Panic claims that "Steam changes every six months" are mostly social-media noise; *crafty-buildy-strategy-simulation*, horror, narrative hooks, and replayable roguelites dominate year after year.
2. **The 2025–2026 Rise of Co-Op "Friendslop":** Beginning with *Lethal Company* (2023) and accelerating through 2025–2026 Next Fests, low-priced physics-heavy multiplayer co-op games (nicknamed "friendslop" in industry commentary) reshaped Steam's concurrent-player charts ([How To Market A Game, 2026](https://howtomarketagame.com/2026/04/13/making-sense-of-the-february-2026-steam-next-fest/); [GameDev Reports / GameDiscoverCo, 2026](https://gamedevreports.substack.com/p/gamediscoverco-results-of-the-october)). These titles pull massive "normie" friend-group audiences who **play heavily without wishlisting at traditional ratios**, driving extreme CCU velocity and Discord/TikTok clip virality—requiring different KPI benchmarking than solo strategy games.
3. **The "Great Conjunction" Genre Lifecycle:** As Zukowski documented in November 2025, hit micro-genres follow a predictable cycle: a breakout pioneer (e.g., *Vampire Survivors*, Dec 2021) sparks a gold rush of fast-follow clones; for 12–24 months players are *omnivorous* (buying five or ten variants), lifting fast followers like *Brotato* (Sep 2022) and *Soulstone Survivors*; then supply saturates, quality floors spike, and hit rates compress back to structural norms—just as **City Builders** dropped from 2.70% (2024) to 0.50% (2025) after a surge of mid-tier entries ([How To Market A Game, 2025](https://howtomarketagame.com/2025/11/12/the-cycle-of-a-hit-genre/)). Entering a trend *late* with derivative mechanics reproduces platformer-level odds even inside a formerly hot tag.

---

## 1.5 The Gross-to-Net Revenue Waterfall: Why Sticker Price Lies

New founders routinely multiply expected units sold by their US retail price (`10,000 × $19.99 = $199,900`) and budget hiring off the result. In reality, **Steam's monthly bank payout typically lands between 50% and 65% of sticker-price gross—and often under 48% when deep discounts, heavy non-US regional volume, or unmitigated US tax withholding hit** ([Trapster / Steamworks Docs, 2026](https://www.trapster.gg/blog/steam-fees-for-developers); [Steamworks Payments FAQ, 2026](https://partner.steamgames.com/doc/finance/payments_salesreporting/faq)).

### Steam's Official Deduction Mechanics

1. **Steam Direct Fee (\$100):** Charged per app upfront; **recouped** once the title passes \$1,000 in adjusted gross revenue ([Trapster / Steamworks Docs, 2026](https://www.trapster.gg/blog/steam-fees-for-developers)).
2. **Regional PPP Pricing & Launch Discounts:** Valve's suggested regional pricing adjusts retail sticker prices downward by 20%–55%+ across lower-income markets (e.g., Latin America, Southeast Asia, Eastern Europe, India, China). Meanwhile, Trapster's connected-account dataset across 21 indie games found **~7 in 10 wishlists originate outside the US** (`Third-Party Estimate`—[Trapster, 2026](https://www.trapster.gg/blog/steam-fees-for-developers)). A 10%–20% launch discount further reduces realized gross per copy during the peak sales week.
3. **VAT & Sales Tax (Included in Price Outside the US):** Valve collects and remits VAT/GST/sales tax across **71 countries plus applicable US/Canadian jurisdictions** ([Steamworks Taxes FAQ, 2026](https://partner.steamgames.com/doc/finance/taxfaq)). Outside North America, tax is **included inside the sticker price** (e.g., 19% German VAT means a `€19.99` sale yields `€16.80` ex-tax before Valve's split!).
4. **Refunds & Chargebacks:** Steam's automated refund policy covers purchases within **14 days and under 2 hours played** ([Trapster, 2026](https://www.trapster.gg/blog/steam-fees-for-developers)). Short narrative/horror titles or buggy Early Access launches routinely suffer 8%–15%+ refund rates; typical healthy launches run ~5%–8%.
5. **Valve's Tiered Revenue Share (Marginal, Per-App Since Oct 1, 2018):** Announced November 30, 2018 ([Steamworks Announcement, 2018](https://steamcommunity.com/groups/steamworks/announcements/detail/1697191267930157838); [Game Developer, 2018](https://www.gamedeveloper.com/business/valve-creates-new-rev-share-tiers-to-give-big-sellers-a-break)):
   - **\$0 to \$10M Net Adjusted Revenue:** **30%** to Valve / **70%** to developer (note: applies to **99%+ of indie games**).
   - **\$10M to \$50M Net Adjusted Revenue:** **25%** to Valve / **75%** to developer (marginal on dollars *above* \$10M).
   - **Above \$50M Net Adjusted Revenue:** **20%** to Valve / **80%** to developer (marginal).
   - *Note:* Third-party Steam keys sold legally on Humble, Fanatical, or direct web stores carry **0% Valve revenue share**, subject to price-parity and key-request limits (default 5,000 keys at launch; 3-week wait for first-time partners) ([Trapster, 2026](https://www.trapster.gg/blog/steam-fees-for-developers)).
6. **US Withholding Tax (0%–30% of US-Source Income):** Non-US studios who fail to file a valid tax-treaty claim (W-8BEN-E + TIN) during Steamworks onboarding suffer **automatic 30% IRS withholding** on US-source payouts—and Valve does not retroactively refund withheld amounts once remitted ([Steamworks Taxes FAQ, 2026](https://partner.steamgames.com/doc/finance/taxfaq)).
7. **Payout Cadence & Downstream Splits:** Valve pays monthly (~30 days after month-end; \$100 minimum threshold) in USD via ACH or SWIFT wire. Any **publisher recoup/rev-share, engine royalty** (e.g., Unreal Engine 5% above \$1M lifetime gross), **middleware/IP license, and corporate/income taxes** deduct *after* Steam's payout.

### Worked Waterfall Table — 10,000 Units at \$19.99 US Sticker (`Illustrative Model`)

| Waterfall Stage | Assumption / Basis | Per-Unit Avg. | Total (10,000 Units) | % of Sticker Gross |
| --- | --- | ---: | ---: | ---: |
| **Nominal US Sticker Gross** | 10,000 × \$19.99 | \$19.99 | **\$199,900** | 100.0% |
| **Less: Regional PPP + Launch/Tail Discounts** | Blended -22% vs. US MSRP (non-US mix + 10%–20% promos) | -\$4.40 | -\$43,978 | -22.0% |
| **Realized Checkout Gross (Steam Dashboard)** | What players actually pay across currencies | \$15.59 | **\$155,922** | 78.0% |
| **Less: VAT / GST / Sales Tax** | ~9% blended tax deducted from ex-US inclusive prices | -\$1.40 | -\$14,033 | -7.0% |
| **Less: Refunds & Chargebacks** | Assumed 6.5% post-tax refund rate | -\$0.92 | -\$9,223 | -4.6% |
| **Adjusted Net Steam Revenue** | Base to which Valve's split applies | \$13.27 | **\$132,666** | 66.4% |
| **Less: Valve Platform Share (30%)** | Standard tier (<\$10M per app) | -\$3.98 | -\$39,800 | -19.9% |
| **Developer Payout (Pre-Withholding)** | With 0% US tax treaty filed | **\$9.29** | **\$92,866** | **46.5%** |
| *(Memo: Unmitigated Non-US 30% US Withholding)* | *If ~35% US sales w/ no treaty claimed* | *-\$0.98* | *-\$9,751* | *-4.9%* |
| **Studio Bank Receipt (Treaty Claimed, Self-Pub)** | Before studio payroll, marketing, & corporate tax | **\$9.29** | **\$92,866** | **46.5%** |
| *(Memo: With 50/50 Post-Recoup Publisher)* | *After recoup cleared (pre-recoup = \$0 to dev)* | *\$4.64* | *\$46,433* | *23.2%* |

*Important Reality Check:* Compare that **46.5% sticker-to-bank realization (\$92,866)** against the naive US-only math (`$199,900 × 0.70 = $139,930`). A self-published studio using naive math overestimates actual cash available for debt service and payroll by **50.7%**. (Conversely, GameDiscoverCo's 2026 analysis of Valve's platform-wide **effective cut (~24%)** reflects AAA and megahit titles above \$10M and \$50M earning the 25%/20% marginal tiers—a break virtually zero median indies ever reach ([GameDiscoverCo, 2026](https://newsletter.gamediscover.co/p/revealed-the-numbers-behind-steams)).)

---

## 1.6 Product-Market Fit vs. Marketing Amplification: Two Empirical Outliers

If Steam's median release earns \$1,136–\$3,482 and only 2.99% clear 1,000 reviews, why do low-budget solo titles occasionally shatter the distribution curve? Because **Steam's discovery engine rewards player retention, streamable novelty, and price-to-dopamine efficiency—never marketing volume in isolation.** As Zukowski summarizes from years of auditing Steam launches: *"a 'well marketed' game can by itself earn about 150 reviews by pure developer will. However to get to 1,000 reviews, the Steam playerbase needs to really like the game which the Steam algorithm picks up on and promotes"* ([How To Market A Game, 2026](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/)).

### *Vampire Survivors* (Poncle, 2021–2022): Frictionless Affordability & Streamer Contagion

Luca Galante developed *Vampire Survivors* in spare evenings while unemployed, spending roughly **£1,100 on stock art, assets, and music** (`Disclosed Actual`—[Steam Page Analyzer / Galante interviews, 2026](https://www.steampageanalyzer.com/blog/famous-indie-game-development-budgets); [Barclays Games, 2022](https://games.creative.barclays/resource-hub/games/industry-insights/how-vampire-survivors-became-a-hit-when-creator-poncle-was-ready-to-give-up/)). Entering Early Access on December 17, 2021 at **\$2.99** with near-zero traditional press outreach, it languished until a single YouTube creator video ignited word-of-mouth velocity, driving the game to an all-time Steam peak of **77,061 concurrent players on February 20, 2022** ([SteamDB, 2026](https://steamdb.info/app/1794680/charts/)). Following its October 2022 1.0 launch, BAFTA Best Game win (March 2023), Xbox Game Pass, console ports, mobile releases, and expansions, Poncle disclosed **27 million+ cumulative players** cross-platform by April 2026 (`Disclosed Actual`—[Indie Maker List, 2026](https://indiemakerlist.com/p/luca-galante/)). Third-party trackers estimate **11.8 million Steam copies `[7M–16.6M]`** (`Third-Party Estimate`—[Gamalytic, 2026](https://gamalytic.com/game/1794680)), while conservative review-multiplier models estimate `5.1M–10M` on Steam base game reviews alone ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/games/1794680)).

![Vampire Survivors swarm combat displaying dark pixel-art bats, glowing blue XP gems, centered timer, and crisp white whip slash arc](../screenshots/vampire_survivors_01.jpg)
*Figure 1: Vampire Survivors — dense dark pixel-art bat swarm parting around a wide white whip-slash arc, with red/white damage numbers (42–67), pale-blue projectile bursts, glowing blue XP gems, and an unmissable top-edge blue XP bar (LV 31, 1:02 timer, 7,384 skull kill counter). Even frozen at a glance or compressed on a Twitch stream, the zero-friction power fantasy communicates its core reward loop in under one second (Source: Steam app 1794680).*

### *Brotato* (Blobfish, 2022–2023): Fast-Follow Execution + Superior Visual Readability

Thomas Gervraud's one-man studio Blobfish released *Brotato*—his **fourth commercial game**—into Steam Early Access on September 27, 2022, entering right at the crest of the "survivors-like" Great Conjunction wave after proving momentum via a free demo (peaking at 1,550 CCU on June 20, 2022) ([SteamDB Demo Charts, 2026](https://steamdb.info/app/1979010/charts/); [Games Press, 2023](https://www.gamespress.com/Brotato-10-Release)). By its June 23, 2023 1.0 launch at **\$4.99**, *Brotato* had already sold **over 2 million copies on Steam** (`Disclosed Actual`—[Games Press, 2023](https://www.gamespress.com/Brotato-10-Release)). Following mobile, Switch, PlayStation, Xbox/Game Pass launches, and its October 2024 *Abyssal Terrors* DLC (which pushed Steam peak concurrency to **38,905 CCU on November 3, 2024** per [SteamDB, 2026](https://steamdb.info/app/1942280/charts/)), Blobfish transferred ongoing development to *Dead Cells* stewards Evil Empire in September 2025, disclosing **10 million+ players worldwide** across PC, console, and mobile (`Disclosed Actual`—[Games Press, 2025](https://www.gamespress.com/Evil-Empire-Set-to-Bring-Spud-Packing-Punches-to-10-Million-Strong-Bro); [Gematsu, 2025](https://www.gematsu.com/2025/09/brotato-post-launch-development-moved-to-evil-empire)).

![Brotato top-down wave combat showing high-contrast purple aliens, white potato protagonist firing with yellow muzzle flash, and glowing green material drops](../screenshots/brotato_01.jpg)
*Figure 2: Brotato — flat dark-gray arena floor maximizing instant figure-ground readability: a white potato protagonist near lower-left fires into a clustered pack of purple alien enemies with crisp white "1" and yellow "2" damage popups, glowing green currency drops, and bold minimalist top HUD (23/23 HP bar, LV.3 XP bar, 118 coin count, WAVE 10 / 15-second countdown, top-right upgrade egg icons). Every mechanical decision—wave timers, build synergies, loot collection—reads cleanly on both desktop monitors and small handheld or stream thumbnails (Source: Steam app 1942280).*

Notice what *both* breakouts share beyond luck:
1. **Prior Craft & Low Capital Burn:** Galante spent `£1,100` in asset packs; Gervraud iterated through *Space Gladiators* and *Lost Potato* before building *Brotato*—neither bet a \$2M burn rate on an untested debut.
2. **Sub-Second Visual & Mechanical Comprehension:** Both frames above (`Figure 1` and `Figure 2`) exhibit ruthless **figure-ground contrast**, zero cinematic clutter, and immediate risk-reward legibility (swarms, glowing XP drops, bold timers, oversized damage numbers) that make creator VODs and Steam thumbnails effortless to parse.
3. **Price-Friction Collapse:** At \$2.99–\$4.99 launch pricing, players did not wait for a 50% seasonal discount or agonize over reviews—lowering the buyer hesitation barrier enough to trigger massive early-velocity cascades inside Steam's revenue-and-player-count ranking loops.
4. **Warning Against Naive Copying:** Low-price *survivors-likes* became the poster child of the Great Conjunction trap by 2024–2026: launching a \$4.99 clone into a saturated field without *Brotato*'s wave-shop depth or *Vampire Survivors*' novelty delivers the worst of both worlds—low per-unit margins **and** saturated genre discovery.

---

## 1.7 Key Strategic Takeaways for Chapters 2–20

- **Benchmark Against Medians, Underwrite for Survival:** Treat the top 3% (1,000+ reviews / \$150K+ gross) and top 1.5% (\$1M+) as **earned upside**, not baseline expectations. Every studio budget should survive the **46%–55% sticker-to-bank waterfall** reality.
- **Genre Selection Is Your Single Highest-Leverage Marketing Decision:** Choosing an underserved, Steam-native genre with strong replayability or creator appeal (e.g., survival craft, management/simulation, horror, incremental, roguelike deckbuilder) shifts baseline odds by **10× to 100×** over saturated puzzle or 2D platformer pools.
- **Stop Confusing Release Volume With Algorithmic Fairness:** The 20,000–29,000+ annual release wave mostly populates the sub-10-review tier. Commercial indie competition happens inside tight, genre-matched launch cohorts vying for finite algorithmic slots—the exact mechanisms dissected in [Chapter 2](./02_storefront_algorithms_and_steam_funnel.md).
- **Respect Product-Market Fit First:** Marketing spends money and creator goodwill to *accelerate* a game players already want to play, watch, and recommend. When early playtest engagement stalls (Chapter 3), doubling ad spend or buying convention booths (Chapters 4–10) merely burns capital faster.

---

## References

1. [Alinea Analytics — "Steam is having another record year for revenue" (July 9, 2026)](https://alineaanalytics.substack.com/p/steam-is-having-another-record-year)
2. [Alinea Analytics — "Steam has already generated \$15B in gross revenue this year" (September 3, 2026)](https://alineaanalytics.substack.com/p/steam-has-already-generated-15b-in)
3. [Barclays Games — "How Vampire Survivors became a hit when creator Poncle was ready to give up" (August 10, 2022)](https://games.creative.barclays/resource-hub/games/industry-insights/how-vampire-survivors-became-a-hit-when-creator-poncle-was-ready-to-give-up/)
4. [Beacon Digital PR — "Indie Game Statistics 2026: Revenue, Releases & Profitability" (November 25, 2026)](https://beacondigitalpr.com/indie-game-statistics-2026)
5. [Flockbay Blog — "Average Indie Game Revenue on Steam: The Median" (October 18, 2026)](https://flockbay.com/blog/average-indie-game-revenue-steam/)
6. [Fungies — "Indie Developer Market 2026: The Complete Industry Analysis" (2026)](https://fungies.io/indie-developer-market-analysis/)
7. [Gamalytic — "What makes people review your game? A deep dive into the Steam review ratio" (July 23, 2023)](https://gamalytic.com/blog/a-deep-dive-into-the-steam-review-ratio)
8. [Gamalytic — "Vampire Survivors Steam stats" (2026)](https://gamalytic.com/game/1794680)
9. [Game Developer — "Valve creates new rev share tiers to give big sellers a break" (November 30, 2018)](https://www.gamedeveloper.com/business/valve-creates-new-rev-share-tiers-to-give-big-sellers-a-break)
10. [Game Developer — "Valve cancels upcoming Steam Next Fest, promises submission improvements after flood of AI-made games" (December 1, 2026)](https://www.gamedeveloper.com/pc/valve-cancels-february-2027-steam-next-fest-to-make-improvements)
11. [GameDev Reports — "Alinea Analytics: Steam earned \$15 billion in the first eight months of 2026" (September 24, 2026)](https://gamedevreports.substack.com/p/alinea-analytics-steam-earned-15)
12. [GameDev Reports — "GameDiscoverCo: October 2026 Steam Next Fest Results" (November 6, 2026)](https://gamedevreports.substack.com/p/gamediscoverco-results-of-the-october)
13. [GameDiscoverCo — "Revealed: the numbers behind Steam's '24% cut' in 2025" (March 24, 2026)](https://newsletter.gamediscover.co/p/revealed-the-numbers-behind-steams)
14. [GameGeniusLab — "Steam Next Fest October 2026: What the Data Says" (October 31, 2026)](https://www.gamegeniuslab.com/steam-next-fest-october-2026/)
15. [Games Press — "Brotato 1.0 Release" (June 23, 2023)](https://www.gamespress.com/Brotato-10-Release)
16. [Games Press — "Evil Empire Set to Bring Spud-Packing Punches to 10 Million-Strong Brotato" (September 29, 2025)](https://www.gamespress.com/Evil-Empire-Set-to-Bring-Spud-Packing-Punches-to-10-Million-Strong-Bro)
17. [GamesIndustry.biz — "Alinea: Steam revenue reaches \$11.1bn, marking highest half-year on record" (July 13, 2026)](https://www.gamesindustry.biz/alinea-steam-revenue-reaches-111bn-marking-highest-half-year-on-record)
18. [Gematsu — "Brotato post-launch development moved to Evil Empire" (September 29, 2025)](https://www.gematsu.com/2025/09/brotato-post-launch-development-moved-to-evil-empire)
19. [How To Market A Game — "The cycle of a hit genre" (November 12, 2025)](https://howtomarketagame.com/2025/11/12/the-cycle-of-a-hit-genre/)
20. [How To Market A Game — "What the hell happened in 2025?" (January 27, 2026)](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/)
21. [How To Market A Game — "Making sense of the February 2026 Steam Next Fest" (April 13, 2026)](https://howtomarketagame.com/2026/04/13/making-sense-of-the-february-2026-steam-next-fest/)
22. [How To Market A Game — "How sloppy is the October 2026 Steam Next Fest" (October 21, 2026)](https://howtomarketagame.com/2026/10/21/how-sloppy-is-the-october-2026-steam-next-fest/)
23. [Indie Maker List — "Luca Galante — Vampire Survivors Creator" (November 15, 2026)](https://indiemakerlist.com/p/luca-galante/)
24. [Inven Global — "83% of New Steam Releases Failed to Peak Above 10 Concurrent Players" (December 3, 2026)](https://www.invenglobal.com/articles/29499/83-of-new-steam-releases-failed-to-peak-above-10-concurrent-players-as-discoverability-crisis-deepens)
25. [presskit.gg — "How Many Wishlists Do You Need to Launch" (December 29, 2025)](https://presskit.gg/field-guides/how-many-wishlists-to-launch)
26. [Sensor Tower / VG Insights — Global Indie Games Market Report 2024](https://app.sensortower.com/vgi/assets/reports/VGI_Global_Indie_Games_Market_Report_2024.pdf)
27. [SteamDB — "Steam Game Release Summary by Year" (2026)](https://steamdb.info/stats/releases/)
28. [SteamDB — "Vampire Survivors Steam Charts" (App 1794680)](https://steamdb.info/app/1794680/charts/)
29. [SteamDB — "Brotato Steam Charts" (App 1942280)](https://steamdb.info/app/1942280/charts/)
30. [SteamDB — "Brotato Demo Steam Charts" (App 1979010)](https://steamdb.info/app/1979010/charts/)
31. [Steam Page Analyzer — "Boxleiter Method: Steam Sales Multipliers Explained (2026)" (March 3, 2026)](https://www.steampageanalyzer.com/blog/boxleiter-method-explained)
32. [Steam Page Analyzer — "Famous Indie Game Development Budgets" (June 25, 2026)](https://www.steampageanalyzer.com/blog/famous-indie-game-development-budgets)
33. [Steam Page Analyzer — "How Many Games Are on Steam? 130,000+, With 20,282 New in 2025" (July 24, 2026)](https://www.steampageanalyzer.com/blog/how-many-games-release-on-steam)
34. [Steam Page Analyzer — "SteamDB vs SteamSpy vs VG Insights vs Gamalytic (2026)" (September 21, 2026)](https://www.steampageanalyzer.com/blog/steamdb-vs-steamspy-vs-vginsights)
35. [Steam Page Analyzer — "The Median Steam Game in 2026: A Data Portrait" (September 4, 2026)](https://www.steampageanalyzer.com/blog/median-steam-game-2026)
36. [Steam Page Analyzer — "Steam Review Labels: All 9 Score Thresholds" (June 26, 2026)](https://www.steampageanalyzer.com/blog/steam-review-score-thresholds)
37. [Steam Page Analyzer — "Vampire Survivors Steam Sales Estimate" (App 1794680)](https://www.steampageanalyzer.com/games/1794680)
38. [Steamworks Development — "New Revenue Share Tiers and other updates to the Steam Distribution Agreement" (November 30, 2018)](https://steamcommunity.com/groups/steamworks/announcements/detail/1697191267930157838)
39. [Steamworks Documentation — "Reporting and Payments FAQ"](https://partner.steamgames.com/doc/finance/payments_salesreporting/faq)
40. [Steamworks Documentation — "Taxes FAQ"](https://partner.steamgames.com/doc/finance/taxfaq)
41. [Steamworks Documentation — "Visibility on Steam"](https://partner.steamgames.com/doc/marketing/visibility)
42. [Trapster — "Steam Fees for Developers: Revenue Share and Payouts" (November 12, 2026)](https://www.trapster.gg/blog/steam-fees-for-developers)

---

[← Topic Index](../README.md) | [Next →](./02_storefront_algorithms_and_steam_funnel.md)
