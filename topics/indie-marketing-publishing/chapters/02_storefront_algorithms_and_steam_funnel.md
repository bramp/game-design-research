[← Topic Index](../README.md) | [← Previous](./01_economics_of_indie_discovery.md) | [Next →](./03_demos_playtests_and_steam_next_fest.md)

# Chapter 2: Storefront Algorithms, Steam Visibility Mechanics & High-Converting Store Page Architecture

Once a studio accepts the power-law realities mapped in [Chapter 1](./01_economics_of_indie_discovery.md), its next operational lever is **Steam itself**. Unlike console storefronts governed by closed platform editorial teams, or mobile ecosystems dominated by paid auction bidding, Steam operates as an automated, revenue-weighted recommendation network where small teams retain substantial agency over how buyers discover, evaluate, and wishlist a game ([How To Market A Game, 2024](https://howtomarketagame.com/2024/07/31/what-steams-big-demo-update-means-for-your-marketing-strategy/)).

Yet folklore persistently misleads indie teams about how that machine works. Developers obsess over raw page-view spikes, pay agencies for untargeted social clicks hoping to "trigger the algorithm," stuff generic tags like `Indie` and `Singleplayer` into their top five slots, bury their opening trailer behind ten seconds of studio logos, and treat community "12% launch-day conversion" myths as financial forecasts. Valve's own Steamworks documentation—cross-checked against 2024–2026 empirical datasets from GameDiscoverCo, Gamalytic, Steam Page Analyzer, *Game Developer*, and *How To Market A Game*—paints a far more mechanical picture.

This chapter dissects Steam's storefront funnel end to end: what signals Valve actually rewards versus ignores, how every major algorithmic surface triggers (including the **2026 Personal Calendar** rollout and the **September 29, 2026 retirement of curated Daily, Midweek, and Weekend Deals**), Steam Tag weighting hygiene, capsule art specifications and click-through-rate (CTR) economics, trailer and screenshot architecture, Early Access versus 1.0 launch mechanics, Steam Deck compatibility, all nine user-review label gates, UTM attribution hygiene, and realistic wishlist-to-sale conversion cohorts.

---

## 2.1 Valve's Core Visibility Doctrine: What Matters vs. What Mostly Doesn't

Valve's official *Visibility on Steam* documentation opens with an unusually blunt thesis: *"Ultimately, we aim to optimize for happy customers"*—meaning Steam is **not** a billboard auction, a social-media engagement feed, or a fairness queue ([Steamworks Visibility Docs, 2026](https://partner.steamgames.com/doc/marketing/visibility)). Every developer should memorize Valve's explicit two-column separation of algorithmic inputs before designing a marketing plan:

| Algorithmic Signal | Valve's Official Stance | Practical Strategic Implication |
| --- | --- | --- |
| **Players & Purchases (Revenue Velocity)** | **"Matters."** Strongest signal that customers want a title; includes base game, DLC, and in-game revenue. | Concentrate marketing beats (launch, major updates, creator embargoes) into synchronized bursts rather than thin trickles. |
| **Supported Languages** | **"Matters."** Steam prioritizes surfacing games to shoppers in languages the product supports. | Strategic localization (especially Simplified Chinese, Japanese, German, French, Spanish, Brazilian Portuguese, Russian) unlocks entirely separate discovery pools. |
| **Steam Tags** | **"Matters."** Governs browse pages, search filters, tag-driven recommendations, and *More Like This* neighbors. | Top 5 tags establish visible store identity; top 20 power recommendation similarity with rare-tag weighting. |
| **Wishlists** | **"(Mostly) Aren't a Factor"** in ongoing algorithmic visibility—*except* **Popular Upcoming**, **Personal Calendar**, and automated email/push blasts. | Wishlists act primarily as a **launch-week revenue battery**—converting fans into Day 1–7 purchases, which then trigger *New & Trending* and *Top Sellers*. |
| **Raw Store Page Traffic** | **"Doesn't Matter."** Traffic alone does not elevate placement. | Bot traffic, viral memes, or cheap broad ads that bounce without buying dilute diagnostics without lifting Steam featuring. |
| **Conversion Rate (Visits → Sales)** | **"Doesn't Matter"** directly in Valve's ranking rules. | High page conversion multiplies *every* impression you earn (and boosts revenue velocity), even though Valve says the ratio itself is not an input. |
| **Review Score (≥ 40% Positive)** | **"(Mostly) Doesn't Matter"** at Mixed (40%+) or above; **below 40% (*Mostly Negative*)** suppresses featuring. | The real cliff between **Mixed (69%)** and **Very Positive (80%+)** is **human shopper trust**—not direct algorithmic suppression. |

> **Crucial Clarification — "No Pay-to-Play":** Valve answers the FAQ *"Can I pay for my game to show up to more customers?"* with a single word: **"Nope."** Paid external user acquisition only helps Steam visibility indirectly when purchased traffic converts into *actual purchases, wishlists, or playtime* inside Steam's telemetry ([Steamworks Visibility Docs, 2026](https://partner.steamgames.com/doc/marketing/visibility)).

---

## 2.2 The Steam Storefront Funnel & Surface Trigger Mechanics

To understand why two seemingly identical games experience wildly different organic reach, map the storefront as a **cascading multi-surface funnel** where each stage hands qualified velocity to the next:

```mermaid
flowchart LR
    A["Impressions (Capsules on Search, Tags, Discovery Queue, Events)"] --> B["CTR Gate (Click Capsule -> Store Page Visit)"]
    B --> C["Page Conversion (Trailer 0-5s, Shots, Short Desc, Reviews)"]
    C --> D["Pre-Launch: Wishlist & Follow (or Demo Play)"]
    C --> E["Post-Launch: Direct Purchase & Playtime"]
    D --> F["Pre-Launch Surfaces: Personal Calendar & Popular Upcoming"]
    D --> G["Launch Day Email / Push Blast"]
    G --> E
    E --> H["Revenue-Velocity Surfaces: New & Trending, Top Sellers, Main Capsule"]
    H --> A
```

### Complete Trigger Matrix of Steam Visibility Surfaces (2024–2026)

| Steam Surface | Lifecycle Phase | Primary Algorithmic Trigger | Notes, Caps & Recent 2026 Changes |
| --- | --- | --- | --- |
| **New Releases Queue** | Full Release (1.0 / EA exit) | Automatic baseline pool; prioritizes least-viewed new titles | Excluded if filtered by user tag/mature-content preferences ([Steamworks Visibility Docs, 2026](https://partner.steamgames.com/doc/marketing/visibility)). |
| **All New Releases** | EA & Full Launch | Chronological list linked from store home | Minimal traffic alone; baseline discovery only. |
| **Discovery Queue** | Coming Soon & Released | Personalized tag overlap + player history + interest momentum | **Demos are excluded** from standard Discovery Queue featuring ([How To Market A Game, 2024](https://howtomarketagame.com/2024/07/31/what-steams-big-demo-update-means-for-your-marketing-strategy/)). |
| **More Like This** | Coming Soon & Released | Overlap across **top 20 Steam tags** + inverse-frequency rarity boost | Displays peer games on your page *and* puts your capsule on theirs ([Steamworks Tags Docs, 2026](https://partner.steamgames.com/doc/store/tags)). |
| **Popular Upcoming** | Pre-launch (final ~10–14 days) | **Wishlist count** (and recent pre-launch velocity) among imminent releases | **One-time-ever slot**—10 slots normally (16 during seasonal sales). Historically **~5,500–7,000 WL** floor; **2026 provisional post-change data**: P30 ~8,500 / median ~13,300 / P70 ~20,000 WL, slowing to 1–3 new entries/day ([Nitric Q3 2026 Report](https://d1i1k6npiwmdo8.cloudfront.net/nitric-docs/Nitric_Steam_Wishlist_Report_Q3_2026.pdf)). |
| **Steam Personal Calendar** *(New 2026)* | 2 months pre-launch → 1 month post-launch | Personalized upcoming recommendations tied to player taste & wishlists | Reported **~33% CTR** vs. 0.8%–1.6% for legacy Popular Upcoming in dev-shared traffic; near-launch games reportedly see 1,000–3,000 WL/day. Early Access titles appear **twice** (EA + 1.0) ([Nitric Q3 2026 Report](https://d1i1k6npiwmdo8.cloudfront.net/nitric-docs/Nitric_Steam_Wishlist_Report_Q3_2026.pdf)). |
| **New & Trending** | EA Launch, 1.0 Launch, & **Demos** (since Jul 2024) | Short-window **revenue velocity** (full games) or player/wishlist burst (F2P/demos) | Fast-moving 10-slot tab; crowded launch weeks (like post-Next Fest) push borderline titles off quickly ([Steamworks Visibility Docs, 2026](https://partner.steamgames.com/doc/marketing/visibility)). |
| **Top Sellers (Global & Genre/Tag)** | Live Post-Launch | **Real-time all-source revenue** (base game + DLC + IAPs) | Automatic real-time ranking; free-to-play titles included by default via IAP revenue ([Steamworks Top Sellers Docs, 2026](https://partner.steamgames.com/doc/store/top_sellers)). |
| **Featured & Recommended (Main Capsule)** | Breakout Live / Major Update | Personalized blend of purchases, playtime, friends' activity, & top sellers | Highest-volume home carousel; completely individualized per shopper ([Steamworks Visibility Docs, 2026](https://partner.steamgames.com/doc/marketing/visibility)). |
| **Update Visibility Rounds** | Post-Launch Major Updates / DLC | Manual developer-triggered slot in *Recently Updated* for owners & wishlisters | Usable only after launch visibility finishes (min. 2 weeks post-EA launch); finite allocation per app ([Steamworks Visibility Docs, 2026](https://partner.steamgames.com/doc/marketing/visibility)). |
| **Discounts & Events (Daily / Midweek / Weekend Deals)** | Post-Launch (Legacy Curated → 2027 Algo) | Previously Valve-curated (focused on top-selling/most-played titles) | **Major Sept 29, 2026 shift:** Valve **paused scheduling** curated Daily/Midweek/Weekend Deals and plans to fully replace them with personalized algorithmic recommendations in early 2027 ([Game Developer, 2026](https://www.gamedeveloper.com/pc/steam-s-discounts-and-events-tab-will-soon-be-fully-algorithm-driven)). |

### The September 29, 2026 Curated Deals Overhaul: A Historic Shift for Indies

For over a decade, earning a Valve-curated **Daily Deal**, **Midweek Deal**, or **Weekend Deal** represented a coveted milestone reserved largely for titles past roughly \$150K–\$250K+ gross revenue or 500–1,000+ reviews. On **September 29, 2026**, Valve announced via Steamworks Development that it had **paused scheduling new curated placements** and expects to *"fully cease using a curated calendar for the Discounts & Events Section"* in early 2027, shifting the tab entirely to personalized algorithmic recommendations ([Steamworks News, 2026](https://store.steampowered.com/news/group/4145017/view/676258795703240951); [MIXED News, 2026](https://mixed-news.com/en/valve-retiring-steam-weekend-midweek-daily-deals-early-2027/)).

Why did Valve pull the plug on manual curation? In live experiments replacing curated slots with dynamic recommendations, Valve reported surfacing **10× more games per day** in the Discounts & Events section, producing *"meaningful increases in store page visits, wishlists, and cart additions"* ([Game Developer, 2026](https://www.gamedeveloper.com/pc/steam-s-discounts-and-events-tab-will-soon-be-fully-algorithm-driven)). Hooded Horse CEO Tim Bender immediately corroborated the shift with disclosed partner telemetry: during Valve's quiet September 2026 test, **one unnamed niche indie generated 7,000+ store visits from Discounts & Events in a single month, compared to just 14 visits across the prior five months combined** (`Disclosed Actual`—[Game Developer, 2026](https://www.gamedeveloper.com/pc/steam-s-discounts-and-events-tab-will-soon-be-fully-algorithm-driven)). For small teams launching in 2027+, **algorithmic tag accuracy and discount discipline permanently replace pitching Valve account reps for Daily Deal slots.**

```mermaid
flowchart TD
    S["Store Page Live & Tagged"] --> Pre["Pre-Launch Phase"]
    S --> Launch["Launch Window (EA or 1.0)"]
    S --> Tail["Post-Launch Tail"]

    Pre --> PC["Personal Calendar (2 mo prior -> 1 mo post)"]
    Pre --> PU["Popular Upcoming (Top ~8.5K-20K WL band; ONCE ever)"]
    Pre --> DemoNT["Demo New & Trending (Standalone Demo Launch Blast)"]

    Launch --> NRQ["New Releases Queue (1.0 / EA Exit Baseline)"]
    Launch --> WLE["Wishlist Launch Email + Mobile Push"]
    Launch --> REV{"Strong Day 1-3 Revenue Velocity?"}
    REV -- "Yes" --> NT["New & Trending Tab"]
    NT --> TS["Top Sellers (Global & Tag Charts)"]
    TS --> MC["Main Capsule (Featured & Recommended)"]
    REV -- "No" --> Stall["Minimal Organic Lift (Discovery Tail Only)"]

    Tail --> UVR["Update Visibility Rounds (Major Patch / DLC)"]
    Tail --> DE["Algorithmic Discounts & Events Feed (2027 Personalized)"]
    Tail --> WLD["Wishlist Discount Email (>= 20% off, > 8 hrs)"]
```

---

## 2.3 Exact Steam Tag Weighting & Hygiene Mistakes

Steam's tagging graph is the nervous system linking your game to buyer cohorts across *More Like This*, *Discovery Queue*, *Personal Calendar*, *Interactive Recommender*, *Search Filters*, and themed festival invitations ([Steamworks Tags Docs, 2026](https://partner.steamgames.com/doc/store/tags)). Yet developers routinely sabotage their own algorithmic targeting during store-page setup.

### Valve's Official Tagging Rules

1. **5 Minimum, Top 20 Active:** Every app must carry at least 5 tags before release, and Valve recommends configuring **all 20**. Beyond slot 20, tags are neither publicly shown nor indexed for store visibility ([Steamworks Tags Docs, 2026](https://partner.steamgames.com/doc/store/tags)).
2. **Tiered Positional Weighting:**
   - **Slots 1–5 (Identity Tier):** Govern the heaviest visibility weight and appear visibly beneath your store capsule for shoppers to scan in half a second. Your **most specific sub-genre tags** belong here—e.g., `Precision Platformer` rather than generic `Action`, or `Roguelike Deckbuilder` rather than `Strategy` ([Steamworks Tags Docs, 2026](https://partner.steamgames.com/doc/store/tags); [How To Market A Game, 2020](https://howtomarketagame.com/2020/11/12/steam-101-how-to-tag-your-game/)).
   - **Slots 6–15 (Filter Tier):** Some Steam store browse filters explicitly prioritize the **first 15 tags**, so sort slots 6–15 strictly by descending mechanical and aesthetic relevance ([Steamworks Tags Docs, 2026](https://partner.steamgames.com/doc/store/tags)).
   - **Slots 16–20 (Similarity Tail):** Complete the 20-tag *More Like This* vector with accurate secondary moods, camera angles, themes, and player modes.
3. **Inverse-Frequency Rarity Weighting:** Valve explicitly notes that recommendation matching **weights rarer tags more heavily than ubiquitous tags**—meaning `Party-Based RPG` exerts far greater matching leverage than `Action` or `Adventure` ([Steamworks Tags Docs, 2026](https://partner.steamgames.com/doc/store/tags)).
4. **Community Tag Drift & Removal:** Players with non-limited accounts can vote tags onto your game, gradually shifting weights (e.g., joke tags like `Psychological Horror` on a cute dating sim, or inaccurate `2D` on a `3D` cel-shaded title). Developers can **audit and remove inaccurate tags** via the Tagging Wizard (`Edit Store Page > Basic Info > Tags`) or by clicking the `+` button next to store-page tags and flagging the offending entry ([Steamworks Tags Docs, 2026](https://partner.steamgames.com/doc/store/tags)).
5. **Localization & Demo Inheritance:** Tags automatically localize into shopper languages (keeping identical slot order), and **Demos inherit their base game's tag profile**—meaning sloppy base-game tagging poisons demo Next Fest matchmaking too ([Steamworks Tags Docs, 2026](https://partner.steamgames.com/doc/store/tags)).

### Five High-Cost Tag Hygiene Mistakes

1. **Burning Top-5 Slots on Fluff Tags:** Leaving `Indie`, `Singleplayer`, `Great Soundtrack`, `Colorful`, or `2D` in positions 1–5 wastes your highest-signal real estate on descriptors that describe 60%+ of Steam ([How To Market A Game, 2020](https://howtomarketagame.com/2020/11/12/steam-101-how-to-tag-your-game/)). Demote them to slots 16–20 or omit them entirely—Valve's Tag Wizard *Suggest Prioritization* tool automatically pushes low-information tags downward as a starting point.
2. **Aspirational Cross-Genre Tagging ("Tag Poisoning"):** Tagging a cozy shopkeeper game as `RPG` or `Immersive Sim` just because it contains upgrade numbers pulls in *System Shock* or *Baldur's Gate* shoppers, cratering CTR and *More Like This* relevance—exactly why Chris Zukowski warns that Steam tag filters inflate denominator counts for `RPG` and `Immersive Sim` ([How To Market A Game, 2026](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/)).
3. **Ignoring "More Like This" Neighbor Audits:** Always inspect the bottom of your *Coming Soon* page. If a hardcore tactical roguelite sits alongside pixel-art platformers or casual match-3 apps, your top 5–10 tags are miscalibrated.
4. **Copying Wrong-Era Fan Tags:** As Zukowski notes in his Steam 101 watch-out guide, legacy AAA titles like *Devil May Cry 5* or *Bayonetta* attract community-applied tags that developers themselves did not pick—blindly copying megahit tag lists can accidentally target mismatched subcultures ([How To Market A Game, 2020](https://howtomarketagame.com/2020/11/18/steam-101-what-steam-tags-should-i-watch-out-for/)).
5. **Forgetting Themed Fest Eligibility Tags:** Valve invites titles to official **Steam Themed Fests** (e.g., RTS Fest, Couch Co-Op Fest, Rhythm Fest, Shop Keeper Fest) largely by checking primary tags ("primarily about the theme")—so burying your core sub-genre below slot 5 can cost you free festival invitations ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/steam-sales-events-2026)).

---

## 2.4 Capsule Art Specs, HiDPI Scaling & Click-Through-Rate (CTR) Benchmarks

Your **capsule image** is the front door of the entire funnel: a shopper scrolling Steam Search, a Next Fest grid, or a seasonal sale makes a click-or-skip decision in **roughly half a second** based solely on a tiny rectangular thumbnail plus your title ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/steam-ctr-benchmarks); [How To Market A Game, 2020](https://howtomarketagame.com/2020/04/13/how-one-new-image-increased-sales-by-20x/)).

### Official Valve Store Capsule Specifications (Post-HiDPI Doubling)

Valve doubled required upload resolutions for modern HiDPI displays while continuing to downscale capsules aggressively in dense UI lists—meaning designers must **test legibility at the legacy `231×87 px` small-capsule footprint (and down to `120×45 px` / `184×69 px`)** ([Steamworks Graphical Assets Docs, 2026](https://partner.steamgames.com/doc/store/assets/standard)):

| Asset Type | Upload Dimensions (2026 Spec) | Legacy Display / Generated Sizes | Primary Storefront Placements |
| --- | --- | --- | --- |
| **Small Capsule** *(Required)* | **462 × 174 px** | Classic **231 × 87 px**; auto-gen **184 × 69** & **120 × 45** | Search results, Top Sellers list, New Releases list, tag rows |
| **Header Capsule** *(Required)* | **920 × 430 px** | Legacy 460 × 215 px | Top of store page, *Recommended For You*, Big Picture, deals |
| **Main Capsule** *(Required)* | **1,232 × 706 px** | Legacy 616 × 353 px | Storefront home carousel (*Featured & Recommended*) |
| **Vertical Capsule** *(Required)* | **748 × 896 px** | Legacy 374 × 448 px | Seasonal sale grids, themed fest cards, featured hero tiles |
| **Bundle Header** *(If bundled)* | **707 × 232 px** | — | Top of bundle detail pages |
| **Page Background** *(Optional)* | **1,438 × 810 px** | Auto-generated from last screenshot if omitted | Ambient desaturated store-page backdrop |
| **Screenshots** *(Min. 5 req.)* | **1,920 × 1,080 px** (16:9 min.) | **≥ 4 must be marked "suitable for all ages"** | Store carousel & homepage hover previews |

*Note on Valve's "All Ages" Screenshot Trap:* Valve's documentation warns that if you fail to flag **at least four screenshots** as suitable for all ages (no gore, heavy violence, or suggestive content), Steam **may withhold your hover-preview frames on the front page** even if your game qualifies algorithmically ([Steamworks Graphical Assets Docs, 2026](https://partner.steamgames.com/doc/store/assets/standard)).

### CTR Benchmarks & The Steamworks Calculation Caveat

Inside Steamworks (`Marketing & Visibility > Store Page Traffic Breakdown`), developers track `visits / impressions` as click-through rate. Before panicking or celebrating, apply **two critical analytical caveats**:
1. **External Traffic Inflation:** Steamworks counts *external visits* (Reddit, YouTube, TikTok clicks) inside total visits even though those users **never saw a Steam capsule impression**, causing small early campaigns to display absurd 25%–50%+ "CTR" figures ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/steam-store-page-conversion-benchmarks); [How To Market A Game, 2022](https://howtomarketagame.com/2022/09/14/what-is-a-normal-click-through-rate-or-wishlist-rate-on-steam/)). Filter down to **organic Steam surfaces** (Search, Tag pages, Discovery Queue, Events) when auditing capsule art.
2. **Impression Broadening:** When Steam pushes a hit game outward into broader, colder audiences, CTR naturally *drops* even as total clicks soar—a phenomenon Zukowski highlights as a counterintuitive sign of algorithmic favor.

With those caveats in mind, Steam Page Analyzer's aggregated indie benchmarks across internal browse placements provide actionable diagnostic bands (`Third-Party Estimate`—[Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/steam-ctr-benchmarks)):

- **Below 2% (Poor):** Likely suppressed reach caused by amateur/muddy capsule art, illegible logo at `231×87 px`, or severely mismatched tags showing the game to the wrong buyers.
- **2% to 4% (Average):** Typical baseline for functional indie pages; neutral algorithmic lift. Moving from 3% to 5% CTR compounds massively when multiplied by impression pools.
- **4% to 7% (Good):** Clear genre signaling, strong figure-ground contrast, clean focal silhouette, accurate tags; meaningfully stronger click volume per 100,000 impressions (4,000–7,000 visits vs. 2,000 at 2%).
- **7%+ (Excellent):** Top-tier visual hooks (common in standout horror, roguelikes, and viral concepts); 10%–15% is rare and typically bolstered by pre-existing external awareness.

> **Why Small-Capsule Design Is Not Key-Art Shrinking:** Valve explicitly permits **different artwork inside your Small Capsule** than in your Header or Main Capsule ([Steamworks Graphical Assets Docs, 2026](https://partner.steamgames.com/doc/store/assets/standard)). At `231×87 px`, **zero marketing taglines, zero review quotes, and zero "Award Winner" laurels** are legible—in fact, Valve's *Graphical Asset Rules* prohibit promotional text strings beyond the game's title on standard capsules (use time-boxed **Artwork Overrides** for major updates). Fill the Small Capsule with a bold, high-contrast silhouette plus an oversized, thick-stroke logo designed for instant thumbnail recognition.

---

## 2.5 High-Converting Store Page Architecture: Trailer, Screenshots & Copywriting

A winning capsule buys **attention**; the store page above the fold converts attention into a **wishlist or purchase** (working indie benchmarks for store-page visitor conversion sit around **8%–12% for wishlists** on unreleased pages and **2%–5% for purchases** on launched games—[Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/steam-store-page-conversion-benchmarks)).

### The First-5-Seconds Trailer Rule

Steam places your **first two trailers ahead of your screenshots** in the primary media carousel and auto-plays muted by default in browsers. Shoppers behave ruthlessly—deciding within **3 to 5 seconds** whether to stay or hit back ([How To Market A Game, 2025](https://howtomarketagame.com/2025/03/10/when-should-i-post-my-steam-coming-soon-page/); [Ziva, 2026](https://ziva.sh/blogs/how-to-make-a-game-trailer)):

- **Zero Opening Logos:** Never open a Steam store-page trailer with a studio logo, publisher sting, engine badge, or slow fade-from-black cinematic panorama. Save credits for the closing end-card.
- **Show Core Gameplay Within 0–3 Seconds (5s Max):** Open *in media res* on your highest-clarity verb—combat impact, base-building placement, card synergy explosion, or terrifying anomaly encounter ([HTMAG Store Page Checklist](https://howtomarketagame.com/wp-content/uploads/2020/03/SteamPageChecklistv1.pdf)).
- **UI-Honest Readability:** Muted autoplay kills voiceover-heavy lore explainers. Use punchy, oversized kinetic title cards (3–5 words max per beat) only *between* gameplay bursts so a silent shopper immediately understands *what the player actually does*.
- **Two-Trailer Split:** Put the gameplay-first **Storefront Launch/Reveal Trailer** in slot #1 (60–90 seconds, high pacing). If you want an atmospheric lore teaser or developer commentary, place it in slot #2 or lower.

### Screenshot Ordering & Visual-Fantasy Proof

Valve's documentation mandates *"exclusively show the gameplay"*—forbidding concept art, pre-rendered cinematics, award badges, or pasted marketing text inside screenshots ([Steamworks Graphical Assets Docs, 2026](https://partner.steamgames.com/doc/store/assets/standard)). Yet Valve's hover preview on the storefront homepage cycles through your **first four screenshots** automatically, meaning ordering carries massive weight:

1. **Screenshot 1 (The Instant Fantasy / Hook Shot):** Highest visual wow-factor frame that communicates genre, palette, and fantasy in 0.5 seconds.
2. **Screenshots 2–4 (Core Loop & Progression Variety):** Show *distinct* biomes, menus/crafting/build UI (so players verify depth), escalating action, and secondary mechanics—never four near-identical shots of the same hallway.
3. **Screenshots 5–8+ (Endgame Breadth & Social Proof of Depth):** Skill trees, map views, customization screens, bosses, or cozy town layouts demonstrating why the game warrants \$14.99–\$29.99.

Two real-world store-page archetypes illustrate how distinct indie genres execute **immediate visual-fantasy clarity** without clutter:

![DREDGE golden-hour harbor frame with low-poly wooden fishing trawler, red-and-white striped lighthouse beam, and hazy sunset coastal village](../screenshots/dredge_01.jpg)
*Figure 3: DREDGE — Black Salt Games' low-poly maritime fishing-horror frame exemplifies warm-vs-cool contrast and zero-HUD environmental storytelling. A red-and-cream trawler anchors the lower-left foreground on calm turquoise water, balanced diagonally against a striped cliffside lighthouse beam and a golden-hour sunset behind silhouetted pines and a distant coastal town. Players instantly read both "cozy maritime exploration" and subtle dusk unease before reading a single sentence of copy (Source: Steam app 1562430).*

Published by Team17 and developed by New Zealand indie Black Salt Games, *DREDGE* launched March 30, 2023, selling **100,000 copies within 24 hours** and surpassing **1 million copies by October 2023** (`Disclosed Actual`—[Game Developer, 2023](https://www.gamedeveloper.com/business/dredge-smashes-internal-expectations-after-topping-1-million-sales))—driven heavily by crisp capsule-to-screenshot tonal coherence pairing cozy fishing clarity with eldritch dusk tension.

![Manor Lords aerial view of a sunlit medieval village with thatched half-timbered cottages, fenced garden plots, dirt roads, and white stone church](../screenshots/manor_lords_01.jpg)
*Figure 4: Manor Lords — Slavic Magic's HUD-free aerial establishing frame places a sprawling medieval Central European village inside dense deciduous forest: winding dirt roads link thatched half-timbered cottages with walled vegetable plots converging on a white-plastered stone church beside a freshly plowed field. Uncluttered painterly realism, legible organic lot grids, and warm afternoon light tell strategy/city-builder shoppers the entire fantasy instantly—helping convert long-tail social views into 3.2 million pre-launch wishlists (Source: Steam app 1363080).*

Published by Hooded Horse, solo/lead-creator Slavic Magic's *Manor Lords* entered Steam Early Access on April 26, 2024 with **3.2 million wishlists**, selling **1 million copies in 24 hours**, **2 million copies in under three weeks**, and **2.5 million+ copies by October 2024** (`Disclosed Actual`—[Game Developer, Apr 2024](https://www.gamedeveloper.com/business/manor-lords-tops-1-million-sales-after-garnering-3-2-million-wishlists); [Game Developer, May 2024](https://www.gamedeveloper.com/business/manor-lords-has-sold-2-million-copies-in-under-three-weeks); [GamesRadar, 2024](https://www.gamesradar.com/games/strategy/manor-lords-publisher-leads-a-strategy-game-renaissance-with-the-medieval-city-builder-racking-up-more-than-half-of-its-4-5-million-yearly-sales/)). Note how *both* `Figure 3` and `Figure 4` complement HUD-dense combat frames (like `Figures 1–2` in Chapter 1) with serene, unmistakable world-fantasy key frames.

### Short Description Copywriting & "About This Game" GIFs

The **300-character Short Description** sits immediately beneath your Header Capsule on desktop and acts as your two-sentence elevator pitch. Avoid lore dumps (*"In the year 3042, the shattered kingdom of Valoria..."*) and lead in the **first clause with exact genre + player verb + differentiating hook**:
- *Weak:* *"A heartfelt journey through forgotten memories as you rediscover what it means to be human."*
- *Strong:* *"Build and defend a medieval village across shifting seasons in this gridless city-builder blending organic burgage-plot economics with real-time tactical battles."*

Below the fold inside *About This Game*, modern high-converting pages use **scannable H2 headers**, **bulleted mechanical verbs**, and **compressed looping WebP/GIF clips** (keeping total embedded media lean so mobile and slow connections don't choke) demonstrating the exact verbs promised above the fold.

---

## 2.6 Early Access vs. 1.0 Launch Dynamics, Steam Deck & Review Thresholds

### Early Access vs. Full 1.0 Visibility Rules

Valve explicitly treats **Early Access (EA)** launch and **transitioning out of Early Access (1.0)** as distinct commercial milestones with asymmetric trade-offs ([Steamworks Visibility Docs, 2026](https://partner.steamgames.com/doc/marketing/visibility); [Steamworks Wishlists Docs, 2026](https://partner.steamgames.com/doc/marketing/wishlist)):

- **EA Launch Triggers:** Appears in Early Access *All New Releases*, can enter EA *New & Trending* and *Top Sellers*, **fires the wishlist launch email**, **consumes your one-time *Popular Upcoming* appearance**, and appears on the **Personal Calendar**.
- **1.0 Exit Triggers:** Receives full-release baseline **New Releases Queue** visibility, fires a **second wishlist launch email** to everyone still wishlisting, and grants a **second Personal Calendar window**—*but does not grant a second Popular Upcoming slot.*
- **Strategic Trap:** Never launch into Early Access "as a quiet beta test" with 800 wishlists thinking you'll fix marketing for 1.0. As Zukowski warns, weak Early Access sales burn your *Popular Upcoming* bullet and poison community word-of-mouth—making recovery into 1.0 extraordinarily difficult ([How To Market A Game, 2024](https://howtomarketagame.com/2024/07/31/what-steams-big-demo-update-means-for-your-marketing-strategy/)). Market Early Access with the full 6+ month pre-launch rigor of a 1.0 release (and use *Steam Playtest*—covered in Chapter 3—for true early testing).

### Steam Deck & Steam Machine Compatibility (2022–2026)

Valve's compatibility program expanded in 2026 into unified **Steam Deck and Steam Machine Compatibility Review**—evaluating four tiers: **Verified**, **Playable**, **Unsupported**, and **Unknown** ([Steamworks Deck Compat Docs, 2026](https://partner.steamgames.com/doc/steamdeck/compat); [Steam Deck Verified](https://steamdeck.com/en/verified)). While *Verified* status does **not** automatically multiply desktop sales on its own, it removes friction for millions of handheld buyers, unlocks dedicated *Great on Deck* storefront shelves, displays the green badge inside search and store headers, and increasingly guarantees smooth *Steam Machine* living-room readiness. For controller-friendly indies—roguelikes, deckbuilders, cozy sims, twin-stick shooters (*Brotato*, *Balatro*, *DREDGE*, *Vampire Survivors*)—budgeting 1–2 engineering weeks for **readable 1280×800 text scale, native gamepad glyphs, suspend/resume safety, and zero mouse-only launchers** before launch review is consistently high-ROI.

### All Nine Steam Review Score Labels & The Mixed Cliff

Valve displays **no numeric stars**—only a binary thumbs-up/thumbs-down aggregate alongside **Recent Reviews** (last 30 days, displayed after 45 days live with sufficient volume; added May 2016) and **All Reviews** (lifetime) ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/steam-review-score-thresholds)). Crucially, **only direct Steam purchases count** toward the percentage badge (Steam key activations and free-weekend reviews are readable on-page *but excluded from the math*; refunded reviews drop off too), requiring ~5 minutes of playtime and a non-limited account (\$5+ lifetime spend).

The nine community-documented thresholds (not officially published by Valve, but stable across years of observation) govern shopper social proof ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/steam-review-score-thresholds)):

| Steam Rating Label | Positive % Band | Min. Counted Reviews | Approx. Units Needed (@ 30× Boxleiter) | Observed Conversion Effect |
| --- | :---: | :---: | ---: | --- |
| *(No Score Displayed)* | — | 0–9 | 0–299 | Invisible to score filters; "Need more user reviews" friction |
| **Overwhelmingly Positive** | **95%–100%** | **500+** | **~15,000+** | Maximum trust; converts **2×–3×** a *Mixed* page |
| **Very Positive** | **80%–100%** *(80–94% at 500+)* | **50–499** *(or 500+)* | **~1,500+** | Standard "safe purchase" benchmark for indie hits |
| **Positive** | **80%–100%** | **10–49** | **~300–1,499** | Same % as Very Positive; volume gate holds it back |
| **Mostly Positive** | **70%–79%** | **10+** | **~300+** | Roughly neutral; cautious shoppers skim top negative reviews |
| **Mixed** | **40%–69%** | **10+** | **~300+** | **Active human deterrent cliff** (algorithm stays neutral ≥40%) |
| **Mostly Negative** | **20%–39%** | **10+** | **~300+** | Algorithmic featuring suppressed + conversion collapse |
| **Negative** | **0%–19%** | **10–49** | **~300–1,499** | Severe featuring & purchase collapse |
| **Very Negative** | **0%–19%** | **50–499** | **~1,500+** | Terminal storefront stigma |
| **Overwhelmingly Negative** | **0%–19%** | **500+** | **~15,000+** | Permanent reputational hazard unless *No Man's Sky*-scale recovery |

*Protection Note:* Since March 2019, Valve runs anomaly detection to exclude **off-topic review bombs** (DRM disputes, external politics) by default from the aggregate score—though legitimate complaints about bugs, pricing, or broken patches *always* count ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/steam-review-score-thresholds)). Notice also that **climbing out of Mixed mathematically requires new sales**: moving from 65% across 200 reviews (130+/70−) to 70% requires **34 consecutive positive reviews**—or **~100 new reviews (~3,000 new sales at 30×)** if post-patch sentiment runs 80% positive!

---

## 2.7 UTM Tracking Hygiene & Empirical Wishlist Conversion Rates

### Steamworks UTM Analytics: Measurement With Eyes Open

Every external link—creator video descriptions, Reddit posts, newsletter CTAs, paid ads, and embedded store iframe widgets—should carry clean **Steamworks UTM parameters** (`utm_source`, `utm_medium`, `utm_campaign`, optional `utm_content` / `utm_term`), e.g.:

`https://store.steampowered.com/app/2379780/Balatro/?utm_source=youtube&utm_medium=creator_vod&utm_campaign=next_fest`

Valve's official UTM specification includes critical operational details and blind spots ([Steamworks UTM Analytics Docs, 2026](https://partner.steamgames.com/doc/marketing/utm_analytics)):

- **Three Visit Buckets:** *Total Visits* (all tagged clicks) → *Trusted Visits* (bots/crawlers stripped) → *Tracked Visits* (logged-in Steam accounts capable of conversion attribution; abnormal spam excluded).
- **Attribution Window:** Credits **Wishlists, Purchases, and Activations** occurring within **72 hours** of clicking the link (even across intermediate Steam pages). Visit counts update hourly; **conversions finalize 4 days after the visit**.
- **April 22, 2025 Sale-Page Pass-Through Update:** External UTM links pointing to a **Steam Sale / Event Page** (`store.steampowered.com/sale/...`) now pass UTM parameters straight through to individual game pages clicked from that event—finally unlocking attribution for regional/themed festivals and publisher sales ([Steamworks UTM Analytics Docs, 2026](https://partner.steamgames.com/doc/marketing/utm_analytics)).
- **Known Blind Spot (Mobile In-App Browsers):** Links clicked inside TikTok, Instagram, X, or Reddit mobile apps open sandboxed WebViews where almost **nobody is signed into Steam**. When players later switch manually to the Steam desktop client and search your game's name, **UTM attribution breaks completely**—meaning short-form social campaigns frequently look far worse in UTM tables than they actually are in aggregate daily wishlist delta spikes. Always cross-check UTM logs against *baseline-adjusted daily wishlist velocity*.

### Realistic Wishlist-to-Sale Conversion Benchmarks (2024–2026)

Valve explicitly cautions: *"Because everyone wishlists for different reasons, there's no formula to accurately predict sales from wishlists"* ([Steamworks Wishlists Docs, 2026](https://partner.steamgames.com/doc/marketing/wishlist)). Still, multi-hundred-game third-party studies anchor realistic P&L bands far better than mythical "12% launch-day" folklore:

| Study / Tracker | Sample & Launch Cohort | Window | Measured Conversion (Sales ÷ Launch WL) | Spread / Caveats |
| --- | --- | --- | :---: | --- |
| **GameDiscoverCo** (Dec 3, 2024) | ~420 games (mostly 5,000+ WL, Aug–Oct 2024) | **Week 1** | **10.5% median** (`0.105x`) | P10: **1.9%** · P25: **4.8%** · P75: **26%** · P90: **59.9%** (`Third-Party Estimate`—[GDCo, 2024](https://newsletter.gamediscover.co/p/revealed-new-data-on-steam-wishlist); [Game World Observer, 2024](https://gameworldobserver.com/2024/12/06/wishlist-to-sales-ratio-steam-gamediscoverco-benchmark)) |
| **GameDiscoverCo** (Oct 17, 2025) | Larger games (`≥25,000 WL`, 2024–2025) | **Week 1** | **~15% median** (`0.15x`) | Higher baseline velocity + price-tier effects (>\$10 splits) (`Third-Party Estimate`—[GDCo, 2025](https://newsletter.gamediscover.co/p/the-state-of-steam-wishlist-conversions); [Automaton, 2025](https://automaton-media.com/en/news/steam-wishlist-to-sales-study-shows-how-genre-release-timing-and-reviews-affect-success-nsfw-games-show-unusually-high-conversion-rate/)) |
| **GameDiscoverCo** (2020 legacy survey) | n = 50 games (all sizes) | **Week 1** | **20% median** (`0.20x`, mean `0.36x`) | Pre-crowding baseline; **no longer safe for 2026 P&Ls** ([GDCo, 2020](https://newsletter.gamediscover.co/p/steam-the-new-wishlists-to-first)) |
| **Gamalytic** (cited 2026) | ~700 games | **Week 1** | **22% median** (`0.22x`) | Includes different cohort mix / estimator methodology ([SPA, 2026](https://www.steampageanalyzer.com/blog/steam-wishlist-conversion-rates)) |
| **Game Oracle** (2024–2025 analysis) | Broad indie dataset (incl. EA & 1.0) | **Month 1** | **~27% median** (`0.27x`; EA **~0.20x**) | Higher-priced games convert fewer % units but more `$` per WL ([Game Oracle, 2025](https://www.game-oracle.com/blog/wishlist-to-sales-2025)) |
| **Nitric Q3 2026 Synthesis** | Multi-source band modeling | **W1 / M1 / Y1** | **0.05x / 0.12x / 0.40x** (W1 bands) | Multipliers from W1: **1.4× for M1, 3.2× for Y1**; only 7%–9% sell >1.0× WL in M1 ([Nitric Q3 2026 Report](https://d1i1k6npiwmdo8.cloudfront.net/nitric-docs/Nitric_Steam_Wishlist_Report_Q3_2026.pdf)) |

*Dispersion Is the Real Lesson:* Notice the **10×–20× range** between a bottom-decile launch (`1.9%` W1) and a top-decile breakout (`59.9%` W1)—which is why forecasting a single point number (`"we have 20,000 wishlists × 0.20 = 4,000 sales"`) ruins studio cash flow. Always model **Downside (`0.05x`), Base (`0.12x`), and Upside (`0.40x`)** W1 cases, **and budget ~9%–13% wishlist deletion shrinkage** prior to launch.

Equally important, **the "old wishlist decay" myth has been refuted by primary Steamworks cohort data**: in disclosed cohort analyses summarized in the Q3 2026 Nitric report, *Song of Iron* (89K WL, 18-month campaign) posted an 8.02% lifetime conversion flat across monthly cohorts (best cohort: **15 months pre-launch**; worst: Next Fest 3 months out at 5.51%), and *Cosmoteer* (4.5-year campaign) held **19.31% flat across 54 monthly cohorts** (`Disclosed Actual` via [Nitric Q3 2026 Report](https://d1i1k6npiwmdo8.cloudfront.net/nitric-docs/Nitric_Steam_Wishlist_Report_Q3_2026.pdf)). Do **not** hold back your Coming Soon page to avoid "stale" wishlists—put it up early as soon as your capsule, trailer, and 5 gameplay screenshots clear the visible-quality bar, and keep your genre promise consistent.

---

## 2.8 Pre-Launch Store Page Checklist & Bridge to Playable Marketing

1. **Tag Audit Complete:** Slots 1–5 contain your sharpest sub-genres (zero fluff tags); all 20 slots populated; *More Like This* neighbors verified.
2. **Capsule Stress-Test Passed:** Small Capsule (`462×174 px`) remains crisp and readable at `231×87 px` and `120×45 px`; zero taglines or award text.
3. **Trailer 0–5s Verified:** Gameplay starts immediately with zero logo cards; core verb legible muted.
4. **Screenshots Ordered & Flagged:** 5+ unique `1920×1080` gameplay frames; **≥ 4 flagged "suitable for all ages"** for homepage hover previews.
5. **Short Description & Deck Plan Ready:** Exact genre + verb + hook inside first clause; gamepad/text-scale tested for Steam Deck compatibility.
6. **UTM Links Standardized:** Unique source/medium/campaign tags pre-built for every creator, ad, newsletter, and showcase link.
7. **P&L Modeled in Bands:** Downside (`0.05x`), Base (`0.12x`), Upside (`0.40x`) W1 wishlist conversion crossed through Chapter 1's ~46%–55% net waterfall.

A high-converting store page maximizes every visitor you send it—but **static store pages rarely ignite Steam velocity alone**. The highest-leverage engine for feeding real players, creators, and wishlist blasts into that store page is **playable marketing**: tiered Steam Playtests, standalone Demo pages, and Steam Next Fest—examined empirically in [Chapter 3](./03_demos_playtests_and_steam_next_fest.md).

---

## References

1. [Automaton West — "Steam Wishlist-to-sales study shows how genre, release timing and reviews affect success" (October 20, 2025)](https://automaton-media.com/en/news/steam-wishlist-to-sales-study-shows-how-genre-release-timing-and-reviews-affect-success-nsfw-games-show-unusually-high-conversion-rate/)
2. [Game Developer — "Dredge smashes internal expectations after topping 1 million sales" (October 6, 2023)](https://www.gamedeveloper.com/business/dredge-smashes-internal-expectations-after-topping-1-million-sales)
3. [Game Developer — "Manor Lords tops 1 million sales after netting 3.2 million wishlists" (April 29, 2024)](https://www.gamedeveloper.com/business/manor-lords-tops-1-million-sales-after-garnering-3-2-million-wishlists)
4. [Game Developer — "Manor Lords has sold over 2 million copies in under three weeks" (May 16, 2024)](https://www.gamedeveloper.com/business/manor-lords-has-sold-2-million-copies-in-under-three-weeks)
5. [Game Developer — "Steam's discounts and events tab will soon be fully algorithm-driven" (September 29, 2026)](https://www.gamedeveloper.com/pc/steam-s-discounts-and-events-tab-will-soon-be-fully-algorithm-driven)
6. [Game Oracle — "What's the Steam Wishlist to Sales Ratio in 2025?" (August 14, 2025)](https://www.game-oracle.com/blog/wishlist-to-sales-2025)
7. [Game World Observer — "Only 10% of new Steam games have wishlist-to-sales conversion above 1.9%" (December 6, 2024)](https://gameworldobserver.com/2024/12/06/wishlist-to-sales-ratio-steam-gamediscoverco-benchmark)
8. [GameDiscoverCo — "Steam: the new 'wishlists to first week sales' expectations" (June 15, 2020)](https://newsletter.gamediscover.co/p/steam-the-new-wishlists-to-first)
9. [GameDiscoverCo — "new data on Steam 'wishlist conversions' & the hit-driven market" (December 3, 2024)](https://newsletter.gamediscover.co/p/revealed-new-data-on-steam-wishlist)
10. [GameDiscoverCo — "The state of Steam wishlist 'conversions': 2024–2025" (October 17, 2025)](https://newsletter.gamediscover.co/p/the-state-of-steam-wishlist-conversions)
11. [GamesRadar — "Manor Lords publisher leads a strategy game renaissance" (October 14, 2024)](https://www.gamesradar.com/games/strategy/manor-lords-publisher-leads-a-strategy-game-renaissance-with-the-medieval-city-builder-racking-up-more-than-half-of-its-4-5-million-yearly-sales/)
12. [How To Market A Game — "How one new image increased sales 20-fold" (April 13, 2020)](https://howtomarketagame.com/2020/04/13/how-one-new-image-increased-sales-by-20x/)
13. [How To Market A Game — "Steam 101: How to tag your game" (November 12, 2020)](https://howtomarketagame.com/2020/11/12/steam-101-how-to-tag-your-game/)
14. [How To Market A Game — "Steam 101: What Steam tags should I watch out for?" (November 18, 2020)](https://howtomarketagame.com/2020/11/18/steam-101-what-steam-tags-should-i-watch-out-for/)
15. [How To Market A Game — "What is a normal click-through rate or wishlist rate on Steam?" (September 14, 2022)](https://howtomarketagame.com/2022/09/14/what-is-a-normal-click-through-rate-or-wishlist-rate-on-steam/)
16. [How To Market A Game — "Steam Page Checklist" (PDF)](https://howtomarketagame.com/wp-content/uploads/2020/03/SteamPageChecklistv1.pdf)
17. [How To Market A Game — "What Steam's big demo update means for your marketing strategy" (July 31, 2024)](https://howtomarketagame.com/2024/07/31/what-steams-big-demo-update-means-for-your-marketing-strategy/)
18. [How To Market A Game — "When should I post my Steam coming-soon page?" (March 10, 2025)](https://howtomarketagame.com/2025/03/10/when-should-i-post-my-steam-coming-soon-page/)
19. [How To Market A Game — "What the hell happened in 2025?" (January 27, 2026)](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/)
20. [MIXED News — "Valve will retire Steam's Weekend, Midweek and Daily Deals, and has paused scheduling them" (October 3, 2026)](https://mixed-news.com/en/valve-retiring-steam-weekend-midweek-daily-deals-early-2027/)
21. [Nitric — "The Steam Wishlist Report — Q3 2026 Edition" (PDF)](https://d1i1k6npiwmdo8.cloudfront.net/nitric-docs/Nitric_Steam_Wishlist_Report_Q3_2026.pdf)
22. [Steam Deck — "Deck Verified"](https://steamdeck.com/en/verified)
23. [Steam Page Analyzer — "Steam CTR Benchmarks: What's a Good Click-Through Rate" (March 3, 2026)](https://www.steampageanalyzer.com/blog/steam-ctr-benchmarks)
24. [Steam Page Analyzer — "Steam Page Conversion Rate: 8–12% Is Median" (March 26, 2026)](https://www.steampageanalyzer.com/blog/steam-store-page-conversion-benchmarks)
25. [Steam Page Analyzer — "Steam Review Labels: All 9 Score Thresholds" (June 26, 2026)](https://www.steampageanalyzer.com/blog/steam-review-score-thresholds)
26. [Steam Page Analyzer — "Steam Sale Dates 2026: Full Schedule & Registration Deadlines" (November 2, 2026)](https://www.steampageanalyzer.com/blog/steam-sales-events-2026)
27. [Steam Page Analyzer — "Steam Wishlist Conversion Rate: 10.5% Median in Week One" (February 21, 2026)](https://www.steampageanalyzer.com/blog/steam-wishlist-conversion-rates)
28. [Steamworks Development — "Upcoming Changes to the Discounts & Events Section on Steam" (September 29, 2026)](https://store.steampowered.com/news/group/4145017/view/676258795703240951)
29. [Steamworks Documentation — "Steam Deck and Steam Machine Compatibility Review"](https://partner.steamgames.com/doc/steamdeck/compat)
30. [Steamworks Documentation — "Steam Tags"](https://partner.steamgames.com/doc/store/tags)
31. [Steamworks Documentation — "Store Graphical Assets"](https://partner.steamgames.com/doc/store/assets/standard)
32. [Steamworks Documentation — "Top Sellers Lists"](https://partner.steamgames.com/doc/store/top_sellers)
33. [Steamworks Documentation — "UTM Analytics"](https://partner.steamgames.com/doc/marketing/utm_analytics)
34. [Steamworks Documentation — "Visibility on Steam"](https://partner.steamgames.com/doc/marketing/visibility)
35. [Steamworks Documentation — "Wishlists"](https://partner.steamgames.com/doc/marketing/wishlist)
36. [Ziva — "How to make a game trailer from gameplay" (December 14, 2026)](https://ziva.sh/blogs/how-to-make-a-game-trailer)

---

[← Topic Index](../README.md) | [← Previous](./01_economics_of_indie_discovery.md) | [Next →](./03_demos_playtests_and_steam_next_fest.md)
