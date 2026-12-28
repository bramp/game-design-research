[← Topic Index](../README.md) | [← Previous](./09_influencers_streamers_press_and_pr_execution.md) | [Next →](./11_self_publishing_vs_indie_publishers.md)

# Chapter 10: Short-Form Video (TikTok/Reels/Shorts), Reddit, Owned Email/Discord Funnels & Paid User Acquisition Math

## 10.1 The Mobile-to-Steam Friction Problem

Every channel examined in this chapter—**TikTok, Instagram Reels, YouTube Shorts, Reddit, X/Twitter, Bluesky, Threads, Imgur, email, Discord, and paid social ads**—operates under a single structural tax: **the shopper is rarely logged into Steam on the device where they discover your game**. Whether a player swipes past a horror jump-scare on a commuter train in Reels, clicks a Meta ad inside Instagram's in-app WebView, or laughs at a GIF on Reddit mobile, converting a thumb-scroll into a logged-in PC Steam wishlist requires jumping across app boundaries, remembering the exact game title, or completing mobile two-factor login.

That cross-platform tax explains both the **wild variance in view-to-wishlist ratios** across short-form video and why **paid user acquisition (UA) math behaves completely differently on Steam than on mobile F2P**. This chapter replaces social-media folklore with empirical conversion benchmarks, owned-funnel architecture, and rigorous breakeven unit economics.

> **Provenance Key:** Every statistic and financial assumption below is explicitly categorized as **`Disclosed Actual`** (platform documentation, regulatory statements, developer-disclosed Steamworks/spend logs), **`Third-Party Estimate`** (Sensor Tower, GameDiscoverCo, Green Man Gaming case reports, industry survey ranges), or **`Illustrative Model`** (breakeven formulas, sensitivity tables, and unit-economics models).

---

## 10.2 Short-Form Vertical Video: TikTok, Instagram Reels & YouTube Shorts

### 10.2.1 Macro Shift & Sensor Tower 2026 Platform Trends

Short-form vertical video moved from experimental indie novelty to a **primary global discovery layer** between 2023 and 2026. GameDiscoverCo's April 2026 Steam fan survey found **36% of respondents** named short-form video as a key way they discover games ([Trapster, 2026](https://www.trapster.gg/blog/tiktok-for-game-developers)).

Sensor Tower's 2025–2026 mobile and game-advertising datasets document where attention and ad dollars migrated ([Sensor Tower 2026 Predictions PDF](https://adindex.ru/publication/analitics/search/341260/img/sensor_tower__predictions_for_the_digital_economy_in_2026.pdf); [GameDev Reports / Sensor Tower, Oct 2026](https://gamedevreports.substack.com/p/sensor-tower-game-advertising-in); [PostEverywhere, May 2026](https://posteverywhere.ai/blog/reels-vs-tiktok)):

- **Short Video Share of Social Time:** Across seven major social apps in the US (Android), short-form video climbed to **32% of total time spent** (+3 percentage points YoY), led by **Reels** representing **45% of Instagram engagement** and **29% of Facebook engagement**—offsetting TikTok's projected share dip in certain periods while US TikTok per-user time spent still reached **1 hr 37 min/day in 2026** (up from 58 min/day in 2024, post–January 2026 TikTok USDS LLC US divestiture).
- **Reels & Shorts Capture Paid Spend:** In US Facebook game advertising, Reels skyrocketed from a minority placement behind Feed (51.6% Feed in Q4 2025) to **70% of US Facebook spend by Q3 2026**. Instagram Reels consistently absorbed **61%–64%** of Instagram game ad spend (Stories fell from 18.1% to 11.7%). On YouTube, **Shorts expanded to 28.4%** of YouTube game ad spend by Q3 2026 (In-Stream still holds 67%–75%).

### 10.2.2 Empirical Conversion Ratios (Disclosed Indie Case Studies)

Unlike YouTube VODs, short-form views carry **massive noise and thin per-view conversion**. Divide reported views by attributed/delta Steam wishlists across public developer disclosures, and a brutal spread emerges—roughly **130 to 2,040+ views per Steam wishlist**:

