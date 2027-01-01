[← Topic Index](../README.md) | [← Previous](./33_execution_playbooks_by_product_profile.md) | [Next →](./35_daily_ritual_logic_grids_and_word_suites.md)

# Chapter 14: Dual-Track Go-To-Market Strategy — Steam Next Fest Demos, VTuber/Streamer Clip Virality, ASO & Mobile Paid-UA Creative Pipelines

## 14.1 Why Discovery in 2026 Punishes Genre-Blind Launches

The discovery baseline for casual puzzle games has inverted over the past decade: prototyping is cheaper than ever, pushing supply skyward while incumbent leaders lock up storefront real estate. Sensor Tower projects **3.55 million new apps and games launching across the App Store and Google Play in 2026**—2.5× the 1.43 million released in 2025, driven heavily by AI-accelerated tooling—with global mobile game downloads dropping ~10% YoY even as puzzle downloads edged up +3% (`Third-Party Estimate`, [GameDev Reports citing Sensor Tower, Dec 2026](https://gamedevreports.substack.com/p/weekly-gaming-reports-recap-december-4a7); [Game World Observer, July 2026](https://gameworldobserver.com/2026/07/06/in-2025-mobile-game-advertising-revenue-exceeded-12-billion-analytics)). On Steam, generic `"Puzzle"` games face equally fierce crowding and short playtimes (*GameDiscoverCo* put `"Puzzle Platformer"` near the bottom of Steam tags at **2.3 hours median lifetime playtime** vs. 7.5 hours for JRPGs; [Trapster citing GameDiscoverCo, Nov 2026](https://www.trapster.gg/blog/how-to-market-a-puzzle-game)).

Yet casual puzzles still break out spectacularly—*when teams execute the exact Go-To-Market (GTM) flywheel matched to their ecosystem*. This chapter gives equal tactical depth to **Track 1 (Premium PC/Console/Handheld Organic, Next Fest & Creator Virality)** and **Track 2 (Mobile F2P / Hybrid-Casual ASO, Paid-UA Creative Pipelines & APAC Market Entry)**. General Steam algorithm mechanics, physical convention ROI tables, press kits, and China Steam vs. ISBN regulatory rules are cross-linked directly to [The Indie Game Marketing, Conventions & Publishing Playbook](../../indie-marketing-publishing/README.md) (specifically [Ch. 2 Storefront Algorithms](../../indie-marketing-publishing/chapters/02_storefront_algorithms_and_steam_funnel.md), [Ch. 3 Demos & Next Fest](../../indie-marketing-publishing/chapters/03_demos_playtests_and_steam_next_fest.md), [Ch. 9 Creators & PR](../../indie-marketing-publishing/chapters/09_influencers_streamers_press_and_pr_execution.md), [Ch. 10 Social Video & Paid Ads](../../indie-marketing-publishing/chapters/10_social_video_community_and_paid_ads.md), and [Ch. 18 China/APAC Playbooks](../../indie-marketing-publishing/chapters/18_regional_market_playbooks_china_apac_and_ppp.md)).

```mermaid
flowchart LR
    subgraph T1 ["Track 1: Premium Indie Organic & Creator Flywheel"]
        A1["3-Sec 'Aha!' / Synergy Hook Clip"] --> A2["Themed Showcase (Wholesome Direct / Cerebral Puzzle)"]
        A2 --> A3["Steam Demo + Next Fest (Target 7K to 70K Wishlists)"]
        A3 --> A4["VTuber / Variety Streamer 'Backseat' & Disaster Clips"]
        A4 --> A5["Switch eShop 14-Day Chart + Sale Ladder Tail"]
    end

    subgraph T2 ["Track 2: Mobile F2P / Hybrid-Casual UA Engine"]
        B1["5 to 8 Weekly Ad Concepts (Video + Playable)"] --> B2["48 to 72h Signal Test (IPM, 3s Hook Rate, CTR)"]
        B2 --> B3["Custom Product Pages / ASO (20% to 50% CVR Lift)"]
        B3 --> B4["ROAS-Optimized Spend (Meta, AppLovin, Unity, TikTok)"]
        B4 --> B5["Retire Fatigued Ads (7 to 14d) -> Feed New Briefs"]
        B5 --> B1
    end
```

---

## 14.2 Track 1: Premium PC, Console & Handheld GTM

### 14.2.1 Escaping the Saturated `"Puzzle"` Tag on Steam

Steam market researcher Chris Zukowski (*How To Market A Game*) has repeatedly flagged pure `"Puzzle"` and `"Match 3"` among indie genres that historically underperform Steam median revenue—*not* because players dislike clever puzzles, but because low prototyping cost floods the store while PC gamers disproportionately reward deep systemic tags (`Roguelike Deckbuilder`, `City Builder`, `Auto Battler`, `Cozy`, `Tower Defense`) ([How To Market A Game, 2021](https://howtomarketagame.com/2021/07/12/how-to-market-your-indie-game-a-10-step-plan/); [Trapster, Nov 2026](https://www.trapster.gg/blog/how-to-market-a-puzzle-game)). Notice how *every* breakout 2021–2026 indie puzzle escaped the ghetto by **hybridizing its primary Steam tags**:
- ***Peglin*** → `Roguelike Deckbuilder` + `Turn-Based Strategy` + `Pachinko` ([Steam — Peglin](https://store.steampowered.com/app/1296610/Peglin/)).
- ***Ballionaire*** → `Roguelike` + `Deckbuilding` + `Physics` + `Auto Battler` ([Gamalytic — Ballionaire](https://gamalytic.com/game/2667120)).
- ***Drop Duchy*** → `Falling Blocks` + `Turn-Based Tactics` + `Card Battler` + `Roguelite` ([Gamalytic — Drop Duchy](https://gamalytic.com/game/2525310)).
- ***Dorfromantik*** → `Relaxing` + `City Builder` + `Board Game` + `Strategy` ([Gamalytic — Dorfromantik](https://gamalytic.com/game/1455840)).

**Tag Hygiene Warning:** Never slap misleading tags to chase traffic. As *Islands of Insight* demonstrated in February 2024, applying `"Online Co-op"` to an asynchronous solo-oriented puzzle game provoked immediate backlash and forced removal within 72 hours ([Trapster, Nov 2026](https://www.trapster.gg/blog/how-to-market-a-puzzle-game)).

### 14.2.2 Steam Next Fest, Curated Showcases & Demo Hook Architecture

As documented in [Playbook Ch. 3](../../indie-marketing-publishing/chapters/03_demos_playtests_and_steam_next_fest.md), **Steam Next Fest** amplifies *existing* wishlist momentum rather than inventing it from zero: Zukowski's February 2025 analysis estimated that reaching Next Fest's **Top 25 `"Popular Upcoming"` slots requires ~7,400 Steam followers (~70,000 wishlists)** *entering* the festival ([How To Market A Game, Mar 2025](https://howtomarketagame.com/2025/03/04/steam-next-fest-feb-2025/)). Baseline launch readiness into Steam's broader Popular Upcoming starts around **5,500–7,000+ wishlists** ([How To Market A Game, 2021](https://howtomarketagame.com/2021/07/12/how-to-market-your-indie-game-a-10-step-plan/)).

For puzzle studios, **curated themed showcases *precede* Next Fest** and punch far above their cost:
- **Cerebral Puzzle Showcase:** Purpose-built Steam sales/demo event reaching high-intent puzzle buyers who actively hunt clever rulesets ([How To Market A Game — Festivals](https://howtomarketagame.com/festivals/)).
- **Wholesome Direct & Day of the Devs:** Proven cozy-puzzle launchpads! Secret Mode's Matthew Pellett traced *A Little to the Left*'s **2.5M+ multi-platform chain reaction** directly to June 2022 Day of the Devs and Wholesome Direct showcases → organic July demo video by creator Gab Smolders → sponsored launch video → horror creator Jacob Forster picking it up in January 2023 and posting **42 TikTok videos totaling 65M+ views** (`Disclosed Actual` publisher briefing, [GameDiscoverCo, Feb 2023](https://newsletter.gamediscover.co/p/a-little-to-the-left-how-tidying); [GamesIndustry.biz, Jan 2024](https://www.gamesindustry.biz/how-digital-showcases-helped-make-a-little-to-the-left-an-indie-hit)).
- **The 10-Minute Demo Rule:** Design your free demo to stop **right after teaching the core rule and showing *one* juicy twist**—paired with a **deterministic daily seed** (for roguelites/score-chasers) so players replay the demo across streams and share scores before buying 1.0! *(Remember: Max Inferno noted in hindsight that entering Feb 2022 Next Fest too early cost momentum compared to targeting the final Next Fest before launch!)*

### 14.2.3 VTuber, Hololive & Variety Streamer Clip-Ability

For casual puzzles, **spectator psychology replaces traditional PR**:
- **Backseat-Driving Impulse (*A Little to the Left*):** Viewers yell *"NO, the pencils go by height!"*—creating visceral urge-to-buy conversion (`"I have to buy it so I can sort it RIGHT"` — [GameDiscoverCo, Feb 2023](https://newsletter.gamediscover.co/p/a-little-to-the-left-how-tidying)).
- **VTuber / Hololive Disaster-and-Triumph Loop (*Suika Game*):** Released quietly in December 2021 for ¥240 (~under \$2), *Suika Game* sat dormant on Japan's Switch eShop for nearly **two years** until **Hololive and Japanese VTubers** picked it up in late 2023—winning **2023 VTuber Awards `"Stream Game of the Year"`** and **2024 Japan Game Awards `"Movement Award"`**, becoming **Japan's #1 most downloaded Switch eShop game in *both* 2023 and 2024** (beating *Zelda: Tears of the Kingdom*!), and prompting English-speaking outlets to publish Japanese-account buying guides before Aladdin X rushed its October 20, 2023 global release (`Disclosed Actual`, [Nintendo Life, Oct 2023](https://www.nintendolife.com/news/2023/10/random-switch-exclusive-watermelon-game-goes-viral-eshop-downloads-skyrocket); [Wikipedia — Suika Game](https://en.wikipedia.org/wiki/Suika_Game_Planet)).
- **Exponential "Broken Synergy" Clips (*Peglin*, *Ballionaire*):** When numbers explode across the screen accompanied by escalating peg chimes, streamers naturally pause talking to watch the chaos—creating perfect 15-second Twitch clips, YouTube Shorts, and TikTok uploads with zero studio ad spend.
- **Designing for Streamers:** Ship **Stream-Safe audio toggles**, **high-contrast portrait/borderless layouts** leaving clean webcam space, **zero mandatory mid-run prose walls**, and **visible score milestones** (like *Suika Game*'s community-invented 3,000-point challenge!).

### 14.2.4 Nintendo Switch eShop Chart Mechanics

Unlike Steam's wishlist-driven algorithm, **Nintendo Switch eShop ranks its `"Best Sellers"` chart strictly on rolling 14-day digital unit volume** (not gross revenue!) ([GameDiscoverCo, Feb 2023](https://newsletter.gamediscover.co/p/a-little-to-the-left-how-tidying)). That rule profoundly favors **\$2.99–\$14.99 casual puzzle games**—a deep -50% sale on a \$9.99 cozy game (*\$4.99 impulse price!*) can surge past \$60 AAA releases into Top 10 visibility, generating free organic discovery for weeks. *(Caveat: price-floor erosion applies if you discount too early; cross-ref [Playbook Ch. 13](../../indie-marketing-publishing/chapters/13_pricing_discounting_localization_and_platforms.md) for disciplined 24-month discount ladders.)*

---

## 14.3 Track 2: Mobile F2P & Hybrid-Casual Paid-UA & ASO Pipeline

### 14.3.1 App Store Optimization (ASO) & Custom Product Pages

In mobile F2P, **ASO is no longer an isolated organic-keyword exercise—it is the conversion multiplier on *every paid ad dollar*.** Because Apple iOS allows **Custom Product Pages (CPPs)** and Google Play allows **Custom Store Listings (CSLs)**, top casual puzzle studios mirror each winning ad creative's theme directly onto the destination store page—reporting **20%–50% lifts in tap-to-install conversion rate (CVR)**, directly shrinking effective CPI without changing media bids (`Third-Party Estimate`, [Artstash Performance Creative Guide, May 2026](https://creative.artstash.io/performance-creative-for-games/); [AdMapix, Apr 2026](https://www.admapix.com/blog/ad-intelligence/mobile-game-ads-guide)).

High-converting puzzle store assets share four rules:
1. **Icon Clarity at 48×48px:** One expressive focal face/character (*Royal Match*'s panicked King Robert, *Candy Crush*'s glossy bomb) or unmistakable geometric contrast (*Block Blast!* primary-color blocks) — zero text.
2. **Screenshots 1–3 = Emotional Verb + Payoff:** Show a juicy chain reaction, clean room restoration transformation, and zero clutter UI—localized into Tier-1 languages.
3. **Keyword Long-Tail Capture:** Pair branded/intent keywords on **Apple Search Ads** (5%–15% CTR due to high store intent vs. 0.5%–1.5% on Meta feed; [AppAgent, 2026](https://appagent.com/blog/mobile-game-retention-benchmarks/)).
4. **Ratings Velocity Hygiene:** Never trigger store-rating prompts immediately after an out-of-moves loss; trigger strictly after a **big win-streak clear or new room unlock** (*Royal Match* maintains **4.63★ across 10.6M+ Android ratings**, [AppBrain](https://www.appbrain.com/app/royal-match/com.dreamgames.royalmatch)).

### 14.3.2 Paid-UA Channel Mix & Creative Testing Cadence (2026)

Post-ATT, **algorithmic targeting narrowed—so *creative itself* became the targeting layer.** Meta consolidated to **>69% of social gaming impression share** (up from ~54%) while TikTok compressed from **21.0% to 12.7%** (Sensor Tower data cited by [AppAgent, 2026](https://appagent.com/blog/mobile-game-retention-benchmarks/)). Meanwhile, independent in-app SDK networks (**AppLovin, Unity Ads, Liftoff, Mintegral, Pangle**) deliver massive casual-puzzle scale—with video representing **74.1% of mobile game ad volume** (+14.2% YoY) and **playable ads** surging to **13.3% of impressions** (`Third-Party Estimate`, [Artstash, May 2026](https://creative.artstash.io/performance-creative-for-games/); [Innovecs, 2026](https://www.innovecsgames.com/blog/hyper-casual-games/)).

| Channel | Typical Format & Role | CTR / Intent Signal | Key Watch-Out (2026) |
| :--- | :--- | :--- | :--- |
| **Meta (FB/IG/Reels)** | Broad LTV/ROAS scaling; video hooks (3s thumb-stop!) | **0.5%–1.5% CTR** | Rapid fatigue: top ads burn out in **7–14 days** ([AppAgent, 2026](https://appagent.com/blog/mobile-game-user-acquisition-strategy/)) |
| **AppLovin / Unity / Liftoff** | In-game rewarded video + **interactive playables** (82% open with short video!) | Highest install intent (`4×–7×` static CVR, [AppFollow](https://appfollow.io/blog/mobile-game-ads-formats-monetization)) | Incentivized/offerwall traffic can inflate D1/D7 while lagging D30 payer quality! |
| **TikTok** | Native UGC / creator-style "fail-retry" hooks; Gen-Z/hybrid-casual discovery | **0.8%–2.5% CTR** | Smaller share post-2025; requires vertical 9:16 sound-on native pacing |
| **Apple Search Ads (ASA)** | High-intent App Store keyword capture + brand defense | **5%–15% CTR** | Expensive defensive CPCs once competitors bid on your game title |
| **Google App Campaigns (UAC)** | Automated multi-surface Android scale (GAID intact post-Oct 2025!) | High Android scale | Needs high asset variety + clean IAP/IAA conversion-event signals |

**Weekly Creative Velocity Benchmarks (Matej Lancaric, Jan 2026):** *Low velocity:* **5–10 creatives/week** · *Medium:* **15–30/week** · *High (Profile E leaders):* **50+/week** ([Lancaric Substack, Jan 2026](https://lancaric.substack.com/p/my-mobile-ua-predictions-for-2026)). Standard mid-size testing loop ([Artstash, May 2026](https://creative.artstash.io/performance-creative-for-games/)):
1. **Launch:** Deploy 5–8 distinct concept variants across **5–10 creatives per ad group** (minimum ≥500 impressions each).
2. **Signal (48–72 hrs):** Rank by **IPM (Installs per Mille)**, **3-second Hook Rate**, and **CTR**.
3. **Scale:** Pour spend into winners while shipping **3–5 micro-iterations** (different colors, fail moments, audio beds, CTA cards).
4. **Retire:** Kill immediately if CPI drifts **>20% above target** or CTR decays via frequency fatigue—feeding post-mortem learnings into next week's creative brief!

*Scale Warning:* Avoid optimizing campaigns purely for **cheap CPI**; always switch to **value/ROAS-optimized bidding** (IAP-ROAS, Ad-ROAS, or blended tROAS) once conversion volume stabilizes, so networks hunt *payers and deep ad viewers* rather than click-farm installs ([AppAgent, 2026](https://appagent.com/blog/mobile-game-user-acquisition-strategy/)).

### 14.3.3 "Fail Ads," `"Save the King"` Hooks & Regulatory Backlash (ASA / FTC)

One of casual gaming's most infamous UA discoveries was the **deliberately incompetent player "fail ad"** and **pull-the-pin rescue mini-game**—leveraging viewer frustration (*"I could solve that in 2 seconds!"*) to collapse CPIs by 40%–70%. **However, misleading creative tactics now carry severe legal and retention costs:**
- **UK ASA Ban on Playrix (October 2020):** Following consumer complaints, the UK **Advertising Standards Authority (ASA)** formally banned Facebook pull-the-pin ads for *Homescapes* and *Gardenscapes*, rejecting Playrix's defense that a `"Not all images represent actual gameplay"` disclaimer or occasional unlockable mini-games justified depicting unrepresentative core mechanics ([GamesIndustry.biz, Oct 2020](https://www.gamesindustry.biz/asa-bans-misleading-homescapes-gardenscapes-ads); [PocketGamer.biz, Oct 2020](https://www.pocketgamer.biz/asa-bans-gardenscapes-and-homescapes-misleading-ads/)).
- **The Quality-Cohort Tax:** Even when tolerated by ad networks, fake-gameplay ads attract players who **rage-uninstall within 3 minutes** (crushing D1 retention, dragging 1-star App Store reviews, and poisoning SKAN optimization signals!).
- **Dream Games' Ethical Synthesis:** Rather than advertising non-existent mechanics, *Royal Match* embedded **real `King's Nightmare` timed rescue levels** *inside the game itself* (unlocking early and recurring periodically)—legally aligning the thrilling rescue creative hook with genuine gameplay! Similarly, **playable ads** perform best when mirroring the **exact first-session verb** ([AdMapix, Apr 2026](https://www.admapix.com/blog/ad-intelligence/mobile-game-ads-guide)).

### 14.3.4 D2C Webshop Loyalty Migration & APAC Puzzle Market Realities

- **Webshop Migration (Post-May 2025 US *Epic v. Apple* Rule):** For scaled mobile titles (>\$1M/yr IAP), GTM now extends *beyond* install to **payment-channel migration**—offering **+5%–10% bonus coins, loyalty punch cards, or free daily chest claims** inside the D2C webshop via direct US in-app links, capturing the 22%–25% fee delta ([PocketGamer.biz, July 2025](https://www.pocketgamer.biz/5-proven-in-game-linkout-strategies-to-drive-ios-players-to-your-webshop/); see full MoR math in [Playbook Ch. 14](../../indie-marketing-publishing/chapters/14_revenue_models_iap_ads_dlc_and_webshops.md)).
- **APAC Puzzle Norms (China, Japan & South Korea):**
  - **China Mini-Games Boom:** Inside **WeChat, Douyin, and Alipay**, zero-install mini-games exploded to **RMB 53.535 billion in 2025 (+34.39% YoY; ~68% IAP / ~32% IAA)** per CADPA data reported by Yicai (`Disclosed Actual` trade association report via [Dataintelo, 2026](https://dataintelo.com/report/global-mobile-game-market))—creating an enormous parallel channel for snackable puzzles that bypass traditional App Store downloads (and note local publisher/ISBN rules for mainland China detailed in [Playbook Ch. 18](../../indie-marketing-publishing/chapters/18_regional_market_playbooks_china_apac_and_ppp.md)).
  - **Japan & South Korea:** Sensor Tower's APAC insights highlight how Western puzzle leaders like *Royal Match* successfully broke into Japan and Korea via **heavy culturalized TV/mobile localization**, competing alongside anime/gacha-infused domestic habits (`Third-Party Estimate`, [Sensor Tower APAC 2024 Report](https://sensortower.com/blog/state-of-mobile-games-in-apac-2024-report))—where Japan rewards mascot collaborations, seasonal events, and high-trust polish (*Suika Game* dominated Japan iOS paid charts in 2024!). Also note demographic skew: Sensor Tower's Jan–Oct 2026 estimates show **women compose 70% of *Candy Crush Saga*'s US audience and 67% of *Royal Match*'s** (vs. **74% male** in Century Games' truck-themed *Truck Star*!) ([GameDev Reports, Dec 2026](https://gamedevreports.substack.com/p/weekly-gaming-reports-recap-december-4a7); [devtodev, Feb 2025](https://www.devtodev.com/resources/articles/game-market-overview-the-most-important-reports-published-in-february-2025))—a powerful reminder that **theme alone unlocks untapped CPI blue oceans**!

---

## 14.4 Repeatable Mobile Puzzle UA Creative-Hook Taxonomy

Because creative serves as the primary audience-filtering lever post-ATT, top puzzle UA teams rotate **six proven visual hook archetypes** rather than endlessly recycling one template:

| Creative Archetype | 3-Second Visual Hook | Relative IPM / CPI | Retention Alignment | Regulatory / Platform Risk |
| :--- | :--- | :---: | :---: | :--- |
| **1. Deliberate "Fail" / Near-Miss** | Hand misses obvious last move; board overflows or 1 blocker remains. | **Very High IPM** | Moderate (attracts solvers) | Low *if* actual board mechanic shown. |
| **2. Embedded Rescue Mini-Level** | King Robert trapped by rising lava / poison (`King's Nightmare`). | **Extreme IPM** | High (when level *exists* in game!) | **High if fake** (UK ASA Playrix ban, Oct 2020!). |
| **3. Tactile ASMR Clear / Satisfying Chain** | Crisp block snap, screw pop, or 12-chain gem cascade with stereo foley. | Strong & Durable | **Very High** (matches cozy flow) | Zero risk—cleanest broad-audience evergreen winner. |
| **4. Before / After Renovation Reveal** | Dilapidated garden/throne snaps into gleaming luxury room via 3 stars. | Moderate–High | High (sells meta fantasy) | Low risk if room matches unlocked progression. |
| **5. IQ / Score Benchmark Challenge** | `"Only 2% pass Level 48!"` / `"Can you reach 3,000 pts?"` overlay. | High on TikTok/Reels | Moderate (competitive skew) | Low risk; avoid claiming scientifically validated IQ. |
| **6. Interactive Video-to-Playable** | 3-sec hook clip handing directly into 15-sec real board control (82% of new playables!). | **Highest Intent (`4×–7×` static CVR)** | **Highest D7/Payer Quality** | Zero risk when matching real Session-1 physics. |

---

## 14.5 Dual-Track 12-Week Execution Timeline & Creator Outreach Hygiene

| Timeline Window | **Track 1: Premium Indie Launch Sprint** (Profiles A–D) | **Track 2: Mobile Soft-Launch → Global Scale** (Profiles A-Hybrid & E) |
| :--- | :--- | :--- |
| **Weeks −12 to −9** | Lock 10-minute demo + daily seed; post **10 muted 8-sec "aha!" clips** across TikTok/Shorts to pick winning trailer/capsule hooks ([Trapster, Nov 2026](https://www.trapster.gg/blog/how-to-market-a-puzzle-game)). | Finalize MMP (Adjust/Tenjin/AppsFlyer), SKAN conversion-value schema, & initial **15–20 video + 2 playable ad assets** aligned with 2–3 ASO Custom Product Pages. |
| **Weeks −8 to −5** | Submit to **Cerebral Puzzle Showcase**, **Wholesome Direct**, or IGF; verify **Switch/Deck readability** & store tags (`Roguelike Deckbuilder`, *not* bare `Puzzle`). | Run Tier-1 **CPI + D1/D7 retention test** (\$15K–\$40K PH/BR/CA/UK); retire bottom 70% creatives within 72 hours; iterate winning hooks ×3–5. |
| **Weeks −4 to −1** | Execute **Steam Next Fest** (final Fest before launch!); send clean, **non-embargoed demo/review keys** to 40–80 targeted puzzle, cozy & roguelite creators (*see [Playbook Ch. 9](../../indie-marketing-publishing/chapters/09_influencers_streamers_press_and_pr_execution.md) for personalized pitch hygiene & avoiding key-reseller scams!*). | Execute **Monetization Soft Launch** (D30/D60 cohort check); activate **AppLovin MAX / Unity LevelPlay** bidding waterfall (if Hybrid) + verify US **D2C webshop links** (if >\$1M/yr scale). |
| **Launch to +4 Wks** | Launch at full price or **-10% launch discount**; monitor **10 paid Steam reviews** immediately; patch friction/bugs in 48 hours; plan **6-month Switch/DLC/bundle cadence**. | Ramp spend **+20%–30%/week per winning channel** (Meta, AppLovin, Unity, ASA, UAC) under strict **tROAS guardrails**; sustain **15–50+ fresh creative variants/week** to outrun 7–14 day fatigue. |

*Cross-Platform Synergy Note:* Successful Track 1 breakouts (*Suika Game*, *Peglin*, *Dorfromantik*) frequently unlock **Track 2-adjacent mobile reach** *after* establishing brand search equity—dramatically compressing mobile CPI on TBYB unlocks without fighting cold auction costs!

---

## References

1. GameDev Reports (December 18, 2026). *Weekly Gaming Reports Recap* (Sensor Tower 3.55M 2026 app releases; US gender skew). https://gamedevreports.substack.com/p/weekly-gaming-reports-recap-december-4a7
2. Game World Observer (July 6, 2026). *In 2025, mobile game advertising revenue exceeded \$12 billion*. https://gameworldobserver.com/2026/07/06/in-2025-mobile-game-advertising-revenue-exceeded-12-billion-analytics
3. Trapster (November 18, 2026). *How to Market a Puzzle Game on Steam (2026 Guide)* (GameDiscoverCo 2.3h median; *Islands of Insight*). https://www.trapster.gg/blog/how-to-market-a-puzzle-game
4. How To Market A Game (July 12, 2021). *How To Market Your Indie Game: A 10 Step Plan*. https://howtomarketagame.com/2021/07/12/how-to-market-your-indie-game-a-10-step-plan/
5. How To Market A Game (March 4, 2025). *Steam Next Fest Feb 2025* (~70K wishlist Top-25 threshold). https://howtomarketagame.com/2025/03/04/steam-next-fest-feb-2025/
6. How To Market A Game (2026). *Festivals List (Cerebral Puzzle Showcase)*. https://howtomarketagame.com/festivals/
7. GameDiscoverCo (February 15, 2023). *A Little To The Left: how tidying (and TikTok!) made a hit* (Switch 14-day chart & Wholesome Direct chain). https://newsletter.gamediscover.co/p/a-little-to-the-left-how-tidying
8. GamesIndustry.biz (January 4, 2024). *How digital showcases helped make A Little To The Left an indie hit*. https://www.gamesindustry.biz/how-digital-showcases-helped-make-a-little-to-the-left-an-indie-hit
9. Nintendo Life (October 8, 2023). *Switch Exclusive "Watermelon Game" Goes Viral, eShop Downloads Skyrocket*. https://www.nintendolife.com/news/2023/10/random-switch-exclusive-watermelon-game-goes-viral-eshop-downloads-skyrocket
10. Wikipedia (2026). *Suika Game* (VTuber Awards, Japan Game Awards, eShop #1 2023–2024). https://en.wikipedia.org/wiki/Suika_Game_Planet
11. Artstash (May 12, 2026). *Performance Creative for Mobile Games: 2026 Strategy Guide* (CPPs/CSLs 20%–50% lift & testing cadence). https://creative.artstash.io/performance-creative-for-games/
12. AdMapix (April 16, 2026). *Mobile Game Ads (2026): Formats, Real Examples & Hooks*. https://www.admapix.com/blog/ad-intelligence/mobile-game-ads-guide
13. AppAgent (2026). *Mobile Game Retention Benchmarks* (Meta 69% vs. TikTok 12.7%, ASA CTRs) & *User Acquisition Strategy 2026 Playbook*. https://appagent.com/blog/mobile-game-user-acquisition-strategy/
14. AppFollow (August 30, 2026). *Mobile Game Ads: 7 Ad Formats + Monetization Guide*. https://appfollow.io/blog/mobile-game-ads-formats-monetization
15. Innovecs Games (2026). *Hyper-Casual Games in 2026* (playable creative share 13.3%). https://www.innovecsgames.com/blog/hyper-casual-games/
16. Matej Lancaric (January 11, 2026). *My mobile UA predictions for 2026* (weekly creative velocity benchmarks). https://lancaric.substack.com/p/my-mobile-ua-predictions-for-2026
17. GamesIndustry.biz (October 13, 2020). *ASA bans misleading Homescapes, Gardenscapes ads*. https://www.gamesindustry.biz/asa-bans-misleading-homescapes-gardenscapes-ads
18. PocketGamer.biz (October 13, 2020). *ASA bans "misleading" Gardenscapes and Homescapes Facebook ads*. https://www.pocketgamer.biz/asa-bans-gardenscapes-and-homescapes-misleading-ads/
19. PocketGamer.biz (July 1, 2025). *Five proven in-game linkout strategies to drive iOS players to your webshop*. https://www.pocketgamer.biz/5-proven-in-game-linkout-strategies-to-drive-ios-players-to-your-webshop/
20. Dataintelo (2026). *Mobile Game Market Report* (China mini-game RMB 53.5B in 2025). https://dataintelo.com/report/global-mobile-game-market
21. Sensor Tower (2024). *APAC Mobile Game Market Insights 2024 Report*. https://sensortower.com/blog/state-of-mobile-games-in-apac-2024-report
22. AppBrain (2026). *Royal Match Google Play Rating Snapshot*. https://www.appbrain.com/app/royal-match/com.dreamgames.royalmatch
23. devtodev (February 2025). *Game Market Overview — Truck Star Gender Skew*. https://www.devtodev.com/resources/articles/game-market-overview-the-most-important-reports-published-in-february-2025

[← Topic Index](../README.md) | [← Previous](./33_execution_playbooks_by_product_profile.md) | [Next →](./35_daily_ritual_logic_grids_and_word_suites.md)
