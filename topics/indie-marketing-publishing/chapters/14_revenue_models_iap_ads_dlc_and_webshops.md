[← Topic Index](../README.md) | [← Previous](./13_pricing_discounting_localization_and_platforms.md) | [Next →](./15_ai_slop_shovelware_and_deceptive_techniques.md)

# Chapter 14: Revenue Sources & Monetization Architecture — Upfront Premium vs. In-App Purchases, In-Game Ads, DLC/Supporter Packs, Webshops & Secondary Streams

If Chapter 13 answered *"how much should you charge?"*, this chapter answers the far more consequential architectural question: ***how* and *where* should money change hands?** Price optimization lifts revenue by 20%–50% within an existing business model; choosing the wrong monetization *architecture*—building a free-to-play live-service PC game with a three-person team, leaving an Android rewarded-video SDK inside a Steam build, or spending six months developing a paid expansion for a base game that grossed \$8,000—can destroy a studio's entire runway regardless of product quality.

Monetization models are **platform-native ecosystems, not interchangeable billing toggles**. Player expectations, platform store rules, user acquisition (UA) economics, privacy frameworks, and retention curves vary so sharply across PC/Steam, consoles, iOS/Android, and HTML5 web portals that a business model generating eight figures on one platform is literally prohibited or commercially fatal on another. This chapter maps the 2025–2026 macro revenue landscape, dissects every major monetization architecture with unit-economics math, evaluates Valve's February 2025 Steam in-game advertising ban alongside post-2025 US/EU direct-to-consumer (D2C) webshop law, and concludes with a worked **\$100,000 net contribution model** for a small independent team.

> **Epistemic Labeling Note:** Throughout this chapter, figures are explicitly tagged as **`Disclosed Actual`** (first-party publisher disclosures, court records, or official platform documentation), **`Third-Party Estimate`** (analytics panels such as Sensor Tower, AppsFlyer, Alinea Analytics, AppMagic, VG Insights, Tenjin, or developer survey medians), or **`Illustrative Model`** (explicitly parameterized studio P&L scenarios constructed for decision analysis).

---

## 14.1 Macro Revenue Split by Platform (2025–2026)

Small teams often ask whether they should "put IAPs in our Steam game" or "charge \$14.99 upfront on Google Play" as if platform storefronts were neutral payment rails. The 2025–2026 empirical market data proves the opposite: each storefront enforces a radically different default contract between player and developer.

### Global Platform Revenue Architecture (2025–2026)