| Game | Platform / Timing | Disclosed Views | Disclosed Wishlists Gained | Approx. Views per Wishlist | Key Lesson / Provenance |
| --- | --- | --- | --- | --- | --- |
| ***Infinitum: The Backrooms Story*** | Instagram Reels (2025–2026, *with* Steam page live) | 1,200,000 | 8,000+ (in 1 week) | **~150** *(dev rule of thumb: ~330K / 1K WL)* | `Disclosed Actual` — sharp horror hook; earlier **3.8M-view Reel posted *before* Steam page existed lost an estimated ~15,000 wishlists** ([Trapster, 2026](https://www.trapster.gg/blog/instagram-reels-for-game-developers)) |
| ***The Matriarch*** | TikTok (2022, reworked trailer) | ~1,000,000 | ~7,500 (3 days; 23K later) | **~133** | `Disclosed Actual` — single reworked hook beat 3 months of <500 WL ([Trapster, 2026](https://www.trapster.gg/blog/tiktok-for-game-developers)) |
| ***I Just Want to be Single!!*** | TikTok (2022, "main menu" clip) | 571,000+ | 2,900+ (several days) | **~197** | `Disclosed Actual` — unexpected quirky UI beat traditional trailer ([Trapster, 2026](https://www.trapster.gg/blog/tiktok-for-game-developers); [HTMAG, 2022](https://howtomarketagame.com/2022/02/07/seven-great-tips-for-marketing-your-indie-game-on-tiktok/)) |
| ***Mortal Rite*** | TikTok (2022 cumulative account) | ~126,100,000 | 61,749 (647.8K followers) | **~2,042** | `Disclosed Actual` — steady account volume converts *far* lower per view than one viral trailer peak ([Trapster, 2026](https://www.trapster.gg/blog/tiktok-for-game-developers)) |
| ***Dead as Disco*** | TikTok + Cross-post (2025 demo) | Multi-million (undisclosed exact sum) | 250,000+ total (>50% traffic from TikTok) | N/A | `Disclosed Actual` — studio told GameDiscoverCo TikTok drove over half of WL traffic ([Trapster, 2026](https://www.trapster.gg/blog/best-tiktok-marketing-agencies-steam-games)) |
| ***DREADMOOR*** | Own TikTok/Reels + IGN preview (Apr 2026) | Multi-million | 13,000 (in 1 week) | N/A | `Disclosed Actual` — beat-stacked short-form clips with press preview ([Trapster, 2026](https://www.trapster.gg/blog/best-tiktok-marketing-agencies-steam-games)) |
| ***Deep Pixel Melancholy*** | Fan-clipped IG Reels vs. Reddit (May 2025) | N/A | 10,000 WL in 40 days (Telegram main) | Lower conv. than Reddit | `Disclosed Actual` — **Instagram drove more store *visits*, Reddit converted higher into *wishlists*** ([Trapster, 2026](https://www.trapster.gg/blog/instagram-reels-for-game-developers)) |

*Critical caveat:* Never plan a studio budget assuming the 133 views/WL viral outlier! Plan conservatively around **1,000–2,000 views per wishlist** (`Third-Party Estimate`) for repeatable steady posting, and treat viral spikes as upside bonuses.

### 10.2.3 Ranking Signals & the 1.5-Second Visual Hook Grammar

Every major short-form feed distributes primarily to **non-followers** based on viewer behavior, not subscriber counts:
- **TikTok For You:** Follower count and past hits are *not* direct ranking factors; **video completion / watch-through rate** carries heavy weight. Reused unedited horizontal trailers often fail eligibility for original For You reach ([Trapster, 2026](https://www.trapster.gg/blog/tiktok-for-game-developers)).
- **Instagram Reels:** Instagram head Adam Mosseri stated in January 2025 that the top three ranking signals are **watch time, likes, and sends (DM shares)**—with **sends weighted heaviest** for reaching non-followers! **Watermarked TikTok exports** (visible TikTok logo/handle) are actively throttled—always export clean masters via CapCut/DaVinci Resolve before uploading separately to TikTok, Reels, and Shorts ([Trapster, 2026](https://www.trapster.gg/blog/instagram-reels-for-game-developers)).
- **Business Account Audio Trap:** TikTok Business Accounts restrict audio to the Commercial Music Library; personal/creator accounts access trending audio, *or* simply upload your game's own original soundtrack/SFX natively to sidestep licensing limits ([Trapster, 2026](https://www.trapster.gg/blog/tiktok-for-game-developers)).

#### Why "Devlog Talking Heads" Fail vs. Visceral Gameplay Clips

First-time developers frequently film themselves at a desk saying, *"Hey guys, I quit my job to build this cozy RPG—Day 47: today I refactored my inventory script."* **That frame loses 80% of non-followers inside 1.5 seconds.** A cold scroller does not know you, does not care about inventory refactoring, and scrolls immediately.

High-converting indie short-form clips obey a **three-beat visual grammar**:
1. **Frames 0–1.5s (Immediate Visual Anomaly / Conflict):** Open *mid-action*—a giant monster rounding a foggy hallway, a ridiculous physics catapult shattering a fortress, a satisfying card synergy multiplying numbers to infinity, or an absurdly clean cozy animation loop. *Never* open with a studio logo, fade-from-black, or talking head.
2. **On-Screen Text Overlay (Silent-Autoplay Hook):** Put one bold, high-contrast line inside the center-safe vertical zone describing the player fantasy or comedic tension (e.g., *"Every time you miss, the shotgun swaps polarity"* or *"We made a city-builder where rain permanently erodes your walls"*). Keep it ≤10 words.
3. **Framing Off-Platform CTAs (Reducing Link-in-Bio Drop-Off):** Captions are non-clickable on TikTok/Reels. Combine **three low-friction bridges**: (a) pin a top comment displaying the **exact searchable Steam title** so mobile viewers can type it on PC later, (b) reshare any taking-off Reel to your **Instagram Story within 60 minutes** with a one-tap Steam Link Sticker, and (c) put a UTM-tagged Steam link in bio. **Mandatory rule:** *never* post teaser clips before your Steam page is live—*Infinitum*'s ~15,000 lost wishlists stand as the canonical warning!

---

## 10.3 Reddit Marketing: Surviving Moderation, 90-9-1 & "Solo Dev" Fatigue

Reddit remains one of the **highest-converting free channels per click**—often beating Instagram on wishlist conversion rate (*Deep Pixel Melancholy*, 2025)—because players browse niche genre subreddits while actively hunting for new PC games on desktop browsers where they are already logged into Steam.

### 10.3.1 Why Mods Ban Devs Instantly (and the 90-9-1 Reality)

Moderators can audit your entire account history in two clicks. If 100% of your posts link to your own Steam page—or you drop three low-effort comments the day before pitching—AutoMod or human mods remove the thread and shadow-ban your domain.

- **Honor the Traditional 9:1 Self-Promo Heuristic:** Spend weeks/months making genuine helpful comments, answering mechanics questions, and praising *other* games inside 2–4 target player subreddits (~9 non-promo interactions per 1 self-promotional post) while verifying each subreddit's exact flair/day rules (e.g., *Indie Sunday*, feedback threads, or dedicated showcase days).
- **Understand the 90-9-1 Lurker Law:** In typical online communities, **~90% lurk silently, ~9% vote/react, and ~1% comment**. Do *not* measure Reddit success solely by upvotes or hostile replies from the 1%—a 40-upvote post in a 100K-member genre subreddit reaches thousands of silent lurkers who wishlist directly. Track real lift via Steamworks UTM links (keeping the 72-hour login cap in mind) ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/reddit-indie-game-marketing)).

### 10.3.2 Player Subreddits vs. Dev Subreddits & 2025–2026 Backlash

- **Target *Buyers*, Not Peers:** `r/gamedev`, `r/Unity3D`, and `r/IndieDev` are valuable for technical debugging and capsule critiques—*not* unit sales. Real buyers congregate in **genre/platform subreddits** (`r/roguelikes`, `r/BaseBuildingGames`, `r/CozyGamers`, `r/horror`, `r/StrategyGames`, `r/SteamDeck`, `r/pcgaming`, `r/gaming` under strict rules).
- **Upload Native Video / GIFs (No Cold External Links):** Text posts linking out to YouTube die in `/new`. Upload crisp, **15–30 second looping native video or GIFs** directly to Reddit (like *Laysara: Summit Kingdom*'s 30-second clip earning **~11,000 wishlists** on `r/gaming` ([How To Market A Game, 2022](https://howtomarketagame.com/2022/01/10/how-a-two-person-team-earned-11000-wishlists-with-one-reddit-post/))), placing the Steam link *once* in the top author comment rather than screaming *"WISHLIST NOW!"* in the headline.
- **Avoid the Tired "I Quit My Job / Solo Dev" Sob Story (2025–2026 Backlash):** While *Song of Iron*'s 2020 post (*"Been working in games for over 10 years thought it was time I made my own"*) famously jumped from **52 to 13,702 wishlists** ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/how-to-get-steam-wishlists)), by 2025–2026 Reddit audiences grew fiercely cynical toward copycat *"Quit my corporate job to chase my dream!"* headlines. What still passes scrutiny is **honest craft, unusual design constraints, before/after visual comparisons, or genuine mechanical questions** (*"Added dynamic mud physics that actually slows down supply wagons—does the camera angle feel readable?"*).

---

## 10.4 Microblogging & Image Feeds: X/Twitter, Bluesky, Threads & Imgur

### 10.4.1 X/Twitter (Post-2024 Algorithm Realities)

X operates under a hostile commercial incentive toward outbound game marketers: **its algorithm actively suppresses tweets containing external links** (such as Steam store URLs) to keep readers inside the ad-monetized feed. Chris Zukowski's measured link-click audits show typical tweets yield just **0.25%–3% link click-through** relative to follower count—capping around **~14%** even when a post goes unusually viral—whereas email and Discord routinely hit **5%–30%** ([How To Market A Game, 2021](https://howtomarketagame.com/2021/02/08/how-to-use-twitter-to-market-your-game/)). Post-2024, X's indie hashtags increasingly skew toward **developer peers, artists, and automated promo bots**—meaning daily dev-focused grinding often nets only ~**30 wishlists/month** ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/how-to-get-steam-wishlists)).

**When X *still* works:** (1) crisp viral meme/aesthetic video hooks with *zero* link in the main tweet (Steam link dropped in a delayed reply), (2) direct DMs/replies with PC streamers, journalists, and indie scouts, and (3) announcing major beats (trailer, demo, launch) to existing fans.

### 10.4.2 Bluesky, Meta Threads & Imgur

- **Bluesky:** Following the **November 2024 developer migration wave** away from X, Bluesky established a warm, tight-knit indie community of developers, composers, wholesome/narrative players, and journalists ([r/gamedev, Nov 2024](https://www.reddit.com/r/gamedev/comments/1grfxsk/for_game_developers_on_bluesky_new_twitter_heres/)). By 2025–2026, developer sentiment remained divided: great for **peer networking, press relationships, and cozy/narrative niches** with higher engagement-per-follower and friendlier moderation than X—yet substantially **smaller total PC buyer reach** than TikTok, Reddit, or YouTube ([r/gamedev, Sep 2025](https://www.reddit.com/r/gamedev/comments/1nd1sck/is_blue_sky_dead_for_game_devs/)). Treat Bluesky as a **low-effort cross-post mirror** (10 minutes/week), not a primary pillar.
- **Meta Threads:** Despite crossing **100M+ users by 2025** ([InfluenceFlow, 2025](https://influenceflow.io/resources/rate-cards-for-creators-complete-guide-to-pricing-your-content-in-2025/)), Threads remains weakly evidenced for PC Steam wishlist conversion; only cross-post if already running Instagram Reels workflows.
- **Imgur Galleries (The Binary Lottery):** Chris Zukowski's longitudinal study of **175+ indie Imgur posts** revealed Imgur's remarkably stark algorithm: clearing **~100 upvotes within 4 hours** pushes a gallery to *"Most Viral"* (**1,000–3,000+ upvotes**), while missing it traps the post in permanent obscurity ([How To Market A Game, 2021](https://howtomarketagame.com/2021/08/30/does-imgur-still-work/)). Although Imgur's overall organic peak volume declined sharply after 2020, repurposing a ready-made Reddit GIF album with 4–6 captioned progress frames takes 15 minutes and occasionally catches front-page desktop PC gamers.

---

## 10.5 Owned Funnels: Email Newsletters vs. Discord Servers

Every social platform and storefront algorithm is **rented land**. A single policy change—Twitter API hikes, TikTok regulatory uncertainty, Steam discovery redesigns, or Discord notification fatigue—can halve overnight reach. That is why high-performing indie studios funnel temporary attention from *rented discovery feeds* into **two complementary conversion/retention engines**: **email newsletters** and **Discord**.

```mermaid
flowchart TD
    Top["Rented Discovery Feeds (TikTok, Reels, Shorts, Reddit, YouTube, Next Fest)"] --> Gate["Steam Store Page (Capsule + Trailer + Demo)"]
    Gate -->|"Many (Low Friction)"| WL["Steam Wishlists (Launch + 20%+ Discount Emails)"]
    Top -->|"High-Intent Opt-In"| Mag["Lead Magnet (Closed Playtest Key / Artbook PDF / Beta)"]
    Gate -->|"Superfans"| Disc["Discord Server (Playtests, Bug Triage, Co-Op LFG, UGC)"]
    Mag --> Email["Owned Email List (Platform-Independent Asset)"]
    Disc -->|"Weekly Role Ping + Event"| Ret["High Playtime & Positive Launch Reviews"]
    Email -->|"Launch Day 1-to-1 Send (20%-40%+ Open Rate)"| Sales["Launch Velocity + Multi-Game Carryover"]
    WL --> Sales
    Ret --> Sales
```

### 10.5.1 Why Email Beats Discord for Launch-Day *Conversion*

Chris Zukowski's funnel maxim remains unsurpassed: *"wishlists are for the many, Discord is for the superfans, the mailing list is for the super-superfans"* ([Gamosy, 2026](https://gamosy.com/blog/discord-community-building)).

| Funnel Metric | Owned Email Newsletter | Discord Server | Steam Wishlist (Valve-Owned) |
| --- | --- | --- | --- |
| **Platform Ownership** | **100% Owned** (portable CSV) | Rented land (server/TOS/mute risk) | Valve-owned (no direct email export) |
| **Algorithmic Suppression** | None (hits primary inbox unless flagged) | High noise (muted servers, `@everyone` fatigue) | Throttled (1 notification / 1–2 wks; ≥20% discount) |
| **Typical Engagement Benchmark** | **20%–40%+ open rates** on small engaged lists (`Third-Party Estimate`); **1%–15% CTR** (Failbetter: **2% CTR, 0.6% unsub** vs. 3% spam danger line) | Strong inside active core; passive lurkers rapidly mute | ~10.5%–15% median Wk-1 purchase ratio (GDC) |
| **Cross-Game Carryover** | **Maximum** ("katamari" studio list for Game #2/#3) | Moderate (server tied to Game #1 identity) | Low–Moderate (Valve Developer Page follows help slightly) |
| **Best Operational Job** | **Day-1 purchase conversion + major milestone blasts** | **Playtesting, bug triage, UGC, fan-art, co-op LFG** | **Automated launch email + Steam algorithm triggers** |

*Provenance notes: Failbetter Games disclosed case (*Mask of the Rose*) from [How To Market A Game, 2022](https://howtomarketagame.com/2022/06/28/using-mailing-lists-to-gain-thousands-of-wishlists/); Discord metrics from [Gamosy, 2026](https://gamosy.com/blog/discord-community-building); Wishlist conversion from [Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/how-to-get-steam-wishlists) and [Indie Wolverine, 2026](https://indiewolverine.com/steam-wishlists-guide/).*

**Concrete Lead Magnets That Actually Fill an Email List:** Nobody types their email into a blank *"Subscribe for dev updates!"* box. Offer immediate tangible utility:
- **Tiered Closed Playtest Access:** *"Enter your email to join Wave 2 weekend Steam Playtest keys"* (the single highest-converting gaming lead magnet—players literally want to play!).
- **Downloadable Digital Freebie:** A high-res **PDF mini-artbook**, lore dossier, mobile wallpaper pack, or 3-track WAV soundtrack sampler.
- **Exclusive Prototype / Pre-Alpha Itch.io Link:** Early unpolished builds reserved for insiders who provide feedback.

### 10.5.2 Discord as a Retention & Playtest Engine (and Its 6 Failure Modes)

While Discord rarely creates *cold* buyers, **Discord's Q4 2025 telemetry** proves its extraordinary *retention and word-of-mouth power*: across **200M+ MAU** (Dec 2025) and **90M+ DAU** (Mar 2026), PC players using voice channels play on **66% more days**, and sessions last **6× longer with one Discord friend in-game** (**8× with three**)—while games integrating Discord's Social SDK saw a median **+25% days played** and **+16% sessions** ([Gamosy, 2026](https://gamosy.com/blog/discord-community-building)).

- ***BattleBit Remastered* (Canonical Playtest Loop):** Ran concentrated weekend-only Discord playtests for 7 years starting with 20–30 testers, pinging an opt-in tester role so lobbies stayed full—compounding into **800,000+ wishlists** and **1.8M copies sold in two weeks** (June 2023) ([Gamosy, 2026](https://gamosy.com/blog/discord-community-building)).
- ***Manor Lords* (`#votes` Ownership):** Solo developer polls inside `#votes` drew **3,400+ votes** per mechanic debate, turning wishlisters into vocal defenders of the game ahead of its 2M+ wishlist run ([Gamosy, 2026](https://gamosy.com/blog/discord-community-building)).

**Six Mistakes That Kill Indie Game Discords:**
1. **Channel sprawl:** Launching with 25 empty channels screams *"dead game"*—start with **6–8 focused channels** and split only under real traffic.
2. **Pinging `@everyone` constantly:** Instant route to permanent mute; reserve `@everyone` strictly for launch/demo-grade milestones and use **opt-in roles** (`@Playtester`, `@PatchNotes`) for everything else.
3. **Absent developer:** No bot replaces 15 minutes/day of the founder actually answering `#feedback` and `#bugs`.
4. **Broadcast-only announcements:** Treating Discord as a worse newsletter with zero community prompt, poll, or screenshot thread.
5. **No moderation plan:** Recruit trusted regulars early before a creator spike hits.
6. **Platform monoculture:** Never skipping an email list because *"everyone's on Discord anyway."*

---

## 10.6 Paid User Acquisition (UA) Math for PC / Steam

### 10.6.1 Why Steam Has Zero Native Ads & the Broken UTM Attribution Gap

Unlike mobile app stores (Apple Search Ads, Google App Campaigns) or e-commerce Shopify stores (server-side Meta Conversions API), **Valve runs ZERO native paid advertising inside Steam** ([Immutable, 2026](https://www.immutable.com/guides/steam-ads); [Steamworks: UTM Analytics](https://partner.steamgames.com/doc/marketing/utm_analytics)). Every paid campaign for a Steam game happens *off-platform* (Meta, Reddit, TikTok, YouTube/Google) and must rely on **Steam UTM Analytics**—which creates a notorious **2× to 4× attribution blind spot**:

- **Strict 72-Hour Logged-In Window:** Valve counts a wishlist, purchase, or activation *only* if the player clicks your UTM link and converts **within 72 hours while logged into Steam in that exact browser**. Valve's documentation states plainly: *"If a player switches browsers or launches the Steam client and searches for the game, we have no way to associate their actions"* ([Immutable, 2026](https://www.immutable.com/guides/game-analytics-for-indie-developers)).
- **Empirical Attribution Gap (Green Man Gaming Case):** In one documented Green Man Gaming campaign, Steam's UTM dashboard captured only **24% of actual wishlists**, reporting a terrifying **£3.30 CPW** against an actual true cost of **£1.71 CPW** (~2× overstatement!) ([Immutable, 2026](https://www.immutable.com/guides/game-analytics-for-indie-developers)). Industry practitioners report Steam UTM captures roughly **20%–30%** of real mobile-social ad conversions due to in-app WebView login loss, cross-device switching (phone → PC), and cookie declines. Always cross-check UTM minimums against **baseline-adjusted daily wishlist lift** during isolated test windows!

### 10.6.2 Disclosed Paid-Ad Cost Per Wishlist (CPW) Benchmarks (2024–2026)

| Platform / Case | Spend | UTM Wishlists vs. Est. Real Total | Cost Per Wishlist (CPW) | Notes / Provenance |
| --- | --- | --- | --- | --- |
| **Reddit Ads Indie Case (Dec 2025–Apr 2026)** | \$7,000 | ~3,000 UTM / 3,600–3,900 est. total | **\$2.33 UTM / \$1.79–\$1.94 est. real** | `Disclosed Actual` dev report via [Immutable, 2026](https://www.immutable.com/guides/steam-ads) |
| **Multi-Channel Indie (Reddit + X + FB, May 2024)** | \$4,365 | ~4,000 est. wishlists | **\$1.10 avg** (\$0.80–\$2.50 ad-group range) | `Disclosed Actual` via Game World Observer / [Immutable, 2026](https://www.immutable.com/guides/steam-ads) |
| ***This Grand Life 2* Paid Ads** | Undisclosed total | Multi-thousand | **\$1.10 avg** | `Disclosed Actual` cited by [Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/how-to-get-steam-wishlists) |
| **Meta (Facebook/Instagram Reels) 2026 Benchmark** | General | Varies wildly by hook & geo | **\$0.30–\$3.00** (stop & fix if >\$3!) | `Third-Party Estimate` ([Immutable, 2026](https://www.immutable.com/guides/steam-ads)); note Tier-3 geo cheap WLs convert horribly! |
| **Poorly Targeted Social Campaigns** | General | Low intent | **\$3.00–\$5.00+** | `Third-Party Estimate` ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/how-to-get-steam-wishlists)) |
| **Google Search & Display Ads (2026)** | General | Very thin buyer intent | **\$25.00+** | `Third-Party Estimate` ([Immutable, 2026](https://www.immutable.com/guides/steam-ads)) — avoid for indies! |

**Quality Warning (*Furnish Master* & Zukowski):** Paid-ad wishlists historically **convert worse than organic/streamer wishlists**—echoed by the developer of *Furnish Master*, who noted *"the wishlists from ads were of worse quality [and] converted into sales less effectively"* ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/how-to-get-steam-wishlists)). Chris Zukowski estimates paid-ad wishlists convert anywhere from **1% to 10%** depending on price and targeting—meaning Tier-1 countries (US/UK/DE/CA) may cost \$2–\$4/WL while cheap global clicks cost \$0.40/WL yet barely purchase!

### 10.6.3 Complete Unit-Economics Breakeven Formula & Sensitivity Table

Here is the cold mathematical reason **paid ads almost NEVER return positive Day-1/Week-1 ROAS for a \$14.99–\$19.99 self-published indie game**.

First, calculate **Net Revenue Per Copy** (`R_net`) keeping realistic Steam deductions (VAT/sales taxes, ~20% global regional-pricing haircut vs. USD MSRP, launch discount, refunds—GameDiscoverCo's 2025 survey logged a **9.5% median refund rate** overall, **8.0%** for 1.0 releases and **12.4%** for Early Access—and Valve's 30% platform cut, netting typically **55%–63%** of US list price before any publisher split ([Indie Wolverine, 2026](https://indiewolverine.com/steam-wishlists-guide/))):

$$R_{\text{net}} = P_{\text{MSRP}} \times (1 - d_{\text{launch}}) \times (1 - h_{\text{geo,tax}}) \times (1 - r_{\text{refund}}) \times (1 - f_{\text{platform}}) \times (1 - s_{\text{pub}})$$

For a **self-published \$19.99 game** ($s_{\text{pub}} = 0$) with a 10% launch discount ($d_{\text{launch}} = 0.10$), blended regional/tax haircut ~20% ($h = 0.20$), 8.0% refund rate ($r = 0.08$), and 30% Steam fee ($f = 0.30$):

$$R_{\text{net}} = \text{USD }19.99 \times 0.90 \times 0.80 \times 0.92 \times 0.70 \approx \text{USD }9.27 \text{ per copy}$$

*(Note: Without the 10% discount or in Tier-1-heavy sales mixes, net per copy rises closer to **\$11.00–\$12.00**, as modeled in Indie Wolverine's 55%–63% rule of thumb. Below we test the **optimistic 60% net yield** to be generous to paid ads!)*

Next, compute **Breakeven Cost Per Wishlist** ($\text{CPW}_{\max}$) over **Week 1** versus **Year 1** (incorporating GameDiscoverCo's 2024 median **3.16× Year-1 / Week-1 revenue multiplier**, while flagging that long-tail discounts carry lower average selling prices than Week 1!):

$$\text{CPW}_{\max,\text{Wk1}} = c_{\text{Wk1}} \times R_{\text{net}} \qquad \text{and} \qquad \text{CPW}_{\max,\text{Yr1}} \approx c_{\text{Wk1}} \times R_{\text{net}} \times M_{\text{Yr1}}$$

*(Assuming an **`Illustrative Model`** conservative `M_Yr1 = 2.5×` net-of-deeper-discounts rather than raw 3.16×, or testing Week-1 standalone cash-recovery ROAS = 1.0×.)*

#### Sensitivity Matrix: Maximum Breakeven CPW (`Illustrative Model`, 60% Net MSRP, Self-Published)

| US MSRP | Net / Copy (`60%`) | Wk-1 @ **5% Conv.** *(weak ad WL)* | Wk-1 @ **10% Conv.** *(>\$10 median)* | Wk-1 @ **15% Conv.** *(all-price median)* | Wk-1 @ **20% Conv.** *(top-tier hit)* | Yr-1 Breakeven @ **10% Wk-1 + 2.5× tail** |
| --- | --- | --- | --- | --- | --- | --- |
| **\$9.99** | \$5.99 | **\$0.30** | **\$0.60** | **\$0.90** | **\$1.20** | **\$1.50** |
| **\$14.99** | \$8.99 | **\$0.45** | **\$0.90** | **\$1.35** | **\$1.80** | **\$2.25** |
| **\$19.99** | \$11.99 | **\$0.60** | **\$1.20** | **\$1.80** | **\$2.40** | **\$3.00** |
| **\$24.99** | \$14.99 | **\$0.75** | **\$1.50** | **\$2.25** | **\$3.00** | **\$3.75** |

*Read the bolded cells carefully!* If you sell a **\$14.99 indie game** and buy Meta/Reddit ads at **\$1.80 CPW** (inside normal 2026 benchmarks) whose ad-sourced wishlists convert at a typical **5%–10% in Week 1**, you earn just **\$0.45–\$0.90 per wishlist in Week 1**—a **−50% to −75% Day-1/Week-1 ROAS loss!** Even if you fund a **\$19.99** title with a publisher taking 30% of net post-recoup, your effective developer share shrinks even further.

```mermaid
xychart-beta
    title "Week-1 Expected Value per Wishlist vs. Typical 2026 Paid Ad CPW ($19.99 Game)"
    x-axis ["Paid Ad 5% Conv", "Median >$10 (10%)", "Strong 15% Conv", "Typ. Reddit CPW", "Poor Ad CPW"]
    y-axis "USD per Wishlist ($)" 0 --> 4.0
    bar [0.60, 1.20, 1.80, 1.90, 3.50]
```

*Chart provenance: `Illustrative Model` comparing Week-1 net revenue per wishlist (self-published \$19.99 game at 60% net = \$11.99/copy) against 2026 paid social CPW ranges from [Immutable, 2026](https://www.immutable.com/guides/steam-ads) (`\$1.79–\$1.94` real Reddit case; `\$3+` weak creative). Notice how typical paid CPW sits **above** Week-1 expected value at both 5% and 10% conversion!*

### 10.6.4 When Paid Ads *Actually* Make Strategic Sense (The 3 Rational Exceptions)

Paid UA is not banned—it is **misunderstood**. Experienced indie teams deploy paid spend inside three narrow, disciplined scenarios ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/how-to-get-steam-wishlists); [Immutable, 2026](https://www.immutable.com/guides/steam-ads)):

1. **Threshold Arbitrage (Algorithmic Unlock):** You are at **5,500–6,500 wishlists** three weeks before launch and spending **\$2,000–\$3,000** pushes you across the **Popular Upcoming / Top-100 Personal Calendar** threshold, buying *organic Valve homepage impressions* whose downstream halo repays the negative direct ad ROAS.
2. **\$300 Rapid Creative & Capsule A/B Testing:** Spend **\$200–\$500** across 4–6 Meta/Reddit creative variations (testing two capsules, two taglines, or two 15-second gameplay hooks) strictly for *click-through rate and wishlist signal*—choosing the winning art **before** spending your one-shot Steam Next Fest!
3. **High-LTV / Multi-SKU / Publisher-Funded Scale:** When a publisher absorbs UA risk outside recoup, *or* when DLC packs / sequel cross-sells / **\$29.99–\$39.99** AA price points lift Year-1 LTV past \$15–\$25+ net per buyer, giving breakeven CPW headroom up to \$2.50–\$4.00+.

For a bootstrapped 1–5 person studio selling a **\$14.99–\$19.99** game, **never spend \$10,000 on paid ads until your capsule art, trailer, standalone demo, Next Fest plan, creator outreach list, Reddit tests, and email funnel are completely exhausted.** Spend \$0–\$500 to validate; spend paid budget only to pour gasoline on an already burning fire.

## References

1. [Trapster — TikTok for Game Developers: What Actually Works (Nov 2026)](https://www.trapster.gg/blog/tiktok-for-game-developers)
2. [Sensor Tower — Predictions for the Digital Economy in 2026 (PDF)](https://adindex.ru/publication/analitics/search/341260/img/sensor_tower__predictions_for_the_digital_economy_in_2026.pdf)
3. [GameDev Reports — Sensor Tower: Game Advertising in 2026 (Oct 2026)](https://gamedevreports.substack.com/p/sensor-tower-game-advertising-in)
4. [PostEverywhere — Reels vs TikTok 2026: The Honest Comparison (May 2026)](https://posteverywhere.ai/blog/reels-vs-tiktok)
5. [Trapster — Instagram Reels for Game Developers: A Practical Guide (Nov 2026)](https://www.trapster.gg/blog/instagram-reels-for-game-developers)
6. [How To Market A Game — Seven great tips for marketing your indie game on TikTok (Feb 2022)](https://howtomarketagame.com/2022/02/07/seven-great-tips-for-marketing-your-indie-game-on-tiktok/)
7. [Trapster — Best TikTok Marketing Agencies for Steam Games (2026) (Dec 2026)](https://www.trapster.gg/blog/best-tiktok-marketing-agencies-steam-games)
8. [Steam Page Analyzer — Reddit Marketing for Indie Games: Rules, Formats, Results (Sep 2026)](https://www.steampageanalyzer.com/blog/reddit-indie-game-marketing)
9. [How To Market A Game — How a two-person team earned 11,000 wishlists with one Reddit post (Jan 2022)](https://howtomarketagame.com/2022/01/10/how-a-two-person-team-earned-11000-wishlists-with-one-reddit-post/)
10. [Steam Page Analyzer — How to Get Steam Wishlists: Tactics Ranked by Real Data (Jun/Dec 2026)](https://www.steampageanalyzer.com/blog/how-to-get-steam-wishlists)
11. [How To Market A Game — How to use Twitter to market your game (Feb 2021)](https://howtomarketagame.com/2021/02/08/how-to-use-twitter-to-market-your-game/)
12. [r/gamedev — For game developers on Bluesky migration thread (Nov 2024)](https://www.reddit.com/r/gamedev/comments/1grfxsk/for_game_developers_on_bluesky_new_twitter_heres/)
13. [r/gamedev — Is Bluesky dead for game devs? (Sep 2025)](https://www.reddit.com/r/gamedev/comments/1nd1sck/is_blue_sky_dead_for_game_devs/)
14. [InfluenceFlow — Rate Cards for Creators: Complete 2025 Pricing Guide (Nov 2025)](https://influenceflow.io/resources/rate-cards-for-creators-complete-guide-to-pricing-your-content-in-2025/)
15. [How To Market A Game — Does Imgur still work? (Aug 2021)](https://howtomarketagame.com/2021/08/30/does-imgur-still-work/)
16. [Gamosy — Discord for Game Developers: How to Build a Player Community (May 2026)](https://gamosy.com/blog/discord-community-building)
17. [How To Market A Game — Using mailing lists to gain thousands of wishlists (Jun 2022)](https://howtomarketagame.com/2022/06/28/using-mailing-lists-to-gain-thousands-of-wishlists/)
18. [Indie Wolverine — The Definitive Guide to Steam Wishlists (2027 Edition) (2026)](https://indiewolverine.com/steam-wishlists-guide/)
19. [Immutable — How to Advertise a Steam Game in 2026 (Sep 2026)](https://www.immutable.com/guides/steam-ads)
20. [Steamworks Documentation — UTM Analytics](https://partner.steamgames.com/doc/marketing/utm_analytics)
21. [Immutable — Game Analytics for Indie Developers: 2026 Guide (Sep 2026)](https://www.immutable.com/guides/game-analytics-for-indie-developers)

---

[← Topic Index](../README.md) | [← Previous](./09_influencers_streamers_press_and_pr_execution.md) | [Next →](./11_self_publishing_vs_indie_publishers.md)
