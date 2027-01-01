[← Topic Index](../README.md) | [← Previous](./31_dual_ecosystem_monetization_and_unit_economics.md) | [Next →](./33_execution_playbooks_by_product_profile.md)

# Chapter 12: Contrasting Candidate Product Profiles — Five Strategic Blueprints Across Micro, Lean Indie & Live-Ops Budgets

## 12.1 Avoiding the "One-Size-Fits-All" Casual Puzzle Trap

When leadership teams greenlight "a casual puzzle game," they routinely mash incompatible templates into a single pitch deck: *Peggle*'s juicy arcade craft, *Dorfromantik*'s cozy Steam tail, *Slay the Spire*'s run replayability, and *Royal Match*'s billion-dollar LTV—all staffed with five developers and \$250,000. That mismatch is the fastest way to burn runway.

Rather than prescribing a single winning formula, this chapter presents **five contrasting, open candidate product profiles** spanning **Micro (\$50K–\$150K)**, **Lean Indie (\$150K–\$750K)**, and **AA / Live-Ops (\$1.5M–\$5.0M dev + matching soft-launch/UA capital)** budgets. Every profile is mapped to verified 2024–2026 market comparables, primary platform lanes, monetization architecture, realistic unit/cohort break-even math (`Illustrative Model`), structural moat, and fatal failure mode. Notice how **both ecosystems—Premium PC/Console/Handheld/Subscription Indie and Mobile F2P/Hybrid-Casual Live-Ops—receive equal strategic footing** across the portfolio.

```mermaid
flowchart TD
    Start["Studio Capital & Live-Ops Capability"] --> B1["Micro: USD 50K to 150K (1 to 3 devs)"]
    Start --> B2["Lean Indie: USD 150K to 750K (2 to 8 devs)"]
    Start --> B3["AA / Live-Ops: USD 1.5M to 5.0M+ Dev + Matching UA"]

    B1 --> PA["Profile A: Falling-Block / Physics-Merge Score-Chaser"]
    B1 --> PC1["Profile C (Lean Variant): Minimalist Cozy Relaxer"]

    B2 --> PB["Profile B: Physics / Pachinko 'Juice' Arcade-Roguelite"]
    B2 --> PC2["Profile C (Full Variant): Cozy Tactile Placement + DLC"]
    B2 --> PD["Profile D: Tactical / RPG Match-Grid Hybrid"]

    B3 --> PE["Profile E: Mobile Blast / Saga Zero-Ad Live-Ops Contender"]

    PA --> MA["Premium USD 2.99 to 9.99 OR Hybrid-Casual IAA+IAP"]
    PB --> MB["Premium USD 9.99 to 17.99 PC/Deck/Switch + Mobile Unlock"]
    PC2 --> MC["Premium USD 7.99 to 14.99 Steam/Switch + Apple Arcade"]
    PD --> MD["Premium USD 14.99 to 19.99 + Sub Buyout"]
    PE --> ME["Pure F2P Zero-Ad IAP + Live-Ops Events + D2C Webshop"]
```

---

## 12.2 Side-by-Side Portfolio Comparison Matrix (Profiles A–E)

