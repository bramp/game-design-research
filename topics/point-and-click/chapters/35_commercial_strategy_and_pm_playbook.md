[← Topic Index](../README.md) | [← Previous](./34_engines_tooling_pipelines.md) | [Next →](./36_synthesis_rubric_and_master_bibliography.md)

# Chapter 11: Commercial Strategy, Market Benchmarks & Senior PM Greenlight Playbook

Cultural prestige and commercial scalability rarely align inside point-and-click adventure games. The genre birthed some of gaming's most durable intellectual property, yet modern storefront telemetry reveals an unforgiving reality: pure nostalgia-driven verb-bar adventures suffer among the lowest hit rates on Steam, while adjacent hybrids—systemic deduction, cozy narrative, investigative horror, and RPG-infused dialogue games—routinely out-earn them by an order of magnitude.

Any rigorous commercial playbook must separate **audited, developer-disclosed actuals** from **third-party algorithmic estimates** (such as Gamalytic, Video Game Insights, GameSensor, or Boxleiter review-multiplier models). Throughout this chapter, every metric carries an explicit provenance label (`Disclosed Actual` vs. `Estimate`) and flags methodological divergences wherever estimation models disagree. Section 11.1 surveys the empirical commercial lineage from the Golden Age through 2026 breakouts. Section 11.2 diagnoses why classic verb-bar clones hit a hard ceiling relative to adjacent hybrids using 2025–2026 Steam tag data. Section 11.3 unpacks pricing, runtime, platform unit economics, and subscription volatility. Section 11.4 audits live Steam Global Achievement completion funnels as of December 2026. Section 11.5 analyzes streamer, YouTube, and "backseating" economics. Finally, Section 11.6 provides risk-adjusted budget tiers and an actionable **2026+ Senior PM Greenlight Playbook**.

---

## 11.1 Empirical Commercial Landscape: Disclosed Actuals vs. Estimates

### Golden Age Baselines and the First Cost Squeeze