| Ecosystem / Channel | Estimated Scale & Trend (2025–2026) | Dominant Monetization Mix | Evidence Type | Primary Source(s) |
| :--- | :--- | :--- | :--- | :--- |
| **Mobile App Stores — IAP** (App Store + Google Play) | **\$81.75B** (often rounded to **\$82B**) in 2025 (+1.3% YoY); **50.4B** downloads (-7.2% YoY, ~95,000/min); **\$1.62** avg. IAP/download. Non-game apps surpassed games for the first time (**\$85.6B** vs. **\$81.8B**). | **96%** of mobile game downloads are free-to-play (**99%** on Google Play); IAP accounts for ~83% of store-measured spending. | `Third-Party Estimate` | [TapHive / Sensor Tower *State of Gaming 2026*, 2026](https://taphivestudios.com/mobile-games-market-2026-data/); [Game World Observer / Sensor Tower, 2026](https://gameworldobserver.com/2026/07/06/in-2025-mobile-game-advertising-revenue-exceeded-12-billion-analytics) |
| **Mobile In-Game Advertising (IAA)** (19-Market Panel) | **>\$12B** across **2.4 trillion** ad impressions and **24.6B** downloads of ad-monetized games in 2025; H1 2026 digital ad spend hit **\$7B** (+8% YoY) across **1.4T** impressions (+14% YoY). | Share of mobile games running ads rose from 45.1% (Jul 2021) to **55.6%** (May 2026). India: **70.3%** ad share vs. US: **22.1%** ad share (Jan–May 2026). | `Third-Party Estimate` | [Game World Observer / Sensor Tower, 2026](https://gameworldobserver.com/2026/07/06/in-2025-mobile-game-advertising-revenue-exceeded-12-billion-analytics); [Sensor Tower H1 2026 Index](https://sensortower.com/report/h1-2026-gaming-digital-market-index) |
| **Mobile D2C Web Shops** (US & Global Bypass) | In the US, **11.1%** of mobile game revenue bypassed app stores via web shops in 2026 (alongside **15.7%** from ads); Xsolla reports **+26%** D2C revenue growth in 2025 vs. +0.2% mobile market growth. | Bonus-bundle top-ups, VIP points, season passes, and high-ticket currency packs steered out-of-app. | `Third-Party Estimate` / Vendor Report | [Game World Observer / Sensor Tower, 2026](https://gameworldobserver.com/2026/07/06/in-2025-mobile-game-advertising-revenue-exceeded-12-billion-analytics); [Xsolla Report Vol. 10, 2026](https://xsolla.com/blog/the-xsolla-report-vol-10-2026-d2c-is-reshaping-monetization) |
| **PC / Steam Ecosystem** (Gross Platform) | **\$19.9B** estimated gross in 2025 (**\$16.2B** through Nov 2025); **\$16.5B** through Sept 2026 (+13% YoY), tracking past **\$20B** for full-year 2026; **20,282** games released in 2025. *(Historical 2022–2024 estimates sat around \$12B–\$15B.)* | Premium upfront buy-to-play + DLC/expansions dominate indie/AA launches; F2P live-service revenue concentrates heavily in evergreen giants (*CS2*, *Dota 2*, *Apex*, *Marvel Rivals*). | `Third-Party Estimate` | [PC Gamer / Alinea Analytics, 2026](https://www.pcgamer.com/software/platforms/after-a-record-breaking-september-its-safe-to-say-steams-yearly-revenue-will-blow-past-usd20b-for-the-first-time/); [App2top / Alinea Analytics, 2026](https://app2top.com/news/alinea-analytics-steams-revenue-for-2026-reached-15-billion-296680.html); [Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/median-steam-game-2026) |
| **HTML5 / Browser Web Portals** (`Poki`, `CrazyGames`) | Emerging casual discovery channel; `CrazyGames` reports **50M+** monthly users; `Poki` surveyed 2,000 players and 400 developers in 2026. | Free instant-play funded by portal-managed display/rewarded video ads (50%–60% dev share); invite-only IAP on top performers. | `Disclosed Actual` / `Third-Party Estimate` | [Cinevva Web Monetization Guide, 2026](https://app.cinevva.com/guides/web-game-monetization); [Poki State of Web Gaming, 2026](https://poki.com/blog/state-of-web-gaming-report-2026) |

Three structural conclusions leap out of this table for indie decision-makers:

1. **Mobile Is Maturing Around Retention, Not Cheap Volume:** Global mobile downloads shrank ~7% in 2025 and stayed soft in 2026 (with Steam itself showing early signs of saturation in late 2026: November 2026 gross dipped 2.7% YoY to **\$1.59B** vs. **\$1.63B** in November 2025 per [Alinea Analytics, 2026](https://alineaanalytics.substack.com/p/steams-discoverability-crisis)). When new installs stop growing, incumbents extract more value per existing player via live-ops events, hybrid monetization, and D2C web shops—raising the bar even higher for undercapitalized newcomers.
2. **Genre Dictates Monetization Inside Mobile:** According to **AppsFlyer's *The State of App Monetization — 2026 Edition*** (analyzing \$900M in IAP, \$800M in subscriptions, and \$7.2B in IAA between January 2025 and March 2026; `Third-Party Estimate`), **Midcore** mobile games are **90% IAP-only** and **Casino** titles are **83% IAP**, whereas **Hypercasual** titles are **79% IAA-only** ([AppsFlyer, 2026](https://www.appsflyer.com/resources/reports/app-marketing-monetization-report/)). **Casual** games are the most diversified category at **47% IAP / 28% IAA / 21% Hybrid**. Day 90 IAP ARPU ranges from **\$2.43** (Casino) and **\$2.13** (Midcore) down to **\$1.34** (Casual), while Day 90 IAA ARPU averages **\$0.55** (Casual), **\$0.47** (Casino), **\$0.40** (Midcore), and **\$0.22** (Hypercasual).
3. **Paid User Acquisition Dominates Mobile F2P:** AppsFlyer reports that **59%** of gaming store IAP revenue originates from **paid installs**—climbing to **61%** in Casual, **64%** in Casino, and **79%** in Hypercasual—while only Midcore approaches parity at **49% paid** ([AppsFlyer, 2026](https://www.appsflyer.com/resources/reports/app-marketing-monetization-report/)). By contrast, Steam's algorithmic storefront surfaces high-converting premium games organically via wishlists, demos, Next Fest, streamers, and seasonal sales—giving tiny studios without a paid UA war chest a viable commercial path.

Note also how mobile **in-game ad revenue concentrates**: Sensor Tower's 2026 ad deep dive reports that **casual and hypercasual titles each captured ~40% of ad revenue**, **hybrid-casual generated 16%**, and **midcore only 4%**, with **puzzle games alone claiming 53%** of total mobile game ad revenue (led by *Block Blast!* at **\$127M** from January to May 2026), and **AppLovin + AdMob controlling 65%** of ad network share ([Game World Observer / Sensor Tower, 2026](https://gameworldobserver.com/2026/07/06/in-2025-mobile-game-advertising-revenue-exceeded-12-billion-analytics); [Sensor Tower Ad Monetization Report, 2026](https://sensortower.com/report/gaming-deep-dive-ad-monetization)).

---

## 14.2 Model 1 — Upfront Premium (Buy-to-Play)

For **95%+ of 1-to-5-person PC and console indie teams**, upfront premium pricing (**\$4.99–\$29.99** on Steam/consoles, plus Steam's 30% revenue share dropping to 25% above \$10M and 20% above \$50M) maximizes expected value and survival probability. The structural reasons are brutally practical:

1. **Front-Loaded Cash Velocity:** Every buyer pays 100% of their lifetime value at `Day 0` (net of Steam's ~30-day payout cycle and ~8% average refund rate). Compare that to F2P IAP or subscriptions, where a studio finances 6–24 months of servers, content updates, and marketing before recovering customer acquisition cost.
2. **Zero Live-Ops Treadmill:** A well-crafted single-player puzzle, strategy, roguelite, or horror game can ship, patch critical bugs for 60–90 days, run seasonal discount pulses for 3–7 years, and immediately free the team to build **Game #2**—compounding studio equity and catalog bundles rather than draining salaries maintaining legacy infrastructure.
3. **Organic Algorithm Alignment on Steam:** Steam's top-seller charts, wishlist notification emails (triggered at ≥20% discounts), Complete-The-Set bundles, and Daily Deals are expressly engineered around **paid base apps**. A free-to-play indie game cannot trigger a "-30% discount!" wishlist blast on its base app; a \$19.99 premium game generates dozens of algorithmic visibility spikes across its multi-year tail.
4. **High Unit Margins & Trust:** Charging upfront eliminates perceived "pay-to-win" hostility, strips out in-game store engineering, payment fraud/chargeback handling, anti-cheat economics, and gambling-law exposure, and aligns developer incentives purely with player delight and positive reviews.

Of course, premium is not a magic shield against discoverability failure: out of **20,282** games released on Steam in 2025, only ~300+ (~1.5%) grossed over \$1M, while the estimated **median** Steam game lifetime gross sat around **\$1,100–\$3,500** (`Third-Party Estimate`, [Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/median-steam-game-2026)). The point is not that premium guarantees success—it is that **premium gives a small team with a finite runway dramatically higher net margin per engaged player** than free-to-play alternatives.

### Mobile Premium Exceptions (2024–2026 Renaissance—With Clear Limits)

On mobile, free expectations and APK/sideload piracy friction suppress paid upfront conversion outside established brands. Yet **PC-and-console-proven indie hits** have carved out a lucrative secondary premium port market. According to AppMagic data reported by *GamesIndustry.biz* and *Mobilegamer.biz* (`Third-Party Estimate`), **premium mobile ports of PC/console games jumped from 7 releases in 2024 to 23 in 2025**, lifting port revenue **+44.6% YoY** and downloads **+38.3% YoY** ([GamesIndustry.biz, 2026](https://www.gamesindustry.biz/premium-mobile-games-are-back-with-releases-up-77-in-2025); [Mobilegamer.biz, 2026](https://mobilegamer.biz/the-indie-games-quietly-making-millions-on-mobile/)).

| Indie Title (Mobile Port) | Monetization Model on Mobile | Est. Lifetime Mobile Gross | Est. Mobile Downloads | Context vs. PC / Notes (`Third-Party Estimate`) |
| :--- | :--- | :--- | :--- | :--- |
| ***Terraria*** | Paid upfront (~505 Games) + Apple Arcade | **\$31.8M** | 24.1M | 50% of revenue from US; Russia leads downloads (23%). |
| ***Stardew Valley*** | Paid upfront (\$4.99) + Apple Arcade | **\$26.3M** | 8.2M | Evergreen cozy-sim fit; zero IAP/ads. |
| ***Balatro*** | Paid upfront (\$9.99) + Apple Arcade | **\$22.2M** | 3.4M | Highest ARPD (~\$6.53 gross/download) among top indie ports; still <31% of Steam's **>\$72M** (~6M copies) ([AppMagic, 2026](https://appmagic.rocks/blog/pc-games-to-mobile)). |
| ***Slay the Spire*** | Paid upfront (\$9.99) + Apple Arcade | **\$12.5M** | — | Ideal turn-based portrait/tablet session loop. |
| ***Papers, Please*** | Paid upfront | **\$4.96M** | <0.9M | Exceptional monetization efficiency (~>\$5.50/download). |
| ***Vampire Survivors*** | Free + Optional Rewarded Ads + Paid DLC | **\$2.3M** *(IAP)* | — | Excludes ad revenue; illustrates lower upfront friction, lower IAP yield vs. *Balatro*. |
| ***Among Us*** *(F2P comparison)* | F2P + Cosmetic IAP | **\$52.2M** | **931M** | Required **~274× more downloads** than *Balatro* to generate ~2.35× the gross mobile revenue! |

*(Source: [Mobilegamer.biz / AppMagic, Dec 2, 2026](https://mobilegamer.biz/the-indie-games-quietly-making-millions-on-mobile/). All figures are AppMagic third-party estimates covering App Store + Google Play store spend only, excluding Apple Arcade / Netflix Games licensing fees and ad revenue.)*

Look at the strategic lesson buried in *Balatro* vs. *Among Us*: **mobile premium works overwhelmingly as a *sequel channel* after PC/console fame creates brand search intent**, not as a cold-launch discovery engine for an unknown studio. Every top paid mobile indie port arrived on iOS/Android with millions of PC wishlists, Game of the Year buzz, or Twitch virality already banked.

---

## 14.3 Model 2 — Post-Launch Add-Ons: Content DLC, Cosmetic "Supporter Packs" & Soundtracks

Adding modular post-launch products on top of a paid base game lets an indie studio capture higher **willingness to pay (WTP)** from superfans—essentially **second-degree price discrimination**—without imposing microtransactions, loot boxes, or pay-to-win resentment on the general player base.

### Empirical 2026 Steam DLC Benchmarks

In March 2026, Steam researcher Chris Zukowski (*How To Market A Game*) published the most comprehensive public indie DLC benchmark to date, combining a **developer survey of 52 games (83 individual DLCs)** with a **catalog scrape of 14,399 paid Steam games released in 2024** matched to VG Insights revenue estimates (`Third-Party Estimate`, [How To Market A Game, Mar 3, 2026](https://howtomarketagame.com/2026/03/03/benchmark-how-much-money-can-you-make-from-dlc/); [Steam Page Analyzer, Oct 16, 2026](https://www.steampageanalyzer.com/blog/steam-dlc-strategy)):

| Base-Game Gross Tier *(Pre-30% Valve Cut)* | 2024 Catalog % Shipping ≥1 DLC | Median Attach Rate *(All DLC)* | Median Revenue *(All DLC)* | Expansion Attach *(Med. Rev)* | Soundtrack Attach *(Med. Rev)* | Supporter Pack Attach *(Med. Rev)* | Art Book Attach *(Med. Rev)* |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Bronze (\$1 – \$10K)** | 5.7% (634 / 11,087) | 1.5% | **\$80** | No data | 0.12% (\$105) | 22% (\$320) | 3.72% (\$83) |
| **Silver (\$10K – \$149K)**\* | 21% (526 / 2,455) | 40%\* | **\$11,639**\* | 35.9% (\$20,000)\* | 16.88% (\$2,400)\* | 6.8% (\$1,371) | No data |
| **Gold (\$150K – \$999K)**\* | 47% (289 / 611) | 3.3%\* | **\$8,600**\* | 16.7% (\$29,500) | 2.84% (\$3,300) | 3.4% (\$3,735) | 8.4% (\$5,876) |
| **Diamond (\$1M+)** | **68%** (207 / 303) | **18%** | **\$1,069,000** | **14%** (**\$1,250,000**) | **2.8%** (**\$65,900**) | **2.3%** (**\$94,405**) | **1.62%** (**\$44,555**) |

*\*Methodological Caveat: Zukowski explicitly warns that the Silver (`n = 9` games) and Gold (`n = 7` games) survey cells suffer from small-sample noise and likely positive self-selection bias among Silver overperformers. Treat the **Bronze (\$80) vs. Diamond (\$1,069,000)** endpoints—and Diamond's type-level attach rates (**14% expansion / 2.8% OST / 2.3% supporter pack / 1.62% art book**)—as the reliable structural signal. Equally important: **Boxleiter review-to-sales multipliers fail completely for DLC** (observed range **199 to 1,126 units per DLC review**), so never estimate a competitor's DLC revenue from Steam review counts.*

Additional empirical patterns from Steam DLC research sharpen execution:

- **Historical Expansion Attach Rates Cluster Around 5%–15%:** Self-reported indie expansions collated by *Game Developer* and *Steam Page Analyzer* show ***Crypt of the NecroDancer: Amplified* (~6%)**, ***Project Highrise: Las Vegas* (~7%)**, and ***Darkest Dungeon: Crimson Court* (~15%)**, bracketing Zukowski's **14%** Diamond-tier median ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/steam-dlc-strategy)). Note that **seasonal sale bundling dramatically lifts attach rates**: Simon Carless (*GameDiscoverCo*) documented *Not Tonight*'s \$9.99 *One Love* DLC jumping from **21% non-sale attach to 36% during a Steam Summer Sale**, *Dead in Vinland* earning **14% of lifetime revenue** across three DLCs (\$1.99–\$4.99), and a deeply discounted Summer Sale title (75% off base + DLC) hitting **~60% attach** ([GameDiscoverCo, 2020](https://newsletter.gamediscover.co/p/the-surprising-way-that-paid-dlc)).
- **The "Horse Armor" Backlash Is Largely a Myth:** Testing Gold and Diamond 2024 Steam games, Zukowski found a **Spearman correlation of `0.005`** (statistically zero!) between DLC count and Steam review positivity, and only **`-0.140`** even for heavily monetized games carrying 5+ DLCs—noting *Train Sim World 5*'s 129 paid DLCs alongside Very Positive reviews ([How To Market A Game, 2026](https://howtomarketagame.com/2026/03/03/benchmark-how-much-money-can-you-make-from-dlc/)). Players punish *cut content perceived as withheld from the base game*, **not** clearly optional expansions, soundtracks, or tip-jar packs.
- **Steamworks Mechanics & Zero Extra Fee:** Adding DLC inside an existing AppID uses the Steamworks *"Add New DLC"* flow without triggering a new \$100 Steam Direct fee (developer-reported; [Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/steam-dlc-strategy)). DLC shares the base game's 30%/25%/20% Valve split, gets a dedicated browse page plus up to five slots beneath the base store's Buy button, and supports standalone **Soundtrack** app types (introduced 2020) purchasable even by non-owners. Crucially, **ship launch-timed Supporter Packs and OSTs *on Day 1* inside a Complete-The-Set bundle**—most buyers purchase only once during launch traffic!

### Three Distinct DLC Sub-Models in Practice

1. **Digital Soundtracks (OSTs, ~2%–3% Attach):** Zero marginal engineering cost once music is commissioned—just MP3/FLAC depots and cover art. At GDC 2026, Zukowski cited a studio earning **\$60,980** from a **2.8% OST attach rate** ([GamesRadar+, Mar 31, 2026](https://www.gamesradar.com/games/that-is-an-usd11-000-gold-texture-steam-researcher-says-supporter-packs-make-a-lot-of-free-money-because-pc-gamers-love-to-spend-on-their-favorite-games/)). Check composer contracts upfront regarding royalty splits (some indies pass 50%–100% of OST net revenue to the composer).
2. **Cosmetic "Supporter Packs" (~2%–3.5% Attach, Near-Zero Opportunity Cost):** A pure goodwill "tip jar" offering gold weapon skins, alternate hats, credit mentions, or HQ wallpapers taking 1–2 weeks (or days!) to assemble. Calling one real studio example *"an \$11,000 gold texture"*, Zukowski highlighted a **2.59% attach rate generating \$11,531** ([GamesRadar+, 2026](https://www.gamesradar.com/games/that-is-an-usd11-000-gold-texture-steam-researcher-says-supporter-packs-make-a-lot-of-free-money-because-pc-gamers-love-to-spend-on-their-favorite-games/)). **Canonical Indie Execution — *Deep Rock Galactic*:** Ghost Ship Games funds **six full free content seasons** with zero FOMO battle passes, zero rotating shops, and zero gameplay gating—monetizing ongoing development through \$7.99–\$9.99 cosmetic armor packs plus two **\$14.99 Supporter Upgrades** (*Supporter Upgrade* and *Supporter II Upgrade*) ([Steam — Deep Rock Galactic](https://store.steampowered.com/app/548430/Deep_Rock_Galactic/)). That player-trust moat drove **8M+ disclosed copies sold across PC, PlayStation, and Xbox by January 2024** (`Disclosed Actual`, with *Supporter II* alone selling **33,583 copies on day one**!; [WN Hub / Ghost Ship Games, 2024](https://wnhub.io/news/finance/item-42726)), preserving a **97% Overwhelmingly Positive** rating across 173,000+ English reviews without ever splitting multiplayer matchmaking queues.
3. **Content Expansions (14% Diamond Attach, High Fixed Cost):** New biomes, campaigns, characters, or licensed crossovers. ***Vampire Survivors*** (Poncle) demonstrates masterclass impulse-tier DLC pacing on a \$4.99 base game: releasing frequent, tightly scoped packs priced in the **\$1.99–\$3.99** range (e.g., *Tides of the Foscari* at **\$1.99**, *Operation Guns* at **\$2.50**, *Ode to Castlevania* at **\$3.99**; [Steam — Vampire Survivors DLC](https://store.steampowered.com/dlc/1794680/Vampire_Survivors/); [Game Informer, 2024](https://gameinformer.com/impressions/2024/05/10/vampire-survivors-contra-dlc-shows-one-of-gamings-best-values-still-has)) so existing owners impulse-buy expansions like coffee while new shoppers enter the *Game + All DLC + OST* bundle during seasonal sales.

![Deep Rock Galactic first-person co-op mining shooter combat inside a low-poly blue ice cavern with red Nitra ore and golden plasma beam firing at insectoid enemies](../screenshots/deep_rock_galactic_01.jpg)
*Figure 1: Deep Rock Galactic (Steam app 548430, base PC release) — First-person combat inside a faceted crystalline ice cavern showing a red mineral vein at upper left, a swarm of dark multi-legged insectoid enemies downrange, and an armored dwarven gauntlet wielding a heavy beam weapon with an amber diegetic readout (`kWh`, `BAT`, `37`, `100.0%`). Ghost Ship Games preserves this uncluttered, queue-unified co-op experience by funding six free content seasons through optional \$7.99–\$9.99 cosmetic armor packs and \$14.99 Supporter Upgrade DLCs—proving ethical tip-jar packs thrive when paired with high-trust base-game value.*

### The Expansion Break-Even Rule (Why Bronze/Silver Studios Should Skip Expansions)

Using the Steam net-per-copy waterfall modeled in Section 14.7 (\$19.99 base MSRP → **\$9.27 net/copy** after 20% blended discount/regional pricing, 8% refunds, 10% VAT, and 30% Valve cut; \$9.99 expansion → **\$4.63 net/DLC copy**), consider the **incremental build cost** (`Illustrative Model`):

- **\$7.99 Supporter Pack + OST Launch Bundle** (\$2,500 incremental art/packaging cost, **8% bundled attach** = **+\$0.30 net/base buyer**): breaks even at **~8,435 base buyers** (~**\$134,892** realized gross base revenue)—almost precisely Zukowski's **\$150K Gold threshold**. A standalone \$7.99 cosmetic pack at a conservative **3.0% attach** (+\$0.11/buyer) breaks even at ~22,493 buyers for \$2,500 cost, or ~**4,500–9,000 buyers** if produced in 1–2 days for \$500–\$1,000!
- **\$9.99 Content Expansion** (\$35,000 incremental team cost for 2–3 months of design/art/QA, **14% Diamond-tier attach** = **+\$0.65 net/base buyer**): requires **~53,970 base buyers (~\$863,096 realized gross base revenue, or ~\$1.08M at list MSRP)** *just to recover the expansion's development cost!* Building an expansion for a Bronze (\$8K) or mid-Silver (\$60K) game isn't just modest profit—it actively *loses money* compared to shipping Game #2.

---

## 14.4 Model 3 — Free-to-Play & In-Game Purchases (IAP)

Free-to-play (F2P) removes the upfront purchase wall to maximize top-of-funnel volume, monetizing downstream via **cosmetics**, **battle/season passes** (broad mid-tier conversion at \$4.99–\$9.99/season), **convenience/consumables/energy** (high repeat velocity, risk of pay-to-win backlash), and **gacha/loot boxes** (randomized variable-ratio rewards driving extreme spender skew).

### Conversion Funnel Physics & Pareto Skew

Across F2P mobile and PC titles, **95%–98.5% of installers pay \$0**—healthy payer conversion typically falls between **1.5% and 5.0%** (`Third-Party Estimate`; note AppsFlyer 2026 measures 30-day one-time mobile gaming buyer conversion at **4.95%** in Casino with **3.01%** repeat buyers, versus lower conversion and wider repeat ratios in Casual; [AppsFlyer, 2026](https://www.appsflyer.com/resources/reports/app-marketing-monetization-report/)). Because **ARPU = Conversion Rate × ARPPU**, two distinct IAP architectures emerge:

- **Whale-Skewed Power Economies (Gacha / 4X / Midcore):** Uncapped consumable or randomized pull loops where the top **0.1%–1% of spenders** ("whales") routinely generate **50%–70%+** of total gross revenue. Achieving profitability requires massive player liquidity, constant meta-power creep, dedicated LiveOps economy designers, and aggressive paid UA.
- **Broad-Conversion Cosmetic & Battle Pass Models:** Capped, non-P2W spending (\$9.99 Battle Pass + \$5–\$20 direct skins). Far friendlier to Steam/console sentiment, *but* capping maximum spend per fan dramatically suppresses whale ARPPU—meaning the game requires **dramatically higher concurrent user (CCU) counts** to fund ongoing art pipelines and servers.

### The Lean Indie F2P Burn-Rate Trap (`Illustrative Model`)

Why do 1-to-5-person PC indie teams almost always run out of runway attempting F2P live-service? Put the monthly burn equation on paper:

$$\text{Monthly Break-Even Installs} = \frac{\text{Team Payroll} + \text{LiveOps / Server / Anti-Cheat Overhead}}{\text{Conversion Rate} \times \text{ARPPU}_{\text{gross}} \times (1 - \text{Tax}) \times (1 - \text{Refunds}) \times (1 - \text{Platform Cut})}$$

Plug in lean numbers for a **3-person indie team** earning a modest \$5,000/month loaded cost each (**\$15,000/mo** team payroll) plus **\$5,000/mo** for servers, auth/inventory backend, anti-cheat, customer support, and seasonal cosmetic production (**\$20,000/mo** total burn; `Illustrative Model`), monetizing at **3.0% payer conversion**, **\$15.00 ARPPU** (\$0.45 gross ARPU), 10% VAT, 3% chargebacks/refunds, and a 30% platform cut (**\$0.2750 net/player**):

$$\text{Monthly Break-Even Installs} = \frac{\text{USD }20{,}000}{\text{USD }0.2750} \approx 72{,}727 \text{ new players / month} \quad (872{,}727 \text{ / year})$$

That team must attract **nearly 873,000 *new* players every single year**—without spending a dollar on paid UA—just to stay cash-flow flat! By contrast, that same 3-person team shipping a **\$19.99 Steam Premium** game (\$180,000/yr payroll + \$5,000/yr minimal patch ops = **\$185,000/yr**, netting **\$9.27/copy**) needs **19,959 lifetime buyers**—**43.7× fewer players**—with zero server collapse risk if player counts dip. Worse, F2P multiplayer matchmaking triggers a **cold-start death spiral**: below ~300–500 concurrent players in a region, queue times spike, non-payers quit, whales follow, and the studio dies before its second content season.

### Global Loot-Box & Gacha Regulatory Matrix (2025–2026)

Any indie considering randomized paid monetization ("crates," "card packs," "mystery chests," "gacha pulls") immediately inherits multi-jurisdictional legal, rating, and **platform-liability** obligations ([Promise Legal, May 9, 2026](https://blog.promise.legal/loot-box-laws-game-developers/); [Royal Society Open Science, 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10049760/)):

| Jurisdiction / Body | Legal / Self-Regulatory Mandate | Key Trigger & Penalty / Operational Impact | Status / Effective Date |
| :--- | :--- | :--- | :--- |
| **Belgium** | **Criminal prohibition** on unlicensed paid loot boxes (*Belgian Gambling Act of 1999*). | Fines up to **€800,000** + up to 5 years prison. **`LS v. Apple` (Antwerp Enterprise Court, Jan 16, 2025)** found Apple facilitated illegal gambling by hosting *Top War*, expanding liability to **distribution platforms**! Most studios geo-block Belgium or remove paid randomness. | Active since Apr 2018; platform liability Jan 2025 |
| **Netherlands** | **"Game-Integration Test"** *(EA reversal)*. | KSA's €10M FIFA fine was **overturned Mar 10, 2022** by the Dutch Council of State because packs integrated into gameplay were not standalone games of chance. Risk persists if items are tradeable for real money or standalone wagering. | Active precedent since Mar 2022 (legislative reform monitored) |
| **China** | **Mandatory probability disclosure** (`文市发〔2016〕32号`) + **90-day draw logs**. | Publicly disclose exact per-item/tier odds on official websites/in-game; maintain 90-day auditable transaction logs; cannot offer purely virtual-item cash-out. *(Compliance far higher than Western voluntary codes per [Royal Society Open Science, 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10049760/).)* | Active since May 2017 |
| **South Korea** | **Game Industry Promotion Act Art. 33** mandatory odds disclosure. | Must display probabilities **in-game, on websites, *and* inside advertisements**. Fines up to **KRW 20M (~\$15,000)** per violation; **266 violation findings** logged in initial enforcement window. | Effective Mar 22, 2024 |
| **ESRB (North America) & PEGI (Europe)** | Mandatory ***"In-Game Purchases (Includes Random Items)"*** (ESRB) & ***"Includes Paid Random Items"*** (PEGI) labels. | Required on digital store pages and physical packaging; PEGI introduced additional interactive-risk rating floor changes in **June 2026**—directly hurting kid/family audience reach. | Labels since Apr 2020; PEGI update Jun 2026 |
| **United States (Federal)** | No standalone federal loot-box statute, **but FTC Section 5 dark-pattern enforcement**. | Misleading odds, obscured real-money conversion rates (layered virtual currencies), or manipulative child-directed checkout flows invite FTC civil penalties. | Ongoing enforcement |

**Senior PM Verdict:** For teams under 10 developers, **never put randomized real-money loot boxes in your game.** Direct-purchase cosmetics and Supporter Packs capture fan spending cleanly with zero gambling-compliance overhead.

---

## 14.5 Model 4 — In-Game Advertising (IAA): Formats, Steam's 2025 Ban & Web Portals

Ad-funded monetization swaps player cash for player *attention*, converting non-paying users (95%+ of mobile/web installs) into impression revenue paid by third-party performance marketers.

### Critical Policy Gate: Valve's February 2025 Ban on In-Game Advertising on Steam

Mobile studios frequently ask: *"Why not port our free ad-supported mobile game straight to Steam and leave the rewarded video button inside?"* **Because Valve explicitly prohibits it.**

In **February 2025**, Valve published a dedicated Steamworks documentation page—**[Advertising on Steam](https://partner.steamgames.com/doc/marketing/advertising)**—clarifying and consolidating rules that **ban paid advertising as a business model on Steam** (`Disclosed Actual`, [Game Developer, Feb 10, 2025](https://www.gamedeveloper.com/business/steam-forbids-devs-from-in-game-paid-advertising-charging-for-steam-features)). Specifically, Valve designates **three "Not Supported" practices**:

1. **Forced / Gated Ads:** Developers *"should not utilize paid advertising as a business model in their game, such as requiring players to watch or otherwise engage with advertising in order to play, or gating gameplay behind advertising."*
2. **Rewarded Video Ads:** Developers *"should not use advertising as a way to provide value to players, such as giving a reward for watching or engaging with advertising in their game."* Even optional *"watch a 30-second ad to revive / double coins"* SDKs are **banned on Steam**.
3. **Paid Steam Feature Access:** Developers cannot charge fellow developers fees for inclusion in Steam sale pages, bundles, franchise pages, or store features.

Valve explicitly instructs mobile porters: *"If your game's business model relies on advertising on other platforms, you will need to remove those elements before shipping on Steam."* Permitted substitutes are switching to a **single-purchase paid app** or **F2P with optional microtransactions/DLC** (passive, non-disruptive cross-promotion and organic real-world brand partnerships/product placements remain allowed). Note also that consoles (Nintendo eShop, PlayStation Store, Xbox) impose strict certification barriers and player-backlash risk against mobile ad SDKs—making **IAA effectively exclusive to Mobile (iOS/Android) and HTML5 Web Portals**.

### Mobile Ad Format & Geographic eCPM Comparison (2026)

All eCPM (effective cost per 1,000 impressions) figures below are **`Third-Party Estimate`** industry benchmarks—actual yield fluctuates sharply by ad network mediation (AppLovin MAX, Google AdMob, Unity LevelPlay), seasonality (Q4 holiday spikes vs. Q1 troughs), retention depth, and advertiser demand. For macro calibration, Sensor Tower's 19-country 2025 dataset (**>\$12B ÷ 2.4T impressions**) implies a **global blended all-format average of ~\$5.00 eCPM** ([Playio / Sensor Tower, 2026](https://blog.playio.co/mobile-game-ad-revenue-calculator)).

| Ad Format | Trigger / Player UX | Typical Tier-1 US eCPM *(2026 Est.)* | Tier-3 Geo eCPM *(LatAm / S. Asia)* | Retention / UX Impact | Strategic Role |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Rewarded Video (RV)** | 100% **opt-in** (revive, 2× gold, hint, energy refill; up to 30–60s non-skippable). | **\$10 – \$25** *(Tenjin 2026 US avg: **\$16.49 Android / \$19.63 iOS**; AppAgent: \$13–\$20 / \$17–\$22)* | **\$1.00 – \$3.00** *(Android; ~5–10× Tier-1 drop)* | **Neutral to positive** when rewards feel fair; often boosts session length. | Core ad backbone for midcore, hybrid-casual, and ethical mobile indies (51.8% of midcore ad rev per TopOn H1 2025). |
| **Interstitial (Video / Playable)** | **Forced** full-screen break between levels/runs (skippable after ~5s). | **\$5 – \$15** *(typical mid-band **\$6 – \$14**)* | **\$0.40 – \$1.50** | **High churn driver** if shown in Session 1 or every <90s; fuels "Remove Ads" IAPs. | Primary workhorse of hypercasual/puzzle (44.3% of casual ad rev on 29.3% of impressions per TopOn). |
| **Banner / MREC** | Persistent small strip anchored at screen edge. | **\$0.50 – \$2.00** | **\$0.07 – \$0.30** | Low direct churn, but cheapens visual polish and invites accidental mis-taps. | High impression volume (37.0% of casual impressions) but tiny revenue (**6.5%** share per TopOn). |
| **Offerwalls** | Opt-in task menu ("play Game X to Level 10 for 500 gems"). | High effective eCPM (\$25–\$100+ equiv. on CPA completion) | Moderate/low fill | Can cannibalize small IAP spenders if poorly calibrated; iOS App Store scrutiny on incentivized installs. | Specialized late-stage add-on for deep midcore/F2P economies. |
| **Intrinsic In-World Ads** | Non-blocking billboards/jerseys rendered *inside* 3D environments. | **\$1 – \$4** *(viewability-weighted, low fill)* | Sub-\$0.50 | Zero interruption—preserves immersion, best fit for racing/sports/open-world sims. | Supplemental brand awareness layer; rarely funds a game solo. |

*(Sources: [Tenjin Ad Monetization Benchmark Report 2026](https://tenjin.com/blog/ad-mon-gaming-2026/); [ProGamesPoint / Tenjin, Jul 2026](https://www.progamespoint.com/blog/rewarded-ads-vs-interstitials-ecpm-2026); [AppAgent, 2026](https://appagent.com/blog/mobile-game-ad-monetization/); [Adjump, 2026](https://adjump.io/blog/ecpm-in-mobile-games-complete-guide); [Playio / TopOn H1 2025](https://blog.playio.co/mobile-game-ad-revenue-calculator).)*

**The ATT / IDFA Privacy Cliff:** Since Apple introduced App Tracking Transparency (ATT) in 2021, only **39% of iOS gaming users opted in** to IDFA tracking as of **Q1 2026** (up slightly from 38% a year earlier, per Adjust data cited by [SuperScale, Dec 14, 2026](https://superscale.com/mobile-game-monetization-strategies)). That loss of user-level targeting forced ad networks onto aggregate SKAdNetwork / AdAttributionKit modeling and pushed **global CPIs up ~30% YoY**, compressing margins for small studios buying ad-arbitrage traffic. On Android, by contrast, **Google retired its Privacy Sandbox initiative in October 2025** without deprecating the GAID identifier—preserving higher deterministic targeting fidelity on Android while keeping overall ad stacks concentrated in AppLovin MAX and Google AdMob (**65%** combined share).

### HTML5 Web Portals: A Viable Zero-SDK Indie Ad Channel

For 1–2 person studios building crisp, instant-load 2D/3D casual or arcade games, **HTML5 web portals** offer an overlooked ad-monetized middle ground without mobile UA bills or app-store review delays:

- **`Poki`:** Published web-exclusive terms pay developers **50% of ad revenue on Poki-brought traffic** and **100% on self-brought players**, with portal teams handling ad ops, QA, and discovery ([Cinevva, 2026](https://app.cinevva.com/guides/web-game-monetization); [Poki State of Web Gaming, 2026](https://poki.com/blog/state-of-web-gaming-report-2026)).
- **`CrazyGames`:** **50M+ monthly users**; its published 2026 GameMaker jam terms confirm **60% of ad revenue** and **70% of IAP revenue** (invite-only Xsolla web integration for top performers), with monthly payouts above €100—well above legacy syndicators like GameDistribution (33%) ([Cinevva, 2026](https://app.cinevva.com/guides/web-game-monetization)).

---

## 14.6 Model 5 — Hybrid Monetization ("Hybrid-Casual" & Free-to-Try)

Between pure upfront premium and pure ad-spam lies **hybrid monetization**—layering **ads, bridge IAPs, and meta-layer purchases** so every player segment contributes proportional to their willingness to pay *and* tolerance for friction:

1. **Pure Ad-Funded Non-Payers (95%+ of audience):** Watch rewarded videos (and, in casual/puzzle titles, capped interstitials), monetizing attention immediately. Remember AppsFlyer 2026's crucial timing finding: **89% of Day 60 IAA revenue lands by Day 7** (**57% on Day 1** overall; **63% on Day 1** in hypercasual!), versus **60%** for IAP and **52%** for subscriptions ([AppsFlyer, 2026](https://www.appsflyer.com/resources/reports/app-marketing-monetization-report/)). Ads convert impatient Day-1 churn into *something* rather than zero.
2. **The "Remove Ads" Bridge IAP (\$2.99–\$6.99):** Converts ad-annoyed casual players into first-time buyers—breaking the psychological payment barrier while permanently replacing interstitials with clean play (optional rewarded buttons can remain).
3. **Meta-Layer Progression / Cosmetics / DLC:** Adding light meta-progression (base upgrades, heroes, seasonal events, battle passes) lifted top-25 **hybrid-casual Day-7 retention to 15.5%**—beating both pure casual (**14.8%**) and hypercasual (**13%**), though still trailing midcore (**21%**; Sensor Tower *State of Mobile 2026* cited by [SuperScale, Dec 14, 2026](https://superscale.com/mobile-game-monetization-strategies)).

Two standout **indie-aligned hybrid case studies** show how to execute hybrid monetization *without* dark patterns:

- ***Vampire Survivors* (Mobile — Free + Opt-In Rewarded Video + Paid DLC):** Finding no mobile porting partner willing to avoid predatory economies, Poncle ported the game in-house as **completely free with zero forced interstitials and zero energy timers** ([PC Gamer, 2023](https://www.pcgamer.com/vampire-survivors-studio-says-it-couldnt-find-a-non-predatory-mobile-developer-so-it-did-the-job-itself/)). Players can watch an **optional** rewarded video once per run to revive or earn bonus gold (and can even *disable ad prompts in settings*), while paying PC-parity prices (\$1.99–\$3.99) for major content DLCs—generating an estimated **\$2.3M in mobile store IAP alone** on top of ad yield (`Third-Party Estimate`, [Mobilegamer.biz, 2026](https://mobilegamer.biz/the-indie-games-quietly-making-millions-on-mobile/)).
- ***Bloons TD 6* (Low-Price Premium + Non-Mandatory IAP + Subscription Licensing):** Originally a Flash browser franchise, Ninja Kiwi shipped *Bloons TD 6* at **\$4.99 mobile (now \$6.99)** and **\$9.99 Steam (now \$13.99)**, scaling to **Xbox/PlayStation (\$29.99)**, **Nintendo Switch (June 18, 2026)**, ***Bloons TD 6+* (Apple Arcade)**, and ***Bloons TD 6 Netflix*** ([Wikipedia — Bloons TD 6](https://en.wikipedia.org/wiki/Bloons_TD_6)). Every core tower, map, and 8+ years of free content updates remain unlockable through play—while an optional shop sells Monkey Money, Insta-Monkeys, Double Cash mode, and cosmetics to time-constrained players, supporting a thriving Steam concurrent base of 10,000+ average players and eight years of live updates without ads or FOMO walls. *(Note: On PC/Steam, this hybrid works because **there are zero ads** and competitive CHIMPS mode disables purchased powers entirely, keeping community trust intact.)*

![Bloons TD 6 colorful volcanic gorge tower defense map on Round 63 with metallic lead bloons, breaching orca, hooded arcane hero Corvus, and clean right-hand tower grid](../screenshots/bloons_td_6_01.jpg)
*Figure 2: Bloons TD 6 (Steam app 960090, PC edition) — Round 63 playfield showing 150 lives (+25 shield), \$12,631 in-match currency (not real money), metallic Lead Bloons and red Bloons encircling a central pool occupied by an orca and warship, the hooded hero Corvus casting green arcane runes above, and a clean right-hand tower sidebar with bottom-right fast-forward and yellow power buttons. Notably absent are banners, interstitials, or aggressive store pop-ups—illustrating Ninja Kiwi's low-price premium plus optional convenience/cosmetic hybrid model across Steam, mobile, Apple Arcade, and Netflix.*

**Free-to-Try (Full Unlock IAP):** A fourth ethical mobile pattern—letting players download Chapter 1 free and unlock the full game with a single **\$4.99–\$9.99 one-time IAP**—solves mobile's try-before-you-buy friction while avoiding F2P grind design. Conversion rates typically hover around **3%–8% of installs**, meaning it works best when paired with Apple App Store featuring or existing IP awareness; otherwise, low install velocity can leave revenue below a modest upfront price.

---

## 14.7 Choosing a Model & Worked Unit-Economics Comparison (\$100,000 Net Target)

Before comparing numbers, use this decision tree to eliminate structurally invalid monetization models for a **1-to-5-person indie studio**:

```mermaid
flowchart TD
    Start["Studio Project: 1 to 5 Devs"] --> Plat{"Primary Launch Platform?"}
    Plat -->|"PC / Steam / Console"| LoopPC{"Expected Core Session & Scope?"}
    LoopPC -->|"Finite or High-Replay Single-Player / Co-op"| Prem["Upfront Premium: USD 9.99 to 29.99"]
    Prem --> LaunchDLC["Day-1 OST + Supporter Pack Bundle"]
    LaunchDLC --> TierGate{"Projected Base Gross > USD 150K?"}
    TierGate -->|"No (< USD 150K)"| NextGame["Move to Game #2; Skip Expansion"]
    TierGate -->|"Yes (USD 150K to 1M+)"| ExpDLC["Scope Paid Content Expansion"]

    LoopPC -->|"Massive Viral F2P Co-op / Competitive"| F2PWarn{"Paid UA / Seed Capital > USD 500K?"}
    F2PWarn -->|"No"| PivotPrem["Pivot to Low-Price Premium (USD 4.99 to 9.99)"]
    F2PWarn -->|"Yes"| F2PPC["F2P Cosmetic + Battle Pass (No Loot Boxes, Zero Ads on Steam)"]

    Plat -->|"Mobile (iOS / Android)"| Brand{"Existing PC Hit / IP Recognition?"}
    Brand -->|"Yes (Brand Search Intent)"| MobPrem["Paid Premium Port (USD 4.99 to 9.99) + Apple Arcade Pitch"]
    Brand -->|"No (Cold Mobile Launch)"| SessionMob{"Core Retention & UA Budget?"}
    SessionMob -->|"Short Arcade Loop / Low Retention"| HybAds["Hybrid-Casual: Rewarded Video + Remove Ads + Meta IAP"]
    SessionMob -->|"Deep Progression + UA Capital"| MobF2P["F2P IAP + LiveOps + App2Web D2C Webshop (> USD 1M/yr)"]

    Plat -->|"HTML5 Web (Instant Play)"| WebPort["Poki (50%/100%) or CrazyGames (60% Ads / 70% IAP)"]
```

### Worked Unit-Economics Comparison Table: Netting **\$100,000** (`Illustrative Model`)

To make the trade-offs visceral, consider a **3-person indie team** targeting **\$100,000 in net operating contribution** (after platform fees, VAT/sales tax, refunds/chargebacks, and incremental 12-month monetization/live-ops overhead—*before* founder salaries, income tax, and paid user acquisition costs). Every calculation below was verified programmatically.

| Model Configuration *(Illustrative Model)* | Gross Revenue / User *(Blended)* | Net Contribution / User *(Post-Cut/Tax/Ref)* | 12-Mo. LiveOps / Add-On Overhead | **Players / Installs Needed** *(Net \$100K)* | Gross Store Rev. Generated | Key Operational Volume / Reality Check |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **A. \$19.99 Steam Premium** *(baseline)* | \$15.99 *(20% avg. disc./PPP)* | **\$9.27** *(×0.92 ref, ×0.90 VAT, ×0.70 Valve)* | **\$5,000** *(minimal patch/QA)* | **11,328 buyers** | **\$181,159** | Lowest audience requirement; ~400 Steam reviews @ 28× Boxleiter. Zero server upkeep. |
| **B. \$19.99 + \$7.99 Supporter Pack/OST** *(8% bundle attach)* | \$16.50 *(+\$0.51/buyer)* | **\$9.57** *(+\$0.30/buyer net)* | **\$7,500** *(+\$2.5K pack/OST art)* | **11,238 buyers** | **\$185,473** | Clears +\$2.5K overhead at ~8,435 buyers; pure upside on **launch bundle** traffic! |
| **B2. \$19.99 + \$9.99 Content Expansion** *(14% attach)* | \$17.11 *(+\$1.12/buyer)* | **\$9.92** *(+\$0.65/buyer net)* | **\$35,000** *(+\$30K dev cost)* | **13,612 buyers** *(higher!)* | **\$232,913** | **Expansion trap at small scale**: needs **2,284 *more* buyers** than plain Premium! Only beats Model A above **53,970 buyers** (~**\$863K** realized gross base). |
| **C. F2P Cosmetic IAP** *(3% conv., \$15 ARPPU, 30% cut)* | \$0.45 *(ARPU)* | **\$0.2750** *(×0.97 ref, ×0.90 VAT, ×0.70 cut)* | **\$60,000** *(servers, anti-cheat, skins)* | **581,829 players** | **\$261,823** | Requires **17,455 paying customers** (more payers than Model A's *entire* buyer count!). |
| **C2. F2P Cosmetic IAP** *(Mobile 15% Small Biz Prog.)* | \$0.45 *(ARPU)* | **\$0.3339** *(×0.97 ref, ×0.90 VAT, ×0.85 SBP)* | **\$60,000** *(same Lean LiveOps)* | **479,153 players** | **\$215,619** | Saves **102,676 installs** vs. 30% cut—still needs **42× more users** than Steam Premium! |
| **D. Mobile Rewarded Video Ads** *(14 imps @ \$8 blended eCPM)* | \$0.1120 *(net of network)* | **\$0.1120** *(no 30% store fee)* | **\$18,000** *(SDKs, mediation, creatives)* | **1,053,571 installs** | **\$118,000** | Demands **14.75 million** completed rewarded video views! *(At \$0.08 LTV, jumps to 1.48M installs!)* |
| **E. Hybrid-Casual Mobile** *(20 RV + 16 INT + 2% \$4.99 RmAds + 1.5% \$12 IAP)* | \$0.5182 *(blended IAA+IAP)* | **\$0.4460** *(15% SBP on IAP)* | **\$32,000** *(events, mediation, meta)* | **295,947 installs** | **\$153,360** | Needs **10.56M ad views**, **5,919 RmAds buyers**, and **4,439 meta IAP buyers**. Cuts install target **72% vs. RV-only**! |

*(Assumptions check: Model D uses a realistic global blend of Tier-1 \$16–\$20 and Tier-2/3 \$1.50–\$4.00 RV eCPMs yielding **\$8.00 blended eCPM**, right inside \$0.08–\$0.14 LTV/install. Model E adjusts interstitial impressions downward by 2% for the 2% Remove-Ads cohort: `(20/1,000 × $8.00) + (0.98 × 16/1,000 × $5.00) = $0.2384 IAA; + $0.2076 net IAP = $0.4460/install`. None of Models C–E include paid UA spend—adding even a modest \$0.80 blended CPI instantly renders F2P/IAA **cash-flow negative** unless LTV exceeds CPI!)*

Because the required audience spans **nearly two full orders of magnitude**—from **11.2K** buyers to **1.05M** installs—plotting on a linear axis squashes Steam bars into an unreadable 1% sliver. The chart below uses a **base-10 logarithmic y-axis (`log10` of users needed)**, with exact player counts embedded directly in each category label:

```mermaid
xychart-beta
    title "Log10 Players/Installs Required to Net USD 100,000 (Illustrative Model)"
    x-axis ["Prem+DLC (11.2K)", "Premium (11.3K)", "Hybrid (296K)", "F2P 15% (479K)", "F2P 30% (582K)", "RV Ads (1.05M)"]
    y-axis "log10(Users) [4 = 10K, 5 = 100K, 6 = 1M]" 3.0 --> 6.5
    bar [4.05, 4.05, 5.47, 5.68, 5.76, 6.02]
```

The takeaway is stark: **every step away from upfront premium multiplies your top-of-funnel acquisition burden by 26× to 94×**. An indie team choosing F2P or ad monetization is not choosing a "better" revenue model—it is choosing an entirely different *distribution problem* that requires millions of installs per dollar of profit.

---

## 14.8 Direct-to-Consumer (D2C) Webshops, App2Web Steering & Legal Landscape (2025–2026)

Until 2025, mobile publishers running Direct-to-Consumer (D2C) web shops could not link or advertise lower web prices inside their iOS apps without forfeiting 27%–30% commissions. Between April 2025 and late 2026, two landmark regulatory shocks cracked open **App2Web steering**—rewriting unit economics for mid-to-large mobile studios while creating nuanced trade-offs for indies.

### 1. United States: *Epic Games v. Apple* (2025–2026 Litigation Status)

- **April 30, 2025 (`Disclosed Actual`):** U.S. District Judge Yvonne Gonzalez Rogers held Apple in **civil contempt** (and referred the matter for possible criminal contempt investigation) for willfully violating her 2021 anti-steering injunction by imposing a **27% commission** on external web purchases alongside intimidating warning screens and restrictive design bans ([PPC Land, Nov 28, 2026](https://ppc.land/32-states-and-dc-tell-supreme-court-apple-broke-its-app-store-court-order/)).
- **May 1, 2025:** Apple updated U.S. App Store guidelines to permit external-purchase links, buttons, and calls to action with **no entitlement and 0% commission**—and restored *Fortnite* to the U.S. App Store on May 20, 2025.
- **December 11, 2025 (Ninth Circuit):** Upheld the contempt finding in relevant part **but vacated Judge Rogers' outright permanent 0% commission ban**, instructing the district court to determine a "reasonable commission" tied to demonstrable coordination costs. Rehearing was denied **March 30, 2026**.
- **Late 2026 Supreme Court Status:** The Supreme Court denied Apple's stay request in May 2026—so **0% commission on US external-link sales remains active as of late 2026**—while granting certiorari solely on the contempt ruling in **`Apple Inc. v. Epic Games, Inc., No. 25-1311`**, with 32 states plus D.C. filing an amicus brief backing Epic on November 20, 2026 and **oral arguments set for January 11, 2027** ([PPC Land, Nov 28, 2026](https://ppc.land/32-states-and-dc-tell-supreme-court-apple-broke-its-app-store-court-order/)).

*Practical PM guidance:* Ship U.S. external-payment links while 0% holds, **but architect your billing backend and analytics so you can absorb a future court-set percentage fee** (likely single-digit to low-double-digit) without rewriting client code.

### 2. European Union: Digital Markets Act (DMA) Fines & June 2025 Terms

- **April 23, 2025 (`Disclosed Actual`):** The European Commission issued its **first DMA non-compliance fines**, penalizing **Apple €500 million** (alongside €200 million on Meta) for breaching anti-steering rules ([European Commission, Apr 23, 2025](https://digital-markets-act.ec.europa.eu/commission-finds-apple-and-meta-breach-digital-markets-act-2025-04-23_en)).
- **June 2025 Apple EU Update (`Disclosed Actual` via RevenueCat):** Apple consolidated link-outs, web-views, and alternative payments into a single *"communication and promotion of offers"* entitlement—**replacing its controversial €0.50 per-install Core Technology Fee (CTF) with a percentage-based 5% Core Technology Commission (CTC) by January 2026** ([RevenueCat, Jun 27, 2025](https://www.revenuecat.com/blog/growth/apple-eu-dma-update-june-2025)):
  - **Standard Developers (non-Small Business Program):** 2% initial acquisition (first 6 mos) + **13%** full Store Services (**5%** without Tier-2 services like discovery, ratings, auto-updates) + **5% CTC** = **20% total Apple fee** (or **12%** without Tier-2 services), *plus* payment processing on top—and apps **cannot mix standard IAP and alternative billing** in the same EU binary.
  - **Small Business Program (SBP, <\$1M/yr net):** 0% initial acquisition + 10% Store Services (or 5% stripped) + 5% CTC = **15% total Apple fee** (or **10%** stripped), *plus* payment processing! **Verdict:** Because standard Apple SBP IAP is an all-in **15%**, opting into EU link-outs actually *increases* total effective cost once Stripe/MoR fees (~3%–8%) and checkout drop-off are factored in.

```mermaid
flowchart LR
    Buy["Mobile Player Initiates Purchase"] --> Geo{"Storefront Region & Revenue Tier?"}
    Geo -->|"iOS US (All Tiers, Late 2026)"| USLink["External Webshop Link: 0% Apple Fee (Pending Rate Reset)"]
    USLink --> MoRUS["Merchant of Record: Xsolla / Paddle / FastSpring (5% to 10%)"]
    Geo -->|"iOS EU / EEA"| EUSize{"Apple Small Business (< USD 1M/yr)?"}
    EUSize -->|"Yes (SBP)"| EUIAP["Keep Standard Apple IAP (15% All-In; Retains Discovery)"]
    EUSize -->|"No (> USD 1M/yr)"| EUDMA["EU Offer Entitlement: 12% to 20% + Payment Fees (No IAP Mix)"]
    Geo -->|"PC / Direct Web Buyers"| SteamKey["0% Valve Cut via Direct Steam Key Widget (Parity Rules Apply)"]
```

### D2C Webshop & Merchant of Record (MoR) Vendor Economics

Operating a global webshop requires handling VAT/GST/sales tax registration in 100+ jurisdictions, fraud/chargebacks, and local payment rails (Pix, Boleto, Alipay, KakaoPay). Most game studios outsource that burden to a **Merchant of Record (MoR)** rather than building raw Stripe pipelines:

| Vendor / Rail | Primary Game-Industry Focus | Reported Fee Structure | MoR Tax / Chargeback Handling? | Source |
| :--- | :--- | :--- | :--- | :--- |
| **`Xsolla Web Shop`** | 800+ mobile D2C web shops; 700+ local payment rails, loyalty & catalog sync. | **5% + channel processing fees** *(~8% effective on \$9.99 card basket)* | Yes (Full MoR) | [Xsolla Newsroom, Aug 2026](https://xsolla.com/newsroom/xsolla-web-shop-becomes-a-complete-d2-c-ecosystem-for-mobile-games); [Xsolla Blog](https://xsolla.com/blog/grow-revenue-by-40-with-xsolla-web-shop-for-mobile-games) |
| **`Stash`** | Mobile-focused D2C webshop & player-loyalty launcher. | **~10%** commission *(third-party reported; verify custom quote)* | Yes (Full MoR) | [Fungies Vendor Comparison, Dec 2024](https://fungies.io/xsolla-alternatives/) |
| **`Paddle`** | Digital software/SaaS MoR (also used for web subscriptions/keys). | **5% + \$0.50** per transaction | Yes (Full MoR) | [Fungies Vendor Comparison, Dec 2024](https://fungies.io/xsolla-alternatives/) |
| **`Fungies`** | Indie-oriented no-code game webstore builder. | **5% + \$0.50** per transaction | Yes (Full MoR) | [Fungies Vendor Comparison, Dec 2024](https://fungies.io/xsolla-alternatives/) |
| **`FastSpring`** | Enterprise-grade D2C billing & embedded web checkouts. | Custom volume pricing *(contact sales)* | Yes (Full MoR) | [Fungies Vendor Comparison, Dec 2024](https://fungies.io/xsolla-alternatives/) |
| **`Stripe`** *(Non-MoR baseline)* | Raw developer-operated card checkout (135+ currencies). | **2.9% + \$0.30** domestic *(+FX/cross-border fees)* | **No** *(studio files global VAT/GST itself)* | [Fungies Vendor Comparison, Dec 2024](https://fungies.io/xsolla-alternatives/) |

**Worked D2C Savings Math (`Illustrative Model`, \$500,000 ex-VAT US iOS IAP at \$9.99 Avg. Basket = 50,050 Orders):**
- **Standard iOS 30% Cut:** \$150,000 fee → **\$350,000 net**.
- **Xsolla D2C (5% + \$0.30 processing):** \$25,000 + \$15,015 = \$40,015 fee (**8.0%**) → **\$459,985 net** (**+\$109,985** delta at 100% migration). At a realistic **40% player shift** to the webshop (offering 5%–10% bonus gems), annual savings = **+\$43,994/year**—meaningfully paying back webshop setup within months!
- **Apple Small Business Program (15% Cut):** \$75,000 fee → **\$425,000 net**. Moving 40% of orders to Xsolla saves only **+\$13,994/year**—rarely justifying engineering upkeep, player auth linking, and checkout-funnel drop-off for a 3-person studio under \$1M/year!

---

## 14.9 Ancillary & Secondary Revenue Streams

Once a core game achieves organic traction (**Silver/Gold+ tiers**), small teams can stack high-margin, low-risk secondary streams onto existing IP and community goodwill:

1. **0%-Valve-Cut Direct Steam Key Sales (`itch.io` / Own Site / Humble Store):** Under official **[Steamworks Steam Keys Documentation](https://partner.steamgames.com/doc/features/keys)** (`Disclosed Actual`), Steam Keys are a **free service carrying 0% Valve revenue share**. Selling keys directly through your own site or **`itch.io`** (default **10%** adjustable platform share before payment fees; [Cinevva, 2026](https://app.cinevva.com/guides/web-game-monetization)) nets **~85%–92%** instead of 70%! Two hard guardrails apply: **(a)** new games start capped at **5,000 Default Release keys** (case-by-case review above) and **2,500 Release State Override (beta) keys** (never sold); **(b)** **Price-Parity Rule**—you cannot give Steam customers a worse deal over time than third-party key buyers, and Valve can deny excess key batches if Steam sales fall far behind key volume. Never treat keys as a way to bypass Steam entirely—use them for loyal newsletters, crowdfunding fulfillment (30-day time-limited campaigns only), and trusted retail partners.
2. **Platform Subscriptions & Curated Charity Bundles:** As detailed in Chapter 13, upfront licensing deals (Xbox Game Pass, Apple Arcade, Netflix Games) trade long-tail unit sales for guaranteed cashflow—ideal risk-hedging for *Bloons TD 6+* or *Stardew Valley* secondary builds. Late in a game's lifecycle (18–36+ months post-launch), curated bundles like **[Humble Choice](https://www.humblebundle.com/)** (monthly PC subscription where 5% supports charity and members get up to 20% off store items) and **`Fanatical`** ([GamerScout, Jun 2026](https://www.gamerscout.io/blog/fanatical-vs-humble-bundle-which-wins)) convert exhausted audiences into lump-sum buyouts or revenue-share checks plus fresh word-of-mouth/DLC upsells. *Caveat:* Watch out for **key leakage** onto grey-market resellers (`G2A`/`Kinguin`) depressing your floor price—never enter a flat-fee bundle until full-price organic sales have decayed.
3. **Boutique Physical Collector Editions:** Once an indie clears ~25K–100K+ units with rabid visual fans (Switch/PS5 especially), specialist partners—**`Fangamer`** ([Fangamer](https://www.fangamer.com/collections/plushes)), **`iam8bit`**, and **`Limited Run Games`** ([Online Tech Tips Overview](https://www.online-tech-tips.com/5-sites-to-find-limited-special-edition-video-games-for-sale/))—handle vinyl OST pressings, physical cartridges, manuals, and collector boxes via open pre-order windows or stocked retail runs, eliminating warehouse/inventory risk for the studio. Expect **5–9 month manufacturing lead times** and modest per-unit royalty checks that shine mostly as *community prestige and PR beats*.
4. **Zero-Inventory Crowdfunded Plushies (`Makeship`):** For games with an iconic mascot or creature (*Animal Well*, *Hollow Knight*-adjacent, cozy/horror viral hits), **[Makeship](https://www.makeship.com/creators)** removes upfront manufacturing capital entirely: fans pre-order during a **21-day campaign**, and production triggers only if the campaign hits **200+ unique pledges** (`Disclosed Actual`). Across 3,000+ creator/brand partners and 4M+ products launched, Makeship reports **\$40M+ in creator payouts**, averaging **15 days** to pay out after campaign close ([Makeship Creators](https://www.makeship.com/creators)). Treat plushies as high-margin **fandom amplifiers and free social-media beats**—typical indie campaigns yield \$1,000–\$15,000+ net without touching a single box of inventory.

---

## 14.10 Key Commercial Takeaways & Monetization Readiness Checklist

Before locking your monetization architecture (ideally **before vertical slice**, never two weeks before launch), audit your plan against seven non-negotiable gates:

1. **Match Architecture to Platform First:** If PC/Steam is primary and your team is 1–5 developers, default to **upfront premium (\$9.99–\$29.99)**; never ship forced interstitials or rewarded video SDKs inside a Steam build (prohibited since Valve's February 2025 policy page).
2. **Ship Day-1 Low-Cost DLC Inside a Bundle:** Package a **Digital Soundtrack** (~2.8% median attach) and a cosmetic **Supporter Pack** (~2.3%–3.4% attach; *"an \$11,000 gold texture"*) in a Day-1 Complete-The-Set bundle—never split multiplayer queues or gate base-game balance.
3. **Gate Content Expansions Strictly Behind Base-Game Demand:** Only greenlight a \$30K–\$50K+ expansion once your base game tracks past **\$150K gross (Gold Tier)**—and remember a \$35K expansion at 14% attach takes **~54K base buyers** to break even on incremental cost alone.
4. **Do Not Build F2P Live-Service Without Liquidity Capital:** If you cannot credibly fund **70K+ *new* monthly installs** (or \$500K+ paid UA/runway) *plus* servers, anti-cheat, and seasonal content, convert to low-price premium or co-op buy-to-play.
5. **Eliminate Loot Boxes & Dark Patterns Early:** Belgium's criminal ban (including 2025 App Store platform liability), South Korea's ad-level probability disclosures, China's 90-day logs, and June 2026 PEGI floors punish randomized paid drops far beyond what an indie can afford to litigate.
6. **Respect Small Business Program Math on App2Web:** For mobile studios **above \$1M/yr**, US external-link webshops (0% Apple fee pending court-set reset; **Xsolla / Paddle / FastSpring**) save **\$40K–\$100K+ per \$500K** of gross IAP. Under \$1M/yr (15% SBP), standard IAP usually wins in both margin *and* App Store discovery.
7. **Stack Secondary Streams *After* Product-Market Fit:** Direct Steam Key widgets (0% Valve cut), *Makeship* 200-unit plushies, boutique vinyl/physical editions (*Fangamer*, *iam8bit*, *Limited Run Games*), and end-of-life *Humble Choice*/*Fanatical* bundles multiply the earnings of hits—they never rescue a miss.

---

## References

- [Adjump — Mobile Game eCPM Benchmarks: Tier 1 to Tier 3 (2026)](https://adjump.io/blog/ecpm-in-mobile-games-complete-guide)
- [Alinea Analytics — Steam's Discoverability Crisis (Dec 1, 2026)](https://alineaanalytics.substack.com/p/steams-discoverability-crisis)
- [App2top — Alinea Analytics: Steam's Revenue for 2026 Reached \$15 Billion (Sep 4, 2026)](https://app2top.com/news/alinea-analytics-steams-revenue-for-2026-reached-15-billion-296680.html)
- [AppAgent — Mobile Game Ad Monetization: Formats That Boost Revenue (2026)](https://appagent.com/blog/mobile-game-ad-monetization/)
- [AppMagic — PC Games to Mobile: to Port or Not to Port? (Apr 16, 2026)](https://appmagic.rocks/blog/pc-games-to-mobile)
- [AppsFlyer — The State of App Monetization: 2026 Edition](https://www.appsflyer.com/resources/reports/app-marketing-monetization-report/)
- [Cinevva — Web Game Monetization: What the Data Actually Says (Jul 17, 2026)](https://app.cinevva.com/guides/web-game-monetization)
- [European Commission — Commission Finds Apple and Meta in Breach of the Digital Markets Act (Apr 23, 2025)](https://digital-markets-act.ec.europa.eu/commission-finds-apple-and-meta-breach-digital-markets-act-2025-04-23_en)
- [Fangamer — Official Plush & Indie Collector Merchandise](https://www.fangamer.com/collections/plushes)
- [Fungies.io — Xsolla Alternatives: 11 Best Payment Providers (Dec 18, 2024)](https://fungies.io/xsolla-alternatives/)
- [Game Developer — Valve Reminds Devs They Can't Use In-Game Paid Advertising on Steam (Feb 10, 2025)](https://www.gamedeveloper.com/business/steam-forbids-devs-from-in-game-paid-advertising-charging-for-steam-features)
- [GameDiscoverCo — The Surprising Way That Paid DLC Works (Jul 13, 2020)](https://newsletter.gamediscover.co/p/the-surprising-way-that-paid-dlc)
- [Game Informer — Vampire Survivors' Contra DLC Impressions (May 10, 2024)](https://gameinformer.com/impressions/2024/05/10/vampire-survivors-contra-dlc-shows-one-of-gamings-best-values-still-has)
- [GamerScout — Fanatical vs Humble Bundle: Which Saves More? (Jun 11, 2026)](https://www.gamerscout.io/blog/fanatical-vs-humble-bundle-which-wins)
- [GamesIndustry.biz — Premium Mobile Games Are Back, With Releases Up 77% in 2025 (Jul 8, 2026)](https://www.gamesindustry.biz/premium-mobile-games-are-back-with-releases-up-77-in-2025)
- [GamesRadar+ — "That is an \$11,000 gold texture": Steam Researcher Says Supporter Packs Make Free Money (Mar 31, 2026)](https://www.gamesradar.com/games/that-is-an-usd11-000-gold-texture-steam-researcher-says-supporter-packs-make-a-lot-of-free-money-because-pc-gamers-love-to-spend-on-their-favorite-games/)
- [Game World Observer — In 2025, Mobile Game Advertising Revenue Exceeded \$12 Billion (Jul 6, 2026)](https://gameworldobserver.com/2026/07/06/in-2025-mobile-game-advertising-revenue-exceeded-12-billion-analytics)
- [How To Market A Game — Benchmark: How Much Money Can You Make From DLC? (Mar 3, 2026)](https://howtomarketagame.com/2026/03/03/benchmark-how-much-money-can-you-make-from-dlc/)
- [Humble Bundle — Official Storefront & Humble Choice](https://www.humblebundle.com/)
- [Makeship — Custom Creator Merch & Zero-Inventory Crowdfunding](https://www.makeship.com/creators)
- [Mobilegamer.biz — The Indie Games Quietly Making Millions on Mobile (Dec 2, 2026)](https://mobilegamer.biz/the-indie-games-quietly-making-millions-on-mobile/)
- [Online Tech Tips — 5 Sites To Find Limited & Special Edition Video Games For Sale](https://www.online-tech-tips.com/5-sites-to-find-limited-special-edition-video-games-for-sale/)
- [PC Gamer — Vampire Survivors Studio Couldn't Find a 'Non-Predatory' Mobile Developer (Jan 4, 2023)](https://www.pcgamer.com/vampire-survivors-studio-says-it-couldnt-find-a-non-predatory-mobile-developer-so-it-did-the-job-itself/)
- [PC Gamer — After a Record-Breaking September, Steam's Yearly Revenue Will Blow Past \$20B (Oct 1, 2026)](https://www.pcgamer.com/software/platforms/after-a-record-breaking-september-its-safe-to-say-steams-yearly-revenue-will-blow-past-usd20b-for-the-first-time/)
- [Playio Blog — How Much Will Your Game Earn From Ads? Mobile Ad Revenue Inputs (2026)](https://blog.playio.co/mobile-game-ad-revenue-calculator)
- [Poki — The 2026 State of Web Gaming: Developer & Player Study (Jun 25, 2026)](https://poki.com/blog/state-of-web-gaming-report-2026)
- [PPC Land — 32 States and DC Tell Supreme Court Apple Broke Its App Store Order (Nov 28, 2026)](https://ppc.land/32-states-and-dc-tell-supreme-court-apple-broke-its-app-store-court-order/)
- [ProGamesPoint — Rewarded Ads vs Interstitials: 2026 eCPM Benchmarks (Jul 13, 2026)](https://www.progamespoint.com/blog/rewarded-ads-vs-interstitials-ecpm-2026)
- [Promise Legal — Loot Box Laws by Jurisdiction: What Game Studios Must Know (May 9, 2026)](https://blog.promise.legal/loot-box-laws-game-developers/)
- [RevenueCat — Apple's June 2025 EU Update: One Entitlement, Three Fees, and CTF's 2026 Sunset (Jun 27, 2025)](https://www.revenuecat.com/blog/growth/apple-eu-dma-update-june-2025)
- [Royal Society Open Science (PMC) — Unsatisfactory Compliance with ESRB, PEGI & IARC Loot Box Labels (Mar 29, 2023)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10049760/)
- [Sensor Tower — Gaming Deep Dive: Ad Monetization Report (2026)](https://sensortower.com/report/gaming-deep-dive-ad-monetization)
- [Sensor Tower — H1 2026 Gaming Digital Market Index (2026)](https://sensortower.com/report/h1-2026-gaming-digital-market-index)
- [Steam — Deep Rock Galactic Store Page (Ghost Ship Games)](https://store.steampowered.com/app/548430/Deep_Rock_Galactic/)
- [Steam — Vampire Survivors DLC Catalog (Poncle)](https://store.steampowered.com/dlc/1794680/Vampire_Survivors/)
- [Steam Page Analyzer — The Median Steam Game in 2026: A Data Portrait (Sep 4, 2026)](https://www.steampageanalyzer.com/blog/median-steam-game-2026)
- [Steam Page Analyzer — Steam DLC Strategy: Attach Rates and Revenue Benchmarks (Oct 16, 2026)](https://www.steampageanalyzer.com/blog/steam-dlc-strategy)
- [Steamworks Documentation — Advertising on Steam (Feb 2025)](https://partner.steamgames.com/doc/marketing/advertising)
- [Steamworks Documentation — Steam Keys](https://partner.steamgames.com/doc/features/keys)
- [SuperScale — Mobile Game Monetization Strategies & Models (Dec 14, 2026)](https://superscale.com/mobile-game-monetization-strategies)
- [TapHive Studios — Mobile Games in 2026: What the Latest Market Data Tells Us (Dec 10, 2026)](https://taphivestudios.com/mobile-games-market-2026-data/)
- [Tenjin — Ad Monetization in Mobile Games: Benchmark Report 2026 (Jun–Oct 2026)](https://tenjin.com/blog/ad-mon-gaming-2026/)
- [Wikipedia — Bloons TD 6](https://en.wikipedia.org/wiki/Bloons_TD_6)
- [WN Hub — Sales of Deep Rock Galactic Exceeded 8 Million Copies (Jan 12, 2024)](https://wnhub.io/news/finance/item-42726)
- [Xsolla — Grow Your Revenue with Xsolla Web Shop for Mobile Games](https://xsolla.com/blog/grow-revenue-by-40-with-xsolla-web-shop-for-mobile-games)
- [Xsolla — The Xsolla Report Vol. 10 (2026): D2C Is Reshaping Monetization (Jul 14, 2026)](https://xsolla.com/blog/the-xsolla-report-vol-10-2026-d2c-is-reshaping-monetization)
- [Xsolla Newsroom — Xsolla Web Shop Becomes a Complete D2C Ecosystem (Aug 11, 2026)](https://xsolla.com/newsroom/xsolla-web-shop-becomes-a-complete-d2-c-ecosystem-for-mobile-games)

---

[← Topic Index](../README.md) | [← Previous](./13_pricing_discounting_localization_and_platforms.md) | [Next →](./15_ai_slop_shovelware_and_deceptive_techniques.md)