| Attribute | Profile A: Physics-Merge / Block Score-Chaser | Profile B: Pachinko "Juice" Arcade-Roguelite | Profile C: Cozy Tactile Placement Relaxer | Profile D: Tactical / RPG Match-Grid Hybrid | Profile E: Mobile Blast / Saga Live-Ops Contender |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Budget Tier** | **Micro** (\$50K–\$150K) | **Lean Indie** (\$200K–\$450K) | **Micro–Lean** (\$150K–\$450K) | **Lean Indie** (\$350K–\$750K) | **AA / Live-Ops** (\$1.5M–\$5.0M dev + \$2M–\$20M+ UA) |
| **Core Team Size** | 1–3 devs | 2–5 devs | 2–5 devs | 4–8 devs | 12–30+ devs + UA/Live-Ops org |
| **Timeline to Ship / Soft Launch** | 4–9 months | 12–18 months (EA or 1.0) | 9–15 months | 15–24 months | 12–18 mo to soft launch; 6–12 mo global tuning |
| **Landmark Comps** | *Suika Game*, *Threes!*, *Drop7*, *Block Blast!* | *Peggle*, *Peglin*, *Ballionaire* | *Dorfromantik*, *ISLANDERS*, *Mini Metro*, *A Little to the Left* | *Puzzle Quest*, *You Must Build A Boat*, *Grindstone*, *Drop Duchy* | *Royal Match*, *Toon Blast*, *Candy Crush Saga*, *Color Block Jam* (hybrid alt.) |
| **Primary Platform Lanes** | Switch eShop, Steam, Mobile (iOS/Android) | Steam, Steam Deck, Switch, TBYB Mobile | Steam, Switch/Switch 2, Apple Arcade / Game Pass | Steam, Steam Deck, Switch, Apple Arcade / Netflix | iOS & Android global + D2C webshop |
| **Monetization Model** | Premium \$2.99–\$9.99 **OR** Hybrid-Casual IAA+IAP | Premium \$9.99–\$17.99 + DLC / one-time mobile unlock | Premium \$7.99–\$14.99 + cosmetic/biome DLC | Premium \$14.99–\$19.99 or subscription buyout | Pure zero-ad F2P IAP (`+5 Moves`, Battle Pass, streaks) |
| **Break-Even Volume** (`Illustrative Model`) | ~22K–65K units (@ \$4.99–\$7.99) or 400K–1M+ hybrid installs | ~36K–80K Steam-equiv. units (@ \$14.99, ~38% net) | ~30K–90K units (@ \$12.99, ~38% net) | ~55K–115K units (@ \$16.99, ~38% net) | **5M–20M+ installs**; positive D180–D365 cohort ROAS |
| **Realistic Breakout Ceiling** (`Gross / Rev`) | \$500K–\$25M+ (*Suika* outlier); \$10M+/yr hybrid (*Block Blast!* outlier) | \$2M–\$12M+ lifetime (*Peglin*, *Ballionaire*) | \$3M–\$30M+ lifetime (*Dorfromantik*, *A Little to the Left*) | \$2M–\$10M+ lifetime (*Drop Duchy*, *Grindstone*) | \$50M–\$1.5B+/yr (*Royal Match* peak tier) |
| **Clone Vulnerability** | **Extreme** (*Threes!* vs. *2048*) | **Low–Moderate** (content + balance synergy) | **Moderate** (art direction & audio feel defend) | **Low** (systems depth + hand-tuned encounters) | **High** (copycats fast-follow winning features in 90 days) |
| **Primary GTM Channel** | VTuber/TikTok virality or AppLovin/TikTok UA | Next Fest demo, Twitch/YouTube build runs | Wholesome Direct, TikTok clips, Switch eShop | Strategy/roguelite fests, Steam demos, creator runs | Paid-UA creatives (15–50+/wk), ASO, celebrity spots |

---

## 12.3 Profile A: Falling-Block / Physics-Merge Score-Chaser

**Budget:** **\$50K–\$150K** (`Micro`, 1–3 developers, 4–9 months) · **Comparable Lineage:** *Suika Game* (2021/2023), *Threes!* (2014), *Drop7* (2009), *Block Blast!* (hybrid-casual benchmark)

### Concept & Player Promise
A **one-thumb, zero-text spatial puzzle** executable in a 60-second bus ride or a 4-hour VTuber endurance stream. The board relies on a single deterministic or 2D-physics rule (merge identical items, fill complete rows/columns, collapse chains) paired with escalating board tension and a clear spectator failure boundary (overflow line, lock-out grid).