Modern expectations of the genre are routinely distorted by survivorship bias surrounding 1990s outliers. Cyan's ***Myst*** (1993, published by Broderbund) was originally proposed on a **\$265,000** budget (ultimately exceeded), with creators expecting 100,000 copies to be "mind-blowing"; instead it sold 500,000 copies by end of 1994, 1 million by March 1995, 3.5 million by 1997, and **6.3 million+ copies worldwide by 2000** (4.3 million+ in the US), holding the crown as the bestselling PC game until *The Sims* surpassed it in 2002 ([Wikipedia — Myst, 2026](https://en.wikipedia.org/wiki/Myst); [Medium — Two Histories of Myst, 2023](https://medium.com/picking-up-the-pieces/two-histories-of-myst-8b37e1504f9e)). Sierra On-Line's flagship ***King's Quest*** franchise similarly aggregated **2.5 million copies by 1994**, 3.8 million by March 1996, and **7 million copies by 1997**—before *King's Quest: Mask of Eternity* pivoted toward real-time 3D action and underperformed ([Wikipedia — King's Quest, 2026](https://en.wikipedia.org/wiki/King%27s_Quest)).

LucasArts' numbers tell a more sobering story—especially when juxtaposed against development budgets:

* ***The Secret of Monkey Island*** (1990) cost **\$200,000** to produce over nine months ([Wikipedia — Secret of Monkey Island, 2026](https://en.wikipedia.org/wiki/The_Secret_of_Monkey_Island)). Ron Gilbert described it as having *"sold well"* yet *"never a big hit,"* while co-designer Dave Grossman later put sales *"north of 100,000, far south of 1 million. Back in those days, a few hundred thousand was a giant smash hit"*—notably driven by European PC and Amiga sales where it became a blockbuster relative to modest US performance ([Wikipedia — Secret of Monkey Island, 2026](https://en.wikipedia.org/wiki/The_Secret_of_Monkey_Island)).
* ***The Curse of Monkey Island*** (1997) foreshadowed Germany's two-decade dominance over adventure publishing. *PC Gamer US*'s Heinrich Lenhardt observed, *"[I]f it wasn't for the sales figures in Germany, LucasArts probably wouldn't have bothered"* to continue the series; it earned a German V.U.D. Gold award (≥100,000 units across DACH) in August 1998 ([Wikipedia — Curse of Monkey Island, 2026](https://en.wikipedia.org/wiki/The_Curse_of_Monkey_Island)). Westwood's Louis Castle estimated 300,000 lifetime copies by 2002, whereas LucasArts artist Bill Tiller stated over 500,000 in 2003 and recalled **700,000–800,000 lifetime copies** in 2009 ([Wikipedia — Curse of Monkey Island, 2026](https://en.wikipedia.org/wiki/The_Curse_of_Monkey_Island)).
* ***Grim Fandango*** (1998) illustrates what happens when budgets outgrow genre ceilings. Built for **\$3 million** (per Tim Schafer), PC Data tracked **58,617 US copies (\$2.33M)** by the end of 1998, **95,000** by March 2000, +16,157 in 2001, +8,032 in H1 2002, and 5,621 jewel-case copies in 2003 ([Wikipedia — Grim Fandango, 2026](https://en.wikipedia.org/wiki/Grim_Fandango)). Schafer later estimated ~**500,000 units worldwide by 2012**—roughly half of *Full Throttle*—and although profitable by 2000, Dave Grossman concluded: *"It was pretty ambitious and expensive, and I don't think it made very much money back"* ([Wikipedia — Grim Fandango, 2026](https://en.wikipedia.org/wiki/Grim_Fandango)). Its shortfall contributed directly to LucasArts canceling *Sam & Max* and *Full Throttle* sequels.

### The German Boom, Daedalic's Pivot, and Wadjet Eye's Discipline

During the 2000s and early 2010s, Hamburg-based **Daedalic Entertainment** (*Edna & Harvey*, *The Whispered World*, *Deponia*) sustained mid-sized 2D adventure production off that resilient DACH market. Yet expanding beyond the genre's ceiling proved fatal to internal development: after Nacon acquired Daedalic in February 2022 for **€32M–€53M** (including earn-outs through 2026), the catastrophic May 2023 launch of *The Lord of the Rings: Gollum* triggered the shutdown of **all internal development**, layoffs of **25 of 90+ staff**, cancellation of a second *Lord of the Rings* title, and a permanent pivot to publishing on June 30, 2023 ([GamesIndustry.biz, 2023](https://www.gamesindustry.biz/daedalic-halting-internal-game-dev-laying-off-25-employees)).

By stark contrast, Dave Gilbert's **Wadjet Eye Games** (*The Shivah*, *Blackwell*, *Unavowed*, *Old Skies*) exemplifies sustainable boutique longevity. Founded in 2006 with zero venture capital, AGS-based tooling, and a maximum internal team of **four people**, Gilbert explicitly prices projects below the genre ceiling ([TechRadar, 2024](https://www.techradar.com/gaming/why-wadjet-eye-games-would-take-millions-of-dollars-and-keep-making-point-and-click-games)). His diagnosis is a foundational theorem of indie portfolio management: *"If I made one of my games with higher production values, I don't know if it would earn significantly more than I do now. There's a plateau for what these games can earn. At least, I don't think it would earn a several-million-dollar budget back"* ([TechRadar, 2024](https://www.techradar.com/gaming/why-wadjet-eye-games-would-take-millions-of-dollars-and-keep-making-point-and-click-games)). Pairing lean self-development with selective publishing—beginning with *Gemini Rue* (2011), which *"sold more within its first week than everything Wadjet Eye had done by that point"* ([TechRadar, 2024](https://www.techradar.com/gaming/why-wadjet-eye-games-would-take-millions-of-dollars-and-keep-making-point-and-click-games))—diversifies hits without inflating fixed payroll.

### Disclosed Modern Case Studies: *Machinarium*, Crowdfunding, *Thimbleweed Park*, and *Return to Monkey Island*

* ***Machinarium* (Amanita Design, 2009 — Disclosed Actual):** Between October 2009 and July 2016, this wordless, visually universal Czech puzzle-adventure sold **4 million+ copies** across PC/Mac/Linux, PS3/Vita, and mobile—self-funding *Botanicula* and *Samorost 3* ([Game Developer, 2016](https://www.gamedeveloper.com/business/machinarium-sales-infographic); [GameSpot, 2016](https://www.gamespot.com/articles/4-million-copies-of-beloved-adventure-game-machina/1100-6442044/)). Its platform split shattered conventional wisdom: **49% PC/Mac/Linux, 44% mobile, and 7% PS3/Vita**. On mobile, **72% of revenue came from iOS** despite Android representing ~80% of the mobile market; on PC, **8% of copies sold directly on Amanita's website generated 27% of PC revenue** by bypassing storefront cuts and deep-discount cycles ([Game Developer, 2016](https://www.gamedeveloper.com/business/machinarium-sales-infographic); [GameSpot, 2016](https://www.gamespot.com/articles/4-million-copies-of-beloved-adventure-game-machina/1100-6442044/)).
* ***Broken Age* (Double Fine, 2014–2015 — Disclosed Actual / Partial):** Asking **\$400,000** (\$300K game + \$100K documentary), Double Fine raised **\$3.3M+** (**\$3.45M+** including premium backers) from 87,000+ backers—onboarding 61,692 new Kickstarter users and sparking \$2.9M for other game campaigns in six weeks ([Wikipedia — Broken Age, 2026](https://en.wikipedia.org/wiki/Broken_Age)). Yet Double Fine had to release Act 1 in January 2014 to fund Act 2 (April 2015). Tim Schafer later admitted: *"we made it [for], like, twice as much almost as we got in. Or more. So we will just about make that back"*—implying **~\$6.6M+ actual spend** to roughly break even ([GameSpot, 2015](https://www.gamespot.com/articles/double-fines-broken-age-will-probably-break-even-s/1100-6428991/)). A decade later, *Broken Sword: Reforged* demonstrated that even iconic European IP struggles to cover full modern costs via crowdfunding alone: raising **£618,000+ (~\$825K)** covered only part of a budget Charles Cecil said ran far higher, compounded by an *"expensive mistake"* attempting AI background upscaling before redrawing assets by hand ([Game Developer, 2025](https://www.gamedeveloper.com/art/broken-sword-s-ai-upscaling-wasn-t-enormously-satisfactory-)).
* ***Thimbleweed Park* (Terrible Toybox, 2017 — Disclosed Actual):** Requesting \$375K, Kickstarter netted **\$564,162** (after **\$57,198** platform/payment fees [5% KS + 3–5% Amazon] and **\$4,890** failed pledges) plus ~\$8K PayPal ([Wikipedia — Thimbleweed Park, 2026](https://en.wikipedia.org/wiki/Thimbleweed_Park)). On January 3, 2026, Ron Gilbert disclosed the full **\$1.1M total budget**—**\$600K** crowdfunding plus **\$500K** private investors—and delivered a stark warning for 2026+ planners: *"Kickstarter for digital games is all but dead. I could not raise the money to make Thimbleweed Park 2 on Kickstarter today"* ([Grumpy Gamer — Making IP, 2026](https://grumpygamer.com/making_ip/)). He added that publishers offered to fund *TWP2* on terms where *"they get rich and I get very little"* ([Grumpy Gamer — Making IP, 2026](https://grumpygamer.com/making_ip/)). Storefront revenue shares disclosed in 2018 (measured in **dollars, not units**) revealed Nintendo Switch generating **3× Steam revenue in Q3 2018** and surpassing Steam life-to-date, GOG beating the typical 5%–10% of Steam benchmark, **75% of Apple revenue coming from iOS** (vs. 25% Mac App Store), Xbox impressing despite controller play, Android paid struggling, and PS4 flopping without dashboard featuring ([Grumpy Gamer — Sales by Store, 2018](https://grumpygamer.com/twp_sales_by_store/); [Grumpy Gamer — TWP Sales, 2018](https://grumpygamer.com/twp_sales/)). By year-end 2017, Gilbert had *"made just enough to just dig myself out of the financial hole"* ([Grumpy Gamer — Sales by Store, 2018](https://grumpygamer.com/twp_sales_by_store/)).
* ***Return to Monkey Island* (Terrible Toybox / Devolver Digital / Lucasfilm, 2022 — Estimate + Publisher Claim):** Built secretly over two years with a **25-person peak remote team**, Devolver hailed it as the **fastest-selling game in series history** ([Wikipedia — Return to Monkey Island, 2026](https://en.wikipedia.org/wiki/Return_to_Monkey_Island)). Neither Devolver nor Disney published audited totals. Third-party **estimate** from GameSensor (cited via Wikipedia) placed Month 1 Steam performance at **~\$3 million / ~100,000 units**—nearly 6× *Thimbleweed Park*'s Month 1 revenue and ~3× its units ([Wikipedia — Return to Monkey Island, 2026](https://en.wikipedia.org/wiki/Return_to_Monkey_Island)). An unaudited **Boxleiter estimate** (8,462 reviews × multiplier at \$24.99) projects **\$7.61M gross / \$2.25M net** lifetime on Steam ([Steam Revenue Calculator, 2026](https://steam-revenue-calculator.com/app/2060130/return-to-monkey-island)), illustrating the massive gap between headline gross and studio net.

### Modern Breakout Benchmarks (2018–2026): Actuals vs. Algorithmic Estimates

| Title (Year) | Sub-Genre / Hook | Launch PC Price | Disclosed Actual / Report | Third-Party Steam Estimate (Units / Gross) | Provenance & Methodological Caveats |
| :--- | :--- | :---: | :--- | :--- | :--- |
| ***Disco Elysium*** (2019) | Narrative RPG / isometric dialogue | \$39.99 | **5M+ copies** all-platforms (reported Sep 2025) ([Wikipedia](https://en.wikipedia.org/wiki/Disco_Elysium)) | **5.7M copies / \$72.4M** base (range \$48.6M–\$96.1M; 134K reviews) ([Gamalytic](https://gamalytic.com/game/632470)) | Studio *Zero Parades* (2026) later underperformed → 32 layoffs Jul 2026 ([Wikipedia](https://en.wikipedia.org/wiki/Disco_Elysium)) |
| ***Return of the Obra Dinn*** (2018) | First-person 1-bit deduction | \$19.99 | None disclosed publicly | **1.63M / \$32.5M** (net \$9.59M) Boxleiter **vs.** **1.1M / \$14M** Gamalytic ([SRC](https://steam-revenue-calculator.com/app/653530/return-of-the-obra-dinn); [Gamalytic](https://gamalytic.com/game/1677770)) | **Severe divergence** (49× flat Boxleiter vs. dynamic Gamalytic); treat as \$14M–\$32.5M band |
| ***Chants of Sennaar*** (2023) | Language-translation puzzle-adv. | \$19.99 | None cited here | **807.1K / \$9.5M** ([Gamalytic overlap](https://gamalytic.com/game/1205520)) | Steam-only algorithmic **estimate**; excludes Switch/PS/Xbox |
| ***The Roottrees are Dead*** (2025) | Browser/genealogy deduction | \$19.99 | None cited here | **559.2K / \$7.3M** ([Gamalytic overlap](https://gamalytic.com/game/1677770)) | Steam-only **estimate**; proves low-asset UI deduction ceiling |
| ***Strange Horticulture*** (2022) | Cozy-occult botanical deduction | \$15.99 | None cited here | **663.7K / \$5.2M** ([Gamalytic overlap](https://gamalytic.com/game/1677770)) | Steam-only **estimate**; excludes console/mobile |
| ***The Case of the Golden Idol*** (2022) | Static-tableau deduction mystery | \$17.99 | None cited here | **378.2K / \$4.5M** (range \$2.9M–\$6.1M; 11.3K reviews, 98% pos.) ([Gamalytic](https://gamalytic.com/game/1677770)) | Steam-only **estimate**; sequel *Rise of the Golden Idol*: **136.6K / \$2.2M** est. ([Gamalytic](https://gamalytic.com/game/1677770)) |
| ***Pentiment*** (2022) | Illustrated historical narrative | \$19.99 | Day-1 Xbox Game Pass (no unit total) | **364.2K / \$4.2M** (range \$2.8M–\$5.7M; 10.2K reviews, 16.1h avg) ([Gamalytic](https://gamalytic.com/game/1205520)) | Steam-only **estimate**; Game Pass cannibalizes PC unit sales |
| ***The Séance of Blake Manor*** (2025) | Supernatural detective mystery | \$19.99 | None cited here | **147.4K / \$2.2M** ([Gamalytic overlap](https://gamalytic.com/game/1677770)) | Steam-only **estimate** |
| ***Lorelei and the Laser Eyes*** (2024) | Surreal puzzle-horror hybrid | \$24.99 | None cited here | **107.3K / \$1.8M** ([Gamalytic overlap](https://gamalytic.com/game/1677770)) | Steam-only **estimate**; excludes Switch |
| ***NORCO*** (2022) | Southern-gothic pixel point-&-click | \$14.99 | None cited here | **100K / \$985K** VGI **vs.** **107.9K / \$757.4K** Gamalytic ([Sensor Tower/VGI](https://app.sensortower.com/vgi/game/norco); [Gamalytic](https://gamalytic.com/game/1205520)) | **30% gross divergence**; avg 3.6h / median 2.1h playtime |
| ***Return to Monkey Island*** (2022) | Classic IP flagship revival | \$24.99 | "Fastest-selling in series" ([Wikipedia](https://en.wikipedia.org/wiki/Return_to_Monkey_Island)) | **~\$3M / ~100K** M1 (GameSensor); **\$7.61M gross / \$2.25M net** LTD Boxleiter ([SRC](https://steam-revenue-calculator.com/app/2060130/return-to-monkey-island)) | Unaudited **estimate**; excludes Switch/PS/Xbox/Apple Arcade |

*Notice the structural warning buried inside that table*: even with **the most famous IP in classic point-and-click history**, *Return to Monkey Island*'s estimated Steam gross (~USD 7.6M) sits roughly alongside single-UI indie deduction games like *The Roottrees are Dead* (~USD 7.3M) and *Chants of Sennaar* (~USD 9.5M)—built with far smaller teams and zero legacy-license royalties.

```mermaid
xychart-beta
    title "Estimated Steam Gross Revenue Benchmarks (USD Millions, Est. Only - Excludes Consoles/GP)"
    x-axis ["NORCO (VGI)", "Lorelei", "Blake Manor", "Pentiment", "Golden Idol", "Strange Hort.", "Roottrees", "RtMI (Boxl.)", "Chants Sennaar", "Obra Dinn (Gam.)"]
    y-axis "Steam Gross (USD M)" 0 --> 16
    bar [0.99, 1.80, 2.20, 4.20, 4.50, 5.20, 7.30, 7.61, 9.50, 14.00]
```

*(Note: Disco Elysium [est. USD 72.4M Steam gross] is omitted from the linear axis above to avoid crushing smaller titles visually; Obra Dinn plots Gamalytic's conservative USD 14.0M estimate rather than Boxleiter's USD 32.5M outlier.)*

---

## 11.2 Market Positioning: The Pure Verb-Bar Ceiling vs. Adjacent Hybrids

Empirical 2025–2026 Steam telemetry explains **mathematically** why Wadjet Eye's "plateau" exists—and why classic verb-bar clones hit a ceiling around 50,000–150,000 lifetime units even when critically acclaimed (*NORCO*'s ~100K est., *Thimbleweed Park*'s modest recoup, classic *Rise*/*Blake Manor* ~135K–150K bands).

In January 2026, Chris Zukowski analyzed **20,282 Steam releases in 2025** using VG Insights data ([How to Market a Game, 2026](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/)). Only **608 games (2.99%)** reached **1,000 user reviews**—Zukowski's proxy for ~**\$150K+** gross ("real Steam"), up slightly from 2.74% (337/12,304) in 2022, 2.56% (354/13,834) in 2023, and 2.44% (445/18,239) in 2024 ([How to Market a Game, 2026](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/)). Yet hit rates diverge wildly by primary genre:

| Steam Genre Tag (2025 VG Insights via Zukowski) | 1,000-Review Hits / Total Releases | 2025 Hit Rate | 2024 Hit Rate | Genre Archetype & PM Implication |
| :--- | :---: | :---: | :---: | :--- |
| **Open World Survival Craft** | 15 / 72 | **20.8%** | 24.47% | High build cost, massive audience appetite |
| **Farming** | 5 / 60 | **8.3%** | 20.83% | Cozy hybrid tailwinds; low supply |
| **Roguelike Deckbuilder** | 11 / 212 | **5.1%** | 6.71% | Classic "voracious" Steam buyers |
| **Simulation** | 43 / 1,048 | **4.1%** | 3.76% | Broad job/cozy/shopkeeper loop scalability |
| **Horror** | 39 / 1,208 | **3.2%** | 1.81% | Massive streamer amplification; surging YoY |
| **Narrative** *(broad incl. VNs/detective/FMV)* | **51 hits** (#1 overall) | N/A (broad tag) | N/A | Still **#3** (32 hits) excluding 19 Chinese FMVs |
| **Puzzle** | 14 / 4,022 | **0.34%** | 0.36% | Flooded supply; only standout hooks clear bar |
| **2D Platformer** | 3 / 1,658 | **0.18%** | 0.25% | Oversaturated nostalgia trap |
| **Point And Click Adventure** | **3 / 1,658** | **0.18%** | **0.13%** | **Tied for worst odds on Steam** |

*Source: [How to Market a Game, Jan 27, 2026](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/).*

This chasm reflects Zukowski's foundational framework: **"90% of your marketing is decided when you pick your genre and art style"**—separating **"voracious"** Steam genres (where players buy five new titles a year: roguelike deckbuilders, visual novels, 4X, horror) from saturated or **"winner-take-all"** categories ([How to Market a Game, 2022](https://howtomarketagame.com/2022/04/18/what-genres-are-popular-on-steam-in-2022/)).

Median revenue data reinforces this skew. Across Steam broadly (where Alinea Analytics estimated **\$16.2B** gross through November 2025, with only ~300 of ~20,000 releases [~**1.5%**] grossing **\$1M+**, and SteamDB found **48.7%** of 2025 launches stalled below **10 reviews**), headline medians depend heavily on dataset filtering: **\$1,136** (2019 VG Insights via Zukowski; 90th pct ~\$198K), **\$3,482** (WeLoveIt/VaporLens 35× model across 104,054 *reviewed paid* games; 2025-so-far **\$2,302**), and **\$249–\$318** (Gamalytic secondhand incl. F2P) ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/median-steam-game-2026)). Within that *reviewed paid* VaporLens 35× slice, tag positioning changes outcomes starkly:

* **Visual Novel**: **\$4,017** (2025) / **\$6,424** (all-years) / **16%** >\$100K
* **Psychological Horror**: **\$3,357** / **\$4,541** / **14%** >\$100K
* **Horror**: **\$2,930** / **\$4,608** / **16%** >\$100K
* **Adventure**: **\$2,099** / **\$3,846** / **14%** >\$100K
* **Point & Click** *(726 games in 2025 slice)*: **\$1,572** / **\$4,198** / **14%** >\$100K
* **Hidden Object**: **\$1,438** / **\$3,015** / **5%** >\$100K
* **Puzzle**: **\$1,399** / **\$2,512** / **9%** >\$100K ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/median-steam-game-2026))

Notice the nuance in that **14% >\$100K** tail versus the brutal **0.18%** 1,000-review rate for *primary* Point & Click games: many games carrying `Point & Click` as a *secondary* tag actually market themselves as **cozy mystery, horror, narrative, or deduction games** (*Strange Horticulture*, *Golden Idol*, *Fran Bow*). Players do not resist clicking on objects; they resist opaque inventory-combination chores sold purely on 1993 nostalgia. Framing the same narrative-interaction loop around **deduction syntax** (fill-in-the-blank logic, genealogy boards, translation codices), **tactile cozy shopkeeping** (botany, tea, antique repair), or **atmospheric horror** immediately shifts the title into larger, hungrier Steam buyer pools.

---

## 11.3 Pricing, Runtime & Unit Economics by Platform

### Steam PC Price Compression and the Gross-to-Net Waterfall

Adventure games face twin margin pressures: **falling real storefront prices** and a steep **gross-to-net haircut**. GameDiscoverCo tracking shows the **units-weighted median** price of top-50 new Steam releases fell **20%**, from **\$19.50** (February 2023) to **\$15.64** (October 2025), while the **revenue-weighted median** fell **14%**, from **\$23.70** to **\$20.35** (overall catalog median launch prices stood at \$4.99 in 2025 and \$5.99 in 2026-to-date) ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/median-steam-game-2026)).

Most commercially viable indie point-and-click/deduction titles cluster between **\$14.99 and \$24.99**—with *NORCO* (2.1h median playtime) at **\$14.99**, *Strange Horticulture* at **\$15.99**, *Golden Idol* at **\$17.99**, *Pentiment*/*Chants of Sennaar*/*Roottrees* at **\$19.99**, and *Return to Monkey Island*/*Lorelei* at **\$24.99** ([Gamalytic — Golden Idol, 2026](https://gamalytic.com/game/1677770); [Gamalytic — Pentiment, 2026](https://gamalytic.com/game/1205520); [Sensor Tower/VGI — NORCO, 2026](https://app.sensortower.com/vgi/game/norco)). Crucially, **\$19.99 list price is not \$19.99 revenue**. The unaudited Boxleiter waterfall modeled for *Return to Monkey Island* illustrates standard Steam erosion across lifetime sales ([Steam Revenue Calculator, 2026](https://steam-revenue-calculator.com/app/2060130/return-to-monkey-island)):

* **Model gross revenue**: **\$7.61M** (100%)
* **Regional pricing adjustment**: −\$685K (−9.0%)
* **Discounts & seasonal sales**: −\$1.52M (−20.0%)
* **Refunds** (critical risk under 2-hour playtime!): −\$914K (−12.0%)
* **VAT / sales taxes**: −\$898K (−11.8%)
* **Steam platform cut** (30% on net base): −\$1.35M (−17.7%)
* **Estimated developer net**: **\$2.25M** (**~29.6% of undiscounted gross**)

*Product Manager Rule of Thumb*: Never model breakeven using `List Price × 0.70`. Model **30%–45% of undiscounted gross** (typically **\$5.50–\$9.50 net per unit** blended on a \$19.99 Steam title across regional pricing, sales, taxes, and refunds, *before* publisher recoup!). Note also the Steam **2-hour refund window**: *NORCO*'s 2.1-hour median playtime puts short narrative titles perilously close to impulse-refund territory unless Act 1 hooks players decisively.

### Long-Tail Multipliers and Direct Storefronts

Simon Carless's GameDiscoverCo study (`n = 75+` Steam titles) establishes baseline post-launch revenue curves relative to **Week 1** ([GamesIndustry.biz — Long Tail, 2021](https://www.gamesindustry.biz/what-might-your-steam-long-tail-revenue-be)):

* **Month 1 / Week 1**: **1.5×** median (typical range 1.2×–1.9×)
* **Year 1 / Week 1**: **3.0×** median (3.05× overall; range 2.0×–4.5×)
* **Year 2 / Week 1**: **4.2×** median (range 2.8×–7.5×)

Higher-priced titles capture slightly healthier tails—**\$30+ (3.0× Y1/W1)** and **\$20–\$29 (2.95×)** beat **\$15–\$19 (2.825×)** and **\$10–\$14 (2.575×)**—because deeper headline discounts activate wishlist backlogs without hitting \$1.99 floor compression ([GamesIndustry.biz — Long Tail, 2021](https://www.gamesindustry.biz/what-might-your-steam-long-tail-revenue-be)). Meanwhile, *Machinarium*'s finding that **8% direct-website PC copies yielded 27% of PC revenue** proves DRM-free direct bundles (Itch.io, Humble, own storefront) remain disproportionate margin boosters for studios with mailing lists ([Game Developer, 2016](https://www.gamedeveloper.com/business/machinarium-sales-infographic)).

### Console, Mobile & Subscription Platform Risks

* **Console (Nintendo Switch vs. PlayStation/Xbox):** *Thimbleweed Park*'s 2018 revenue split demonstrated that handheld ergonomics turn Switch into a primary adventure-game platform—doing **3× Steam revenue in Q3 2018** and beating Steam life-to-date—while exposing raw dashboard-featuring dependence: *"90% of your attention comes from being on the front page or dashboard"* ([Grumpy Gamer — Sales by Store, 2018](https://grumpygamer.com/twp_sales_by_store/); [Grumpy Gamer — TWP Sales, 2018](https://grumpygamer.com/twp_sales/)). Unfeatured PS4 ports collapse regardless of install base.
* **Mobile (iOS/Android Race to the Bottom):** Paid Android struggles chronically (*Machinarium* earned **72% of mobile revenue on iOS**; *Thimbleweed Park* generated **75% of Apple revenue on iOS** vs. Mac App Store, with Android weak) ([Game Developer, 2016](https://www.gamedeveloper.com/business/machinarium-sales-infographic); [Grumpy Gamer — Sales by Store, 2018](https://grumpygamer.com/twp_sales_by_store/)). Even *Return to Monkey Island* priced its mobile edition as a free ~1-hour trial with a **\$9.99 full unlock IAP**—a **60% haircut** below PC's \$24.99 ([Apple App Store, 2026](https://apps.apple.com/us/app/return-to-monkey-island/id1658628321)).
* **Subscription Deals (Apple Arcade & Netflix Games):** Apple Arcade offers predictable flat-fee upside for family-safe back-catalog hits (*Return to Monkey Island+* joined Apple Arcade in June 2024 on the \$7/mo / \$50/yr tier) ([CNET, 2024](https://www.cnet.com/tech/gaming/stay-cool-inside-this-summer-with-the-latest-apple-arcade-games/)). However, **never build a studio's recurring plan on streaming-subscription renewals**: in June 2025, Netflix abruptly purged ~20 mobile titles—including *The Case of the Golden Idol*, *Hades*, and *Monument Valley*—with Color Gray Games' Andrejs Klavins noting the removal was *"recent news"* even to developers ([Eurogamer.es, 2025](https://www.eurogamer.es/netflix-sacara-de-su-catalogo-una-veintena-de-juegos-para-smartphones-hades-monument-valley-golden-idol)). Treat subscription buyouts strictly as **non-recoupable bonus windfalls**, never core unit-economics infrastructure.

---

## 11.4 Retention & Steam Global Achievement Completion Funnels

Point-and-click adventures are uniquely vulnerable to mid-game abandonment because **a single obscure puzzle halts 100% of forward momentum**. Auditing live Steam Global Achievement percentages (pulled December 26, 2026) exposes where players actually quit—contrasting classic puzzle design against modern deduction loops.

| Game (Steam AppID) | Early / Onboarding Beat | Mid-Game Checkpoint | Late-Game Checkpoint | Finale / Main Completion | 100% / Stretch Beat | Early-to-Finale Retention* |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| ***The Case of the Golden Idol*** (`1677770`) ([Steam](https://steamcommunity.com/stats/1677770/achievements)) | Case 1: **93.7%** | Case 5: **78.5%** | Case 8: **71.0%** / Case 10: **64.7%** | Case 11: **61.0%** | DLC1 #1→#3: **37.5%→32.3%**; DLC2: **30.1%→27.3%** | **65.1%** |
| ***Return of the Obra Dinn*** (`653530`) ([Steam](https://steamcommunity.com/stats/653530/achievements)) | Any 6 fates: **61.7%** | Any 15: **52.8%** | Any 30: **47.6%** | `The End` (Ch. X): **46.5%** | `Obra Done` (all 60): **44.7%** (`Abandon Ship`: 23.5%) | **75.4%** |
| ***NORCO*** (`1221250`) ([Steam](https://steamcommunity.com/stats/1221250/achievements)) | `Primal Stare`: **80.7%** | Act 1: **51.9%** | Act 2: **34.5%** | Complete: **31.9%** | N/A | **39.5%** |
| ***Day of the Tentacle Rem.*** (`388210`) ([Steam](https://steamcommunity.com/stats/388210/achievements)) | `Trespasser`: **77.4%** | `Number One`: **35.4%** | `Number Two`: **34.6%** | `Yesterday's News`: **33.7%** | `OCD` (100%): **4.1%** | **43.5%** |
| ***Machinarium*** (`40700`) ([Steam](https://steamcommunity.com/stats/40700/achievements)) | `SURVIVOR`: **62.1%** | `FREE ROBOT`: **47.5%** | `BOARD GAME MASTER`: **38.3%** → `DEACTIVATOR`: **28.9%** | `ESCAPER`: **27.4%** | N/A | **44.1%** |
| ***Broken Age*** (`232790`) ([Steam](https://steamcommunity.com/stats/232790/achievements)) | `She's Doomed Us All`: **41.0%** | `Something Not Light`: **31.8%** | `She Must Have a Reason`: **21.6%** / `He...`: **14.2%** | `Unbroken`: **23.7%** | 100%: **1.2%** | **57.8%** |
| ***Grim Fandango Rem.*** (`316790`) ([Steam](https://steamcommunity.com/stats/316790/achievements)) | Year 1: **33.1%** | Year 2: **23.3%** | Year 3: **20.2%** | Year 4: **18.8%** | `The Right Way` (tank ctrl): **3.9%** | **56.8%** |

*\*Early-to-Finale Retention = Finale % ÷ Early Beat % (controls partially for unlaunched backlog owners).*
*Caveats: Steam achievement percentages divide by owners who launched the game (or post-patch owners for retroactively patched achievements); deep bundle discounting depresses raw % on older classics (*Machinarium*, *Broken Age*); walkthrough usage artificially elevates completion.*

Compare those finale rates against a cross-genre Steam baseline checked October 18, 2026: ***Hades*** **46.7%**, ***Celeste*** **34.6%**, ***Portal 2*** **34.1%**, ***Terraria*** **24.7%**, ***Hollow Knight*** **24.5%**, and ***Cuphead*** **17.6%** ([Ruxar, 2026](https://ruxar.com/blog/posts/steam-game-completion-rates.html)).

Three decisive product-design findings jump off the table:
1. **Classic adventures bleed hardest in Act 1, then stabilize—or die on friction.** *Day of the Tentacle Remastered* gets **77.4%** past its opening joke yet loses over half of them before `Number One` (**35.4%**), after which **95%** of survivors finish (`33.7%`)! *Grim Fandango Remastered* loses two-thirds of buyers before completing Year 1 (**33.1%**), and only **3.9%** endure original tank controls for the whole game—confirming how archaic controls and sprawling multi-room friction obliterate retention early.
2. **Self-contained deduction loops produce staggering completion.** *Golden Idol*'s **61.0%** finale rate crushes *Hades* (**46.7%**) and *Portal 2* (**34.1%**), losing only 1–8 points per case—while *Obra Dinn* converts **75.4%** of players who solve 6 fates all the way to the finale (**46.5%**), and **44.7%** solve *all 60 fates*! Short, discrete tableaux with crisp feedback loops defeat the "I took a two-week break and forgot what every inventory item does" amnesia curve.
3. **DLC attach signals evergreen fandom.** *Golden Idol*'s standalone DLC cohorts (**37.5%** touching DLC1 #1 → **32.3%** finishing; **30.1% → 27.3%** DLC2) demonstrate that high-retention case structures unlock monetizable post-launch episode packs—turning single-purchase narrative games into scalable catalogs without rebuilding engines.

---

## 11.5 Streamer, YouTube & "Backseating" Economics: The Spoiler-Sensitivity Paradox

Linear story-driven adventures confront a painful discovery paradox: **watching a playthrough can substitute for buying the game.** Ryan Green of Numinous Games articulated this tension starkly in 2016 regarding *That Dragon, Cancer*: *"for a short, relatively linear experience like ours, for millions of viewers, Let's Play recordings of our content satisfy their interest and they never go on to interact with the game in the personal way that we intended"* ([Game Developer, 2016](https://www.gamedeveloper.com/business/-i-that-dragon-cancer-i-dev-on-a-difficult-relationship-with-let-s-plays)). Traditional single-solution comedy adventures share this substitution risk whenever a viewer watches a streamer solve the sole critical path, laugh at every punchline, and close the browser.

Yet modern deduction hybrids (*Obra Dinn*, *Golden Idol*, *The Roottrees are Dead*, *Chants of Sennaar*) invert the Let's Play curve entirely:

* **Why streamers play them**: Deduction boards generate **high-arousal chat participation ("backseating")**, dramatic *eureka!* reactions, and suspense over whether the streamer's hypothesis locks in—creating far better Twitch/YouTube pacing than watching someone silently click every inventory item on a locked door.
* **Why viewers *still* buy them**: Watching someone else solve Case 1 triggers *"Wait, I spotted a clue they missed!"*—creating curiosity to test **one's own** deductive competence rather than passively consuming cutscenes.

**Creator-Friendly Design Levers for 2026+:**
1. **Hard demo curtain at peak curiosity**: End demos right after Case 1/Act 1's revelation so streamers naturally tell audiences *"I'm stopping here so I don't spoil it."*
2. **Optional anti-backseat / progressive hint UI**: Built-in tiered hints prevent frustrated streamers from alt-tabbing to a wiki mid-broadcast (which kills retention and chat mood) without giving away the answer on click 1.
3. **Licensed/DMCA-safe OST toggle**: Mandatory for creator coverage on YouTube VODs and Twitch clips.
4. **Readable 1080p+ typography & crisp contrast**: Text-heavy adventures die on streams when compressed 720p mobile viewers cannot read parchment fonts; test legibility at 480p thumbnail scale.

---

## 11.6 Risk-Adjusted Budget Tiers & Senior PM Greenlight Playbook (2026+)

### Risk-Adjusted Budget Tiers & Breakeven Model

*Methodological note: Breakeven unit math below applies an **illustrative \$7.00 blended net-per-unit assumption** (representing ~35% net capture on a \$19.99 PC/Switch title after regional pricing, discounts, VAT, refunds, and 30% platform fee—**before** publisher recoup or revenue share). Always stress-test ±25% around net-per-unit.*

| Budget Tier | Total Budget (USD) | Typical Team & Timeline | Recommended Engine (Ch. 10) | Scope & VO Strategy | Breakeven @ \$7.00 Net (Self-Pub.) | Required Launch Wishlists @ 0.2 W1 / 3.0× Y1\* | Target Market Positioning |
| :--- | :---: | :--- | :--- | :--- | :---: | :---: | :--- |
| **Micro Indie** | **\$50K–\$150K** | 1–2 devs (+ freelance audio), 12–18 mo | **Godot 4** / **AGS** / **Visionaire €99–€499** | 10–20 rooms or 6–10 deduction cases; 3–5 hr; **no or minimal VO** | **7,143 – 21,429 units** | **12K – 36K WL** | Deduction micro-game, folk-horror, cozy tactile puzzle |
| **Boutique Indie** | **\$250K–\$750K** | 3–6 devs, 18–26 mo | **Godot 4** / **Unity + AC (\$80+Pro)** / **Visionaire €499** | 25–45 rooms or 12–15 cases; 6–10 hr; **partial/key-beat VO** | **35,714 – 107,143 units** | **60K – 179K WL** | Flagship hybrid mystery, horror-adventure, Switch + PC dual launch |
| **AA Narrative** | **\$1.5M–\$4M+** | 10–25+ devs, 24–36 mo | **Unity Pro** / **UE5** / **Custom C++** | 3D/2.5D cinematic, 8–15 hr, full multi-lang VO | **214,286 – 571,429 units** | **357K – 952K WL** *(or pub./GP offset)* | **Requires** proven IP, publisher MG, or RPG/systemic crossover |

*\*Illustrative W1→Y1 wishlist math using Carless medians: 0.20 W1 sales/WL × 3.0× Y1/W1 multiplier = **0.60 Y1 units per launch wishlist** ([GamesIndustry.biz — Followers, 2021](https://www.gamesindustry.biz/are-steam-followers-the-best-predictor-of-success-for-unreleased-games); [GamesIndustry.biz — Long Tail, 2021](https://www.gamesindustry.biz/what-might-your-steam-long-tail-revenue-be)). Under publisher funding (50/50 split after recoup), double unit targets!*

### Wishlist Math & The 2026–2027 Discovery Shock

Simon Carless's GameDiscoverCo benchmark (`n = 113` unreleased games) found a **median 9.6× follower-to-wishlist multiplier** (avg 9.64×, range 5×–14×; 7.77× without festivals, 10× with festival, 10.45× fest + Steam feature) and a **0.20 median Week-1 sales-per-wishlist ratio** (with enormous variance—*Peglin*'s 76K WL converted into 80,204 W1 units / \$1.05M, whereas *Song of Iron*'s 89,082 WL converted at a flat 8.02% cohort rate across 18 months, proving old wishlists do not go stale) ([GamesIndustry.biz — Followers, 2021](https://www.gamesindustry.biz/are-steam-followers-the-best-predictor-of-success-for-unreleased-games); [Presskit.gg — Timeline, 2026](https://presskit.gg/field-guides/indie-game-marketing-timeline)).

Steam Next Fest survey data from February 2025 (`n = 208` of 2,244 participants) uncovered a counterintuitive store-page truth: **68%–88% of festival wishlisters NEVER played the demo!** ([Presskit.gg — Next Fest, 2025](https://presskit.gg/field-guides/analyzing-next-fest-results)):
* **Diamond (10K+ pre-fest WL)**: 926,369 impressions; 15,039 demo players; **32%** played→WL, **68%** did *not* play
* **Gold (7K–10K WL)**: 366,593 impressions; **15%** played→WL, **81%** did not play
* **Silver (1K–7K WL)**: 288,883 impressions; **20%** played→WL, **81%** did not play
* **Bronze (0–1K WL)**: 92,845 impressions; **18%** played→WL, **88%** did not play
* **Pre-fest WL → Fest WL earned**: 0–999 → **+462 (150%)**; 1K–9,999 → **+1,513 (45%)**; 10K–99,999 → **+6,360 (28%)**; 100K+ → **+23,731 (13%)** ([Presskit.gg — Next Fest, 2025](https://presskit.gg/field-guides/analyzing-next-fest-results))

**Critical 2026+ Market Shock**: Never hinge a 2027 marketing plan on a single Steam Next Fest beat. As reported in GamesIndustry.biz's December 17, 2026 Year in Review, **Valve cancelled February 2027's Steam Next Fest**, citing a *"substantial increase in games and related content"* amid an unprecedented submission deluge ([GamesIndustry.biz — 2026 Review, 2026](https://www.gamesindustry.biz/the-11-biggest-games-industry-stories-of-2026-year-in-review)). Store-page capsule art, genre tags, GIF hooks, creator outreach, and third-party curated showcases (Day of the Devs, LudoNarraCon-style digital events, Nintendo Indie World pitches) now carry primary discovery weight—with Steam demos serving *retention proof and streamer bait* as much as raw festival impressions.

### Five-Gate Senior PM Greenlight Flowchart & Checklist

```mermaid
flowchart TD
    G0["Gate 0: Concept & Tag Test\n(Paper PDC + Comp Matrix + Art Hook)"] --> Q0{"Pure Verb-Bar\nClone > USD 250K?"}
    Q0 -->|"Yes"| KILL0["KILL OR RE-POSITION\n(Pivot to Hybrid / Cut to Micro Tier)"]
    Q0 -->|"No (Hybrid / Lean)"| G1["Gate 1: Vertical Slice\n(1 Self-Contained Room/Case + CI Pipeline)"]
    G1 --> Q1{"Blind Playtest:\n>= 70% Complete w/o Dev Help?"}
    Q1 -->|"No"| PIV1["ITERATE PUZZLE SIGNPOSTING\n(Add Tiered Hints / Cut Friction)"]
    PIV1 --> G1
    Q1 -->|"Yes"| G2["Gate 2: Public Storefront & Demo\n(Capsule CTR + Trailer + Creator Seed)"]
    G2 --> Q2{"Hitting Tier WL Pace &\nCreator Replay Pull?"}
    Q2 -->|"No"| PIV2["RE-CUT CAPSULE / TAGS / SCOPE\n(Downgrade Budget Tier)"]
    Q2 -->|"Yes"| G3["Gate 3: Content Lock & QA Gate\n(VO/Loc Freeze + BFS Solver Green)"]
    G3 --> G4["Gate 4: Launch & Long-Tail\n(PC + Switch Parity, Clean Refunds, DLC Option)"]
```

* **Gate 0 — Paper Validation**: Complete Act-level **Puzzle Dependency Chart**, tag/adjacent-genre positioning, target price (\$14.99–\$24.99), gross-to-net unit breakeven @ 30%–40% of list, and **engine/console audio plan** (including FMOD/Wwise if console-bound).
* **Gate 1 — Vertical Slice**: One polished 20–30 minute room/case with final-bar art, save migration `v1` envelope, localization string-ID hookup, and blind external playtest targeting **≥70% unassisted completion** and zero fatal softlocks.
* **Gate 2 — Announcement & Demo**: Launch Steam page ≥9–12 months pre-release with capsule art tested against genre peers; distribute a **spoiler-safe vertical demo** (ending on a cliffhanger hook!) to 50–150 mid-tier puzzle/mystery streamers; monitor **follower velocity** (using ~9.6× WL proxy conservatively).
* **Gate 3 — Production Lock & QA**: Enforce Telltale-lesson **hard script lock** at Alpha *before* studio VO booking (zero 60%–90% post-lock rewrites!); run headless BFS solver + golden-save migration CI + pseudo-localization overflow audit.
* **Gate 4 — Launch & Tail**: Prioritize PC + Nintendo Switch parity where budget permits (Switch featuring remains transformative); maintain **DMCA-safe OST toggle**; hold back ≥10% marketing budget for Post-Launch / 20%–30% Seasonal Discount spikes; structure case/chapter architecture to enable low-cost DLC packs if Week-1 hits exceed forecast.

### What NOT to Greenlight in 2026+

As a Senior PM reviewing pitches in 2026, reject the following six structures outright:

1. **Undifferentiated 1990s nostalgia verb-bar clones budgeted above \$250K–\$300K** without a breakout IP, systemic hook, or distinct visual magnet—facing **0.18% Steam 1,000-review odds** ([How to Market a Game, 2026](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/)).
2. **Kickstarter-dependent financing models** for original adventure IP—as Ron Gilbert bluntly concluded in January 2026, digital-game Kickstarter cannot fund boutique budgets reliably ([Grumpy Gamer — Making IP, 2026](https://grumpygamer.com/making_ip/)).
3. **AI-upscaled backgrounds or generated art/writing pitched as a "cost saver"**—proven to provoke audience backlash and rework cost, as seen in *Broken Sword: Reforged* ([Game Developer, 2025](https://www.gamedeveloper.com/art/broken-sword-s-ai-upscaling-wasn-t-enormously-satisfactory-)), and explicitly disallowed in community stacks like AGS ([AGS GitHub, 2026](https://github.com/adventuregamestudio/ags)).
4. **Subscription-exclusive financial plans** (Netflix Games / Apple Arcade)—volatile strategic pivots can erase catalog residency overnight ([Eurogamer.es, 2025](https://www.eurogamer.es/netflix-sacara-de-su-catalogo-una-veintena-de-juegos-para-smartphones-hades-monument-valley-golden-idol)).
5. **100% custom-voiced combinatorial bark matrices or pre-lock VO recording**—quadratic authoring/recording costs crush margins before players ever test core puzzles.
6. **Sub-2-hour linear mysteries priced at \$14.99–\$19.99 with zero replayability or creator-safe hook**—simultaneously maximizing Steam 2-hour refund exposure *and* Let's Play substitution risk.

In 2026 and beyond, adventure games thrive not by shrinking costs into obscurity or gambling \$3M on nostalgia, but by uniting **lean, data-driven tooling** (Chapter 10) with **high-retention, streamer-friendly deduction/hybrid loops** priced honestly for a global, multi-platform audience.

---

### References & Primary Sources

1. Wikipedia (2026). *Myst* (Budget & 6.3M Sales History). [https://en.wikipedia.org/wiki/Myst](https://en.wikipedia.org/wiki/Myst)
2. Medium — Picking Up the Pieces (2023). *Two Histories of Myst* (\$265K Proposal & Broderbund Sales Curve). [https://medium.com/picking-up-the-pieces/two-histories-of-myst-8b37e1504f9e](https://medium.com/picking-up-the-pieces/two-histories-of-myst-8b37e1504f9e)
3. Wikipedia (2026). *King's Quest* (Franchise 7M Sales by 1997). [https://en.wikipedia.org/wiki/King%27s_Quest](https://en.wikipedia.org/wiki/King%27s_Quest)
4. Wikipedia (2026). *The Secret of Monkey Island* (\$200K Budget & Sales Quotes). [https://en.wikipedia.org/wiki/The_Secret_of_Monkey_Island](https://en.wikipedia.org/wiki/The_Secret_of_Monkey_Island)
5. Wikipedia (2026). *The Curse of Monkey Island* (German V.U.D. Gold & 700K–800K Recall). [https://en.wikipedia.org/wiki/The_Curse_of_Monkey_Island](https://en.wikipedia.org/wiki/The_Curse_of_Monkey_Island)
6. Wikipedia (2026). *Grim Fandango* (\$3M Budget, PC Data US Sales & 500K Worldwide Est.). [https://en.wikipedia.org/wiki/Grim_Fandango](https://en.wikipedia.org/wiki/Grim_Fandango)
7. Sinclair, B. / GamesIndustry.biz (2023). *Daedalic Halting Internal Game Dev, Laying Off 25 Employees*. [https://www.gamesindustry.biz/daedalic-halting-internal-game-dev-laying-off-25-employees](https://www.gamesindustry.biz/daedalic-halting-internal-game-dev-laying-off-25-employees)
8. Benson, J. / TechRadar (2024). *Why Wadjet Eye Games Would Take Millions of Dollars and Keep Making Point-and-Click Games*. [https://www.techradar.com/gaming/why-wadjet-eye-games-would-take-millions-of-dollars-and-keep-making-point-and-click-games](https://www.techradar.com/gaming/why-wadjet-eye-games-would-take-millions-of-dollars-and-keep-making-point-and-click-games)
9. Dvorský, J. / Game Developer (2016). *Machinarium Sales Infographic* (4M+ Copies, Platform & Direct Splits). [https://www.gamedeveloper.com/business/machinarium-sales-infographic](https://www.gamedeveloper.com/business/machinarium-sales-infographic)
10. Newhouse, A. / GameSpot (2016). *4 Million Copies of Beloved Adventure Game Machinarium Sold*. [https://www.gamespot.com/articles/4-million-copies-of-beloved-adventure-game-machina/1100-6442044/](https://www.gamespot.com/articles/4-million-copies-of-beloved-adventure-game-machina/1100-6442044/)
11. Wikipedia (2026). *Broken Age* (Kickstarter \$3.3M+ / \$3.45M+ Backer Data). [https://en.wikipedia.org/wiki/Broken_Age](https://en.wikipedia.org/wiki/Broken_Age)
12. Newhouse, A. / GameSpot (2015). *Double Fine's Broken Age Will Probably Break Even, Says Tim Schafer*. [https://www.gamespot.com/articles/double-fines-broken-age-will-probably-break-even-s/1100-6428991/](https://www.gamespot.com/articles/double-fines-broken-age-will-probably-break-even-s/1100-6428991/)
13. Game Developer (2025). *Broken Sword's AI Upscaling "Wasn't Enormously Satisfactory"* (£618K Kickstarter). [https://www.gamedeveloper.com/art/broken-sword-s-ai-upscaling-wasn-t-enormously-satisfactory-](https://www.gamedeveloper.com/art/broken-sword-s-ai-upscaling-wasn-t-enormously-satisfactory-)
14. Wikipedia (2026). *Thimbleweed Park* (Kickstarter Net \$564,162 Fee Breakdown). [https://en.wikipedia.org/wiki/Thimbleweed_Park](https://en.wikipedia.org/wiki/Thimbleweed_Park)
15. Gilbert, R. / Grumpy Gamer (2018a). *Thimbleweed Park Sales by Store*. [https://grumpygamer.com/twp_sales_by_store/](https://grumpygamer.com/twp_sales_by_store/)
16. Gilbert, R. / Grumpy Gamer (2018b). *Thimbleweed Park Sales (Switch 3× Steam Q3 2018)*. [https://grumpygamer.com/twp_sales/](https://grumpygamer.com/twp_sales/)
17. Gilbert, R. / Grumpy Gamer (2026). *Making IP* (\$1.1M Budget & Kickstarter Viability). [https://grumpygamer.com/making_ip/](https://grumpygamer.com/making_ip/)
18. Wikipedia (2026). *Return to Monkey Island* (Devolver Launch & GameSensor Est.). [https://en.wikipedia.org/wiki/Return_to_Monkey_Island](https://en.wikipedia.org/wiki/Return_to_Monkey_Island)
19. Steam Revenue Calculator (2026). *Return to Monkey Island — Unaudited Boxleiter Estimate*. [https://steam-revenue-calculator.com/app/2060130/return-to-monkey-island](https://steam-revenue-calculator.com/app/2060130/return-to-monkey-island)
20. Apple App Store (2026). *Return to Monkey Island (iOS Free Trial + \$9.99 Unlock)*. [https://apps.apple.com/us/app/return-to-monkey-island/id1658628321](https://apps.apple.com/us/app/return-to-monkey-island/id1658628321)
21. CNET (2024). *Stay Cool Inside This Summer With the Latest Apple Arcade Games* (*RtMI+*). [https://www.cnet.com/tech/gaming/stay-cool-inside-this-summer-with-the-latest-apple-arcade-games/](https://www.cnet.com/tech/gaming/stay-cool-inside-this-summer-with-the-latest-apple-arcade-games/)
22. Eurogamer.es (2025). *Netflix Removals (~20 Smartphone Games incl. Golden Idol, Hades, Monument Valley)*. [https://www.eurogamer.es/netflix-sacara-de-su-catalogo-una-veintena-de-juegos-para-smartphones-hades-monument-valley-golden-idol](https://www.eurogamer.es/netflix-sacara-de-su-catalogo-una-veintena-de-juegos-para-smartphones-hades-monument-valley-golden-idol)
23. Wikipedia (2026). *Disco Elysium* (5M+ Copies & ZA/UM 2026 Updates). [https://en.wikipedia.org/wiki/Disco_Elysium](https://en.wikipedia.org/wiki/Disco_Elysium)
24. Gamalytic (2026). *Disco Elysium Steam Estimate (`632470`)*. [https://gamalytic.com/game/632470](https://gamalytic.com/game/632470)
25. Steam Revenue Calculator (2026). *Return of the Obra Dinn — Unaudited Boxleiter Estimate*. [https://steam-revenue-calculator.com/app/653530/return-of-the-obra-dinn](https://steam-revenue-calculator.com/app/653530/return-of-the-obra-dinn)
26. Gamalytic (2026). *The Case of the Golden Idol & Related Deduction Estimates (`1677770`)*. [https://gamalytic.com/game/1677770](https://gamalytic.com/game/1677770)
27. Gamalytic (2026). *Pentiment & Overlap Estimates (`1205520`)*. [https://gamalytic.com/game/1205520](https://gamalytic.com/game/1205520)
28. Sensor Tower / VG Insights (2026). *NORCO Steam Estimate*. [https://app.sensortower.com/vgi/game/norco](https://app.sensortower.com/vgi/game/norco)
29. Zukowski, C. / How to Market a Game (2026). *What the Hell Happened in 2025?* [https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/)
30. Zukowski, C. / How to Market a Game (2022). *What Genres Are Popular on Steam in 2022?* [https://howtomarketagame.com/2022/04/18/what-genres-are-popular-on-steam-in-2022/](https://howtomarketagame.com/2022/04/18/what-genres-are-popular-on-steam-in-2022/)
31. Steam Page Analyzer (2026). *Median Steam Game 2026 Data Portrait*. [https://www.steampageanalyzer.com/blog/median-steam-game-2026](https://www.steampageanalyzer.com/blog/median-steam-game-2026)
32. Carless, S. / GamesIndustry.biz (2021a). *Are Steam Followers the Best Predictor of Success for Unreleased Games?* [https://www.gamesindustry.biz/are-steam-followers-the-best-predictor-of-success-for-unreleased-games](https://www.gamesindustry.biz/are-steam-followers-the-best-predictor-of-success-for-unreleased-games)
33. Carless, S. / GamesIndustry.biz (2021b). *What Might Your Steam Long-Tail Revenue Be?* [https://www.gamesindustry.biz/what-might-your-steam-long-tail-revenue-be](https://www.gamesindustry.biz/what-might-your-steam-long-tail-revenue-be)
34. Presskit.gg (2025). *Analyzing Next Fest Results (Feb 2025 Zukowski Survey)*. [https://presskit.gg/field-guides/analyzing-next-fest-results](https://presskit.gg/field-guides/analyzing-next-fest-results)
35. Presskit.gg (2026). *Indie Game Marketing Timeline* (*Peglin*, *Song of Iron*). [https://presskit.gg/field-guides/indie-game-marketing-timeline](https://presskit.gg/field-guides/indie-game-marketing-timeline)
36. GamesIndustry.biz (2026). *The 11 Biggest Games Industry Stories of 2026: Year in Review* (Valve Cancels Feb 2027 Next Fest). [https://www.gamesindustry.biz/the-11-biggest-games-industry-stories-of-2026-year-in-review](https://www.gamesindustry.biz/the-11-biggest-games-industry-stories-of-2026-year-in-review)
37. Steam Global Achievements (checked Dec 26, 2026): *Broken Age* [https://steamcommunity.com/stats/232790/achievements](https://steamcommunity.com/stats/232790/achievements); *Grim Fandango Remastered* [https://steamcommunity.com/stats/316790/achievements](https://steamcommunity.com/stats/316790/achievements); *Day of the Tentacle Remastered* [https://steamcommunity.com/stats/388210/achievements](https://steamcommunity.com/stats/388210/achievements); *Machinarium* [https://steamcommunity.com/stats/40700/achievements](https://steamcommunity.com/stats/40700/achievements); *NORCO* [https://steamcommunity.com/stats/1221250/achievements](https://steamcommunity.com/stats/1221250/achievements); *Return of the Obra Dinn* [https://steamcommunity.com/stats/653530/achievements](https://steamcommunity.com/stats/653530/achievements); *The Case of the Golden Idol* [https://steamcommunity.com/stats/1677770/achievements](https://steamcommunity.com/stats/1677770/achievements)
38. Ruxar (2026). *Steam Game Completion Rates Baseline* (*Hades*, *Celeste*, *Portal 2*, *Terraria*, *Hollow Knight*, *Cuphead*). [https://ruxar.com/blog/posts/steam-game-completion-rates.html](https://ruxar.com/blog/posts/steam-game-completion-rates.html)
39. Green, R. / Game Developer (2016). *That Dragon, Cancer Dev on a Difficult Relationship With Let's Plays*. [https://www.gamedeveloper.com/business/-i-that-dragon-cancer-i-dev-on-a-difficult-relationship-with-let-s-plays](https://www.gamedeveloper.com/business/-i-that-dragon-cancer-i-dev-on-a-difficult-relationship-with-let-s-plays)
40. Adventure Game Studio (2026). *AGS Official GitHub Repository (AI Policy Reference)*. [https://github.com/adventuregamestudio/ags](https://github.com/adventuregamestudio/ags)

---

[← Topic Index](../README.md) | [← Previous](./34_engines_tooling_pipelines.md) | [Next →](./36_synthesis_rubric_and_master_bibliography.md)
