[← Topic Index](../README.md) | [← Previous](./15_ai_slop_shovelware_and_deceptive_techniques.md) | [Next →](./17_early_access_vs_straight_to_1_0_economics.md)

# Chapter 16: Crowdfunding, Pledge Managers & Community Funding — Kickstarter, BackerKit, Gamefound, Patreon & Physical Fulfillment Math

Every year, hundreds of independent studios treat Kickstarter as a venture fund of last resort: their savings hit two months of runway, publisher pitches stall, and someone suggests *"let's launch a crowdfunding campaign to raise \$150,000 and prove demand."* That instinct is roughly a decade out of date. In 2026, **video game crowdfunding is a demand-multiplication and community-marketing beat, not a cold capital-formation market**. The entire Kickstarter video game category disburses roughly **\$26 million per year** across ~443 funded games—an annual output equal to roughly **two weeks of Steam releases** ([ICO Partners, 2026](https://medium.com/icopartners/kickstarter-video-games-in-2025-90f15c2fd7bd); [GameDiscoverCo, 2026](https://newsletter.gamediscover.co/p/what-worked-for-video-game-crowdfunding); [Trapster, 2026](https://www.trapster.gg/blog/kickstarter-for-games)). Worse, headline totals mask brutal gross-to-net leakage: dropped pledges, platform and payment fees, physical manufacturing, post-2025 US import tariffs following the repeal of the \$800 *de minimis* exemption, and year-end cash-basis income tax traps routinely strip **40%–60%+** off a physical-heavy campaign before a single dollar reaches software development.

This chapter replaces crowdfunding folklore with audited 2016–2026 unit economics. Section 16.1 maps the structural divergence between tabletop and video game crowdfunding alongside benchmark case studies from *Hollow Knight* to *Mina the Hollower*. Section 16.2 derives pre-launch list sizing, the 48-hour algorithmic velocity rule, and Steamworks' binding 30-day key restrictions. Section 16.3 runs a verified **\$100,000 gross-raise waterfall** (`Digital-Only` vs. `Physical-Heavy`), including the December income-tax trap and post-2025 tariff sensitivity matrix. Section 16.4 audits the 2025–2026 pledge-manager and platform shakeup (Kickstarter's native Pledge Manager, BackerKit, Gamefound's acquisition of Indiegogo), recurring devlog funding (Patreon's August 2025 10% reset, iOS's 30% fee, Ko-fi, Buy Me a Coffee), and backer design-tier creep. Section 16.5 examines equity crowdfunding's cautionary arc—from Fig's shutdown to SEC Regulation Crowdfunding compliance costs and cap-table risk—and Section 16.6 closes with copyable Senior PM Go/No-Go and Reward-Tier Margin worksheets.

> **Currency Note (Verified Through December 29, 2026):** Crowdfunding infrastructure changed dramatically during 2025–2026. Kickstarter launched its native **Tariff Manager** (April 2025), **Pledge Manager** and **Pledge Over Time** (May 2025), default EU/UK VAT collection (August 2025, opt-out added April 2026), and backer self-serve add-ons plus a Shopify integration (2026). **Gamefound acquired Indiegogo** on July 24, 2025, retiring flexible funding on October 16, 2025. The US ended its **\$800 duty-free *de minimis* exemption globally on August 29, 2025**; the US Supreme Court invalidated IEEPA-based sweeping tariffs on February 20, 2026, though statutory tariffs and customs-entry requirements remain. **Patreon** moved new creators after August 4, 2025 onto a flat **10%** platform fee and forced legacy billing migration by November 1, 2026. Always re-verify processor rates, VAT rules, and HTS tariff codes prior to launch.

> **Epistemic Labeling Note:** Every financial figure, fee rate, conversion benchmark, or worked calculation in this chapter is tagged as **`Disclosed Actual`** (official platform docs, SEC filings, court decisions, or first-party studio disclosures), **`Third-Party Estimate`** (industry trackers such as ICO Partners, BoardGameGeek trackers, CPA/agency benchmarks, or academic datasets), or **`Illustrative Model`** (explicitly parameterized P&L scenarios verified mathematically for studio decision-making).

---

## 16.1 Macro Trajectory of Video Game vs. Tabletop Crowdfunding (2016–2026)

Small indie teams frequently read headline crowdfunding news—*"Games on Kickstarter hit \$270 million!"* or *"80% success rate!"*—and assume video games enjoy tabletop economics. They do not. Mixing tabletop and video games inside Kickstarter's single "Games" top-level category creates one of the most expensive statistical illusions in indie publishing.

### The Two-Market Split Inside Kickstarter "Games"

Over Kickstarter's full history through January 2026, **Games** remained the platform's largest category at **\$2.85B** out of **\$9.42B** cumulative pledges (30.3% share), alongside a **42.74%** overall platform-wide project success rate (`Disclosed Actual`, [TCF / Kickstarter Stats, Nov 2026](https://www.tcf.team/blog/indiegogo-vs-kickstarter)). Inside Games, however, **tabletop overwhelmingly dominates**: in 2024, tabletop projects absorbed **83%** of all Games pledges—**\$220M** across **5,314** funded campaigns out of **6,646** launched, delivering a record **80% tabletop success rate** (`Disclosed Actual`, [Kickstarter Blog, Feb 2025](https://updates.kickstarter.com/kickstarter-biggest-platform-for-games/)). Mega-launches reinforced that gap in 2024–2026: Brandon Sanderson's *Cosmere RPG* raised **\$15.1M+** (55,106 backers), and *The Official Cyberpunk Trading Card Game* topped **\$28M** in early 2026 (`Disclosed Actual`, [Kickstarter Blog, Feb 2025](https://updates.kickstarter.com/kickstarter-biggest-platform-for-games/); [Kickstarter Blog, May 2026](https://updates.kickstarter.com/video-games-are-leveling-up-on-kickstarter/)).

Video games occupy a far smaller, steadier, and more polarized lane:

| Year / Segment | Funded Campaigns | Gross Pledged (USD) | Avg. Per Funded Campaign | Success Rate & Notes | Evidence Type & Source |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **Video Games (2016)** | 407 | **\$16.0M** | ~\$39,300 *(rep. \$39K)* | Post-2015 baseline after initial Kickstarter boom cooled | `Third-Party Estimate` ([GameDiscoverCo / ICO, Feb 2026](https://newsletter.gamediscover.co/p/what-worked-for-video-game-crowdfunding)) |
| **Video Games (2023, implied)** | ~405\* | ~**\$20.3M**\* | ~\$50,100\* | Back-calculated from Kickstarter's disclosed 2024 YoY gains (+9% count, +28% \$) | `Third-Party Estimate` (derived from [Kickstarter Blog, Feb 2025](https://updates.kickstarter.com/kickstarter-biggest-platform-for-games/)) |
| **Video Games (2024)** | **441** *(ICO: 463)* | **\$26.0M** | ~\$58,957 *(KS count)* | Best year since 2015; 62 campaigns raised \$100K+ (ICO count) | `Disclosed Actual` / `Third-Party Estimate` ([Kickstarter Blog, Feb 2025](https://updates.kickstarter.com/kickstarter-biggest-platform-for-games/); [ICO Partners, Feb 2026](https://medium.com/icopartners/kickstarter-video-games-in-2025-90f15c2fd7bd)) |
| **Video Games (2025)** | **443** | ~**\$26.0M** | ~**\$58,000** | 55 games ≥\$100K; **11 games ≥\$500K** (highest count since 2015, >2× 2024) | `Third-Party Estimate` ([ICO Partners, Feb 2026](https://medium.com/icopartners/kickstarter-video-games-in-2025-90f15c2fd7bd); [GameDiscoverCo, Feb 2026](https://newsletter.gamediscover.co/p/what-worked-for-video-game-crowdfunding)) |
| **Video Games (Q1–May 2026)** | In progress | Pacing ahead | — | **"Strongest Q1 in 13 years"**; 4 campaigns ≥\$500K, 2 ≥\$1M by May 4 | `Disclosed Actual` ([Kickstarter Blog, May 2026](https://updates.kickstarter.com/video-games-are-leveling-up-on-kickstarter/)) |
| **Video Games (2009–Hist. Rate)** | Historical cohort | — | — | **~32%** avg. success rate; **0 of 15** asking \$2.5M+ succeeded | `Third-Party Estimate` ([CompaniesHistory / Narwhal.ax, Oct 2026](https://www.companieshistory.com/crowdfunding-success-rate/)) |
| **Tabletop Games (2024)** | **5,314** | **\$220.0M** | ~\$41,400 | **80%** success rate (6,646 launched); **83%** of all Games pledges | `Disclosed Actual` ([Kickstarter Blog, Feb 2025](https://updates.kickstarter.com/kickstarter-biggest-platform-for-games/)) |
| **Board Games Only (2025)** | 1,021 | \$173.0M | ~\$169,442 | **84%** success rate (vs. \$185M in 2024); excludes TTRPGs/cards | `Third-Party Estimate` ([CompaniesHistory / BGG Tracker, Oct 2026](https://www.companieshistory.com/crowdfunding-success-rate/)) |

*\*Note: 2023 video game figures are arithmetic back-calculations from Kickstarter's official February 2025 disclosure that 2024 represented "+28% pledged" and "+9% successful campaigns" year-over-year. Kickstarter discontinued its live public per-category stats table; its legacy stats URL now redirects to annual summaries without standalone video game failure rates ([Trapster, Nov 2026](https://www.trapster.gg/blog/kickstarter-for-games)).*

```mermaid
xychart-beta
    title "Kickstarter Funded Gross Pledges: Video Games vs Tabletop (USD Millions)"
    x-axis ["VG 2016", "VG 2023 Est", "VG 2024", "VG 2025", "Tabletop 2024"]
    y-axis "Gross Pledged (USD Millions)" 0 --> 240
    bar [16, 20.3, 26, 26, 220]
```

*Sources: `Third-Party Estimate` for VG 2016 & VG 2025 ([GameDiscoverCo / ICO, 2026](https://newsletter.gamediscover.co/p/what-worked-for-video-game-crowdfunding)); derived `Est.` for VG 2023 and `Disclosed Actual` for VG 2024 & Tabletop 2024 ([Kickstarter Blog, 2025](https://updates.kickstarter.com/kickstarter-biggest-platform-for-games/)). Tabletop's 2024 total (\$220M) is **8.5× larger** than video games' entire annual total (\$26M).*

Why does this gap exist? **Tabletop buyers treat Kickstarter as a primary retail channel for physical collector editions** with proven publisher track records (*Terraria: The Board Game*, *Root* expansions, *Discworld RPG*), whereas video game buyers already have **Steam**, Early Access, demos, and regional sales with instant delivery and a two-hour refund guarantee. Furthermore, **power-law skew hollows out the video game mean**: in 2025, just **11 campaigns exceeding \$500,000**—*Elestrals Awakened* (**\$1.4M**), *Autonomica* (**\$1M**), *Animation VERSUS* (**\$1M**), *Starfinder: Afterlight* (**\$937K**), *Ahoy* (**\$860K**), *STARS REACH* (**\$817K**), *POSTAL 2 Redux Founder's Edition* (**\$645K**), *The Sinking City 2* (**\$607K**), *DungeonBox* (**\$594K**), *Windstorm: The Legend of Khiimori* (**\$560K**), and *Diesel Knights* (**\$526K**)—captured roughly **\$8.95M (~34% of the entire category's ~\$26M)** (`Third-Party Estimate`, [ICO Partners, Feb 2026](https://medium.com/icopartners/kickstarter-video-games-in-2025-90f15c2fd7bd)). Strip out those top 11 outliers, and the remaining **432 funded video games averaged only ~\$39,477 gross**—before fees, failed payments, taxes, or fulfillment—while the **median** funded indie raise sits far lower.

### Benchmark Video Game Campaigns: Seed Capital vs. Brand Multipliers

The table below contrasts landmark campaigns across 2013–2025 so Senior PMs can distinguish **repeatable indie realities** from **franchise/IP outliers and survivorship bias**:

| Title (Year) | Initial Goal | Final KS Raised | Backers | Avg. Pledge | Goal Multiple | Structural Lesson & Evidence Type |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| ***Shovel Knight*** (2013) | \$75,000 | **\$311,502** *(+\$17K PayPal)* | ~14,749 | ~\$21.12 | 4.15× | Underfunded full budget; devs worked final months unpaid; **took 6.7 yrs** (to Dec 2019) to finish stretch-goal campaigns (`Disclosed Actual`, [Wikipedia, 2026](https://en.wikipedia.org/wiki/Shovel_Knight)). |
| ***Mighty No. 9*** (2013) | \$900,000 | **\$3,845,170** *(+\$186K PayPal)* | 67,226 | \$57.20 | 4.27× | Legendary director IP surge; multi-console stretch-goal sprawl (Wii U/3DS/Vita/PS4/X1), PR friction, weak reception; Comcept shut down in 2026 (`Disclosed Actual`, [Kickstarter FAQ](https://www.kickstarter.com/projects/mightyno9/mighty-no-9/faqs); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Mighty_No._9)). |
| ***Hollow Knight*** (2014) | AU\$35,000 | **AU\$57,138** *(~US\$46.7K)* | 2,158 | AU\$26.48 | 1.63× | Barely crossed line late; **supplemented by savings + undisclosed Indie Fund**; Hornet goal spun into *Silksong* (Sep 2025, >7M copies) (`Disclosed Actual`, [Kickstarter](https://www.kickstarter.com/projects/11662585/hollow-knight); [Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/famous-indie-game-development-budgets)). |
| ***Bloodstained: Ritual of the Night*** (2015) | \$500,000 | **\$5,545,991** | 64,867 | ~\$85.49 | 11.09× | Demand-proof campaign enabling 505 Games publishing deal; **\$5M roguelike stretch goal canceled in 2020** (`Disclosed Actual`, [ArtPlay, 2015](https://artplay.co.jp/en/news/bloodstained-kickstarter-result/); [PC Games Insider, 2020](https://www.pcgamesinsider.biz/news/70616/bloodstained-ritual-of-the-night-bails-on-5m-kickstarter-stretch-goal-pledge/)). |
| ***Sea of Stars*** (2020) | CA\$133,000 | **CA\$1,628,126** | 25,589 | CA\$63.63 | 12.24× | Studio pedigree (*The Messenger*, TGA Best Debut) + Yasunori Mitsuda; funded in 7 hours; *Throes of the Watchmaker* DLC shipped free (`Disclosed Actual`, [MobileSyrup, 2020](https://mobilesyrup.com/2020/04/20/quebec-city-sabotage-sea-of-stars-canada-kickstarter/); [BackerTracker](https://www.backerkit.com/projects/sabotagestudio/sea-of-stars)). |
| ***Coral Island*** (2021) | \$70,000 | **\$1,639,368** | 36,374 | \$45.07 | 23.42× | Funded in 36 hrs; unlocked **all 15 stretch goals** (multiplayer, Switch, merfolk); **victim of \$4K fake Indiegogo clone** (`Disclosed Actual`, [Kickstarter](https://www.kickstarter.com/projects/coralisland/coral-island-reimagining-the-farm-sim-game); [IGN SEA, 2021](https://sea.ign.com/sea-indie-games/169685/news/indiegogo-scammers-making-money-off-ofindonesian-farming-simulator-coral-island)). |
| ***Mina the Hollower*** (2022) | \$311,503 | **\$1,239,584** | 21,439 | \$57.82 | 3.98× | Franchise halo (*Shovel Knight* devs) self-funding majority; **delayed repeatedly from Dec 2023 est. into 2026** alongside 2024 layoffs (`Disclosed Actual`, [Kickstarter](https://www.kickstarter.com/projects/yachtclubgames/mina-the-hollower); [Game World Observer, Dec 2025](https://gameworldobserver.com/2025/12/02/the-future-of-the-creators-of-shovel-knight-is-uncertain-and-depends-on-the-success-of-their-next-game)). |
| ***Foolish Mortals*** (2022)\* | £12,000 | **£48,652** | ~713+ *(core tier)* | — | 4.05× | Finishing-fund campaign (voice acting/localization) by ex-Imagineer duo; funded <24 hrs; **universal stretch goals**; shipped Nov 2025 (`Disclosed Actual`, [Wikipedia](https://en.wikipedia.org/wiki/Foolish_Mortals); [Steam News, Oct 2022](https://store.steampowered.com/news/app/1848440/view/3287089315693513102)). |
| ***Crescent County*** (2025) | ~£45K *(implied)* | ~**£95,000** | — | — | >2.0× | Modern indie blueprint: gameplay GIFs + dev sketches; signed afterward by **Kinetic Publishing** (`Disclosed Actual`, [GamesIndustry.biz, Sep 2026](https://www.gamesindustry.biz/crowdfunding-is-fundamentally-a-marketing-and-a-community-exercise-what-developers-need-to-know-about-funding-a-game-with-kickstarter-in-2026)). |

*\*Note: Inklingwood Studios' official Steam News announcement and Adventure Game Hotspot interview confirm Foolish Mortals ran its Kickstarter in October 2022 (secondary summaries occasionally misdate the campaign to 2023).*

![Steam store screenshot of Sea of Stars showing pixel-art turn-based combat in a snow-covered cavern](../screenshots/sea_of_stars_01.jpg)

> Steam store screenshot of **Sea of Stars** (AppID `1244090`, Sabotage Studio; commercial release edition rather than the 2020 Kickstarter prototype build). Three party members—Garl (brown hair, wooden shield), Zale (blond hair, curved blade, active command menu showing `ATTACK`, `SKILLS`, `COMBO`, `ITEMS`, `SWAP`), and Valere (blue ponytail, moon staff)—stand on a frozen lane facing two teal stone-and-ice golems framed by snow-laden pines and blue-veined cavern rock. The timed-hit `Attack` banner sits overhead, the upper golem displays the signature `PWR 100%` lock-breaking meter with sword/hammer icons and a `3`-turn timer, and the bottom-left HUD tracks `COMBO MAX` alongside `HP`/`MP` bars (`76/16`, `92/15`, `76/16`). Sabotage Studio's CA\$1,628,126 Kickstarter capitalized on *Shovel Knight*-level studio pedigree (*The Messenger*) plus guest composer Yasunori Mitsuda, converting a CA\$133,000 goal into a 12.24× flagship campaign whose final stretch goal (*Throes of the Watchmaker*) shipped later as free DLC ([MobileSyrup, 2020](https://mobilesyrup.com/2020/04/20/quebec-city-sabotage-sea-of-stars-canada-kickstarter/)).

![Steam store screenshot of Coral Island showing an isometric autumn farmstead with barn, coop, livestock, and crop plots](../screenshots/coral_island_01.jpg)

> Steam store screenshot of **Coral Island** (AppID `1158160`, Stairway Games; post-Kickstarter commercial release build showing the mature cozy-sim art pipeline rather than early 2021 campaign vertical-slice footage). The bright isometric autumn scene frames a fenced yellow barn (brown and spotted cows inside), a white coop with chickens, chicks, and a duck, a seasonal bench decorated with a pumpkin and skeleton, and the player character in blue overalls hugging a smiling bell-collared cow in the dirt courtyard. Below lie mango trees beside tall grass and a potted chomping plant, plus neat crop plots of pink flowers, blue blooms, tomatoes, corn, and watermelons centered on carved statues. *Coral Island*'s \$1,639,368 raise (36,374 backers, 23.42× its \$70,000 goal) exemplifies how instantly legible cozy-sim visuals fuel viral stretch-goal cascades—while also illustrating brand-clone risk when scammers raised >\$4,000 copying its campaign assets on Indiegogo ([IGN SEA, 2021](https://sea.ign.com/sea-indie-games/169685/news/indiegogo-scammers-making-money-off-ofindonesian-farming-simulator-coral-island)).

### Why Cold Video Game Campaigns Fail in 2026

In 2012, *Elite: Dangerous* could raise over £1.5M pitching concept art and reputation. By 2026, four structural shifts punish cold campaigns ([GamesIndustry.biz, Sep 2026](https://www.gamesindustry.biz/crowdfunding-is-fundamentally-a-marketing-and-a-community-exercise-what-developers-need-to-know-about-funding-a-game-with-kickstarter-in-2026)):

1. **The "Nearly Complete" Production Bar:** As ICO Partners CEO Thomas Bidaux summarizes, backers now expect *"release-quality footage, and it is even better if you can offer a demo."* You cannot turn to Kickstarter because cash ran dry before vertical slice; reaching Kickstarter-readiness *itself* requires vertical-slice funding.
2. **Pre-Built Audience Requirement:** Kickstarter Head of Games Asher McClennahan reports that the platform contributes roughly **30%** of backings organically—*"for every seven backers that you bring to the platform, Kickstarter will naturally bring you three to four"* (`Disclosed Actual`, [Trapster / The Game Business, Nov 2026](https://www.trapster.gg/blog/kickstarter-for-games)). Zero external audience multiplied by 1.43× is still zero.
3. **High-Tier Fraud & Phantom Pledges:** Skyhook Games (*Lawn Mowing Simulator 2*) was hit twice by scammer accounts making massive fake pledges that were later removed—dropping the campaign **below its funding goal in the final 24 hours** after sitting "funded" for three weeks, requiring a rare one-week Kickstarter extension to survive ([GamesIndustry.biz, Sep 2026](https://www.gamesindustry.biz/crowdfunding-is-fundamentally-a-marketing-and-a-community-exercise-what-developers-need-to-know-about-funding-a-game-with-kickstarter-in-2026)).
4. **Delivery Skepticism & Alternative Platforms:** Years of delayed or abandoned digital Kickstarters—combined with the frictionless alternative of **Steam Early Access** (instant playability, Valve refund safety)—push casual buyers to click *"Wishlist on Steam"* rather than lock up \$25 for two to four years. Note that Kickstarter's **generative AI disclosure rules** (also enforced by Indiegogo) add further scrutiny; audiences actively reward visible human process such as rough concept sketches and devlog WIPs, as *Crescent County* demonstrated ([GamesIndustry.biz, Sep 2026](https://www.gamesindustry.biz/crowdfunding-is-fundamentally-a-marketing-and-a-community-exercise-what-developers-need-to-know-about-funding-a-game-with-kickstarter-in-2026); [TCF, Nov 2026](https://www.tcf.team/blog/indiegogo-vs-kickstarter)).

---

## 16.2 Pre-Launch List Sizing, the 48-Hour Velocity Rule & Goal Calibration

On Kickstarter, the **campaign is decided before you click Launch**. Once live, a video game page primarily amplifies kinetic energy accumulated over the preceding **3–6 months** of pre-launch audience building.

### Pre-Launch Conversion Benchmarks by Channel Warmth

Not all "followers" convert equally. Treating 10,000 TikTok followers like 10,000 Kickstarter pre-launch watchers—or paying an agency for low-intent bot accounts—guarantees a flat Day 1. The matrix below synthesizes published platform, agency, and community benchmarks:

| Pre-Launch Audience Channel | Typical Full-Campaign Conversion | Expected First 48-Hr Conversion | Empirical Basis / Caveat | Evidence Type & Source |
| :--- | :---: | :---: | :--- | :--- |
| **Cold / General Email List** | **1%–3%** *(up to 5%)* | ~0.5%–2% | Unwarmed newsletter or sweepstakes leads; low crowdfunding literacy | `Third-Party Estimate` ([Scale Up Lab, Sep 2026](https://www.thescaleuplab.com/blog/kickstarter-strategy-guide)) |
| **Warm High-Quality Email List** | **3%–5%** | ~2%–4% | BackerKit estimates ~**5%** of a high-quality list backs; LaunchBoom quotes **3%–5%** | `Disclosed Actual` (Vendor Guide) ([BackerKit Help, Dec 2026](https://help.backerkit.com/article/649-frequently-asked-questions); [Samit Patel, Dec 2026](https://samitpatel.net/kickstarter-first-48-hours/)) |
| **Discord / Active Community** | **2%–8%** *(niche-dependent)* | ~1%–5% | Varies wildly: passive lurkers (~1%–2%) vs. active playtesters/tool users (see *Ahoy!*) | `Illustrative Model` (triangulated from [ICO Partners, 2026](https://medium.com/icopartners/kickstarter-video-games-in-2025-90f15c2fd7bd)) |
| **Kickstarter "Notify Me" Followers** | **~15%–28%** *(~25.4% Gaming avg)* | **~10%–15%** *(~12% base)* | Highest-intent organic channel: already holds KS account + card. First-timers ~24%, repeat ~28% *(community raw dataset; discount to 10%–12% conservatively for Day 1–2)* | `Third-Party Estimate` ([Reddit / KS Dataset, Jan 2025](https://www.reddit.com/r/kickstarter/comments/1i6x81y/are_there_strong_statistics_around_followers_of/); [Trapster, Nov 2026](https://www.trapster.gg/blog/kickstarter-for-games)) |
| **\$1 VIP Deposit Reservation List** | **15%–30%** *(up to 40%–50%)* | **15%–30%** *(90% of list backs in 48h)* | Paid-ad funnel (*LaunchBoom* model: \$1.50–\$5/email lead, 5%–15% take \$1 deposit). **Caution:** high CAC works mainly on **\$80–\$200+ physical/tabletop tiers**, rarely \$20 digital games! | `Third-Party Estimate` (Vendor-Reported) ([Scale Up Lab, Sep 2026](https://www.thescaleuplab.com/blog/kickstarter-strategy-guide); [Samit Patel, Dec 2026](https://samitpatel.net/kickstarter-first-48-hours/)) |

Real 2025 campaigns confirm the **Coming Soon follower rule**—with one instructive caveat. *Autonomica* launched with **10,000+ Kickstarter followers** and closed past **12,000 backers** (**\$1M** raised), while Ironward CEO Hrvoje Horvatek sets **500 real followers** as the absolute floor before launching any small campaign (`Disclosed Actual` / `Third-Party Estimate`, [Trapster, Nov 2026](https://www.trapster.gg/blog/kickstarter-for-games); [GamesIndustry.biz, Sep 2026](https://www.gamesindustry.biz/crowdfunding-is-fundamentally-a-marketing-and-a-community-exercise-what-developers-need-to-know-about-funding-a-game-with-kickstarter-in-2026)). Conversely, *Ahoy!* raised **\$860K** from only **351 KS followers**—not by luck, but because it mobilized a dedicated off-platform niche community ([ICO Partners, Feb 2026](https://medium.com/icopartners/kickstarter-video-games-in-2025-90f15c2fd7bd)). Similarly, *Teamcrafter* raised **€85K** by porting an existing *Final Fantasy XIV* crafting-tool userbase ([Trapster, Nov 2026](https://www.trapster.gg/blog/kickstarter-for-games)).

### The 48-Hour Algorithmic Velocity Threshold

Early momentum matters for three compounding reasons: **social proof** (strangers hesitate to back a project stalled at 4%), **press/creator pickup** (journalists cover *"Funded in 7 hours!"* rather than *"Begging for \$12K"*), and **platform discovery ranking** (Kickstarter's ranking formula is proprietary, but agencies consistently observe early velocity lifting browse visibility).

- **Historical Thresholds:** Kickstarter's own early disclosures (reported by *TechCrunch* in 2011–2012) showed **43%** of all projects funded overall, **82%** of projects reaching **20%** of goal funded, and **90%** of projects reaching **30%** of goal funded (`Disclosed Actual` historical, [Samit Patel, Dec 2026](https://samitpatel.net/kickstarter-first-48-hours/)). Treat those figures as **correlation, not magic**: reaching 30% fast signals you brought an audience. Academic studies echo that pattern—Ethan Mollick (2014, *n* = 48,526 projects) documented bimodal "narrow success / wide failure" outcomes, while Crosetto & Regner (2018) observed information cascades in the first **10%** and final **25%** of a campaign ([Samit Patel, Dec 2026](https://samitpatel.net/kickstarter-first-48-hours/)).
- **Is 48-Hour Funding Mandatory?** No. A reader audit of 100 live funded tabletop projects cited by Stonemaier Games found **64 funded within 48 hours and 36 afterward** (`Third-Party Estimate`, [Samit Patel, Dec 2026](https://samitpatel.net/kickstarter-first-48-hours/)). Still, aiming to clear **30%–60% of your funding goal inside the first 48 hours** dramatically improves expected outcome and enables Kickstarter's native **48-hour closing reminder email** to convert fence-sitters in the final stretch.

### Worked Pre-Launch List Sizing Table (Target: 40% of Goal in First 48 Hours)

Use the formula `Required List = (Goal × 0.40) / (Avg. Pledge × 48-Hr Conversion Rate)` (`Illustrative Model`, verified via `verify_ch16.py`):

| Funding Goal | Avg. Pledge | 40% Day 1–2 Target | Backers Needed (48h) | Warm Email Only (`4%`) | KS Pre-Launch Followers (`12%`) | \$1 VIP Deposit List (`20%`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **\$25,000** | \$40 *(digital)* | \$10,000 | 250 | 6,250 | **2,083** | 1,250 |
| **\$25,000** | \$80 *(mixed/phys.)* | \$10,000 | 125 | 3,125 | **1,042** | 625 |
| **\$50,000** | \$40 *(digital)* | \$20,000 | 500 | 12,500 | **4,167** | 2,500 |
| **\$50,000** | \$80 *(mixed/phys.)* | \$20,000 | 250 | 6,250 | **2,083** | 1,250 |
| **\$100,000** | \$40 *(digital)* | \$40,000 | 1,000 | 25,000 | **8,333** | 5,000 |
| **\$100,000** | \$80 *(mixed/phys.)* | \$40,000 | 500 | 12,500 | **4,167** | 2,500 |
| **\$250,000** | \$40 *(digital)* | \$100,000 | 2,500 | 62,500 | **20,833** | 12,500 |
| **\$250,000** | \$80 *(mixed/phys.)* | \$100,000 | 1,250 | 31,250 | **10,417** | 6,250 |

Look closely at the **\$100,000 digital** row: clearing 40% in 48 hours takes **~8,333 authentic Kickstarter followers**—or **25,000 email subscribers**. Paid Meta ads at \$1.50–\$5.00 per email lead ([Scale Up Lab, Sep 2026](https://www.thescaleuplab.com/blog/kickstarter-strategy-guide)) would burn **\$37,500–\$125,000** just acquiring that email list, destroying ROI unless your average pledge is **\$100+** or organic reach drives the bulk of sign-ups. That is why BackerKit's own Performance Marketing service **refuses live campaigns under \$50,000 organically raised**, explicitly warning that paid ads below that threshold risk leaving creators in marketing debt (`Disclosed Actual`, [BackerKit Help, Dec 2026](https://help.backerkit.com/article/649-frequently-asked-questions)).

### Goal Calibration: "Seed / Dev Fund" vs. "Finishing Fund / Marketing Beat"

Because Kickstarter is strictly **all-or-nothing**, goal calibration creates a treacherous ethical and financial tension:

- **True Full-Dev Budget Goal (High Failure Risk):** Asking for \$350,000 to fund a 3-person team for 24 months requires ~29,000 KS followers at \$40 avg—virtually impossible without prior IP. Most honest full-budget goals stall below 30% and die.
- **Finishing Fund / Vertical-Slice Marketing Beat (Lower Goal, Higher Leverage):** Studios like Inklingwood (*Foolish Mortals*, £12K for voice acting/localization), Team Cherry (*Hollow Knight*, AU\$35K for contractors alongside savings + Indie Fund), and Electric Saint (*Crescent County*, ~£95K followed by a **Kinetic Publishing** signing) set goals for **incremental scope**—VO, porting, music, or final runway—*after* core production is already de-risked. The campaign's real ROI is **Steam wishlists + publisher validation**: *The Witch's Bakery* reportedly jumped from **10,000 to 37,000 Steam wishlists (+270%)** during its Kickstarter run (`Disclosed Actual` self-report, [Trapster, Nov 2026](https://www.trapster.gg/blog/kickstarter-for-games)).
- **The "Under-Funded Goal" Trap:** As indie director Daniel Milo warns, *"funded in 35 seconds"* culture tempts teams to set targets far below deliverable cost—trapping them with **\$40K in obligations to finish a \$250K game** ([GamesIndustry.biz, Sep 2026](https://www.gamesindustry.biz/crowdfunding-is-fundamentally-a-marketing-and-a-community-exercise-what-developers-need-to-know-about-funding-a-game-with-kickstarter-in-2026)). **Hard Rule:** Never set your goal below the bare minimum required to ship *if you raised exactly 100%* (after subtracting 15% for fees/drops and reserving Year-1 taxes).

### Steamworks Crowdfunding Rules (The Rules Most Indie Teams Miss)

Valve imposes strict Steam Key rules on crowdfunded PC games—violating them can get your key request **rejected**, stranding thousands of backers (`Disclosed Actual`, [Steamworks Keys Documentation](https://partner.steamgames.com/doc/features/keys)):

1. **30-Day Campaign Maximum:** Steam keys may *only* fulfill backers of **"time-limited crowdfunding campaigns,"** explicitly capped at **30 days**. Even though Kickstarter permits 60-day campaigns, a 31–60-day video game campaign forfeits standard Steamworks crowdfunding key eligibility!
2. **No Pre-Launch "Late Pledge" Steam Keys:** Valve explicitly states *"Steam keys are not intended to be used for ongoing crowdfunding ('slacker backer' or Late Pledge campaigns) prior to your game's availability for purchase on Steam."* Do not sell perpetual Steam keys via BackerKit/Kickstarter Late Pledges before release day without Valve written clearance.
3. **Confirmed AppID First:** You may **not** promise Steam keys or display Steam logos until onboarded as a Steamworks partner with an AppID (first-time developers must also wait three weeks after AppID creation before requesting keys).
4. **2,500 Beta Key Cap:** `Release State Override` (alpha/beta) keys are generally **capped at 2,500 total** and may *never* be sold standalone—use free **Steam Playtest** for larger closed betas (and never charge for Playtest keys). Default Release keys (5,000 initial soft cap, larger batches reviewed case-by-case) unlock at launch.
5. **Backer Reviews Do NOT Count:** Steam reviews posted via redeemed Steam keys are visible to shoppers, **but excluded from your official Steam review score percentage and threshold** (`10 / 50 / 500` paid reviews for algorithmic visibility; [Trapster, Nov 2026](https://www.trapster.gg/blog/kickstarter-for-games)). Your 2,000 most loyal fans will *not* carry your launch-day review badge—you still need paying Steam launch buyers!

```mermaid
flowchart TD
    Prep["Pre-Launch: 3 to 6 Months"] --> Steam["Live Steam Page + Playable Demo + KS Coming Soon Page"]
    Steam --> Gate{"KS Followers: 500 to 8,000+ (Scaled to Goal)?"}
    Gate -->|"No (Under 30% Day-1 Capacity)"| Delay["Delay Launch: Build Demo, Creators & Organic List"]
    Gate -->|"Yes"| Launch["Launch Max 30-Day KS (Steam Key Rule), Tue 7-10 AM ET"]
    Launch --> Vel{"Hit 30% to 60% Inside First 48 Hours?"}
    Vel -->|"Yes"| Flywheel["KS Organic (+30% Share) + Press + Wishlist Halo"]
    Vel -->|"No"| Rescue["Mid-Campaign Updates, Creator Demo Keys, Flash Tiers"]
    Flywheel --> Close["Campaign Closes: 7-Day Card Retry + 14-Day Payout"]
    Rescue --> Close
    Close --> PM["Pledge Manager: Surveys, Add-Ons, VAT, Tariffs (No Pre-Launch Steam Key Sales)"]
    PM --> Ship["Ship Game + Fulfill Physical Waves + Convert Non-Backer Steam Wishlists"]
```

---

## 16.3 Gross-to-Net Crowdfunding Waterfall, Tax Traps & Physical Fulfillment Risk

A **\$100,000** green funding bar on Kickstarter is **never** \$100,000 in development runway. Even a purely digital game loses nearly **20%** before taxes—and a physical-heavy collector's edition easily loses **55%–80%+** once BOM, freight, 3PL pick/pack, post-2025 US tariffs, and cash-basis tax timing collide.

### Published Fee Stack & Payout Mechanics

- **Kickstarter Platform Fee:** **5%** of total collected funds on successfully funded campaigns (0% if goal missed), plus **5%** on Late Pledges and Pledge Manager charges (`Disclosed Actual`, [Kickstarter Fees](https://www.kickstarter.com/help/fees); [Kickstarter Legal §7](https://legal.kickstarter.com/)).
- **Stripe Payment Processing (US):** **3% + \$0.30** per pledge (`$10+`), or discounted micropledge fee **5% + \$0.08** for pledges under `$10` (`Disclosed Actual`, [Kickstarter Fees](https://www.kickstarter.com/help/fees)). International cards, FX conversion, and non-US entities push effective processing closer to **4%–5%** (Kickstarter guides quote **3%–5%** overall).
- **Dropped / Errored Pledges:** BackerKit estimates **1%–5%** of pledges fail collection due to expired cards, bank fraud flags, or maxed limits; creators frequently see **3%–8%** (and occasionally up to 10%) initially error before recovery ([BackerKit Failed Payments Guide](https://blog.backerkit.com/guides/post-campaign-guide/dealing-with-failed-payments/)). Kickstarter emails errored backers every 48 hours for **7 days**, retries once, then permanently drops unresolved pledges. (Failed payments *do not* revoke "funded" status even if collected funds dip below 100%.)
- **Payout Timing:** Kickstarter initiates a single lump-sum payout **14 days** after the deadline, taking **3–14 additional business days** to clear (~3–4 weeks cash gap). Late Pledges collect immediately and pay out on a **7-day cycle starting Day 21** ([Trapster, Nov 2026](https://www.trapster.gg/blog/kickstarter-for-games); [TCF, Nov 2026](https://www.tcf.team/blog/indiegogo-vs-kickstarter)). Note: **Indiegogo** (post-Oct 2025) pays weekly but **holds back 5% for 180 days** in most cases!

### Worked \$100,000 Gross Raise Waterfall: Digital-Only vs. Physical-Heavy

All figures below are **`Illustrative Model`** outputs verified by Python calculation script (`verify_ch16.py`), applying published Kickstarter US fees (`5%` + `3% + $0.30`), BackerKit's published tiered campaign fee (`2.00%` up to \$50K + `1.85%` from \$50K–\$100K on collected funds), and conservative **5% dropped pledges**:

| Waterfall Line Item | Digital-Only (`2,500 × $40`) | % of Gross | Physical-Heavy (`1,000 × $100`) | % of Gross | Key Assumption / Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Gross Headline Pledges** | **\$100,000.00** | **100.0%** | **\$100,000.00** | **100.0%** | Displayed green progress bar total |
| Less: Dropped / Errored Pledges (5.0%) | -\$5,000.00 | -5.0% | -\$5,000.00 | -5.0% | Digital: 2,375 collected; Physical: 950 collected |
| **Collected Gross Pledges** | **\$95,000.00** | **95.0%** | **\$95,000.00** | **95.0%** | Basis for platform fee & Stripe capture |
| Less: Kickstarter Platform Fee (5.0%) | -\$4,750.00 | -4.8% | -\$4,750.00 | -4.8% | `Disclosed Actual` rate |
| Less: Stripe US Processing (`3% + $0.30`) | -\$3,562.50 | -3.6% | -\$3,135.00 | -3.1% | Digital: 3.75% of collected; Phys: 3.30% *(FX adds ~1%+)* |
| **Kickstarter Wire Deposit (Pre-Tax)** | **\$86,687.50** | **86.7%** | **\$87,115.00** | **87.1%** | Actual cash arriving ~3–4 wks post-deadline |
| Less: Campaign Creation & Marketing | -\$5,000.00 | -5.0% | -\$7,000.00 | -7.0% | Trailer, GIFs, mockups, prototypes, ad test |
| Less: Pledge Manager Base Campaign Fee | \$0.00 | 0.0% | -\$1,832.50 | -1.8% | Digital: KS Native; Phys: BackerKit (`$50K×2% + $45K×1.85%`) |
| Less: Physical BOM (`1,000 × $18.00`) | \$0.00 | 0.0% | -\$18,000.00 | -18.0% | Collector box, artbook, pin, poster + 5.3% spare buffer |
| Less: Ocean Freight & Brokerage | \$0.00 | 0.0% | -\$4,500.00 | -4.5% | `$4.50/unit` factory-to-regional hub estimate |
| Less: US Import Tariff (20% blended BOM) | \$0.00 | 0.0% | -\$2,160.00 | -2.2% | 600 US-bound units × \$18 BOM × 20% post-2025 base |
| Less: Unrecovered 3PL / Ship Subsidy Gap | \$0.00 | 0.0% | -\$6,175.00 | -6.2% | 950 × `$6.50` (`$18.50` actual vs. `$12.00` charged) |
| Less: VAT/IOSS Admin & Damaged Reships | \$0.00 | 0.0% | -\$1,500.00 | -1.5% | Missing IOSS, lost parcels, box crush replacements |
| Less: Backer Support & Survey Admin | -\$1,000.00 | -1.0% | -\$3,000.00 | -3.0% | Address changes, customs tickets, key support |
| **PRE-TAX DEV RUNWAY AVAILABLE** | **\$80,687.50** | **80.7%** | **\$42,947.50** | **42.9%** | **Digital yields +\$37,740 (+88% more) runway!** |
| *Cash-Basis Year-1 Taxable (Dec Collect)* | *\$81,687.50* | *81.7%* | *\$78,282.50* | *78.3%* | *Assuming Jan–Dec Y2 dev/COGS not yet spent!* |
| Less: Dec 31 Tax Reserve (`25%` eff. corp/pass-thru) | -\$20,421.88 | -20.4% | -\$19,570.62 | -19.6% | Reserve needed if **cash-basis** without deferral |
| **Cash Remaining in Year 1 After 25% Tax** | **\$60,265.62** | **60.3%** | **\$23,376.88** | **23.4%** | **Drops to \$15,548.62 at 35% sole-prop/SE tax!** |

*(Stress Check: If international cards lift Stripe fees from 3.75% to 5.0% blended processing and dropped pledges hit 8%, the Digital-Only wire deposit drops to **\$82,800**, leaving **\$76,800** pre-tax runway; Physical-Heavy carries far greater downside tail risk, modeled below. Note also that the table excludes optional post-campaign shipping revenue separately collected inside the Pledge Manager—any gap between charged and actual postage sits in the `$6.50/backer` unrecovered line.)*

```mermaid
xychart-beta
    title "USD 100,000 Gross Raise Remaining Cash: Digital-Only vs Physical-Heavy"
    x-axis ["Gross", "Collected", "KS Wire", "Pre-Tax Runway", "After 25% Dec Tax"]
    y-axis "USD Remaining" 0 --> 105000
    bar [100000, 95000, 86688, 80688, 60266]
    bar [100000, 95000, 87115, 42948, 23377]
```

*Left bars: `Digital-Only` (`2,500 × $40`). Right bars: `Physical-Heavy` (`1,000 × $100`, 20% US tariff base + `$6.50/backer` unrecovered shipping gap). Values rounded to nearest dollar from `verify_ch16.py` (`Illustrative Model`).*

### The Calendar-Year Corporate Income Tax Trap

Many first-time developers wrongly assume Kickstarter pledges are "donations" or "grants" exempt from tax. In US tax law, **reward-based crowdfunding where backers receive a game or perk is advance sales revenue—ordinary business income** (`Disclosed Actual` tax rule, [Blue Cloud CPA, Dec 2026](https://bluecloudcpa.com/guides/small-business-crowdfunding-kickstarter-income-tax)). Worse, payment processors issue **Form `1099-K`** reporting **gross** processed pledges *before* fees or refunds whenever payments exceed **\$20,000 across more than 200 transactions** (so you must report gross receipts and deduct returns/allowances plus platform fees separately to avoid automated IRS mismatch notices).

Here is how the **December timing trap** kills cash-basis indie studios ([Joe Starzyk CPA](https://starzykcpa.com/kickstarter-tax-issues-is-it-taxable/); [Blue Cloud CPA, Dec 2026](https://bluecloudcpa.com/guides/small-business-crowdfunding-kickstarter-income-tax)):
- If your campaign wires **\$87,115** into your bank account in **December Year 1**, you have only paid immediate platform/marketing/PM fees—you have *not yet* paid Year-2 salaries, contractor invoices, or manufacturing COGS (note also that physical inventory purchased in Year 1 and shipped in Year 2 generally cannot be deducted until Year 2 under small-business inventory rules!).
- Under **cash-basis accounting**, you show **\$78,283–\$81,688 of taxable profit** on December 31—triggering a **\$19,571–\$20,422** tax bill at 25% (or **33%–40%**, **\$27K–\$29K+**, for a US sole proprietor hit with 15.3% self-employment tax; Blue Cloud CPA notes a comparable hypothetical sole-prop owes **\$25,881** on \$70K taxable!)—followed by a huge **paper loss in Year 2** when you actually build and ship the game.
- **Three Mitigations:** (1) **Launch Q1–Q2 (January–April)** so funds arrive early in the tax year and get offset by 8–11 months of same-year payroll, contractors, and marketing; (2) elect **accrual-basis accounting** with an **IRC § 451(c) / Treas. Reg. § 1.451-8 advance-payment deferral** (defers recognition to delivery or one tax year later—requires a CPA before filing!); and (3) **never** spend 100% of a Q4 payout before confirming your entity's federal/state/VAT tax reserve.

### Physical Fulfillment Traps: Freight, VAT/IOSS & the 2025–2026 Tariff Shock

Before 2025, indie teams treated physical rewards (art books, plushies, collector's boxes) as charming fan service. In 2025–2026, three structural shocks turned unhedged physical tiers into **studio-ending liabilities**:

1. **The Death of \$800 *De Minimis* & Tariff Whiplash:** For a decade (2015–2025), individual parcels valued under **\$800** entered the US duty-free (*de minimis* shipments surged from 134M in 2015 to **1.36B in 2024**). On **May 2, 2025**, China and Hong Kong lost *de minimis*; on **August 29, 2025**, it was **repealed globally** (made indefinite by CBP in June 2026 and permanently removed by statute starting July 2027), requiring formal or informal customs entries and duties on every single US-bound parcel—plus flat postal penalties of \$80–\$200/item on postal routes (`Disclosed Actual`, [Adam Webb, Sep 2026](https://adamwebb.pro/blog/kickstarter-us-tariffs/); [Fulfillrite, Jul 2026](https://fulfillrite.com/blog/usa-tariffs-what-ecommerce-kickstarter-brands-must-know/)). During 2025, US tariff rates **changed 20 times**, peaking at **145%** on Chinese-origin goods ([Kickstarter Tariff Guide, Feb 2026](https://updates.kickstarter.com/how-to-reduce-tariff-costs-tips-for-kickstarter-creators/)). On **February 20, 2026**, the US Supreme Court ruled **6–3** in *Learning Resources, Inc. v. Trump* that sweeping IEEPA tariffs were unlawful (`Disclosed Actual`, [SCOTUS Opinion, Feb 2026](https://www.supremecourt.gov/opinions/25pdf/24-1287_4gcj.pdf)), invalidating roughly half of import taxes—yet *de minimis* remains dead and statutory tariffs (Sections 301/232/Trade Act) remain live.
2. **Real Publisher Casualties:** *Stonemaier Games* paid nearly **\$300,000** in tariffs and faced **\$1.5M** in pending bills before absorbing them rather than billing fans (`Disclosed Actual`, [Stonemaier Games, Apr 2025](https://stonemaiergames.com/we-are-suing-the-president/); [Wargamer, Feb 2026](https://www.wargamer.com/board-games/supreme-court-tariffs)). *Greater Than Games* (*Spirit Island*) and *Final Frontier Games* (three unfulfilled Kickstarters worth **~\$1.4M**) shut down operations in April 2025 citing tariffs, while *CMON* froze new game development. Even pre-tariff freight shocks destroy studios: *Elf Creek Games* suffered a **\$226,000** freight bill in 2022 (>4× estimate).
3. **Origin Beats Postage & VAT/IOSS Double-Billing:** US Customs assesses duties by **country of origin and HTS code**, *not* shipping origin—importing Chinese-made artbooks to the UK first triggers UK import VAT *and still* triggers China-origin US tariffs ([Adam Webb, Sep 2026](https://adamwebb.pro/blog/kickstarter-us-tariffs/)). Always bulk-import **DDP** (Delivered Duty Paid) to a US 3PL warehouse (assessed on *manufacturing cost*, not retail value!) rather than single-parcel shipping—and in Europe, **always** pass Kickstarter's **IOSS** number electronically on shipments where Kickstarter collected EU VAT (default since August 2025), or couriers will double-charge VAT at the door and trigger mass refusals.

### Physical-Heavy Sensitivity Matrix: Tariff Rate × Unrecovered Shipping Gap

Starting from the `$100,000` `Physical-Heavy` campaign (`$51,282.50` remaining *before* US tariffs and unrecovered shipping/3PL subsidies; `Illustrative Model`, verified via `verify_ch16.py`):

| US Tariff Rate on 600 × \$18 BOM | Tariff Bill (USD) | \$0.00 / backer Ship Gap | +\$6.50 / backer *(Base)* | +\$12.00 / backer *(Spike)* | +\$18.00 / backer *(Crisis)* |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **0%** *(Pre-May 2025 de minimis era)* | \$0 | \$51,282 | \$45,108 | \$39,882 | \$34,182 |
| **20%** *(Blended 2026 Base)* | \$2,160 | \$49,122 | **\$42,948** | \$37,722 | \$32,022 |
| **40%** *(Elevated China Eff. Rate)* | \$4,320 | \$46,962 | \$40,788 | \$35,562 | \$29,862 |
| **145%** *(April 2025 Peak Shock)* | \$15,660 | \$35,622 | \$29,448 | \$24,222 | **\$18,522** |

> **Takeaway:** In the worst historical 2025 stress cell (145% tariff + \$18 freight/3PL overshoot), **81.5% of a \$100,000 gross raise evaporates**—leaving just **\$18,522** pre-tax to develop the actual video game. Senior PM rule for physical merch: **partner with zero-inventory print/merch specialists** (*Fangamer*, *Makeship*, *Limited Run Games*, as noted in Chapter 14) after funding rather than self-manufacturing collector boxes during your first campaign.

---

## 16.4 Pledge Managers, Late Pledges, Recurring Devlogs & Design-Tier Creep

Between 2024 and 2026, the post-campaign ecosystem consolidated violently: **Kickstarter** absorbed pledge management, **Gamefound** bought **Indiegogo** (July 24, 2025), and **BackerKit** repositioned as an end-to-end launch platform.

### 2026 Platform & Pledge Manager Comparison

| Platform / Tool | Core Crowdfunding Fee | External Pledge Manager Fee | Post-Campaign / Payment Features (Dec 2026) | Notable Strategic Trade-Off |
| :--- | :--- | :--- | :--- | :--- |
| **Kickstarter** *(Native Late Pledges + PM)* | **5%** + **3% + \$0.30** US *(5% + \$0.08 <\$10)* | **\$0 base fee**; **5% + 3% + \$0.30** on PM add-ons/ship/late pledges | Native **Pledge Manager** (May 2025), **Tariff Manager** (US-only, Apr 2025), **Pledge Over Time** (3 inst., \$125+ US), **EU/UK VAT** default (Aug 2025; opt-out Apr 2026), **Shopify app** & self-serve add-ons (2026) | Largest audience (**26M+ backers**, 3,464 live campaigns Oct 2026); 25 creator countries; no PayPal; **no reserve hold** (`Disclosed Actual`, [Kickstarter PM, Aug 2026](https://updates.kickstarter.com/built-with-creators-how-kickstarters-pledge-manager-has-grown-since-launch/); [TCF, Nov 2026](https://www.tcf.team/blog/indiegogo-vs-kickstarter)) |
| **BackerKit** *(Crowdfunding + PM)* | **5%** + **2.9% + \$0.30** US *(PM campaign fee waived; **5%** on PM txns)* | **2.00%→1.10%** tiered campaign fee\* + **3.5%** PM txn fee + Stripe | Claims **"15% more raised on average"** via add-ons/pre-orders; 90% in-house support; **\$99** Launch email fee (free if native); failed-payment recovery surveys | Best-in-class support & multi-SKU ops, **expensive for low post-campaign video game volume** (`Disclosed Actual`, [BackerKit PM Pricing](https://www.backerkit.com/pricing/pledge_manager); [BackerKit Pricing](https://www.backerkit.com/pricing)) |
| **Gamefound / Indiegogo** *(Unified Stack)* | **5%** + **3% + \$0.20** *(Adyen on IGG post-Oct 2025)* | **\$0 base fee**; **5% + 3% + \$0.20** per collected txn | **Stretch Pay** (2–10 installments), **19 payment methods** (iDEAL, BLIK, Klarna), **Stable Pledge** (full refund if shipping >+10%); IGG **37 countries** & goal-free **Express** (Feb 2026) | IGG retired flexible funding **Oct 16, 2025**, holds **5% reserve for 180 days**, and **paused EU VAT Aug 4, 2026**; tiny live volume vs. KS (224 vs. 3,464) (`Disclosed Actual`, [Gamefound Fees, Aug 2026](https://help.gamefound.com/article/284-fees-for-projects-funded-on-gamefound); [Gamefound Blog, Jul 2025](https://gamefound.com/en/blog/post/gamefound-acquires-indiegogo); [TCF, Nov 2026](https://www.tcf.team/blog/indiegogo-vs-kickstarter)) |
| **PledgeBox** *(External PM Only)* | N/A | **\$0 base fee**; **3%** on upsells/survey charges + Stripe | Free surveys for address/SKU capture; add-on/pre-order storefront; lower barrier for small creators | Cheaper fee floor than BackerKit on small campaigns; weaker organic marketplace discovery than KS/Gamefound (`Disclosed Actual`, [PledgeBox, Dec 2025](https://www.pledgebox.com/post/crowdfunding-for-video-games)) |

*\*BackerKit tiered external campaign fee (published April 1, 2021): `2.00%` up to \$50K, `1.85%` (\$50K–\$100K), `1.70%` (\$100K–\$250K), `1.55%` (\$250K–\$500K), `1.40%` (\$500K–\$1M), `1.25%` (\$1M–\$2.5M), `1.10%` (\$2.5M+); capped at `$5/backer` if average pledge exceeds `$250`.*

### Worked Pledge Manager Fee Trap: \$100K Base + \$30K Post-Campaign Volume

Suppose a **\$100,000** Kickstarter video game collects **\$20,000** in post-campaign add-ons/late pledges (**+20% lift**, inside the agency **10%–25%** benchmark and near BackerKit's **15%** average) plus **\$10,000** in collected shipping (**\$30,000 total**, **500 transactions** at \$60 avg; `Illustrative Model`, verified via `verify_ch16.py`):

| Pledge Manager Option | Base Campaign Fee | Post-Campaign % Fee + Processing | Total PM Cost (USD) | % of \$30K Post-Camp |
| :--- | :---: | :---: | :---: | :---: |
| **PledgeBox** *(3% on \$20K upsells only)* | \$0.00 | \$600 + \$1,020 Stripe (`2.9%+$0.30`) | **\$1,620.00** | 5.40% |
| **PledgeBox** *(3% on all \$30K collected)* | \$0.00 | \$900 + \$1,020 Stripe (`2.9%+$0.30`) | **\$1,920.00** | 6.40% |
| **Gamefound Native** *(if launched on GF)* | \$0.00 | \$1,500 (`5%`) + \$1,000 (`3%+$0.20`) | **\$2,500.00** | 8.33% |
| **BackerKit Native** *(if launched on BK)* | \$0.00 | \$1,500 (`5%`) + \$1,020 Stripe | **\$2,520.00** | 8.40% |
| **Kickstarter Native PM** *(KS-launched)* | \$0.00 | \$1,500 (`5%`) + \$1,050 (`3%+$0.30`) | **\$2,550.00** | 8.50% |
| **BackerKit External PM** *(KS-launched)* | **\$1,925.00**\* | \$1,050 (`3.5%`) + \$1,020 Stripe | **\$3,995.00** | **13.32%** |

*\*Assessed on \$100K gross (`$50K×2.00% + $50K×1.85%`); on \$95K collected it drops slightly to \$1,832.50 (total \$3,902.50).*

**Key Senior PM Insight:** On pure fees, **BackerKit External PM costs \$1,445 *more* than Kickstarter Native PM** at \$30K post-campaign volume—and only **breaks even once post-campaign volume exceeds \$120,312.50** on a \$100K base (`$1,925 ÷ (8.0% - 6.4%)`)! For most digital/light-physical indie games, **Kickstarter Native PM** (keeping backers inside one login with built-in EU/UK VAT + Tariff Manager) or **PledgeBox** wins cleanly on cost, unless you need BackerKit's dedicated backer support queue, custom failed-pledge recovery, or complex multi-wave SKU logic.

### Recurring Community Funding: Patreon, Ko-fi & Buy Me a Coffee (2026 Economics)

Unlike Kickstarter's one-shot spike, recurring platforms monetize monthly devlogs, alpha builds, or art packs. However, **2025–2026 fee hikes and Apple's iOS cut fundamentally altered take-home math**:

- **Patreon's August 4, 2025 Reset & iOS Trap:** New pages published after August 4, 2025 pay a flat **10% platform fee** + `2.9% + $0.30` US card processing + `2.5%` FX + `$0.25` direct deposit (`Disclosed Actual`, [Patreon Fees Overview, Nov 2026](https://support.patreon.com/hc/en-us/articles/11111747095181-Creator-fees-overview)). Legacy creators (5% Founders / 8% Pro / 11% Merch) keep old rates **only** if never unpublished—even briefly! All legacy billing migrated to subscription billing by **November 1, 2026**. Worse, eligible purchases inside **Patreon's iOS app incur Apple's 30% App Store fee** *plus* Patreon's 10% platform fee (no Stripe fee) and a **75-day payout hold** ([Patreon iOS Docs, Nov 2026](https://support.patreon.com/hc/en-us/articles/27991664769677-How-iOS-in-app-purchases-work-on-Patreon); [Built by Foundry, Sep 2026](https://www.builtbyfoundry.io/blog/patreon-vs-ko-fi-2026-same-1000-month-189-or-101)). Always direct fans to **web checkout** (or enable Patreon's default iOS markup option so iOS buyers absorb Apple's cut!).
- **Ko-fi's Quiet Default Change:** New creators start on **Standard (5% on everything including tips)** to unlock supporter-only posts; switching off Standard (**Free**) restores **0% on one-off tips** but removes gated posts! **Ko-fi Gold (`$12/mo`, annual retired)** removes the 5% fee across all revenue—**breaking even at \$240/month**—but subscribe *before* opening memberships, as pre-Gold Stripe memberships stay locked at 5% and Standard must be manually toggled off ([Built by Foundry, Sep 2026](https://www.builtbyfoundry.io/blog/patreon-vs-ko-fi-2026-same-1000-month-189-or-101)).
- **Buy Me a Coffee (BMC):** Flat **5%** platform fee + Stripe `2.9% + $0.30` + `0.5%` subscription surcharge + `0.5%` payout surcharge (no monthly plan to eliminate the 5%; [Built by Foundry, Dec 2026](https://www.builtbyfoundry.io/blog/ko-fi-vs-buy-me-a-coffee-2026-899-or-853-same-1000-month)).

| Platform Plan | Monthly Scenario: `200 × $5 = $1,000/mo` *(Net / %)* | Monthly Scenario: `500 × $10 = $5,000/mo` *(Net / %)* | Key Operational Note |
| :--- | :---: | :---: | :--- |
| **Ko-fi Gold** (`$12/mo` + Stripe) | **\$899.00** *(89.9%)* | **\$4,693.00** *(93.9%)* | Best margin above \$240/mo; you handle VAT/disputes |
| **Ko-fi Standard** (`5%` + Stripe) | **\$861.00** *(86.1%)* | **\$4,455.00** *(89.1%)* | Lowest friction <\$240/mo with gated devlogs |
| **Buy Me a Coffee** (`5%`+Stripe+`1%` add'l) | **\$851.00** *(85.1%)* | **\$4,405.00** *(88.1%)* | Clean UX; no fee-waiver tier |
| **Patreon Legacy Pro** (`8%`+proc+`$0.25`) | **\$830.75** *(83.1%)* | **\$4,304.75** *(86.1%)* | Pre-Aug 4, 2025 accounts only; **never unpublish!** |
| **Patreon Standard** (`10%`+proc+`$0.25`) | **\$810.75** *(81.1%)* | **\$4,204.75** *(84.1%)* | Smart declined-card retries, VAT handling, video host |
| **Patreon iOS (if absorbed)**\* | **\$600–\$630** *(60%–63%)* | **\$3,000–\$3,150** *(60%–63%)* | **\$370–\$400/mo** lost per \$1K unless marked up on iOS! |

*\*Range reflects whether Patreon's 10% applies to gross (`$600`) or post-Apple net (`$630`); Patreon's fee table notes creators should leave markup enabled by default (`Illustrative Model`, verified via `verify_ch16.py`; matches [Built by Foundry, Sep 2026](https://www.builtbyfoundry.io/blog/patreon-vs-ko-fi-2026-same-1000-month-189-or-101) to the cent on web rates).*

**Strategic Reality Check for Indies:** Recurring devlog platforms work superbly for **long-tail cult solo/duo studios**—most famously *Bay 12 Games* (*Dwarf Fortress*), which launched Patreon in 2015 and compounded community patronage to **~\$165,000/yr in 2022 (~`$975,000` over a decade)** before its Steam release exploded past **\$7.2 million** in weeks (`Disclosed Actual`, [Game Developer, 2023](https://www.gamedeveloper.com/business/bay-12-games-has-earned-over-7-2-million-since-launching-dwarf-fortress)). For a standard 12-to-24-month indie PC game, however, monthly patrons expect *monthly playable builds and devlogs*, turning engineering time into community content production for typically **\$300–\$2,000/month**—far better deployed as a zero-expectation **Ko-fi tip link** while concentrating development on a Steam launch.

### Backer "Design-Tier Creep" & Stretch-Goal Forensics

The silent killer of funded video game campaigns is **under-priced scope disguised as rewards**:

- **Custom Backer Content Traps:** Selling *"Design a boss / NPC / questline for \$500–\$2,500"* sounds like pure margin, yet each custom character requires concept art, backer email approvals (often months of back-and-forth), animation rigging, narrative integration, localization, and QA—easily costing **\$2,000–\$10,000+ in loaded studio hours**. Even Team Cherry's 2014 *Hollow Knight* backer character *Steel Assassin Sharpe* was cut from the original game and only scheduled for *Silksong*'s free *Steelslayer* expansion announced **December 23, 2026—12 years later** (`Disclosed Actual`, [Wikipedia, Dec 2026](https://en.wikipedia.org/wiki/Hollow_Knight:_Silksong)).
- **Stretch-Goal Debt:** *Shovel Knight* spent **nearly six years post-launch** (to December 2019) delivering three boss campaigns and *Showdown*. *Bloodstained* canceled its **\$5M roguelike dungeon** stretch goal in 2020 ([PC Games Insider, 2020](https://www.pcgamesinsider.biz/news/70616/bloodstained-ritual-of-the-night-bails-on-5m-kickstarter-stretch-goal-pledge/)). *Mighty No. 9* committed to 8+ platforms (PC, PS3/PS4, X360/X1, Wii U, 3DS, Vita) that fractured engineering across porting partners. Indie RPG *Witchmarsh* became a cautionary decade-long delay trying to honor **12 bespoke playable investigators** with branching dialogue ([Witchmarsh BackerKit Updates](https://witchmarsh.backerkit.com/hosted_preorders/project_updates)).
- **The Senior PM Fix — Universal, Low-Engineering Stretch Goals:** Follow *Foolish Mortals*' principle ([Indie Bandits, 2023](https://indiebandits.com/2023/06/12/how-to-run-a-successful-kickstarter/)): **only offer stretch goals that benefit 100% of backers** (not single-language localizations) and cost **fixed, predictable contractor cash**—extra soundtrack tracks, voice-acted lines, cosmetic palettes, photo mode, or museum galleries—*never* new game modes, multiplayer netcode, or additional console ports until you have signed quotes covering **2× the engineering estimate**. Cap high-tier "creative input" rewards strictly to **naming pools, portrait frames, pet skins, or flavor-text gravestones** with explicit studio veto clauses and submission deadlines.

---

## 16.5 Equity Crowdfunding & Fan-Investment Pitfalls (Fig, Republic & SEC Reg CF)

Whenever reward crowdfunding feels too small, founders ask: *"What if we just sell shares or revenue share directly to fans?"* Empirical history answers bluntly: **for 99% of 1–5 person indie studios, equity crowdfunding is strictly worse than reward crowdfunding, publisher deals, or grants.**

### Fig's Rise, Republic Acquisition & Shutdown (2015–2023)

Launched in August 2015 by former Double Fine COO Justin Bailey, **Fig** pioneered hybrid reward + unaccredited securities investing via SEC Regulation A+ "Fig Gaming Shares" tied to single-game revenue shares. Its golden-era roster looked dazzling: *Outer Wilds* (**220%** investor return), *Phoenix Point* (**255%**), and *Kingdoms & Castles* (**300%**), averaging **118%** returns across early payouts (`Disclosed Actual` company claims, [GamesIndustry.biz, Apr 2020](https://www.gamesindustry.biz/republic-acquires-fig)). Yet structural cracks appeared fast:

- **M&A Conflict:** When Microsoft acquired Double Fine, *Psychonauts 2*'s ongoing sales-linked payouts converted into a one-time fixed buyout; when Embracer Group acquired Gearbox, Gearbox dropped reserved Fig investments ([PC Gamer, May 2023](https://www.pcgamer.com/crowdfunding-website-fig-is-no-more/)).
- **Platform Pivot & Liquidation:** **Republic acquired Fig in April 2020**, redirecting it toward broader startup/hardware offerings—most notoriously the *Intellivision Amico* microconsole (whose SEC Reg A+ offering sought up to **\$13.76M** with **\$201,000** in estimated offering expenses alone; [SEC EDGAR Filing](https://www.sec.gov/Archives/edgar/data/1658966/000121390020032092/ea128494-1aa7_figpublishing.htm)). On **May 28, 2023**, Republic **permanently shut down the Fig website**, absorbing residual obligations into Republic ([PC Gamer, May 2023](https://www.pcgamer.com/crowdfunding-website-fig-is-no-more/)). No dedicated, scaled video game equity crowdfunding platform has replaced it as of December 2026.

### US SEC Regulation Crowdfunding (Reg CF): Legal & Accounting Realities (2026)

Issuing securities to US retail fans generally requires **SEC Regulation Crowdfunding (Reg CF)**—an expensive, heavily regulated capital-markets process (`Disclosed Actual`, [SEC Reg CF Issuer Guide](https://www.sec.gov/resources-small-businesses/small-business-compliance-guides/regulation-crowdfunding-guidance-issuers)):

- **Eligibility & Caps:** **US-organized entities only** (non-US indies must form a US parent C-Corp); **\$5,000,000** 12-month rolling max; must run exclusively through **one** SEC/FINRA-registered portal (Wefunder, StartEngine, Republic). Non-accredited investors face annual limits (`greater of $2,500 or 5%` if income/net worth `<$124K`; `10%` capped at `$124K` otherwise).
- **3-Tier Financial Statement Regime:** `≤$124,000`: officer-certified financials + tax returns. `$124,001–$618,000`: **independent CPA review** (commonly **\$7,500–\$15,000** for two years of GAAP financials). `>$618,000`: **CPA audit** (**\$25,000–\$60,000+**), *except* first-time Reg CF issuers raising up to **\$1,235,000** may use CPA-reviewed statements ([SEC Reg CF Issuer Guide](https://www.sec.gov/resources-small-businesses/small-business-compliance-guides/regulation-crowdfunding-guidance-issuers); [Beancount Guide, May 2026](https://beancount.io/blog/2026/05/18/regulation-crowdfunding-section-4a6-startups-raise-5-million-public-form-c-sec-funding-portals-safe-notes-bookkeeping-guide)).
- **Ongoing Compliance & Ad Restrictions:** Must file **`Form C`** on EDGAR, **`Form C-U`** progress updates, and annual **`Form C-AR`** within **120 days** of fiscal year-end until filing 1 report with `<300` holders of record or 3 reports with `≤$10M` assets (`Form C-TR` exit). Rule 204 strictly restricts advertising offering terms outside portal links—violating it creates **investor rescission liability**.

### Worked \$250,000 Raise Comparison: Reg CF vs. Digital Kickstarter

Comparing a **\$250,000** headline raise across **Wefunder**, **StartEngine**, and a **Digital Kickstarter** (`Illustrative Model`, verified via `verify_ch16.py`; platform fee actuals from [Crowdfunded Wealth, Oct 2026](https://www.crowdfundedwealth.com/reviews/wefunder-review) and [Angel Investors Network, Jun 2026](https://angelinvestorsnetwork.com/capital-raising/startengine-review-2026-equity-crowdfunding-platform)):

| Metric (\$250,000 Gross Raise) | Wefunder (Reg CF) | StartEngine (Reg CF) | Digital Kickstarter (`$50` avg) |
| :--- | :---: | :---: | :---: |
| Platform Commission + Setup | \$19,750 *(`7.9%` cash)* | \$31,250 *(`8.5%` mid of `7–10%` + `$10K`)* | \$11,875 *(`5%` on \$237.5K coll.)* |
| Payment Processing / Dropped Pledges | Investor pays `2%–5.5%` | Investor pays `3.5%` (cap \$700) | -\$12,500 drop; -\$8,550 Stripe |
| Legal / Form C + CPA Review (Yr 1) | -\$25,000 *(`$15K` legal + `$10K` CPA)* | -\$25,000 *(`$15K` legal + `$10K` CPA)* | \$0 (marketing -\$10K; supp. -\$2.5K) |
| **Year-1 Net Cash Before Income Tax** | **\$205,250** *(82.1%)* | **\$193,750** *(77.5%)* | **\$204,575** *(81.8%)* |
| 3-Yr Ongoing Admin / Transfer Agent | -\$3,000 *(`$1K/yr` max)* | -\$10,500 *(`$3.5K/yr` est.)* | \$0 |
| **3-Year Net Cash Before Income Tax** | **\$202,250** *(80.9%)* | **\$183,250** *(73.3%)* | **\$204,575** *(81.8%)* |
| **Equity Dilution & Tax Status** | **Dilutes studio** (+ no tax on cap. contrib.) | **Dilutes studio + `2%` warrant!** (+ cap. contrib.) | **0% equity diluted** *(ordinary taxable income!)* |

*Note the subtle tax trade-off: **equity Reg CF proceeds are non-taxable capital contributions**, whereas Kickstarter rewards are **ordinary taxable income** ([Blue Cloud CPA, Dec 2026](https://bluecloudcpa.com/guides/small-business-crowdfunding-kickstarter-income-tax)). Even so, a break-even indie studio burning \$204K on development payroll/contractors in the same tax year neutralizes most corporate income tax—keeping 100% ownership **and** banking 4,750 paying pre-launch fans!*

### Cap-Table Pollution & Secondary Illiquidity

Two final traps kill equity crowdfunding for growth-oriented studios ([GrowthTurbine, May 2026](https://growthturbine.com/blogs/venture-capital-vs-equity-crowdfunding-cap-table-dilution); [Angel Investors Network, Jun 2026](https://angelinvestorsnetwork.com/capital-raising/startengine-review-2026-equity-crowdfunding-platform)):

1. **Cap-Table Pollution Killing Publishers & M&A:** Placing 500–2,000 retail shareholders directly onto your common-stock ledger scares off institutional VCs, strategic acquirers, and corporate publishers—chasing down hundreds of retail signatures for charter amendments or asset sales is operationally crippling, and crossing **2,000 holders of record** (or 500 non-accredited) risks **Exchange Act §12(g) public reporting**! Even if using an **Investment Company Act Rule 3a-9 SPV** (single-line LLC co-issuer; [SEC Reg CF Issuer Guide](https://www.sec.gov/resources-small-businesses/small-business-compliance-guides/regulation-crowdfunding-guidance-issuers)), founders still absorb annual Form C-AR filings, K-1 admin, and perpetual investor-relations drag from fans who check quarterly reports like day traders.
2. **Brutal Secondary Illiquidity:** Reg CF shares carry a **12-month statutory resale lockup**. Even on *StartEngine Secondary* ATS, round-trip transaction fees hit **8.5%** (`3.5%` buyer + `5%` seller), trades clear in **30+ days** with no execution guarantee, and historical portfolio exit rates sit around **1.2%** (`Third-Party Estimate`, [Angel Investors Network, Jun 2026](https://angelinvestorsnetwork.com/capital-raising/startengine-review-2026-equity-crowdfunding-platform)). Selling illiquid startup equity in a hit-driven single-game studio to unsophisticated fans invites intense community backlash whenever a project misses schedule or pivots.

**Quick Capital-Routing Key** (choosing the lowest-friction funding rail by stage):
- **Pre-vertical-slice runway:** Self-fund, grants, or micro-funds (skip both Kickstarter and Reg CF).
- **Multi-year cult solo sim or mod tool:** Ko-fi Gold or web-first Patreon (avoid Apple's 30% iOS fee).
- **Playable vertical slice + 1,000–8,000+ followers:** 30-day digital-first Kickstarter (finishing fund + Steam wishlist halo).
- **Hardware or collector merch SKU:** Post-launch *Fangamer*, *Makeship*, or *Limited Run Games* licensing (avoid tariff exposure).
- **\$500K–\$2M+ full development budget:** Publisher, angel, or Early Access (skip Reg CF cap-table pollution).

---

## 16.6 Senior PM Execution Tools: Crowdfunding Go/No-Go Scorecard & Reward-Tier Margin Worksheet

### Tool 1: 12-Criterion Crowdfunding Go/No-Go Scorecard (60 Points)

Score each item honestly **0–5** (`0` = absent / critical blocker; `3` = partial; `5` = verified with evidence) **60 days before opening your pre-launch page**:

| # | Gate Criterion | 0 Points (Stop Sign) | 3 Points (Borderline) | 5 Points (Launch-Ready) | Score |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | **Playable Build & GIFs** | Concept art / CGI only | Short gameplay clip, no demo | Release-quality vertical slice + public demo | /5 |
| 2 | **Pre-Launch List Capacity** | <500 total followers | Covers 15%–29% Day-1 goal | Covers **≥40%** Day-1 goal (e.g., 12% KS follow) | /5 |
| 3 | **Steam Page & AppID** | No Steam page yet | Live page, <2K wishlists | Confirmed AppID + ≥5K–10K wishlists | /5 |
| 4 | **Campaign Duration Lock** | Planned 45–60 days | Unsure | **≤30 days** (Steamworks key compliance) | /5 |
| 5 | **Goal Calibration** | Full dream dev budget | Stretch-dependent survival | Ships cleanly at **100% funded** (after cuts) | /5 |
| 6 | **Fee & Drop-Off Buffer** | Models 100% of green bar | Deducts 8% KS+Stripe only | Models **5% drop + 5% KS + 3.5%–5% FX** | /5 |
| 7 | **Physical Fulfillment Hygiene** | Custom factory boxes, raw guess | Flat shipping table quoted | **Digital-only** OR DDP/3PL quotes + tariff pad | /5 |
| 8 | **Calendar-Year Tax Plan** | Dec launch, cash-basis, no CPA | Aware, informal reserve | **Q1–Q2 launch** OR accrual/§451(c) CPA review | /5 |
| 9 | **Reward & Tier Scope Cap** | Open-ended NPC/boss promises | Capped tiers, no veto text | Strict cosmetic/name pools + studio veto | /5 |
| 10 | **Stretch-Goal Discipline** | Ports/netcode at +\$20K | Mixed tiers, loose quotes | **Universal**, low-risk, 2× cost-buffered | /5 |
| 11 | **Creator / Press Readiness** | Cold launch, no outreach | 5–10 small contacts | Demo keys sent 2–4 wks pre-launch + press kit | /5 |
| 12 | **Anti-Scam & Admin Plan** | Uncapped \$10K joke tier | Basic FAQ | Tier caps (prevents *Lawn Mowing Sim 2* drop) + Steam review plan | /5 |

**Decision Thresholds:** **`48–60` = Green Light** (proceed to launch checklist); **`36–47` = Conditional Hold** (delay 60–90 days to grow followers, strip physical SKUs, or lock CPA/demo); **`0–35` = Red Light / Pivot** (skip Kickstarter; route effort to Steam Next Fest, Early Access, publisher pitching, or cultural grants).

### Tool 2: Copyable Reward-Tier Unit-Margin & Scope-Risk Worksheet

Use this worksheet (`Illustrative Model` rows populated for an indie action-RPG; replace numbers with factory quotes before locking tiers—remember **tiers become permanently locked once a single backer pledges**!):

| Tier Name | Price | Format | BOM / Direct Cost | Freight + Tariff (20% US Base) | Ship Gap *(Actual − Charged)* | KS+Stripe+PM *(US 8%+\$0.30)* | Dev Hrs *(Loaded @ \$50/hr)* | **Net Margin (\$ / %)** | Hard Cap | Risk |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| *Supporter (Credits)* | \$10 | Digital | \$0.00 | \$0.00 | \$0.00 | \$1.10 | 0.02 hr (\$1) | **\$7.90** *(79%)* | None | Low |
| *Core Game Key* | \$25 | Digital | \$0.00 | \$0.00 | \$0.00 | \$2.30 | 0.00 hr (\$0) | **\$22.70** *(91%)* | None | Low |
| *Deluxe Digital (OST+Art)* | \$45 | Digital | \$0.00 | \$0.00 | \$0.00 | \$3.90 | 0.00 hr (\$0) | **\$41.10** *(91%)* | None | Low |
| *Pet / Gravestone Name* | \$150 | Digital | \$0.00 | \$0.00 | \$0.00 | \$12.30 | 0.50 hr (\$25) | **\$112.70** *(75%)* | 50 | Low |
| *Collector Box (Self-Mfg)* | \$100 | Physical | \$18.00 | \$6.66 | \$6.50 | \$10.30\* | 0.50 hr (\$25) | **\$33.54** *(34%)*\* | 1,000 | **HIGH** |
| *Custom Boss NPC* | \$1,000 | Digital | \$0.00 | \$0.00 | \$0.00 | \$80.30 | **40+ hr (\$2,000)** | **-\$1,080.30** *(-108%!)* | 0 *(CUT)* | **FATAL** |
| `[Your Tier]` | `$___` | `Dig/Phys` | `$___` | `$___` | `$___` | `$___` | `___ hr` | `$___ (___%)` | `___` | `L/M/H` |

*\*Note: Self-manufactured `$100` Collector Box assumes `$4.50` freight + `60% US × $18 × 20% = $2.16` blended tariff (`$6.66`), plus `$8.30` US KS/Stripe and `$2.00` BackerKit 2.00% base fee (`$10.30`)—earning only **\$33.54** margin per unit (before any dropped-pledge share) and **turning negative** under a 145% tariff spike + freight overshoot! Always compare against licensing a zero-inventory partner post-launch.*

### Tool 3: Seven Non-Negotiable Launch & Post-Campaign Control Gates

1. **Build the Audience First, Launch Second:** Never open Kickstarter hoping platform browse traffic saves a cold page—verify **≥30%–40% Day-1 goal coverage** from real KS followers or niche community channels before locking launch day.
2. **Respect Steam's 30-Day & Review Rules:** Run **≤30 days**, hold a confirmed AppID before referencing Steam keys, cap `Release State Override` betas at ≤2,500 keys (use Steam Playtest above that), and **never** sell pre-release Steam keys in ongoing Late Pledges.
3. **Default to Digital-Only (or Post-Launch Merch Partners):** Defer collector boxes, plushies, and vinyl to zero-inventory specialists (*Makeship*, *Fangamer*, *Limited Run Games*) until *after* product-market fit—unless your studio hires a dedicated logistics broker quoting DDP bulk freight and HTS tariffs.
4. **Separate Shipping, VAT & Tariffs in the Pledge Manager:** Reward prices lock permanently upon backing; collect exact zone shipping, IOSS/EU/UK VAT, and US tariff surcharges (via Kickstarter Tariff Manager or BackerKit) post-campaign—and pass IOSS numbers electronically to prevent double-VAT courier holds.
5. **Kill December Launches & Cash-Basis Surprises:** Run Q1–Q2 campaigns when possible so Year-1 payroll/development expenses offset advance-sales income; engage a CPA regarding **IRC § 451(c)** accrual deferral before spending campaign proceeds.
6. **Price Pledge Managers by Breakeven, Not Brand:** Audit BackerKit's tiered campaign fee against **Kickstarter Native PM** (remember the **\$120K+ post-campaign breakeven** on a \$100K raise) and **PledgeBox** before migrating backers off-platform.
7. **Reject Equity Crowdfunding for Core Indie Production:** Unless building a multi-game US C-Corp platform play with \$500K+ raised via a Rule 3a-9 SPV and dedicated securities counsel, stay completely off Reg CF—keep **100% of your cap table clean** for future publishers, strategic partners, and Game #2.

---

## References

- [Adam Webb — Kickstarter US Tariffs: What Creators Actually Pay in 2026 (Sep 29, 2026)](https://adamwebb.pro/blog/kickstarter-us-tariffs/)
- [Angel Investors Network — StartEngine Review 2026: Honest Assessment for Investors (Jun 29, 2026)](https://angelinvestorsnetwork.com/capital-raising/startengine-review-2026-equity-crowdfunding-platform)
- [ArtPlay — Bloodstained Kickstarter Ends at \$5.5M, All Goals Unlocked (Jun 13, 2015)](https://artplay.co.jp/en/news/bloodstained-kickstarter-result/)
- [BackerKit — Crowdfunding Platform Plans & Pricing](https://www.backerkit.com/pricing)
- [BackerKit — Pledge Manager Pricing Calculator](https://www.backerkit.com/pricing/pledge_manager)
- [BackerKit Blog — Chapter 1: Dealing with Failed Payments](https://blog.backerkit.com/guides/post-campaign-guide/dealing-with-failed-payments/)
- [BackerKit Help — Frequently Asked Questions (Dec 23, 2026)](https://help.backerkit.com/article/649-frequently-asked-questions)
- [BackerTracker — Sea of Stars Kickstarter Record](https://www.backerkit.com/projects/sabotagestudio/sea-of-stars)
- [Beancount — Regulation Crowdfunding: CPA Review & Audit Costs (May 18, 2026)](https://beancount.io/blog/2026/05/18/regulation-crowdfunding-section-4a6-startups-raise-5-million-public-form-c-sec-funding-portals-safe-notes-bookkeeping-guide)
- [Blue Cloud CPA — Crowdfunding and Kickstarter Income: When It's Taxable (Dec 8, 2026)](https://bluecloudcpa.com/guides/small-business-crowdfunding-kickstarter-income-tax)
- [Built by Foundry — Ko-fi vs Buy Me a Coffee 2026 Fees (Dec 6, 2026)](https://www.builtbyfoundry.io/blog/ko-fi-vs-buy-me-a-coffee-2026-899-or-853-same-1000-month)
- [Built by Foundry — Patreon vs Ko-fi in 2026: \$189 or \$101 (Sep 30, 2026)](https://www.builtbyfoundry.io/blog/patreon-vs-ko-fi-2026-same-1000-month-189-or-101)
- [CompaniesHistory — Crowdfunding Success Rate Statistics (Oct 16, 2026)](https://www.companieshistory.com/crowdfunding-success-rate/)
- [Crowdfunded Wealth — Wefunder Review 2026: Fees and 2,912 Form C Filings (Oct 11, 2026)](https://www.crowdfundedwealth.com/reviews/wefunder-review)
- [Fulfillrite — USA Tariffs: What Ecommerce & Kickstarter Brands Must Know (Jul 23, 2026)](https://fulfillrite.com/blog/usa-tariffs-what-ecommerce-kickstarter-brands-must-know/)
- [Game Developer — Bay 12 Games Has Earned Over \$7.2M Since Launching Dwarf Fortress (2023)](https://www.gamedeveloper.com/business/bay-12-games-has-earned-over-7-2-million-since-launching-dwarf-fortress)
- [GameDiscoverCo — What Worked for Video Game Crowdfunding in 2025? (Feb 10, 2026)](https://newsletter.gamediscover.co/p/what-worked-for-video-game-crowdfunding)
- [Gamefound Blog — Gamefound Acquires Indiegogo (Jul 24, 2025)](https://gamefound.com/en/blog/post/gamefound-acquires-indiegogo)
- [Gamefound Knowledge Base — Fees (Aug 10, 2026)](https://help.gamefound.com/article/284-fees-for-projects-funded-on-gamefound)
- [GamesIndustry.biz — "Crowdfunding Is Fundamentally a Marketing and a Community Exercise" (Sep 25, 2026)](https://www.gamesindustry.biz/crowdfunding-is-fundamentally-a-marketing-and-a-community-exercise-what-developers-need-to-know-about-funding-a-game-with-kickstarter-in-2026)
- [GamesIndustry.biz — Republic Acquires Fig (Apr 17, 2020)](https://www.gamesindustry.biz/republic-acquires-fig)
- [Game World Observer — The Future of the Creators of Shovel Knight Depends on Mina the Hollower (Dec 2, 2025)](https://gameworldobserver.com/2025/12/02/the-future-of-the-creators-of-shovel-knight-is-uncertain-and-depends-on-the-success-of-their-next-game)
- [GrowthTurbine — Venture Capital vs. Equity Crowdfunding: Cap Table & Dilution (May 20, 2026)](https://growthturbine.com/blogs/venture-capital-vs-equity-crowdfunding-cap-table-dilution)
- [ICO Partners — Kickstarter & Video Games in 2025 (Feb 5, 2026)](https://medium.com/icopartners/kickstarter-video-games-in-2025-90f15c2fd7bd)
- [IGN SEA — Fake Indiegogo Page for 'Coral Island' Collects Over US\$4,000 (Mar 12, 2021)](https://sea.ign.com/sea-indie-games/169685/news/indiegogo-scammers-making-money-off-ofindonesian-farming-simulator-coral-island)
- [Indie Bandits — How to Run a Successful Kickstarter According to Indie Devs (Jun 12, 2023)](https://indiebandits.com/2023/06/12/how-to-run-a-successful-kickstarter/)
- [Joe Starzyk CPA — Kickstarter Tax Issues: Is It Taxable?](https://starzykcpa.com/kickstarter-tax-issues-is-it-taxable/)
- [Kickstarter — Coral Island Campaign Page](https://www.kickstarter.com/projects/coralisland/coral-island-reimagining-the-farm-sim-game)
- [Kickstarter — Fees: United States](https://www.kickstarter.com/help/fees)
- [Kickstarter — Hollow Knight Campaign Page](https://www.kickstarter.com/projects/11662585/hollow-knight)
- [Kickstarter — Legal Center / Section 7 Fees](https://legal.kickstarter.com/)
- [Kickstarter — Mighty No. 9 FAQ Page](https://www.kickstarter.com/projects/mightyno9/mighty-no-9/faqs)
- [Kickstarter — Mina the Hollower Campaign Page](https://www.kickstarter.com/projects/yachtclubgames/mina-the-hollower)
- [Kickstarter Blog — 2024 Was a Big Year for Games on Kickstarter (Feb 5, 2025)](https://updates.kickstarter.com/kickstarter-biggest-platform-for-games/)
- [Kickstarter Blog — Built With Creators: How Kickstarter's Pledge Manager Has Grown (Aug 18, 2026)](https://updates.kickstarter.com/built-with-creators-how-kickstarters-pledge-manager-has-grown-since-launch/)
- [Kickstarter Blog — How To Reduce Tariff Costs: Tips for Kickstarter Creators (Feb 22, 2026)](https://updates.kickstarter.com/how-to-reduce-tariff-costs-tips-for-kickstarter-creators/)
- [Kickstarter Blog — Video Games Are Leveling Up on Kickstarter (May 4, 2026)](https://updates.kickstarter.com/video-games-are-leveling-up-on-kickstarter/)
- [MobileSyrup — Sabotage Wraps Sea of Stars Kickstarter (Apr 20, 2020)](https://mobilesyrup.com/2020/04/20/quebec-city-sabotage-sea-of-stars-canada-kickstarter/)
- [Patreon Help Center — Creator Fees Overview (Nov 24, 2026)](https://support.patreon.com/hc/en-us/articles/11111747095181-Creator-fees-overview)
- [Patreon Help Center — How iOS In-App Purchases Work on Patreon (Nov 9, 2026)](https://support.patreon.com/hc/en-us/articles/27991664769677-How-iOS-in-app-purchases-work-on-Patreon)
- [PC Gamer — Crowdfunding Website Fig Is No More (May 29, 2023)](https://www.pcgamer.com/crowdfunding-website-fig-is-no-more/)
- [PC Games Insider — Bloodstained Bails on \$5M Kickstarter Stretch Goal (Mar 4, 2020)](https://www.pcgamesinsider.biz/news/70616/bloodstained-ritual-of-the-night-bails-on-5m-kickstarter-stretch-goal-pledge/)
- [PledgeBox — Crowdfunding for Video Games: Launch and Master Campaign (Dec 1, 2025)](https://www.pledgebox.com/post/crowdfunding-for-video-games)
- [Reddit r/kickstarter — Pre-Launch Follower Conversion Dataset Discussion (Jan 22, 2025)](https://www.reddit.com/r/kickstarter/comments/1i6x81y/are_there_strong_statistics_around_followers_of/)
- [Samit Patel — The First 48 Hours on Kickstarter: What Early Funding Predicts (Dec 22, 2026)](https://samitpatel.net/kickstarter-first-48-hours/)
- [Scale Up Lab — Kickstarter Strategy Guide: Plan, Launch & Grow in 2026 (Sep 21, 2026)](https://www.thescaleuplab.com/blog/kickstarter-strategy-guide)
- [SEC EDGAR — Fig Publishing, Inc. Form 1-A/A (Intellivision Amico Offering)](https://www.sec.gov/Archives/edgar/data/1658966/000121390020032092/ea128494-1aa7_figpublishing.htm)
- [SEC.gov — Regulation Crowdfunding: Guidance for Issuers (Oct 16, 2024)](https://www.sec.gov/resources-small-businesses/small-business-compliance-guides/regulation-crowdfunding-guidance-issuers)
- [Steam News — Foolish Mortals Kickstarter Live (Oct 8, 2022)](https://store.steampowered.com/news/app/1848440/view/3287089315693513102)
- [Steam Page Analyzer — Famous Indie Game Development Budgets: Hollow Knight (Jun 25, 2026)](https://www.steampageanalyzer.com/blog/famous-indie-game-development-budgets)
- [Steamworks Documentation — Steam Keys (Crowdfunding Rules)](https://partner.steamgames.com/doc/features/keys)
- [Stonemaier Games — We Are Suing the Executive Branch (Apr 21, 2025)](https://stonemaiergames.com/we-are-suing-the-president/)
- [Supreme Court of the United States — Learning Resources, Inc. v. Trump, 607 U.S. (Feb 20, 2026)](https://www.supremecourt.gov/opinions/25pdf/24-1287_4gcj.pdf)
- [TCF — Indiegogo vs Kickstarter in 2026: Fees, Rules & Differences (Nov 1, 2026)](https://www.tcf.team/blog/indiegogo-vs-kickstarter)
- [Trapster — Kickstarter for Video Games in 2026: Real Numbers and a Plan (Nov 16, 2026)](https://www.trapster.gg/blog/kickstarter-for-games)
- [Wargamer — Supreme Court Tariff Ruling Brings Board Game Creators Relief (Feb 23, 2026)](https://www.wargamer.com/board-games/supreme-court-tariffs)
- [Wikipedia — Foolish Mortals](https://en.wikipedia.org/wiki/Foolish_Mortals)
- [Wikipedia — Hollow Knight: Silksong](https://en.wikipedia.org/wiki/Hollow_Knight:_Silksong)
- [Wikipedia — Mighty No. 9](https://en.wikipedia.org/wiki/Mighty_No._9)
- [Wikipedia — Shovel Knight](https://en.wikipedia.org/wiki/Shovel_Knight)
- [Witchmarsh — BackerKit Project Updates](https://witchmarsh.backerkit.com/hosted_preorders/project_updates)

---

[← Topic Index](../README.md) | [← Previous](./15_ai_slop_shovelware_and_deceptive_techniques.md) | [Next →](./17_early_access_vs_straight_to_1_0_economics.md)