### Dual-Track Monetization Choice
Profile A is uniquely **bifurcated** across both ecosystems:
- **Track 1 (Premium Micro, \$2.99–\$9.99):** Launch on Switch eShop and Steam with clean leaderboards, local 2P mode, and theme skins. *Suika Game* launched at **¥240 (~ \$2 USD / \$2.99 global)** on Switch, achieving **11M+ downloads** across Switch/iOS/Android by October 2024 before adding paid local-multiplayer DLC (`Disclosed Actual`, [Wikipedia — Suika Game](https://en.wikipedia.org/wiki/Suika_Game_Planet)). Under our `Illustrative Model` (**38% blended net Steam yield**), a **\$100K budget** breaks even at **~33,000 units at \$7.99 MSRP** (or **~53,000 units at \$4.99**).
- **Track 2 (Mobile Hybrid-Casual IAA+IAP):** Ship free on iOS/Android using a *Block Blast!*-adjacent high-score endless loop paired with **rewarded-video revives/shuffles**, capped interstitials (≤2/session to avoid the 20%–30% D7 retention cliff documented by [AppFollow, 2026](https://appfollow.io/blog/mobile-game-ads-formats-monetization)), and a **\$2.99–\$4.99 "No Ads" IAP**. Remember Sensor Tower's H1 2026 estimate: *Block Blast!* alone earned **\$127M in ad revenue in five months** ([Game World Observer, July 2026](https://gameworldobserver.com/2026/07/06/in-2025-mobile-game-advertising-revenue-exceeded-12-billion-analytics)), and *Arrow Puzzle Escape* scaled to **129.9M installs** in its first full year ([Singular, Dec 2026](https://www.singular.net/blog/top-mobile-games/)). Partnering with a mobile hybrid-casual publisher shifts paid-UA risk off the micro team's balance sheet.

### Strategic Moat & Failure Mode
- **Why It Wins:** Ultra-fast iteration—you know within **14 days** whether strangers laugh, gasp, and hit "Retry."
- **Primary Failure Mode:** **Clone commoditization and algorithmic invisibility.** *Threes!* lost search mindshare to free clone *2048* within weeks ([Wikipedia — Threes](https://en.wikipedia.org/wiki/Threes)), and *Suika Game* immediately saw unofficial free knockoffs capture the #1 free charts on Japan's App Store and Google Play ([Wikipedia — Suika Game](https://en.wikipedia.org/wiki/Suika_Game_Planet)). Mitigate via **simultaneous multi-platform launches**, distinctive mascot/audio identity, and rapid seasonal updates/DLC.

---

## 12.4 Profile B: Physics / Pachinko "Juice" Arcade-Roguelite

**Budget:** **\$200K–\$450K** (`Lean Indie`, 2–5 developers, 12–18 months) · **Comparable Lineage:** *Peggle* (2007) × *Peglin* (2022/2024) × *Ballionaire* (2024)

### Concept & Player Promise
Fuse **PopCap-grade audiovisual "juice"**—ricochets, pitch-escalating peg chimes, anticipation zooms, screen shake, and "Extreme Fever" payoff bursts—with **draft-and-break roguelite progression** (*Slay the Spire*-inspired branching maps, synergistic orbs/balls, passive board-mutating relics, and Ascension difficulty ladders). Every shot asks both a spatial aiming question *and* a multiplicative build-crafting question.

### Commercial Architecture & Unit Math
- **Target Platforms & MSRP:** Steam + Steam Deck Verified at **\$12.99–\$17.99** (leveraging Valve's roguelite deckbuilder tag velocity!), followed by **Nintendo Switch / Switch 2** and **try-before-you-buy mobile** (free Act 1 demo → one-time \$7.99–\$9.99 unlock IAP, echoing *Peglin*'s strategy).
- **Verified Comps:** *Peglin* (team of four at Early Access launch!) sold **400,000 copies in Year 1 of EA** (`Disclosed Actual`, [Wikipedia — Peglin](https://en.wikipedia.org/wiki/Peglin)), later adding a Switch Indie World 1.0 launch (August 2024) and Act 4 v2.0 update (March 2026). *Ballionaire* (solo dev `newobject` + Raw Fury) hit **~407K Steam copies / ~\$3.7M gross** (`Third-Party Estimate`, [Gamalytic](https://gamalytic.com/game/2400510); [Steam — Ballionaire](https://store.steampowered.com/app/2667120/Ballionaire/)). Note how *both* titles outperform the median Steam puzzle game dramatically by escaping the crowded generic "Puzzle" tag into **"Roguelike Deckbuilder" / "Auto-Battler" / "Physics"** discovery pools.
- **Break-Even (`Illustrative Model`):** On a **\$325K development budget** (4 devs, ~15 months) at **\$14.99 MSRP** (blended net **\$5.65/unit** at 37.7% yield), break-even = **~57,500 lifetime units**—well within reach of a well-executed Next Fest demo paired with 2–3 mid-tier roguelite streamers. (Cross-ref [Playbook Ch. 11 & 12](../../indie-marketing-publishing/chapters/11_self_publishing_vs_indie_publishers.md) if pitching a publisher like Raw Fury or IndieArk for porting/China localization funding.)

### Strategic Moat & Failure Mode
- **Why It Wins:** Combinatorial build videos ("Infinite Multiball Broken Run!") act as **self-sustaining free marketing** on YouTube, Twitch, and TikTok for years after launch.
- **Primary Failure Mode:** **Physics frustration & "RNG felt rigged."** When a run ends because an unpredictable bounce missed a single critical peg, players feel cheated rather than outplayed. Mitigate via **deterministic aim-arc previews**, forgiving peg-refresh/bomb mechanics, generous deck-skipping, and capped boss scaling (see Ch. 5 & Ch. 9).

---

## 12.5 Profile C: Cozy Tactile Placement / Flow Relaxer

**Budget:** **\$150K–\$450K** (`Micro–Lean Indie`, 2–5 developers, 9–15 months) · **Comparable Lineage:** *Dorfromantik* (2021/2022), *ISLANDERS* (2019), *Mini Metro* (2015), *A Little to the Left* (2022)

### Concept & Player Promise
Zero timers, zero harsh loss-punishment, soft ASMR-adjacent soundscapes, and a **clean visual satisfaction loop**: snapping hexagonal terrain tiles (*Dorfromantik*), aligning minimalist transit networks (*Mini Metro*), placing tidy dioramas (*ISLANDERS*), or sorting everyday household objects (*A Little to the Left*). The player's finished board doubles as a **shareable postcard** on social feeds.

### Commercial Architecture & Unit Math
- **Target Platforms & MSRP:** Steam + Switch/Switch 2 at **\$9.99–\$14.99**, bolstered by **low-risk biome/theme DLC packs (\$4.99–\$7.99)** (*Dorfromantik — Medieval Biome Pack*, June 2026; *A Little to the Left — Cupboards & Drawers*, *Seeing Stars*), **OST bundles**, and **subscription licensing** (Xbox Game Pass, Apple Arcade, Netflix Games).
- **Verified Comps:** *Dorfromantik* (German student team Toukana Interactive) reached **~1.8M estimated Steam copies / ~\$15.6M gross**, averaging **39.3 hours of playtime** at **96% positive reviews** (`Third-Party Estimate`, [Gamalytic](https://gamalytic.com/game/1455840); [Steam](https://store.steampowered.com/app/1455840/Dorfromantik/)). *A Little to the Left* (husband-and-wife duo Max Inferno + Secret Mode) scaled from a 48-hour GMTK Jam prototype to **2.5M+ multi-platform copies sold** (`Disclosed Actual`, [Freaking Cool Indies, Nov 2025](https://freakingcoolindies.com/17-2/); [GamesIndustry.biz, Jan 2024](https://www.gamesindustry.biz/how-digital-showcases-helped-make-a-little-to-the-left-an-indie-hit)). *Mini Motorways* reached **~1.5M Steam copies / ~\$12.2M gross** (`Third-Party Estimate`, [Gamalytic](https://gamalytic.com/game/1455840)).
- **Break-Even (`Illustrative Model`):** A **\$280K budget** at **\$13.99 MSRP** (net **\$5.27/unit** at 37.7% yield) breaks even at **~53,100 units**—or fewer if Switch eShop sales match 35%–50% of Steam volume.

### Strategic Moat & Failure Mode
- **Why It Wins:** Unmatched **demographic breadth**—reaching cozy, non-hardcore, family, and gifting audiences who ignore roguelite/RPG tags completely—plus low localization costs (minimal text).
- **Primary Failure Mode:** **"Pretty screenshot, zero depth" refund wave.** Cozy games risk feeling like shallow \$2 toy apps if placement rules lack subtle score-chasing mastery (*Dorfromantik*'s perfect-edge quests) or multi-solution cleverness (*A Little to the Left*). Keep sessions rich enough that players exceed the 2-hour Steam refund window comfortably via "one more tile" flow.

---

## 12.6 Profile D: Tactical / RPG Match-Grid Hybrid

**Budget:** **\$350K–\$750K** (`Lean Indie`, 4–8 developers, 15–24 months) · **Comparable Lineage:** *Puzzle Quest* (2007), *You Must Build A Boat* (2015), *Grindstone* (2019), *Drop Duchy* (2025)

### Concept & Player Promise
Combine **turn-based tactical grid mastery** (match-3 mana engines, tile-linking paths, or falling-piece terrain drafting) with **deep campaign/RPG stakes** (enemy intents, gear loadouts, class builds, persistent hub crafting, or branching army encounters). Players make high-tension risk-reward trades between *clearing threats now* vs. *setting up a cascade combo next turn*.

### Commercial Architecture & Unit Math
- **Target Platforms & MSRP:** Steam + Steam Deck + Nintendo Switch at **\$14.99–\$19.99**—with strong upside as a **marquee Apple Arcade or Netflix Games exclusive/buyout** (just as Capybara Games launched *Grindstone* as Apple Arcade's flagship 2019 puzzle battler before expanding to Switch/EGS/Steam at \$19.99, [Capybara Games](https://press-staging.capybaragames.com/sheet.php?p=grindstone)).
- **Verified Comps:** *Drop Duchy* (Sleepy Mill Studio / The Arcade Crew) generated **~292K Steam copies / ~\$3.2M gross** within ~18 months at \$14.99 MSRP plus paid DLC *The Tribe* (`Third-Party Estimate`, [Gamalytic](https://gamalytic.com/game/2400510); [Steam — Drop Duchy](https://store.steampowered.com/app/2525310/Drop_Duchy/)). *Puzzle Quest* established an enduring franchise across DS/PSP/XBLA/PC/mobile (`Metacritic 82`, [Metacritic via cross-refs](https://www.metacritic.com/game/garden-mania-saga/)).
- **Break-Even (`Illustrative Model`):** A **\$550K budget** at **\$16.99 MSRP** (net **\$6.41/unit** at 37.7% yield) breaks even at **~85,800 units**—requiring tighter scope discipline, publisher co-funding, or a Day-1 subscription MG covering 60%–100% of production costs (cross-ref [Playbook Ch. 11 & 13](../../indie-marketing-publishing/chapters/13_pricing_discounting_localization_and_platforms.md)).

### Strategic Moat & Failure Mode
- **Why It Wins:** Highest **review-score ceiling and player-identity stickiness** among lean indie profiles; deep tactical decisions inoculate it against hyper-casual cloning.
- **Primary Failure Mode:** **UI clutter + scope creep in campaign art/localization.** *Puzzle Quest*-style world maps, dialogue trees, and 60+ enemy sprites explode art/writing budgets faster than engineers anticipate. Constrain scope via **iconographic storytelling** (*Grindstone*, *You Must Build A Boat*) rather than 100,000-word fantasy prose.

---

## 12.7 Profile E: Mobile Blast / Saga Zero-Ad Live-Ops Contender

**Budget:** **\$1.5M–\$5.0M development** (`AA / Live-Ops`, 12–30+ devs + Live-Ops/BI/UA team) **plus \$2.0M–\$20.0M+ soft-launch & UA scaling capital** · **Comparable Lineage:** *Royal Match* (2021), *Royal Kingdom* (2024), *Toon Blast* (2017), *Candy Crush Saga* (2012) — with *Color Block Jam* / *Screwdom* representing the leaner \$500K–\$2M **hybrid-casual stepping stone**!

### Concept & Player Promise
A **zero-forced-ad, 60fps tactile match-3 or tap-to-blast mobile service** engineered for decade-long retention: instant load-to-board latency (`<2 seconds`), smart power-up combinations (propellers seeking active goals, double-color Super Balls), biweekly content drops (50–100 handcrafted, bot-validated levels), stacked solo/team competitive tournaments, and seamless D2C webshop loyalty hooks.

### Commercial Architecture & Unit Math
- **The Bar in 2026:** AppMagic's February 2025 analysis of the *"Match-3 with Complex Meta"* category reveals brutal winner-take-most gravity: **of 60 new titles launched in 2024, only 5 (8.3%) cleared even \$50,000 in monthly revenue**—and Playrix's own *Roomscapes* saw active work apparently suspended (`Third-Party Estimate`, [devtodev citing AppMagic, Feb 2025](https://www.devtodev.com/resources/articles/game-market-overview-the-most-important-reports-published-in-february-2025)). Yet the winners print generational cash: Scopely (\$1.63B), Playrix (\$1.53B), King (\$1.28B), Dream Games (\$1.25B), and Peak Games (\$512M) led global casual publisher IAP in 2024 ([Game World Observer, Nov 2024](https://gameworldobserver.com/2024/11/29/scopely-top-casual-publisher-by-revenue-appmagic)).
- **The Hybrid-Casual On-Ramp (Profile E-Lite):** Notice the **dramatically better risk-adjusted entry** proven in 2025–2026: launching a novel **tactile core mechanic** (screw-sorting, color-block jamming, pixel-flow clearing) with hybrid IAA+IAP monetization—where *Color Block Jam* (**\$148M**), *Screwdom* (**\$120M**), and *Pixel Flow* (**\$105M** in under 10 months!) proved you can break past incumbent Match-3 CPI walls without a \$100M TV-commercial budget (`Third-Party Estimate`, [MobileGamer.biz, June 2026](https://mobilegamer.biz/data-digest-pixel-flow-hits-100m-mays-top-games-neverness-to-everness-pokemon-go-more/)).
- **Break-Even (`Illustrative Model`):** A **\$3.0M dev build** + **\$5.0M soft-launch/UA ramp** requiring **\$4.50 blended T1 CPI** must earn **>\$6.43 gross IAP LTV** (before 30% platform cut) or **>\$5.11 gross blended LTV** (with 40% US D2C webshop migration at ~8% MoR fee) by D365—demanding **1.2M–2.5M+ active paying-funnel installs** merely to clear initial capital outlay!

### Strategic Moat & Failure Mode
- **Why It Wins:** Unrivaled **asset value & exit multiples**—proven by Dream Games' **\$5B PE valuation (May 2025)** and Scopely/Playrix enterprise scales ([CVC, May 2025](https://www.cvc.com/media/news/2025/dream-games-announces-strategic-investment-by-cvc-to-support-next-chapter-of-growth-and-continued-global-leadership-in-mobile-games/)).
- **Primary Failure Mode:** **Entering "Me-Too Match-3" undercapitalized.** Launching an "almost *Royal Match*" with \$2M dev and zero UA war chest guarantees death in Tier-1 auctions where Dream Games deploys LeBron James celebrity spots and 18-month payback tolerances. Unless funded at \$15M–\$50M+ (or backed by a top-5 publisher), **pivot Profile E toward a novel Hybrid-Casual mechanic** (*Screwdom*/*Pixel Flow* class) with D60–D120 payback.

---

## 12.8 Budget-vs-Ceiling Synthesis & Decision Framework

```mermaid
xychart-beta
    title "Illustrative Capital Required vs. Breakout Gross Ceiling (Indexed Log-Scale Tiers, 1=USD 100K, 4=USD 100M)"
    x-axis ["Profile A (Micro)", "Profile B (Roguelite)", "Profile C (Cozy)", "Profile D (RPG Hybrid)", "Profile E-Lite (Hybrid)", "Profile E (Match-3 AA)"]
    y-axis "Order of Magnitude (1=100K, 2=1M, 3=10M, 4=100M, 5=1B)" 0 --> 5
    bar [1.0, 1.5, 1.4, 1.75, 2.2, 3.0]
    line [2.8, 3.0, 3.2, 2.9, 4.1, 5.0]
```
*Figure 12.2 (`Illustrative Model` order-of-magnitude visualization — bars = typical pre-scale dev + initial test capital log10 index relative to \$10K base: `1.0` ≈ \$100K, `1.5` ≈ \$320K, `2.2` ≈ \$1.6M, `3.0` ≈ \$10M incl. UA float; line = realistic breakout title annual/lifetime gross revenue order of magnitude: `2.8` ≈ \$6M, `3.2` ≈ \$16M, `4.1` ≈ \$125M, `5.0` ≈ \$1B). Note survivorship bias: median outcomes for ALL six bars sit far below the breakout ceiling!*

**Senior PM Portfolio Rule:**
- **Under \$500K cash, zero UA team:** Choose **Profile A (Premium)**, **Profile B**, or **Profile C**. Maximize design originality, Next Fest/creator hooks, and Switch/Deck portability.
- **\$350K–\$750K + experienced systems/art team:** Choose **Profile D** (ideally hedged with an Apple Arcade / Netflix Games / boutique publisher deal) or **Profile B** with a co-op/DLC roadmap.
- **\$1M–\$2M+ + performance-UA capability:** Choose **Profile E-Lite (Novel Hybrid-Casual Puzzle)**—*never* a clone of *Royal Match*'s classic swap-3 board.
- **\$15M–\$50M+ publisher/VC balance sheet + elite Istanbul/Helsinki-caliber live-ops veterans:** Only then greenlight **Profile E (Zero-Ad Match-3/Blast Contender)**.

---

## 12.9 Downside Stress-Test & Funding-Partner Fit Matrix (`Illustrative Model`)

Breakout ceilings (*Suika Game*, *Dorfromantik*, *Royal Match*) distort executive intuition if quoted without downside dispersion. Table 12.2 models **bear (`P25`), sustainable base (`P60`), and breakout (`P95`) net-to-studio cash outcomes** alongside recommended capital structures across all five profiles—plus the *Profile E-Lite* hybrid-casual on-ramp. All dollar outputs represent **illustrative pre-tax cash returned after platform cuts, VAT/refunds, discounts, and UA/live-ops burn**, explicitly *not* forecasts.

| Profile (Typical Total Capital At Risk) | Bear Case (`P25` Outcome) | Sustainable Base (`P60` Outcome) | Breakout (`P95` Outcome) | Recommended Funding / Risk-Transfer Structure |
| :--- | :--- | :--- | :--- | :--- |
| **Profile A — Premium** (\$100K dev) | 6,000 units → **~\$18K net** *(−\$82K)* | 45,000 units → **~\$135K net** *(+\$35K)* | 500K+ units → **~\$1.5M+ net** *(+Switch)* | **Self-funded / micro-grant**; retain 100% IP—publisher rev-share erodes micro margins ([Playbook Ch. 11](../../indie-marketing-publishing/chapters/11_self_publishing_vs_indie_publishers.md)). |
| **Profile A — Hybrid-Casual** (\$100K dev + \$150K test) | Fails D1/CPI soft launch → **−\$120K write-off** | 1.2M installs, modest payback → **+\$100K–\$250K** | 25M+ installs → **\$5M–\$20M+/yr net** | **Mobile hybrid-casual publisher** (covers UA float + mediation stack for ~40%–50% net rev share post-recoup). |
| **Profile B — Roguelite** (\$325K dev) | 18,000 units → **~\$102K net** *(−\$223K)* | 85,000 units → **~\$480K net** *(+\$155K)* | 400K+ units + Switch/mobile → **\$2.5M–\$5M+ net** | **Self-funded or boutique indie publisher** (Raw Fury / IndieArk tier) funding porting, LQA & China localization. |
| **Profile C — Cozy Relaxer** (\$280K dev) | 15,000 units → **~\$79K net** *(−\$201K)* | 75,000 units + DLC → **~\$420K net** *(+\$140K)* | 1M+ units multi-plat → **\$5M–\$12M+ net** | **Self-funded, Secret Mode-tier publisher, or regional cultural fund**; pitch **Switch + Apple Arcade** post-PC slice. |
| **Profile D — Tactical RPG Hybrid** (\$550K dev) | 25,000 units → **~\$160K net** *(−\$390K)* | 110,000 units → **~\$705K net** *(+\$155K)* | 350K+ units + Arcade → **\$2.5M–\$6M+ net** | **Subscription MG (Apple Arcade / Netflix Games)** covering 60%–100% dev cost, *or* co-funded mid-tier publisher. |
| **Profile E-Lite — Novel Hybrid** (\$1.2M dev + \$1M UA) | Soft-launch kill → **−\$1.3M write-off** | D90 payback, steady tail → **\$2M–\$5M/yr EBITDA** | *Color Block Jam*-class → **\$20M–\$50M+/yr EBITDA** | **Seed/Series A gaming VC** or established mobile publisher offering \$3M–\$10M dedicated UA credit line. |
| **Profile E — Zero-Ad Match-3 AA** (\$3M dev + \$10M UA) | Killed or trapped in negative ROAS → **−\$6M to −\$13M** | Niche top-50 grossing → **\$10M–\$25M/yr net** | *Royal Match*-class → **\$250M–\$500M+/yr EBITDA** | **Tier-1 VC / PE syndicate or Top-10 mobile publisher** only; *never* attempt on founder bootstrap capital. |

Notice the **asymmetric portfolio insight** across that table: **Profiles B and C optimize risk-adjusted cash-on-cash efficiency for small independent teams**, whereas **Profile E-Lite** offers the cleanest entry vector into eight-figure annual mobile cashflows without stepping directly into *Royal Match*'s \$50M+ TV-and-celebrity moat. Teams that match their **capital source** to their **downside variance** survive long enough to ship a second hit—which empirically multiplies greenlight odds more than any single mechanic tweak.

---

## References

1. Wikipedia (2026). *Suika Game* (price, downloads & DLC). https://en.wikipedia.org/wiki/Suika_Game_Planet
2. AppFollow (August 30, 2026). *Mobile Game Ads: 7 Ad Formats + Monetization Guide*. https://appfollow.io/blog/mobile-game-ads-formats-monetization
3. Game World Observer (July 6, 2026). *In 2025, mobile game advertising revenue exceeded \$12 billion*. https://gameworldobserver.com/2026/07/06/in-2025-mobile-game-advertising-revenue-exceeded-12-billion-analytics
4. Singular (December 15, 2026). *Top mobile games 2026: who leads on downloads, revenue and DAU* (*Arrows Puzzle Escape* 129.9M installs). https://www.singular.net/blog/top-mobile-games/
5. Wikipedia (2026). *Threes* (clone dynamics vs. *2048*). https://en.wikipedia.org/wiki/Threes
6. Wikipedia (2026). *Peglin* (team of 4, 400K EA sales, mobile clone trigger, 1.0/v2.0). https://en.wikipedia.org/wiki/Peglin
7. Gamalytic (2026). *Ballionaire & Drop Duchy Steam Comparables*. https://gamalytic.com/game/2400510
8. Steam Store (2024). *Ballionaire* (App 2667120). https://store.steampowered.com/app/2667120/Ballionaire/
9. Gamalytic (2026). *Dorfromantik, ISLANDERS & Mini Motorways Steam Estimates*. https://gamalytic.com/game/1455840
10. Steam Store (2022–2026). *Dorfromantik* (App 1455840). https://store.steampowered.com/app/1455840/Dorfromantik/
11. Freaking Cool Indies (November 10, 2025). *From Game Jam to 2.5M Sales: Max Inferno's A Little to the Left*. https://freakingcoolindies.com/17-2/
12. GamesIndustry.biz (January 4, 2024). *How digital showcases helped make A Little To The Left an indie hit*. https://www.gamesindustry.biz/how-digital-showcases-helped-make-a-little-to-the-left-an-indie-hit
13. Capybara Games (2021). *Grindstone Official Press Sheet*. https://press-staging.capybaragames.com/sheet.php?p=grindstone
14. Steam Store (2025). *Drop Duchy* (App 2525310). https://store.steampowered.com/app/2525310/Drop_Duchy/
15. devtodev (February 2025). *Game Market Overview — Match-3 with Complex Meta (8.3% success rate, Roomscapes)*. https://www.devtodev.com/resources/articles/game-market-overview-the-most-important-reports-published-in-february-2025
16. Game World Observer (November 29, 2024). *Scopely becomes top casual games publisher of 2024*. https://gameworldobserver.com/2024/11/29/scopely-top-casual-publisher-by-revenue-appmagic
17. MobileGamer.biz (June 17, 2026). *Data digest: Pixel Flow hits \$100m* (*Color Block Jam*, *Screwdom*). https://mobilegamer.biz/data-digest-pixel-flow-hits-100m-mays-top-games-neverness-to-everness-pokemon-go-more/
18. CVC Capital Partners (May 1, 2025). *Dream Games announces strategic investment by CVC*. https://www.cvc.com/media/news/2025/dream-games-announces-strategic-investment-by-cvc-to-support-next-chapter-of-growth-and-continued-global-leadership-in-mobile-games/

[← Topic Index](../README.md) | [← Previous](./31_dual_ecosystem_monetization_and_unit_economics.md) | [Next →](./33_execution_playbooks_by_product_profile.md)
