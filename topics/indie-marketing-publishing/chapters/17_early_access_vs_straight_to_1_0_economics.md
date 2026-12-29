[← Topic Index](../README.md) | [← Previous](./16_crowdfunding_pledge_managers_and_community_funding.md) | [Next →](./18_regional_market_playbooks_china_apac_and_ppp.md)

# Chapter 17: Early Access vs. Straight-to-1.0 Lifecycle Economics — Genre Fit Matrices, Visibility Choreography, Pricing Ramps & The 1.0 Multiplier

Deciding whether to launch on Steam in **Early Access (EA)** or hold until a **Straight-to-1.0** full release is not a scheduling preference—it is a one-way architectural commitment that reshapes your funding curve, algorithmic visibility budget, Steam Next Fest eligibility, review trajectory, pricing power, and community operations for the next two to five years. For small independent studios (1–5 developers with finite runway), few go-to-market errors are more expensive than entering Early Access for the wrong reason: running out of cash on a linear narrative game and expecting Steam players to finance completion, treating EA as a consequence-free "soft beta," or raising base price a week before 1.0 and accidentally locking out the launch discount.

This chapter dissects Early Access versus Straight-to-1.0 economics through **December 29, 2026**. It audits Valve's official Steamworks rulebook—including the **February 2025 inactive Early Access warning banner** and the **February 2026 planned 1.0 date / Personal Calendar** rollout—builds an empirical **Genre × Early Access Fit Matrix**, quantifies the **1.0 Launch Multiplier** (and why four out of five graduates earn *less* at 1.0 than in EA month one), details the **30-day price-increase discount cooldown** trap, and compares **Python-verified 24-month lifecycle cashflow models** across systemic and linear games.

> **Epistemic Labeling Note:** Throughout this chapter, figures are explicitly tagged as **`Disclosed Actual`** (first-party studio/publisher announcements, Valve Steamworks documentation, or official GDC disclosures), **`Third-Party Estimate`** (empirical catalog studies and analytics panels such as *GameDiscoverCo*, *Gamer of Passion*, *How To Market A Game*, *SteamDB*, *Gamalytic*, *Steam Page Analyzer*, and *Newzoo*), or **`Illustrative Model`** (explicitly parameterized studio P&L scenarios verified in Python for decision analysis). All platform rules and market events are verified current as of **December 29, 2026**.

---

## 17.1 Official Steamworks Early Access Architecture & 2024–2026 Storefront Realities

Steam Early Access launched on March 20, 2013, with 12 titles ([Jumbo Jelly, 2026](https://jumbojelly.com/glossary/early-access/)). Thirteen years later, it is a mainstream commercial lane—not an experimental corner of PC gaming. According to Valve's GDC 2025 Early Access presentation (`Disclosed Actual`, as reported by [WN Hub, 2025](https://wnhub.io/news/stores-and-publishing/item-47434) and [Playio, 2026](https://blog.playio.co/steam-early-access-guide)), **over 14,000 games** carry the Early Access designation (note that Valve's figure likely includes announced-but-unreleased Coming Soon EA pages; live purchasable snapshots count roughly **12,320** active EA store pages as of September 2026 per [Gamer of Passion, 2026](https://gamerofpassion.com/steam-early-access-study/)), **2,897 new games** launched into Early Access in 2024 alone (~14% of new Steam releases, historically hovering between 13% and 19%), and **28% of 2024's top-grossing new releases** began in Early Access.

Yet the gap between *how developers imagine Early Access works* and *what Valve's documentation actually permits* has widened into a systemic hazard. Even Pocketpair's communications and publishing lead John Buckley (whose studio shipped *Palworld* into EA in January 2024 and graduated to 1.0 in July 2026) warned *GamesRadar+* in September 2026 that *"Early Access, essentially, has lost its meaning. People just buy an early access game like they buy a normal game and treat it like that's the game,"* adding that the most frequent abuse is *"We'll release it now because we need money"* ([GamesRadar+, 2026](https://www.gamesradar.com/games/survival/palworld-lead-worries-steam-early-access-has-lost-its-meaning-players-treat-it-like-a-normal-game-and-the-program-has-been-abused-for-a-lot-of-reasons/)).

### Valve's Official "What Early Access Is Not" Contract

Valve's Steamworks Early Access documentation (`Disclosed Actual`, [Steamworks Early Access, 2026](https://partner.steamgames.com/doc/store/earlyaccess)) draws three bright legal and commercial boundaries before listing seven mandatory compliance rules:

1. **Not Crowdfunding:** Valve states verbatim: *"Early Access is not a way to crowdfund development of your product. You should not use Early Access solely to fund development."* If your studio cannot finish the game when EA units sell far below forecast, Early Access converts a business shortfall into permanent reputational liability. (For true pre-sales development financing, see Chapter 16.)
2. **Not Pre-Purchase:** Every buyer must receive a playable alpha or beta build worth its asking price *on day one*. Tech demos and concept prototypes belong in a private **Steam Playtest** (which can be paused or taken down) or an invite-only beta—never behind a paid Early Access Buy button.
3. **Not "Advance Access":** Valve distinguishes Steam Early Access from **Advance Access** ([Steamworks Advance Access, 2026](https://partner.steamgames.com/doc/store/advancedaccess)), which other platforms confusingly call "early access"—a 3-to-7-day head start sold as a Deluxe-edition pre-purchase perk on an already finished game.

Beyond those three exclusions, Valve enforces **seven mandatory operational rules** ([Steamworks Early Access, 2026](https://partner.steamgames.com/doc/store/earlyaccess)):

| Rule # | Steamworks Requirement | Operational Trap / Consequence |
| :---: | :--- | :--- |
| **1** | Display Steam EA branding, current-state summary, EA FAQ link, and Q&A copy on **all third-party Steam-key storefronts** | Selling EA Steam keys on Humble, Fanatical, or a studio webshop without EA labeling violates distribution terms. |
| **2** | **No specific promises** about future events, completion dates, or guaranteed features | Promising "Act 3 ships December 2027" in store copy violates Valve policy and fuels refund/review-bomb backlash when scope slips. |
| **3** | EA must be available for sale on Steam **no later than** anywhere else | Prevents running paid EA on Epic/itch.io/direct website first while leaving Steam in Coming Soon (historic 2019–2020 exclusives like *Hades* and *Satisfactory* predated or negotiated around separate launch arrangements). |
| **4** | Steam EA price **must not exceed** any other store or website | Blocks offering "cheaper direct supporter keys" that undercut Steam's EA list price. |
| **5** | Disclose **known issues** upfront everywhere—especially save-breaking updates | Silent save wipes trigger severe review spikes (see Section 17.4). |
| **6** | Require a **playable game** plus a **gameplay video trailer** | Concept art trailers without real gameplay fail review; unfinished concepts belong in Playtest. |
| **7** | **Do not launch EA if finished** (only final bug testing remaining) | Abusing EA purely for "a second launch" violates rules and forfeits Next Fest / pre-launch polish upside. |

### The 2025–2026 Transparency Overhaul: Three Storefront Shifts

Between February 2025 and October 2026, Valve introduced three structural changes that permanently alter Early Access risk management (`Disclosed Actual`):

- **Automated 12-Month "Inactive Early Access" Warning Banner (February 2025):** Spotted by SteamDB and confirmed directly to *PC Gamer* by Valve on February 6, 2025 ([PC Gamer, 2025](https://www.pcgamer.com/software/platforms/steam-now-warns-you-if-that-early-access-game-youre-eyeing-up-has-been-abandoned-by-its-devs/); [Forbes, 2025](https://www.forbes.com/sites/jasonevangelho/2025/02/05/valve-warns-millions-of-steam-users-about-abandoned-games/)), Steam now pins a highlighted staleness notice directly above the Developer Questionnaire stating how many months or years have elapsed since the last update—and warning shoppers that *"The information and timeline described by the developers here may no longer be up to date."* Crucially, the notice triggers when **either** condition is met ([Steamworks Early Access, 2026](https://partner.steamgames.com/doc/store/earlyaccess)):
  1. More than **12 months** have elapsed since a build was assigned to the **`default` branch** in Steamworks; **or**
  2. More than **12 months** have elapsed since the developer posted an official **"update" type event** (*Major Update*, *Regular Update*, or *Patch Notes*).
  - **The Beta-Branch Blind Spot:** Updates pushed solely to experimental/beta branches or YouTube devlogs do *not* reset the clock. *PC Gamer* highlighted *Heartbound* receiving beta-branch fixes four days prior while still displaying an *"over 13 months ago"* warning to casual store browsers ([PC Gamer, 2025](https://www.pcgamer.com/software/platforms/steam-now-warns-you-if-that-early-access-game-youre-eyeing-up-has-been-abandoned-by-its-devs/)). Small teams executing massive engine rewrites must ship periodic QoL/compatibility builds to `default` paired with Patch Notes events—or risk looking dead.
- **Official Planned 1.0 Date Display & Personal Calendar (February–October 2026):** In February 2026, Valve added a dedicated **planned 1.0 release date / window picker** to the Steamworks Early Access tab, displaying the target graduation directly on the store page and feeding it into the **Steam Personal Calendar** (which exited Steam Labs on October 23, 2026) ([GamingOnLinux, 2026](https://www.gamingonlinux.com/2026/02/steam-early-access-games-can-now-have-a-planned-release-date-listed/); [PCGamesN, 2026](https://www.pcgamesn.com/steam/1-0-release-feature-for-early-access-games); [Trapster, 2026](https://www.trapster.gg/blog/best-time-to-release-a-game)). Valve warned developers candidly: *"Just because this feature exists, does not mean you should or must use it... use this date display only... when you have a very high degree of confidence."* Setting a date locks community expectations publicly—leaving it blank until scope is frozen is safer than slipping twice.
- **Popular Upcoming Rework (June 2026):** Valve updated *Popular Upcoming* to *"better capture the most anticipated releases of the coming month,"* steering smaller/niche games toward the personalized *Personal Calendar* ([Trapster, 2026](https://www.trapster.gg/blog/best-time-to-release-a-game)). Combined, these shifts raise the visibility bar at both ends of the EA funnel while exposing stagnant EA projects to instant shopper rejection.

```mermaid
flowchart LR
    CS["Coming Soon Page (min 14 days)"] --> PT["Steam Playtest / Free Demo (reversible)"]
    PT --> NF["Steam Next Fest (ONE-SHOT before any release)"]
    NF -->|"Path A: Straight-to-1.0"| V1S["Full Release 1.0 (full homepage visibility)"]
    NF -->|"Path B: Early Access"| EA["EA Launch (EA tab + WL email, NO Next Fest later)"]
    EA --> LOOP["Active Dev Loop (default branch + Update Events)"]
    LOOP -->|"Gap > 12 mo"| WARN["Automated Staleness Warning Banner"]
    WARN -->|"Push default build + Patch Notes"| LOOP
    LOOP -->|"Feature Complete"| V1G["1.0 Graduation (IRREVERSIBLE, removes EA badge)"]
    LOOP -->|"Discontinue (Option 1)"| NOEA["Valve Removes EA Tag (NO 1.0 visibility boost)"]
    LOOP -->|"Discontinue (Option 2)"| DEL["Delisted From Steam (refund risk, no republish)"]
```

### Empirical Graduation Rates, Abandonment & Time-in-EA Benchmarks (2026 Reconciliation)

Internet folklore routinely claims *"75% of Early Access games are abandoned"*—a zombie statistic traced to a November 2014 EEDAR count taken when Steam Early Access was only 20 months old ([Gamer of Passion, 2026](https://gamerofpassion.com/steam-early-access-study/)). The most comprehensive public audit to date—*Gamer of Passion*'s **23,247-game Steam Early Access study** (store snapshot September 26, 2026, reconciled directly against Valve GDC 2025 disclosures, EEDAR 2014/2016, and *GameDiscoverCo* 2025; `Third-Party Estimate`)—reveals a much sharper, review-stratified reality:

| EA Cohort / Review Tier (2013–2023 Entrants, `n = 14,597`) | Games | Reached 1.0 Full Release | Still in EA (Updated `<12 mo`) | Still in EA (Flagged `12+ mo` No Update) | Removed From Sale in EA (Min.) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Under 10 Reviews** | 4,456 | **30.8%** | 3.7% | **59.0%** | 6.5% |
| **10–99 Reviews** | 5,540 | **51.7%** | 4.2% | **36.2%** | 7.9% |
| **100–999 Reviews** | 2,977 | **67.1%** | 7.1% | **18.8%** | 7.0% |
| **1,000+ Reviews** | 1,624 | **78.8%** | 11.1% | **6.4%** | 3.6% |
| **All Reviewed (`10+` Reviews, Headline Cohort)** | **10,141** | **61%** | **6%** | **26%** | **7%** |
| **All Entrants (Including `<10` Reviews)** | **14,597** | **51%** | — | — | — |

*(Source: [Gamer of Passion, Oct/Dec 2026](https://gamerofpassion.com/steam-early-access-study/), Steam public snapshot Sept 26, 2026; `Third-Party Estimate`. Note that 404 of the 6,144 graduates—4% of the 10,141 cohort—were later removed from sale post-1.0, and removed counts are lower bounds due to snapshot gaps.)*

Four empirical findings from this dataset directly govern studio planning:

1. **The Storefront Looks Worse Than Outcomes—Because Winners Graduate Out:** On September 26, 2026, **6,989 of 12,320** active EA store pages (56.7% overall; **77%** of the 9,063 games in EA for 1+ year; **53%** of those with 10+ reviews) displayed Steam's 12-month staleness warning! That number alarms players because successful games *leave* the EA shelf while stalled games remain parked there indefinitely—and **more than 80%** of flagged titles are still being sold for money.
2. **Commercial Traction Drives Graduation—Not Vice Versa:** Nearly **79%** of EA games with 1,000+ reviews reach 1.0, versus **31%** under 10 reviews. (Note: this is bidirectional, since graduation itself adds reviews, yet early sales clearly fund finishing.) Crucially, *How To Market A Game*'s 2023 VG Insights finding that *"90% of the 2016 class never shipped 1.0"* appears to have been an artifact of VG Insights tracking 1.0 dates reliably only from mid-2019 onward; *Gamer of Passion* reconciled 2019–2022 classes within ~1 percentage point while placing 2016 graduation at **55.0%** ([Gamer of Passion, 2026](https://gamerofpassion.com/steam-early-access-study/); [Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/steam-early-access-graduation)).
3. **Duration & The Three-Year Decay Cliff:** Median EA duration for 2013–2020 reviewed graduates (within five years) was **315 days** (~10.5 months; IQR 140–642 days), with **84%** finishing within three years. Larger commercial games stay longer: for 2025 graduates selling 5,000+ early copies, *GameDiscoverCo* recorded a **437-day median** (mean **643 days**; [Playio, 2026](https://blog.playio.co/steam-early-access-guide)), matching *Gamer of Passion*'s **438-day median** for top-month-review 2025 graduates. If a game fails to ship 1.0 after **3 years**, only **20.7%** reach 1.0 over the next five years (falling to **13.5%** after 4 years and **9.3%** after 5 years—exceptions like *Valheim* at 5.6 years, *Caves of Qud* at 9.4 years, and *7 Days to Die* at 10.6 years notwithstanding).
4. **The Chronic Time-Estimate Lie:** Among **5,294** active EA games (10+ reviews) with a readable store-page duration estimate, **~70%** promised "one year or less"—and by September 26, 2026, **71%** had already broken their own estimate ([Gamer of Passion, 2026](https://gamerofpassion.com/steam-early-access-study/)).

> **Bottom Line for Small Teams:** Remember Valve's **discontinuation options** ([Steamworks Early Access, 2026](https://partner.steamgames.com/doc/store/earlyaccess)) if funding dies before 1.0: (1) if the game is playable and well-received, Valve can strip the EA tag *without* triggering 1.0 launch visibility (irreversible); or (2) delist the game permanently—forfeiting future republishing and risking forced refunds. Never launch EA assuming you can quietly "rewind" to Coming Soon; Steam explicitly forbids it ([Steamworks Release Options, 2026](https://partner.steamgames.com/doc/store/types)).

---

## 17.2 Genre × Early Access Fit Matrix: Compounding Systems vs. Spoiler-Bound Stories

As *GameDiscoverCo* observed in its May 2026 graduate analysis (summarized in [Playio, 2026](https://blog.playio.co/steam-early-access-guide)), **the surprise of a first-time playthrough only happens once**. Systemic games multiply in value every time a developer adds a biome, playable class, relic, or automation tier, turning existing EA buyers into returning evangelists who pull friends in. Content-bound, spoiler-sensitive games *cannibalize* their own climax when released incomplete: streamers broadcast Act 1, viewers move on permanently, and reviewers punish the unfinished ending.

Empirical recovery odds reinforce the same divide. In Chris Zukowski's February 2025 scrape of Steam Early Access games (`Third-Party Estimate`, [How To Market A Game, 2025](https://howtomarketagame.com/2025/02/10/how-likely-are-you-to-overcome-a-failed-launch-so-youre-telling-me-theres-a-chance/)), **Open World Survival Craft** titles achieved a **24.47%** rate of reaching 1,000 reviews (23 games in his recovery cohort window), versus **6.71%** for **Roguelike Deckbuilders**, **5.43%** for **Management**, and **3.76%** for general **Simulation**. Zukowski's blunt December 2024 rule remains valid in late 2026: *"Do not do Early Access if you are making a linear game where once someone plays it, they don't want to play it again. And no, adding a level editor or a speedrunning leaderboard will not make enough people want to replay it"* ([How To Market A Game, 2024](https://howtomarketagame.com/2024/12/31/7-things-i-learned-about-steam-in-2024/)).

### Cross-Genre Early Access Suitability Matrix (2026 Benchmarks)

| Genre / Subgenre | EA Fit Rating | Structural Reason (Replay vs. Exhaustion) | Verified Anchor Cases (EA → 1.0 Timeline & Scale) | Recommended Release Path |
| :--- | :---: | :--- | :--- | :--- |
| **Open-World Survival-Crafting** | **Tier S (Ideal)** | Infinite sandbox loop, server co-op virality, modular biome expansion, massive creator longevity. | ***Valheim*** (Feb 2021 → Sep 2026; **5.6 yrs**, **17M+ units** `Disclosed Actual`/reported); ***Palworld*** (Jan 2024 → Jul 2026; **2.5 yrs**); ***Subnautica*** (Dec 2014 → Jan 2018; **5.23M paid** `Disclosed Actual`, [GamesIndustry.biz, 2020](https://www.gamesindustry.biz/subnautica-has-sold-over-5m-copies)); ***Subnautica 2*** (EA May 2026; **2M units in 12 hrs**, **467K** Steam CCU `Disclosed Actual`/press, [Gematsu, 2026](https://www.gematsu.com/2026/05/subnautica-2-early-access-sales-top-two-million-in-12-hours)). | **Early Access** (once core gather-build-survive loop holds 10+ hrs). |
| **Factory, Automation & Colony/City Sims** | **Tier S (Ideal)** | Combinatorial replayability, balance-sensitive math, community mod/blueprint ecosystems, low spoiler decay. | ***Satisfactory*** (Epic Mar 2019 / Steam Jun 2020 → Sep 2024; **5.5M EA**, **8M / \$185M+** post-1.0 `Third-Party Estimate`/investor); ***Against the Storm*** (Nov 2022 → Dec 2023; **1M+** Mar 2024, **1.5M+** Apr 2025 `Disclosed Actual`); ***Timberborn*** (Sep 2021 → Mar 2026; **4.5 yrs**); ***Factorio*** (Feb 2016 → Aug 2020; **4.4 yrs**). | **Early Access** (with experimental branch + regular systems patches). |
| **Action Roguelites & Roguelike Deckbuilders** | **Tier S / A** | Run-based structure means players replay 50–200 hrs while new gods, cards, weapons, and bosses drop—high balance ROI. | ***Hades*** (Dec 2019 Steam → Sep 2020; **700K EA + 300K in 3 days** at 1.0); ***Hades II*** (May 2024 → Sep 2025; **16.6 mos**); ***Slay the Spire*** (Nov 2017 → Jan 2019; **200→400→200** launch days → **1.5M** by Mar 2019 `Disclosed Actual`); ***Slay the Spire 2*** (EA Mar 5, 2026; **\$24.99**, *PC Gamer* Best EA 2026). | **Early Access** (requires tight day-one game feel + telemetry balancing). |
| **Co-Op Sandbox Horror / "Friendslop" & Crime Sims** | **Tier A (High Viral Fit)** | Cheap social chaos, TikTok/Twitch clip generation, low polish expectation if group voice/physics work day one. | ***Schedule I*** (EA Mar 24, 2025; **\$19.99**, **459,075** peak CCU Apr 6, 2025, [SteamDB, 2026](https://steamdb.info/app/3164500/charts/), est. **\$60M–\$125M+** gross `Third-Party Estimate`); ***Lethal Company*** (EA Oct 2023; **240,817** peak CCU); ***Escape the Backrooms*** (EA 2022 → 1.0 2025; **6M LTD** est., **+189%** 1.0 spike). | **Early Access** or **Cheap 1.0** (don't delay virality for years of art polish). |
| **CRPGs & Modular Act-Based RPGs** | **Tier B (Studio-Trust Only)** | Extreme dialogue/branching cost means EA Act 1 acts as an expensive focus test—risks re-recording voice actors and player fatigue. | ***Baldur's Gate 3*** (Oct 2020 → Aug 2023; **2.5M EA** @ **\$59.99**, temporarily dipped `<75%` Steam reviews before surging to **15M+** / **20M+** by end 2025 `Disclosed Actual`/press). | **Straight-to-1.0** for indies; EA only if studio has prior IP + 2+ yrs runway. |
| **Competitive Multiplayer / F2P Arena** | **Tier C (High Risk)** | Small indie queues starve quickly; `<1 hr` free-to-play reviewers punish unfinished depth against 5-to-8-year incumbent live services. | Cautionary: *Kingshunt* (F2P EA brawler suffered `<1 hr` negative review flood + update grindstone, [GameDiscoverCo, 2023](https://newsletter.gamediscover.co/p/the-state-of-quest-2-vr-games-2023)). | **Closed/Open Playtests** → **Full 1.0** with creator/server-launch surge. |
| **Linear Narrative, Interactive Fiction & Visual Novels** | **Tier F (Avoid)** | Zero replay loop; cliffhanger endings earn *"unfinished"* negative reviews; creators burn the plot permanently during Act 1. | Cautionary hybrid: ***We Happy Few*** (2016 EA clash between procedural survival & linear story; pulled *off sale* Jan 2018 to finish story in private before Aug 2018 1.0!). | **Free Act-1 Demo → Next Fest → Straight-to-1.0.** |
| **Deduction Mysteries, Short Puzzle & Cinematic Action** | **Tier F (Avoid)** | One-time "aha" discovery breaks completely if solved early online; 3-to-8-hr runtime offers no EA update hook. | Genre norm: *Outer Wilds*, *Return of the Obra Dinn*, and short puzzle hits preserve full spoiler embargo until 1.0 review embargo lifts (see our *Narrative & Adventure* and *Puzzle* monographs). | **Closed QA Playtest → Demo → Straight-to-1.0.** |

### Pixel-Grounded Case Comparisons: Two Archetypal Early Access Engines

![Hades II isometric action-roguelite combat clearing in Erebus, Steam store screenshot](../screenshots/hades_ii_01.jpg)

*Figure 17.1: **Hades II** (Supergiant Games — Steam Early Access May 6, 2024; Version 1.0 released September 25, 2025; Steam store screenshot, clean gameplay capture with no HUD overlay). Shown mid-combat inside a moonlit indigo-and-violet woodland clearing (Erebus): Melinoë sweeps a luminous cyan-and-magenta crescent blade slash that triggers two bright impact flashes against spectral foes, flanked by a dead tree draped in glowing magenta vines at center, a robed glowing-eyed enemy upper-left, pale claw-armed shades upper-right, and small green ghostly wisps rising from murky water at lower-right. Even during Early Access, Supergiant shipped visual polish and responsive run-to-run combat indistinguishable from a finished 1.0 indie—allowing the studio to hold **\$29.99** flat from EA day one through 1.0 ([RageQuit.gg, 2026](https://ragequit.gg/steam-charts/hades-ii/); [Supergiant Games, 2025](https://www.supergiantgames.com/blog/hades2-coming-sep25/)), ship three headline Major Updates (*Olympic*, *Warsong*, *Unseen*), and achieve **94 Metacritic (PC) / 95 (NS2) / 98 (NS)** and **99% OpenCritic recommend** ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Hades_II)). Note also the sole blemish—criticism of the 1.0 true ending, which Supergiant patched with expanded scenes a month post-launch—proving that even tier-one studios keep narrative *conclusions* gated until 1.0.*

![Satisfactory sprawling alien-planet factory showcase by Community Contributor Let's Game It Out, Steam store screenshot](../screenshots/satisfactory_01.jpg)

*Figure 17.2: **Satisfactory** (Coffee Stain Studios — Epic Games Store Early Access March 19, 2019; Steam Early Access June 8, 2020; Version 1.0 released September 10, 2024; console release November 4, 2025; Steam store screenshot). Under a vivid magenta alien sky, a towering inverted-cone tornado of stacked conveyor belts rises from the center of a chaotic mega-factory surrounded by rows of billowing nuclear cooling towers, a pale sky-manta gliding overhead at upper-right, and foreground belts carrying glowing yellow-green rods and ore. Crucially, the upper-right overlay badge reads **`Community Contributor / Let's Game It Out`**, demonstrating *why* systemic factory sandboxes compound during multi-year Early Access: every major update inspires creators to break the physics and share absurd, viral screenshots that act as evergreen acquisition engines. By February 2024 (pre-1.0), Satisfactory had sold **5.5 million copies** (`Disclosed Actual`, [Game World Observer, 2024](https://gameworldobserver.com/2024/09/11/satisfactory-peaks-at-over-100k-ccu-launch)); at 1.0 it surged to **186,158 all-time peak Steam CCU** (`96.20%` positive, [SteamDB, 2026](https://steamdb.info/tag/1695/)) and reached **8 million copies / \$185M+ revenue** by October 2025 (`Third-Party Estimate`, [GAMES.GG, 2025](https://games.gg/news/coffee-stain-hits-700-million-in-sales/)), with its first paid DLC (*Core Values*) announced September 29, 2026 ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Satisfactory)).*

### Two Cautionary Anti-Patterns: *We Happy Few* and *Kerbal Space Program 2*

1. **The Genre-Mismatch Pivot — *We Happy Few* (2016–2018):** Compulsion Games launched its dystopian survival-procedural hybrid into Early Access and Xbox Game Preview in July 2016. Almost immediately, players asked *"Where is the story?"*—and when narrative director Alex Epstein replied that three interwoven linear stories were coming, community skepticism toward EA vaporware forced a painful retreat. Compulsion acknowledged *"you can't begin to balance a game until you know what all the systems are"* and *"we could not be fine-tuning the game if we were trying to manage a community of people, too"*—ultimately **pulling *We Happy Few* off sale in January 2018** before returning for its full August 2018 release after re-cutting ~15% of cinematics and adding ~40 audio flashbacks to stitch linear narrative beats onto procedural terrain ([PC Games Insider, 2018](https://www.pcgamesinsider.biz/interviews-and-opinion/67469/how-compulsion-developed-we-happy-few-on-early-access/); [Game Developer, 2018](https://www.gamedeveloper.com/design/how-early-access-shaped-the-narrative-structure-of-i-we-happy-few-i-)). *(Note: pulling an EA game off sale is even harder today under Valve's modern rules prohibiting "rewind to Coming Soon.")*
2. **The Over-Promised Sequel & Publisher Abandonment — *Kerbal Space Program 2* (2023–2026):** Intercept Games and Private Division launched *KSP2* into EA on February 24, 2023, missing core pillars (science/exploration, colonies, interstellar travel, multiplayer) promised on a multi-year roadmap while suffering severe launch bugs and performance issues. Even after a well-received December 2023 *"For Science!"* update, Take-Two shut down Intercept Games (layoffs June 28, 2024) and later sold the Private Division label to Haveli Investments in November 2024 ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Kerbal_Space_Program_2)). Its last update landed in **June 2024**—triggering Steam's automated *"over two years"* staleness warning banner alongside Mostly Negative reviews, permanently scarring a beloved franchise ([Gamer of Passion, 2026](https://gamerofpassion.com/steam-early-access-study/)). Even AAA publisher backing does not immunize EA from abandonment risk.

---

## 17.3 Algorithmic Visibility Splitting & The Empirical "1.0 Launch Multiplier"

The single most dangerous myth in indie publishing is: **"Early Access is our soft launch; 1.0 is our *real* launch."** The exact opposite is true empirically—both in Valve's storefront mechanics and in multi-year sales data.

### Steamworks Visibility Surface Audit: EA Launch vs. 1.0 Transition

Cross-referencing Steamworks' official Visibility, Early Access, and Update Visibility Rounds documentation (`Disclosed Actual`, [Steamworks Visibility, 2026](https://partner.steamgames.com/doc/marketing/visibility); [Steamworks Update Rounds, 2026](https://partner.steamgames.com/doc/marketing/visibility/update_rounds); [Playio, 2026](https://blog.playio.co/steam-early-access-guide)) clarifies exactly which levers split across the two launches and which fire **only once**:

| Visibility / Storefront Surface | Early Access Launch | 1.0 Graduation ("Released") | Strategic Implication |
| :--- | :--- | :--- | :--- |
| **Steam Next Fest** | **Eligible beforehand** (1× lifetime shot while unreleased) | **INELIGIBLE** (EA counts as already released) | *Never* skip Next Fest before EA thinking you can save it for 1.0. |
| **Baseline Queue / Release Lists** | `"All New Releases"` tab inside the **Early Access section** only | Full **New Releases Queue** + homepage `"All New Releases"` list | 1.0 adds real baseline impressions, *if* players aren't already owners. |
| **Homepage `New & Trending`** | **Excluded** from homepage `New & Trending` (EA-page tab only) | **Eligible** for homepage `New & Trending` (velocity-gated) | EA must rely on wishlists, creators, and `Top Sellers` revenue rank. |
| **Wishlist Notification Email** | Fires to **all pre-EA wishlisters** | Fires again **only to remaining / new non-owner wishlisters** | Buyers auto-drop off wishlists; 1.0 email size = EA-era WL growth + holdouts! |
| **Update Visibility Rounds** | Available 2 weeks post-EA launch | **SHARED pool of 5 starting rounds** (30 days or 1M impressions each) | Burning all 5 rounds in EA leaves **0** for post-1.0 DLC / major patches! *(Seasonal sales eat round days without showing!)* |
| **Steam Personal Calendar** | Standard Coming Soon pre-EA eligibility | Official planned 1.0 date display (added Feb 2026) | Set date **60+ days** out for calendar page, **3+ weeks** for front page when confident. |
| **Review Score & Label** | Carries `"Early Access Review"` tag; **no reset at 1.0** | Reviews carry over permanently; `Recent (30-day)` splits from `All-Time` (45+ days post-launch) | An EA buyer who updates their review post-1.0 strips the EA flag; low EA score haunts 1.0 forever. |
| **Launch Discount** | Available (configured pre-launch) | Available **unless** base price rose within **previous 30 days** | Violating the 30-day cooldown silently kills your 1.0 discount (Section 17.4). |
| **Reversibility** | Cannot return to `Coming Soon` | Cannot return to `Early Access` | Two one-way doors. |

> **Operational Horror Story — Always Audit Your 1.0 Wishlist Email on Day +1:** In December 2024, *Planet Centauri* exited Early Access with **138,675 wishlists** and sold only **581 copies in five days**. In September 2025, Valve confirmed a rare platform bug had silently failed to send launch wishlist emails to *"less than 100"* releases since 2015—*Planet Centauri* included—and offered a compensatory Daily Deal ([Jumbo Jelly, 2026](https://jumbojelly.com/early-access-to-1-0-save-compatibility/); [Playio, 2026](https://blog.playio.co/steam-early-access-guide)). Check your Steamworks Traffic Breakdown for `"Email / Wishlist Notification"` impressions within **24 hours** of flipping the 1.0 switch!

### Empirical 1.0 Launch Multipliers (2025–2026 Graduate Cohorts)

For two consecutive years, *GameDiscoverCo* tracked every Steam Early Access graduate that had sold **5,000+ copies** (or earned \$10K+ if free) in its first 30 days of EA (`Third-Party Estimate`, [GameDiscoverCo Dec 2025](https://newsletter.gamediscover.co/p/the-state-of-steam-early-access-graduates); [GameDiscoverCo May 2026](https://newsletter.gamediscover.co/p/what-happened-to-early-access-graduates); [Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/steam-early-access-graduation)):

- **2025 Cohort (`n = 225` graduates):** Only **20% (45 games)** earned more gross revenue in their first 30 days at 1.0 than in their first 30 days of Early Access. The **median 1.0 launch month brought in ~40% (`0.40×`)** of the median EA launch month. *(By comparison, GameDiscoverCo's older 2015–2023 three-month unit-sales benchmark placed median 1.0 units around `0.70×` EA units—and Newzoo's Sept 2025 report found games spending **4–9 months** in EA, peaking near **6 months**, captured the strongest post-1.0 new-player growth; [Playio, 2026](https://blog.playio.co/steam-early-access-guide).)*
- **2026 Cohort (`n = 91` graduates through May 19, 2026):** Only **21%** beat their EA launch month—virtually identical. Median EA duration was ~15 months.

As Simon Carless concluded ([Game World Observer, 2025](https://gameworldobserver.com/2025/12/10/according-to-gamediscoverco-most-games-on-steam-earn-less-after-leaving-early-access-than-they-do-at-launch)): *"The concept that a slow launch can be 'redeemed by a 1.0 release' is increasingly out of step with reality. Your 1.0 debut is really another notification to wishlisters and marketing 'beat'... perhaps over-rated as a state change in Steam."*

```mermaid
xychart-beta
    title "Empirical 1.0 vs. EA Month-1 Gross Revenue Ratio (2025 Graduates)"
    x-axis ["Supermarket Sim", "Backpack Battles", "Slime Rancher 2", "2025 Median", "2015-23 Unit Med", "News Tower", "Mars First Log.", "Escape Backrooms"]
    y-axis "Ratio (1.0 M1 / EA M1)" 0 --> 3.2
    bar [0.05, 0.13, 0.15, 0.40, 0.70, 2.38, 2.81, 2.89]
```

*(Data notes — `Third-Party Estimate` from [GameDiscoverCo, Dec 2025](https://newsletter.gamediscover.co/p/the-state-of-steam-early-access-graduates) and [Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/steam-early-access-graduation): Supermarket Simulator M1 EA grossed \$10.7M, 1.0 fell -95% [0.05×]; Backpack Battles M1 EA \$6.7M → 1.0 \$850K [-87%, 0.13×, post-1.0 = 13% of 1.35M units]; Slime Rancher 2 hit 11K CCU at 1.0 vs 22K EA, rev -85% [0.15×]; 2015–23 benchmark measures 3-month **units** [0.70×]; News Tower M1 EA \$350K → +138% rev [2.38×, ~170K units]; Mars First Logistics M1 EA ~\$300K → +181% rev [2.81×, 150K total]; Escape the Backrooms M1 EA ~\$500K → +189% rev [2.89×, driven by evergreen 6M-copy momentum].)*

Look at what cleanly separates the **bottom 80%** from the **top 20%**:

1. **Explosive Day-One EA Consumes Demand Upfront:** When a viral EA hit (*Supermarket Simulator*, *Backpack Battles*, *Slime Rancher 2*) captures millions of buyers and runs repeated 20%–40% EA discounts, *everyone who wanted the game already owns it*. Even when **CCU rebounds** from returning EA owners, **new-buyer revenue drops 85%–95%**—never confuse CCU spikes with cash velocity!
2. **Modest EA + Compounding Wishlists + New Market Unlock Wins 1.0:** *News Tower* entered EA quietly (\$350K M1) and re-viralized at its November 18, 2025 1.0 launch ([Wikipedia, 2026](https://en.wikipedia.org/wiki/News_Tower)). *Mars First Logistics* added broad **multi-language localization** alongside its September 25, 2025 1.0 update ([Steam News, 2025](https://store.steampowered.com/news/app/1532200/view/532110628895064194)), unlocking unaddressed non-English markets where Steam shows localized builds natively. *Hades* sold 700K in EA then 300K in 3 days at 1.0 (`~0.43×` cumulative EA in one weekend)—but it was Supergiant's fourth title with an Overwhelmingly Positive reputation and simultaneous Nintendo Switch launch.

### Why Stalled `<70% Mixed` EA Launches Almost Never Recover

Two brutal statistical walls crush teams hoping *"1.0 will save our Mixed EA launch"*:

- **The `<100 Reviews` Velocity Cliff:** Scraping all Steam EA-to-1.0 transitions, Chris Zukowski found that games earning **fewer than 100 reviews in EA Month 1** have only a **~5% chance** of hitting 1,000 reviews in the month after 1.0 ([How To Market A Game, Feb 2025](https://howtomarketagame.com/2025/02/10/how-likely-are-you-to-overcome-a-failed-launch-so-youre-telling-me-theres-a-chance/)). Across *all* Steam launches (EA and 1.0 combined), failing to hit 100 reviews in M1 yields a **0.2%** chance of ever reaching 1,000 reviews—and in 2024, only **28 games (`0.156%` of releases)** recovered from `<150` M1 reviews to `500+` reviews a year later ([How To Market A Game, Feb 2026](https://howtomarketagame.com/2026/02/12/only-28-games-recovered-from-a-bad-launch-in-2024-what-do-they-have-in-common/)).
- **The Unfinished-Game Review Penalty & Survivorship Bias:** Zukowski's Early Access analysis shows games **still in EA** average **69% positive** (below the critical 70% *Mostly Positive* threshold!) vs. **72%** for normal launches and **75%** for graduated 1.0s; among 100+-review games, EA still trails **78% vs. 82%** ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/steam-early-access-graduation)). *Jumbo Jelly*'s September 2026 index found EA launches drew a median **11.1%** of early reviews mentioning bugs versus **5.9%** for full releases—and **33 of 37** tracked 2026 graduations actually lost review points during their first two weeks of 1.0 if patch stability slipped ([Jumbo Jelly, 2026](https://jumbojelly.com/early-access-to-1-0-save-compatibility/)).
- **Correcting the Survivorship-Bias Chart:** Naive blogs cite median gross revenues (100+-review games, 2019+) of **\$43.5K (Normal Launch) vs. \$62.8K (EA Launch) vs. \$77.0K (1.0 Graduate)** (`Third-Party Estimate`, [Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/steam-early-access-graduation)) as proof that EA beats Straight-to-1.0 by 77%. **That comparison is methodologically poisoned by survivorship bias:** the three bars compare *one* survival filter (100+ reviews) against *two* and *three* stacked filters (100+ reviews *and* surviving 1+ years *and* electing to graduate). Do not budget off the \$77K survivor bar.

---

## 17.4 Update Cadence Engineering, Roadmap Hygiene & EA-to-1.0 Pricing Ramps

Once you cross the EA threshold, you are operating a **live product with a finite reserve of goodwill and Steamworks Update Visibility Rounds**. Successful studios align three operational systems: **predictable update cadence**, **anti-date-lock roadmaps**, and **cooldown-safe pricing ramps**.

### Three-Layer Update Cadence & Studio Benchmarks

Small teams burn out when they treat *every* patch as a marketing event—or vanish for nine months chasing a mega-update and trip Steam's 12-month banner. The durable architecture uses three distinct layers:

1. **Hotfixes (24–72 hrs post-issue):** Crashes, progression softlocks, save corruption (`Patch Notes` event; *zero* Visibility Round spent).
2. **Devlogs / Minor Patches (Every 2–4 weeks):** Balance tweaks, QoL, transparent progress previews (`Regular Update` or community announcement; builds visible momentum without promising ship dates).
3. **Major Content Updates (Every 2–4 months):** New biome, faction, class, or systemic rework—*this* is where you spend **1 of your 5 shared Update Visibility Rounds** (target splitting **2–3 during EA** and reserving **2–3 for 1.0 + Year-2 DLC**, never overlapping major seasonal sales that consume round days off the front page; [Steamworks Update Rounds, 2026](https://partner.steamgames.com/doc/marketing/visibility/update_rounds)).

| Studio / Title | Team Profile | EA Duration | Update Cadence Strategy | Pricing Ramp Strategy | Verified Outcome |
| :--- | :--- | :--- | :--- | :--- | :--- |
| ***Slay the Spire*** (Mega Crit) | 2 co-founders + contractor audio | **14 mos** (Nov 2017 → Jan 2019) | **Weekly** balance/card/relic patches (intense 2-person feedback loop) | Lower EA → raised near 1.0 (multiple documented hikes) | 200→400→200 EA days → **1.5M+ copies** by Mar 2019 ([GamesBeat, 2025](https://gamesbeat.com/slay-the-spire-passes-1-5-million-copies-sold/)). |
| ***Against the Storm*** (Eremite / Hooded Horse) | 6-person Polish team | **13 mos** (Nov 2022 → Dec 2023) | **29 biweekly** content updates ([Steam News, 2023](https://store.steampowered.com/news/app/1336490/view/3877099642468454845)) | **\$19.99 → \$29.99** *once* mid-EA (Apr 27, 2023 after -25% sale; [Eremite, 2023](https://eremitegames.com/sentinels-of-the-forest-update/)) | **95% OP**, **1M+** Mar 2024, **1.5M+** Apr 2025 ([Games Press, 2025](https://www.gamespress.com/Against-the-Storm-DLC-Bats)). |
| ***Hades II*** (Supergiant Games) | ~20–25 veteran team | **16.6 mos** (May 2024 → Sep 2025) | **Quarterly** Major Updates (*Olympic*, *Warsong*, *Unseen*) + point patches | **Held \$29.99 flat** EA → 1.0 ([RageQuit.gg, 2026](https://ragequit.gg/steam-charts/hades-ii/)) | **94–98 Metacritic**, 99% OpenCritic; Apr 2026 PS5/Xbox launch. |
| ***Timberborn*** (Mechanistry) | Growing indie sim team | **4.5 yrs** (Sep 2021 → Mar 2026) | Major themed updates (experimental branch first, then stable) | **\$24.99 → \$34.99** mid-EA (Oct 24, 2024 after -20% sale; 16+ mos pre-1.0) | **96% OP** (41,977+ reviews as of Oct 2026; [Overbaked, 2026](https://overbaked.studio/blog/games-like-frostpunk-but-easier/)). |
| ***Satisfactory*** (Coffee Stain) | AA internal studio | **5.5 yrs** total (4.3 yrs Steam) | Major numbered **Updates 1–8** (6–12 mo mega-beats) + iconic dev vlogs | **\$29.99 → \$39.99** *two mos pre-1.0* (post-July 11, 2024 Summer Sale; [PCGamesN, 2024](https://www.pcgamesn.com/satisfactory/price-increase)) | **186,158** peak CCU; **8M / \$185M+** rev by Oct 2025. |
| ***Valheim*** (Iron Gate) | Started 5 devs, expanded | **5.6 yrs** (Feb 2021 → Sep 2026) | Slow, large biome drops (*Mistlands*, *Ashlands*, *Deep North*) | **\$19.99 → \$29.99** (+50%) *at* Sep 9, 2026 1.0 after Summer Sale warning ([BigGo, 2026](https://finance.biggo.com/news/fdda6fe1-35cd-4142-a22a-eb8af5950ce7)) | **17M+ units**, simultaneous PS5 / Switch 2 crossplay launch. |
| ***Baldur's Gate 3*** (Larian) | 400+ AA/AAA indie | **2.8 yrs** (Oct 2020 → Aug 2023) | Large *Panel From Hell* Act 1 systemic patches | **Held \$59.99 flat** EA → 1.0 (zero EA discounts!) | **2.5M EA** → **20M+** by end 2025 ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Baldur%27s_Gate_3)). |

*Lesson for 1–5 person teams:* Do **not** blindly copy *Slay the Spire*'s weekly pace or *Against the Storm*'s 29-update biweekly sprint unless your architecture is decoupled and content-modular. Notice Eremite *stopped* biweekly updates immediately upon hitting 1.0 to avoid permanent burnout. For most tiny teams, **monthly minor patches + quarterly Major Updates** maximizes signal-to-effort.

### Save Compatibility & Roadmap Hygiene

Save wipes during 1.0 graduation are silent review-score killers. In *Jumbo Jelly*'s October 2026 audit of **nine prominent 2022–2026 EA graduates**, **5 of 9** loaded old saves, **1** preserved bases/items while resetting the story, **1** required a fresh save for 1.0 content, and **2** broke old saves outright—and **4 of the 9** shipped save-fix patches within 14 days of launch ([Jumbo Jelly, 2026](https://jumbojelly.com/early-access-to-1-0-save-compatibility/)). Two low-cost safeguards prevent backlash: (1) preserve a **legacy Steam beta branch** holding the final pre-1.0 build (used by *Xenonauts 2* and *V Rising*) so players can finish old campaigns; and (2) test **Steam Cloud Auto-Cloud** conflicts on a second machine, since old synced files can reappear after local wipes (as Larian warned before *Baldur's Gate 3* 1.0).

On **roadmaps**, Valve offers a dedicated store-page **Roadmap** section above the written description recommending images **at least `1600px` wide**—and explicitly cautions studios *"to err on the side of making less concrete promises instead of making promises that you have to go back and change"* ([Steamworks Roadmaps, 2026](https://partner.steamgames.com/doc/store/roadmap)). Avoid hard calendar dates (e.g., *"Multiplayer — May 15"*) in favor of **Now / Next / Exploring** buckets or completion bars. Remember: **71%** of EA pages with readable timelines are already overdue!

### The 30-Day Price-Increase Discount Cooldown Trap

Raising your price from EA to 1.0 sounds effortless—until Valve's **30-day discount cooldown** ambushes your launch week (`Disclosed Actual`, [Steamworks Discounting, 2026](https://partner.steamgames.com/doc/marketing/discounts); [Steamworks Seasonal Sales, 2026](https://partner.steamgames.com/doc/marketing/discounts/seasonalsales)):

> *"A product cannot be discounted for 30 days following a price increase in any currency. There are no exceptions to this rule... If you increase your price within 30 days of your transition from Early Access to fully released, your launch discount will not apply."*

Even **a \$0.01 bump in a single minor currency** locks out your global 1.0 launch discount and blocks seasonal-sale entry for 30 days! Coffee Stain ran straight into this constraint before *Satisfactory* 1.0: community manager Snutt Treptow admitted in June 2024, *"We wanted to time the change with the 1.0 release and it's a bit of a bummer that we have to do it now... unfortunately there are some rules in place on Steam and EGS regarding price changes that in our case made it so we needed to do it beforehand"* ([PCGamesN, 2024](https://www.pcgamesn.com/satisfactory/price-increase))—forcing Coffee Stain to jump **\$29.99 → \$39.99** after the July 11, 2024 Summer Sale, two full months ahead of 1.0.

Valve's Discounting docs explicitly lay out **three legal orderings** (plus the fatal T-7d trap). Below is our Python-verified comparison per **1,000 base-case launch-week buyer equivalents** on a **\$19.99 EA → \$24.99 1.0** ramp (`Illustrative Model`, US MSRP basis, `NET_FACTOR = 0.59892`, modeled conversion indices reflecting **≥20% wishlist-discount email** triggers vs. zero-discount sticker friction):

| Sequencing Option | Pricing & Discount Steps | Effective 1.0 Price | Modeled Launch Units (vs. 1,000 Base) | Launch Gross (`US MSRP`) | Launch Net-to-Studio (`59.89%`) | Strategic Best Fit |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Option 1: Hold + Launch Disc → Raise Post-Sale** | Hold **\$19.99** at 1.0 with `-20%` launch discount; raise to **\$24.99** **30+ days after** launch sale ends. | **\$15.99** | 1,000 (`1.00×`) | \$15,992 | \$9,578 | Maximizing wishlist conversion volume at 1.0; stacks *"last chance at EA price + sale"* urgency. |
| **Option 2: Raise at 1.0, Skip Discount** | Raise **\$19.99 → \$24.99** at 1.0 release; **0% launch discount** (blocked 30 days). | **\$24.99** | 680 (`0.68×`) | \$16,993 | \$10,178 | Mega-hits with overwhelming demand (*Valheim* Sep 2026) proving EA buyers saved 33%+. |
| **Option 3: Raise `T-35d` + 1.0 Launch Disc** | Run `-25%` "Last Chance EA" sale ending `T-30d`; raise **\$19.99 → \$24.99** immediately (two 30d cooldowns overlap!); ship 1.0 with `-20%` discount! | **\$19.99** | 900 (`0.90×`) | **\$17,993** | **\$10,776** | **Optimal revenue balance** when 1.0 date is locked 60+ days out (*Satisfactory*, *Against the Storm* model). |
| **TRAP: Raise `T-7d` (Accidental Lockout)** | Raise **\$19.99 → \$24.99** a week pre-1.0; launch discount **silently blocked**; no honest last-chance sale! | **\$24.99** | 580 (`0.58×`) | \$14,494 | \$8,681 | **Worst of all worlds**—loses `-20%` wishlist email nudge *and* angers holdouts. |

*(Model note: `Illustrative Model` assuming illustrative demand elasticities—Opt 1 at 1.00× base units, Opt 2 at 0.68× due to higher sticker price and missing `-20%` badge, Opt 3 at 0.90× keeping `-20%` badge while anchoring against \$24.99, Trap at 0.58× adding backlash drag. Exact elasticities vary by genre; actual prices verified in Valve's official `Bass Ain't Bitin' 2` Example 3 in [Steamworks Discounting, 2026](https://partner.steamgames.com/doc/marketing/discounts). Note also: never run a **permanent discount** during EA—Valve explicitly bans it.)*

```mermaid
sequenceDiagram
    participant Dev as Studio (Steamworks)
    participant Store as Steam Storefront / Cooldown
    participant Players as Wishlisters & EA Owners

    Note over Dev,Players: Option 3 Recommended Sequence (Raise Price Before 1.0 + Launch Discount)
    Dev->>Players: T-50d: Announce 1.0 window + final EA-price sale (no hidden hike!)
    Dev->>Store: T-44d to T-30d: Run 14-day Final EA Discount
    Dev->>Store: T-30d: Sale ends, raise base price (e.g. USD 19.99 to USD 24.99)
    Note over Store: Custom-discount 30d + Price-increase 30d cooldowns OVERLAP
    Dev->>Players: T-14d: Creator/press keys + save-migration FAQ + legacy beta branch
    Store-->>Dev: T-1d: Both 30-day cooldowns expire cleanly
    Dev->>Store: T-0: Publish 1.0 build, remove EA badge, apply 20% Launch Discount
    Store->>Players: T-0: Automatic 1.0 Wishlist Email + Homepage New & Trending shot
    Dev->>Store: T+1d: Audit Traffic Breakdown for Wishlist Email impressions (email bug check!)
    Dev->>Players: T+1d to T+14d: Rapid hotfixes + patch notes citing review feedback
```

---

## 17.5 Python-Verified 24-Month Lifecycle Cashflow Models (`Illustrative Model`)

To turn qualitative strategy into CFO-ready decisions, every table below is generated and verified by a standalone Python simulation (`verify_ch17.py`). All scenarios share identical **lean 3-person indie economics** (`Illustrative Model`):

- **Baseline Team Burn:** **\$18,000 / month** (\$6,000/person/month loaded bootstrapped cost; baseline 24-month cost = \$432,000 before launch/live-ops deltas).
- **Starting Cash Reserve (Month 1, Playable Alpha Complete):** **\$150,000** (covers 8.33 months of zero-revenue burn).
- **Global Blended Realized Price Factor (`PPP_BLEND`):** **`0.78×`** US MSRP (capturing regional PPP pricing—see Chapter 18).
- **Steam Gross-to-Net Payout Factor (`NET_FACTOR`):** `(1 - 0.08 refunds) × (1 - 0.07 VAT/FX/withholding) × (1 - 0.30 Valve cut)` = **`0.59892` (~59.9%)** net cash to studio. *(Check: \$24.99 full price nets **\$11.67/unit** globally; \$24.99 at blended -15% nets **\$9.92/unit**; \$19.99 full nets **\$9.34/unit**.)*
- **EA Operating Overhead:** **+\$1,500/month** during live EA months (community moderation, patch QA, save-compatibility regression) plus **\$4,000 per launch beat** (EA + 1.0 = \$8,000 vs. \$6,000 consolidated Straight-to-1.0 marketing push).

### Model A — Systemic Replayable Roguelite / Colony Sim (\$19.99 EA → \$24.99 1.0)

Four scenarios starting from identical playable-alpha status at Month 1. Path **A1** enters Early Access at Month 4 (`8,500` M1 units at `-15%` off \$19.99 = **\$112,654 gross / \$67,471 net**), runs three Major Updates (M7, M10, M13), raises base price **\$19.99 → \$24.99** in Month 15 (30+ days pre-1.0 via Option 3!), and ships **1.0 at Month 16** (`-20%` launch discount = \$19.99 US MSRP). Path **A2** stays heads-down until Month 16 and launches Straight-to-1.0 (`15,500` M1 units consolidated).

| Scenario (24-Month Horizon) | Total Units | 24-Mo Gross (`USD`) | Net-to-Studio (`59.89%`) | Total Cost | 24-Mo Profit / (Loss) | Min Cash (Trough) | External Funding Gap | 24-Mo ROI |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A1-Base:** EA → 1.0 (**`0.40×` M16** median) | 36,110 | \$536,922 | \$321,574 | \$456,500 | (\$134,926) | **+\$15,074** | **\$0** | -29.6% |
| **A1-Breakout:** EA → 1.0 (**`1.60×` M16** top 20%) | 50,994 | \$776,900 | **\$465,301** | \$456,500 | **+\$8,801** | **+\$39,967** | **\$0** | **+1.9%** |
| **A1-Stalled:** EA **`<70% Mixed`** → 1.0 (`0.46×` own) | 4,875 | \$70,370 | \$42,146 | \$456,500 | (**\$414,354**) | (-\$264,354) | **\$264,354** | -90.8% |
| **A2:** Straight-to-1.0 at M16 (Single Launch) | 33,650 | \$550,167 | **\$329,506** | \$438,000 | (\$108,494) | (-\$120,000) | **\$120,000** | -24.8% |

**Phase-by-Phase Cashflow Decomposition (`A1-Base` vs. `A2` Straight-to-1.0):**

| Phase | `A1-Base` Units | `A1-Base` Net Rev | `A1-Base` Cost | `A1-Base` Ending Cash | `A2` Units | `A2` Net Rev | `A2` Cost | `A2` Ending Cash |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **M1–M3:** Vertical Slice / Next Fest | 0 | \$0 | \$54,000 | \$96,000 | 0 | \$0 | \$54,000 | \$96,000 |
| **M4:** EA Launch (`A1`) / Dev (`A2`) | 8,500 | \$67,471 | \$22,000 | **\$141,471** | 0 | \$0 | \$18,000 | \$78,000 |
| **M5–M14:** 3 Major Updates (`A1`) / Dev (`A2`) | 13,000 | \$108,093 | \$195,000 | \$54,564 | 0 | \$0 | \$180,000 | (-\$102,000) |
| **M15:** 30d Price-Hike Cooldown (`A1`) | 420 | \$4,903 | \$19,500 | **\$39,967** | 0 | \$0 | \$18,000 | (**-\$120,000**) |
| **M16:** 1.0 Launch (`0.40×` vs. Consolidated) | 2,890 | \$26,991 | \$22,000 | \$44,958 | 15,500 | \$144,761 | \$24,000 | \$761 |
| **M17–M24:** Year-2 Long Tail (`-25%` sales) | 11,300 | \$114,116 | \$144,000 | **+\$15,074** | 18,150 | \$184,745 | \$144,000 | **+\$41,506** |

Look closely at the **executive-level insight buried in those two tables**:
- **`A2` (Straight-to-1.0) wins on raw 24-month accounting profit by \$26,432 (and +\$7,933 net revenue)** because it consolidates hype into one larger \$24.99 launch and avoids \$18,500 of EA live-ops/double-launch drag.
- **Yet `A1-Base` (EA → 1.0 at the disappointing `0.40×` median!) saves \$120,000 in peak external financing!** `A2` burns through the studio's \$150,000 reserve in **Month 9** (\$150K / \$18K = 8.33 mos) and requires **\$120,000 of bridge debt or publisher advance**—if financed via a publisher taking 40% net rev share post-recoup, `A2`'s long-term studio equity gets hammered! Meanwhile `A1-Base` never dips below **+\$15,074** in cash.
- **Conversely, `A1-Breakout` (`1.60×` M16) delivers `1.41×` A2's net revenue (+\$135,794 net delta)** and hits full cash breakeven inside 24 months (versus ~**46,004 units** required for A1 breakeven or **44,139 units** for A2 at \$24.99 blended -15%).
- **And `A1-Stalled` proves Valve's warning:** launching a broken systemic game at `<70% Mixed` leaves a **-\$264,354 hole**—\$144K *worse* than never shipping EA at all!

**1.0 Launch Multiplier Sensitivity Table (`M16` Units & Cash at \$24.99, `-20%` Launch Discount, EA M4 Gross = \$112,654):**

| 1.0 / EA M1 Gross Ratio | Empirical Benchmark Cohort | Required M16 Units | M16 Gross (`USD`) | M16 Net-to-Studio | Strategic Interpretation |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **`0.4×`** | **2025 *GameDiscoverCo* Median** | 2,890 | \$45,066 | \$26,991 | Realistic baseline budget assumption; do *not* bank on more. |
| **`0.7×`** | 2015–2023 3-Mo Unit Median | 5,057 | \$78,858 | \$47,229 | Healthy, steady wishlist accumulation with clean pricing ramp. |
| **`1.0×`** | Top ~20%–21% Threshold | 7,224 | \$112,649 | \$67,468 | EA launch matched; strong non-owner wishlist pool + creator beat. |
| **`1.6×`** | Expanding-Audience Breakout | 11,559 | \$180,248 | \$107,954 | New localization / console parity / viral mid-EA re-discovery. |
| **`2.8×`** | Extreme Outlier (*Mars First* / *Backrooms*) | 20,228 | \$315,431 | \$188,918 | Rare top-decile surge; never model baseline runway around this. |

### Model B — Linear Narrative / Deduction Mystery Game (\$19.99 Target Price)

Now compare the *exact same 3-person studio* building a 6-hour story-driven mystery (\$150,000 cash reserve, \$18,000/mo burn):
- **Path B1 (Premature EA):** Ships Act 1 (2.5 hrs) into EA at Month 4 (\$14.99, `-10%` launch discount), forfeits Steam Next Fest, gets **66% Mixed** reviews (*"too short, cliffhanger, spoiled by YouTubers"*), trickles through M5–M11 (+\$1,200/mo live-ops cost), and drops 1.0 at Month 12 (\$19.99, `-15%`).
- **Path B2 (Free Demo → Next Fest → Straight-to-1.0):** Releases a spoiler-free 45-minute demo at M6 (+\$1.5K), runs **Steam Next Fest** at M9 (+\$1.5K), and ships polished 1.0 at M12 (+\$5K marketing push) with **92% Very Positive** reviews and intact plot secrecy.

| Scenario (24-Month Horizon) | Total Units | M12 1.0 Gross | 24-Mo Gross (`USD`) | Net-to-Studio (`59.89%`) | Total Cost | 24-Mo Profit / (Loss) | Min Cash / Gap |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **B1:** Premature EA (Act 1 M4 → 1.0 M12) | 7,730 | \$18,555 *(0.50× EA)* | \$90,567 | \$54,242 | \$446,400 | (**\$392,158**) | **-\$242,158** |
| **B2:** Free Demo → Next Fest → 1.0 M12 | **26,950** | **\$145,787** | **\$364,078** | **\$218,054** | \$440,000 | (**\$221,946**) | **-\$71,946** |
| **Delta (`B2 − B1`)** | **+19,220** | **+\$127,232** | **+\$273,511** | **+\$163,811 (`4.02×`!)** | -\$6,400 | **+\$170,211** | **\$170,211 less gap** |

*(Note: Even B2's solid 26,950-unit 24-month outcome does not fully recoup \$440,000 within 24 months—at **\$9.34** net/unit full price, breakeven requires **~47,117 units**! That sobering reality reinforces Chapter 16's lesson: linear narrative games spending >\$300K should pair **Demo → Next Fest → Straight-to-1.0** with **grants, publisher co-funding, or scoped-down budgets**—never premature Early Access, which turns a manageable shortfall into a **-\$392,158 wipeout**.)*

---

## 17.6 Copyable Operational Templates: Decision Gate & High-Trust EA Q&A Box

### Template 1: Early Access vs. Straight-to-1.0 Strategic Decision Gate

Score each criterion `0`, `1`, or `2` (**maximum 20 points**). **Any `HARD VETO` forces Straight-to-1.0 (with Playtest/Demo + Next Fest)** regardless of total score.

| # | Evaluation Criterion | `0` (Straight-to-1.0) | `1` (Borderline) | `2` (Early Access Fit) | Hard Veto? |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | **Core Loop Replayability** | Linear 3–10 hr once-and-done story/mystery | Short campaign + weak challenge mode | Systemic/procedural loop players replay 30–100+ hrs | **Yes (0 = Veto)** |
| 2 | **Spoiler Vulnerability** | Ending/twist *is* the product value | Mild lore reveals | Mechanics/builds/sandbox dominate; story minimal or deferred | **Yes (0 = Veto)** |
| 3 | **Day-1 Playable Value** | Tech demo / `<2 hrs` content | 2–4 hrs rough slice | Polished **6–15+ hr** loop worth the EA price *today* | **Yes (0 = Veto)** |
| 4 | **Survival Runway Floor** | Cannot finish 1.0 without strong EA sales | 6–9 mos post-EA runway | **12+ mos runway** even if EA sells only 25% of forecast | **Yes (0 = Veto)** |
| 5 | **Design Feedback Leverage** | Content-locked; only QA bugs remain | Minor balance tuning | Economy, balance, synergies & build variety genuinely improve via live telemetry | No |
| 6 | **Pre-EA Wishlist Readiness** | `<2,000` wishlists (cold launch) | `2,000–6,999` wishlists | **`7,000+` wishlists** + verified creator interest *(Next Fest already booked/run!)* | No |
| 7 | **Update Operations Capacity** | Team lacks patch/community bandwidth | Ad-hoc patches only | Committed owner + cadence (**monthly minor / quarterly Major** + `<72 hr` hotfix) | No |
| 8 | **Save-Migration Architecture** | Fragile serialized world state | Manual reset acceptable | Versioned save schema + legacy Steam beta branch plan | No |
| 9 | **1.0 Localization / Port Upside** | English-only, PC-only forever | Partial localization | Multi-language / console parity planned to *re-expand* audience at 1.0 | No |
| 10 | **Pricing & Round Discipline** | Unclear price target / zero sale plan | Planned mid-EA bump | Explicit EA→1.0 price strategy respecting **30d cooldown** & **2–3 saved Visibility Rounds** | No |

- **Scoring Rule:** **`16–20` (zero vetoes)** → Strong **Early Access** candidate. **`11–15` (zero vetoes)** → Default to **Playtest + Demo + Next Fest → Re-evaluate**. **`0–10` OR any Hard Veto** → **Straight-to-1.0**.

### Template 2: High-Trust Steam Early Access Q&A Box (Valve-Compliant)

Replace every `[bracketed]` field with honest, conservative language. Notice zero hard dates, zero guaranteed future features, explicit save-wipe transparency, and clear pricing-ramp intent—complying strictly with Valve's Rules 1–7 ([Steamworks Early Access, 2026](https://partner.steamgames.com/doc/store/earlyaccess)).

```markdown
# Why Early Access?
"[GAME TITLE] is built around interconnected [genre/system] mechanics where real player
decisions expose balance synergies, pacing bottlenecks, and edge cases faster than any
internal QA team can. Launching in Early Access lets us shape [2–3 specific systems,
e.g., endgame progression, economy balance, and faction variety] directly alongside our
community—while delivering a fun, playable core loop from day one."

# Approximately how long will this game be in Early Access?
"We currently estimate remaining in Early Access for roughly [12–18] months, depending on
the scope of community-requested refinements and balance iterations. We will update this
estimate here and in our Steam News posts as major milestones ship—and will only display
an official 1.0 release date once final scope is locked and tested."

# How is the full version planned to differ from the Early Access version?
"We plan to build toward Version 1.0 by expanding content volume, polish, and endgame
depth. Planned additions—subject to adjustment based on player feedback—include:
- [Content Pillar 1, e.g., 2 additional biomes / maps]
- [Content Pillar 2, e.g., 1 new playable class / faction + balancing pass]
- [Content Pillar 3, e.g., full endgame resolution, achievements, Steam Deck optimization]
- Additional localizations ([target languages]) and quality-of-life refinements.
Note: Priorities may shift during development; please purchase [GAME TITLE] based on what
is playable today rather than planned future features."

# What is the current state of the Early Access version?
"As of [Month Year / Build v0.X], the game includes:
- [Exact playable scope: X hours of core loop, Y biomes/levels, Z classes/items, co-op status]
- Known limitations: [honestly list missing features, placeholder art/audio, temp languages]
- Save compatibility: [Explicitly state whether updates may reset saves/progression, and
  confirm whether legacy beta branches will be maintained to preserve old runs.]
We review and update this section after every Major Update."

# Will the game be priced differently during and after Early Access?
"We [plan to raise the base price gradually as major content pillars ship / plan to raise
the price once ahead of Version 1.0 / expect to hold the current price through 1.0]. Any
price increase will be announced at least 14–30 days in advance on Steam News so everyone
has fair notice (and an opportunity to buy at the lower price) before the change takes effect.
Players who purchase during Early Access receive all updates through Version 1.0 at no extra cost."

# How are you planning on involving the Community in your development process?
"We read every thread in the Steam Discussions Hub and run feedback channels in our Discord
server ([link]). Our committed rhythm is rapid hotfixes for critical bugs, regular devlogs
or patch notes at least [monthly], and larger Major Updates roughly [every quarter], with
experimental builds available on Steam's opt-in beta branch before rolling out to default."
```

### Template 3: T-35 to T+14 Version 1.0 Graduation Checklist

1. **T-60 Days:** Lock 1.0 scope; *only now* optionally set the official planned 1.0 date in Steamworks (feeds Personal Calendar); verify 2–3 Update Visibility Rounds remain unspent; check Steam seasonal-sale blackout dates.
2. **T-50 Days:** Announce final EA-price sale + exact upcoming price increase (if using Option 3).
3. **T-30 Days:** End final EA discount; apply base-price increase across *all* currencies simultaneously (starts overlapping 30-day custom-discount + price-increase cooldowns). Freeze base prices until 1.0!
4. **T-14 Days:** Upload Release Candidate to opt-in beta; run **save-migration tests across every EA save version + Steam Cloud second-PC test**; configure a **Legacy Pre-1.0 Beta Branch** if any saves break; send embargoed creator/press keys with a *"What Changed Since EA Launch"* 1-page visual diff.
5. **T-1 Day:** Confirm both 30-day cooldowns have cleared; verify 1.0 Launch Discount (`-15%` to `-20%`) is armed in Steamworks Release Options; refresh store screenshots, capsule, trailer, and remove stale EA phrasing from description.
6. **T-0 (Launch Day):** Flip to `"Released"`, publish celebratory 1.0 announcement + clear *"Thank you to EA backers"* + *"What's new for returning players"* callouts.
7. **T+24 Hours (Critical Audit):** Open **Steamworks → Marketing & Visibility → Traffic Breakdown** and verify **Wishlist Launch Email** impressions spiked (guarding against the *Planet Centauri* silent-email bug!). Monitor `Recent` reviews, crash logs, and save-load threads hourly through T+72 hours.

---

## References

1. **Valve Corporation (2026).** *Early Access — Steamworks Documentation* (`Disclosed Actual`: non-crowdfunding rules, 7 mandates, 12-month default-branch / update-event staleness notice, pricing options, discontinuation options). [https://partner.steamgames.com/doc/store/earlyaccess](https://partner.steamgames.com/doc/store/earlyaccess)
2. **Valve Corporation (2026).** *Advance Access (Beta) — Steamworks Documentation* (`Disclosed Actual`: distinction vs. Steam Early Access). [https://partner.steamgames.com/doc/store/advancedaccess](https://partner.steamgames.com/doc/store/advancedaccess)
3. **Valve Corporation (2026).** *Discounting — Steamworks Documentation* (`Disclosed Actual`: 30-day price-increase cooldown & Example 3 EA-to-1.0 pricing sequence). [https://partner.steamgames.com/doc/marketing/discounts](https://partner.steamgames.com/doc/marketing/discounts)
4. **Valve Corporation (2026).** *Seasonal Sales — Steamworks Documentation* (`Disclosed Actual`: cooldown interactions with seasonal sales). [https://partner.steamgames.com/doc/marketing/discounts/seasonalsales](https://partner.steamgames.com/doc/marketing/discounts/seasonalsales)
5. **Valve Corporation (2026).** *Visibility on Steam — Steamworks Documentation* (`Disclosed Actual`: EA vs. Full Release visibility surfaces). [https://partner.steamgames.com/doc/marketing/visibility](https://partner.steamgames.com/doc/marketing/visibility)
6. **Valve Corporation (2026).** *Update Visibility Rounds — Steamworks Documentation* (`Disclosed Actual`: 5 shared rounds, 30 days / 1M impressions cap, seasonal sale blackout behavior). [https://partner.steamgames.com/doc/marketing/visibility/update_rounds](https://partner.steamgames.com/doc/marketing/visibility/update_rounds)
7. **Valve Corporation (2026).** *Roadmaps — Steamworks Documentation* (`Disclosed Actual`: 1600px roadmap spec & avoiding concrete promises). [https://partner.steamgames.com/doc/store/roadmap](https://partner.steamgames.com/doc/store/roadmap)
8. **Valve Corporation (2026).** *Release Options — Steamworks Documentation* (`Disclosed Actual`: 2-week Coming Soon requirement & EA→1.0 transition lock). [https://partner.steamgames.com/doc/store/types](https://partner.steamgames.com/doc/store/types)
9. **Wolens, Joshua — PC Gamer (Feb 5–6, 2025).** *Steam now warns you if that early access game you're eyeing up has been abandoned by its devs* (Valve confirmation + *Heartbound* beta-branch blind spot). [https://www.pcgamer.com/software/platforms/steam-now-warns-you-if-that-early-access-game-youre-eyeing-up-has-been-abandoned-by-its-devs/](https://www.pcgamer.com/software/platforms/steam-now-warns-you-if-that-early-access-game-youre-eyeing-up-has-been-abandoned-by-its-devs/)
10. **Evangelho, Jason — Forbes (Feb 5, 2025).** *Valve Warns Millions Of Steam Users About Abandoned Games*. [https://www.forbes.com/sites/jasonevangelho/2025/02/05/valve-warns-millions-of-steam-users-about-abandoned-games/](https://www.forbes.com/sites/jasonevangelho/2025/02/05/valve-warns-millions-of-steam-users-about-abandoned-games/)
11. **Dawe, Liam — GamingOnLinux (Feb 9, 2026).** *Steam Early Access games can now have a planned release date listed*. [https://www.gamingonlinux.com/2026/02/steam-early-access-games-can-now-have-a-planned-release-date-listed/](https://www.gamingonlinux.com/2026/02/steam-early-access-games-can-now-have-a-planned-release-date-listed/)
12. **PCGamesN (Feb 9, 2026).** *Valve's latest Steam feature lets devs list 1.0 release dates, but only if they have "a very high degree of confidence"*. [https://www.pcgamesn.com/steam/1-0-release-feature-for-early-access-games](https://www.pcgamesn.com/steam/1-0-release-feature-for-early-access-games)
13. **Trapster (Nov 17, 2026).** *Best Time to Release a Game on Steam* (June 2026 *Popular Upcoming* rework & Oct 23, 2026 Personal Calendar launch). [https://www.trapster.gg/blog/best-time-to-release-a-game](https://www.trapster.gg/blog/best-time-to-release-a-game)
14. **Gamer of Passion (Oct 9, 2026; updated Dec 24, 2026).** *Do Early Access Games Ever Get Finished? 23,000 Steam Games* (`Third-Party Estimate`: Sept 26, 2026 snapshot, 61%/51% graduation, 6,989 flagged, 71% overdue estimates, 315d/438d medians, EEDAR/GDC/HTMAG reconciliation). [https://gamerofpassion.com/steam-early-access-study/](https://gamerofpassion.com/steam-early-access-study/)
15. **WN Hub (Mar 27, 2025).** *More than half of the games on Steam have been in early access for less than a year* (Valve GDC 2025 summary: 14,000+ EA, 13–19% share, 28% top-grossing 2024 releases). [https://wnhub.io/news/stores-and-publishing/item-47434](https://wnhub.io/news/stores-and-publishing/item-47434)
16. **Playio Blog (Dec 11, 2026).** *Steam Early Access in 2026: When to Use It, Valve's Rules and Required Questions, Pricing, Running Updates and Reviews, and What the 1.0 Launch Really Delivers* (2,897 new EA games in 2024, Newzoo 4–9 mo finding, May 2026 GDC/GDC-summary synthesis). [https://blog.playio.co/steam-early-access-guide](https://blog.playio.co/steam-early-access-guide)
17. **Steam Page Analyzer (Aug 10, 2026).** *Steam Early Access to 1.0 Launch: Sales and Review Data (2026)* (GameDiscoverCo 20%/21% & 40% median, Zukowski 69% vs 72% vs 75% reviews, survivorship-bias chart, *Hades* 700K+300K). [https://www.steampageanalyzer.com/blog/steam-early-access-graduation](https://www.steampageanalyzer.com/blog/steam-early-access-graduation)
18. **Carless, Simon — GameDiscoverCo (Dec 9, 2025).** *The state of Steam Early Access 'graduates' in 2025* (225 graduates, 437d median, *Supermarket Simulator*, *Backpack Battles*, *Slime Rancher 2*, *News Tower*, *Mars First Logistics*, *Escape the Backrooms*). [https://newsletter.gamediscover.co/p/the-state-of-steam-early-access-graduates](https://newsletter.gamediscover.co/p/the-state-of-steam-early-access-graduates)
19. **Carless, Simon — GameDiscoverCo (May 19, 2026).** *What happened to Early Access graduates in 2026 so far?* (2026 cohort: 21% beat EA launch). [https://newsletter.gamediscover.co/p/what-happened-to-early-access-graduates](https://newsletter.gamediscover.co/p/what-happened-to-early-access-graduates)
20. **Game World Observer (Dec 10, 2025).** *According to GameDiscoverCo, most games on Steam earn less after leaving Early Access than they do at launch*. [https://gameworldobserver.com/2025/12/10/according-to-gamediscoverco-most-games-on-steam-earn-less-after-leaving-early-access-than-they-do-at-launch](https://gameworldobserver.com/2025/12/10/according-to-gamediscoverco-most-games-on-steam-earn-less-after-leaving-early-access-than-they-do-at-launch)
21. **Carless, Simon — GameDiscoverCo (Mar 29, 2023).** *Kingshunt F2P Early Access postmortem notes*. [https://newsletter.gamediscover.co/p/the-state-of-quest-2-vr-games-2023](https://newsletter.gamediscover.co/p/the-state-of-quest-2-vr-games-2023)
22. **Zukowski, Chris — How To Market A Game (Dec 31, 2024).** *7 things I learned about Steam in 2024* (when not to do Early Access). [https://howtomarketagame.com/2024/12/31/7-things-i-learned-about-steam-in-2024/](https://howtomarketagame.com/2024/12/31/7-things-i-learned-about-steam-in-2024/)
23. **Zukowski, Chris — How To Market A Game (Feb 10, 2025).** *How likely are you to overcome a failed launch? That low? So you're telling me there's a chance!* (`<100` EA M1 reviews ≈ 5% chance of 1,000 M1 1.0 reviews; genre recovery rates). [https://howtomarketagame.com/2025/02/10/how-likely-are-you-to-overcome-a-failed-launch-so-youre-telling-me-theres-a-chance/](https://howtomarketagame.com/2025/02/10/how-likely-are-you-to-overcome-a-failed-launch-so-youre-telling-me-theres-a-chance/)
24. **Zukowski, Chris — How To Market A Game (Feb 12, 2026).** *Only 28 games recovered from a bad launch in 2024, what do they have in common?* (`0.156%` weak-launch recovery). [https://howtomarketagame.com/2026/02/12/only-28-games-recovered-from-a-bad-launch-in-2024-what-do-they-have-in-common/](https://howtomarketagame.com/2026/02/12/only-28-games-recovered-from-a-bad-launch-in-2024-what-do-they-have-in-common/)
25. **Jumbo Jelly (Oct 31, 2026).** *Early Access to 1.0: what 9 games did with old saves* (*Planet Centauri* 138,675 WL email bug, 9-game save wipe audit, 11.1% vs. 5.9% bug-mention review index, 33/37 2026 graduations review-point dip). [https://jumbojelly.com/early-access-to-1-0-save-compatibility/](https://jumbojelly.com/early-access-to-1-0-save-compatibility/)
26. **Jumbo Jelly (Dec 23, 2026).** *Steam Early Access: what it is and the 12-month rule* (March 20, 2013 launch with 12 games). [https://jumbojelly.com/glossary/early-access/](https://jumbojelly.com/glossary/early-access/)
27. **GamesRadar+ (Sep 9, 2026).** *Palworld lead worries Steam early access has "lost its meaning": players treat it like "a normal game" and the program has been "abused for a lot of reasons"*. [https://www.gamesradar.com/games/survival/palworld-lead-worries-steam-early-access-has-lost-its-meaning-players-treat-it-like-a-normal-game-and-the-program-has-been-abused-for-a-lot-of-reasons/](https://www.gamesradar.com/games/survival/palworld-lead-worries-steam-early-access-has-lost-its-meaning-players-treat-it-like-a-normal-game-and-the-program-has-been-abused-for-a-lot-of-reasons/)
28. **Supergiant Games (Sep 12, 2025).** *Hades II v1.0 Coming September 25, 2025!*. [https://www.supergiantgames.com/blog/hades2-coming-sep25/](https://www.supergiantgames.com/blog/hades2-coming-sep25/)
29. **Wikipedia (2026).** *Hades II* (May 2024 EA, Sep 25, 2025 1.0, Metacritic 94/95/98, OpenCritic 99%, ending revision, Apr 2026 PS5/Xbox). [https://en.wikipedia.org/wiki/Hades_II](https://en.wikipedia.org/wiki/Hades_II)
30. **RageQuit.gg (Dec 15, 2026).** *Hades II Player Count and Price History* (\$29.99 price, May 6, 2024 soundtrack release). [https://ragequit.gg/steam-charts/hades-ii/](https://ragequit.gg/steam-charts/hades-ii/)
31. **Wikipedia (2026).** *Satisfactory* (Mar 19, 2019 Epic EA, 5.5M pre-1.0, Sep 10, 2024 1.0, Nov 4, 2025 consoles, *Core Values* DLC Sept 2026). [https://en.wikipedia.org/wiki/Satisfactory](https://en.wikipedia.org/wiki/Satisfactory)
32. **PCGamesN (Jun 30, 2024).** *Satisfactory is about to go up in price, but you can grab it cheap now* (\$29.99 → \$39.99 pre-1.0 Steam/EGS rule explanation). [https://www.pcgamesn.com/satisfactory/price-increase](https://www.pcgamesn.com/satisfactory/price-increase)
33. **Game World Observer (Sep 11, 2024).** *Satisfactory peaks at over 100k concurrent players after its 1.0 launch* (5.5M Feb 2024 milestone). [https://gameworldobserver.com/2024/09/11/satisfactory-peaks-at-over-100k-ccu-launch](https://gameworldobserver.com/2024/09/11/satisfactory-peaks-at-over-100k-ccu-launch)
34. **SteamDB (2026).** *Open World Games on Steam* (*Satisfactory* 186,158 peak CCU / 96.20% rating; *Factorio* / *Subnautica* charts). [https://steamdb.info/tag/1695/](https://steamdb.info/tag/1695/)
35. **GAMES.GG (Oct 31, 2025).** *Coffee Stain Hits \$700 Million in Sales* (*Satisfactory* 8M copies, \$185M+ post-1.0). [https://games.gg/news/coffee-stain-hits-700-million-in-sales/](https://games.gg/news/coffee-stain-hits-700-million-in-sales/)
36. **Eremite Games / Steam News (Dec 8, 2023).** *Against the Storm 1.0 Available Now!* (29 biweekly content updates). [https://store.steampowered.com/news/app/1336490/view/3877099642468454845](https://store.steampowered.com/news/app/1336490/view/3877099642468454845)
37. **Eremite Games (Apr 13, 2023).** *Sentinels of the Forest Update* (single \$19.99 → \$29.99 mid-EA price increase notice). [https://eremitegames.com/sentinels-of-the-forest-update/](https://eremitegames.com/sentinels-of-the-forest-update/)
38. **Games Press / Hooded Horse (Apr 4, 2025).** *Against the Storm teases next DLC with new species reveal* (1.5M copies milestone). [https://www.gamespress.com/Against-the-Storm-DLC-Bats](https://www.gamespress.com/Against-the-Storm-DLC-Bats)
39. **Overbaked Studio (Dec 7, 2026).** *Games Like Frostpunk but Easier* (*Timberborn* Mar 12, 2026 1.0, \$34.99, 96% OP / 41,977 reviews). [https://overbaked.studio/blog/games-like-frostpunk-but-easier/](https://overbaked.studio/blog/games-like-frostpunk-but-easier/)
40. **BigGo Finance (Sep 9, 2026).** *Valheim Launches 1.0 With Massive Arctic Biome After 17 Million Sales* (\$19.99 → \$29.99 +50%, PS5/Switch 2 crossplay). [https://finance.biggo.com/news/fdda6fe1-35cd-4142-a22a-eb8af5950ce7](https://finance.biggo.com/news/fdda6fe1-35cd-4142-a22a-eb8af5950ce7)
41. **GamesBeat (Jun 20, 2025).** *Slay the Spire passes 1.5 million copies sold* (GDC postmortem: 200/400/200 EA launch days). [https://gamesbeat.com/slay-the-spire-passes-1-5-million-copies-sold/](https://gamesbeat.com/slay-the-spire-passes-1-5-million-copies-sold/)
42. **GamesIndustry.biz (Jan 14, 2020).** *Subnautica has sold over 5m copies* (5.23M paid copies disclosed by Charlie Cleveland). [https://www.gamesindustry.biz/subnautica-has-sold-over-5m-copies](https://www.gamesindustry.biz/subnautica-has-sold-over-5m-copies)
43. **Gematsu (May 15, 2026).** *Subnautica 2 Early Access sales top two million in 12 hours* (467K+ Steam CCU). [https://www.gematsu.com/2026/05/subnautica-2-early-access-sales-top-two-million-in-12-hours](https://www.gematsu.com/2026/05/subnautica-2-early-access-sales-top-two-million-in-12-hours)
44. **SteamDB (2026).** *Schedule I Steam Charts* (459,075 all-time peak CCU on Apr 6, 2025; \$19.99 MSRP). [https://steamdb.info/app/3164500/charts/](https://steamdb.info/app/3164500/charts/)
45. **Wikipedia (2026).** *Baldur's Gate 3* (2.5M EA, `<75%` EA dip, 15M+ / 20M+ by end 2025). [https://en.wikipedia.org/wiki/Baldur%27s_Gate_3](https://en.wikipedia.org/wiki/Baldur%27s_Gate_3)
46. **Wikipedia (2026).** *News Tower* (Feb 13, 2024 EA → Nov 18, 2025 1.0) & **Steam News** *Mars First Logistics 1.0* (Sep 25, 2025). [https://en.wikipedia.org/wiki/News_Tower](https://en.wikipedia.org/wiki/News_Tower) | [https://store.steampowered.com/news/app/1532200/view/532110628895064194](https://store.steampowered.com/news/app/1532200/view/532110628895064194)
47. **PC Games Insider (Jul 20, 2018) & Game Developer (Oct 8, 2018).** *How Compulsion developed We Happy Few on Early Access*. [https://www.pcgamesinsider.biz/interviews-and-opinion/67469/how-compulsion-developed-we-happy-few-on-early-access/](https://www.pcgamesinsider.biz/interviews-and-opinion/67469/how-compulsion-developed-we-happy-few-on-early-access/) | [https://www.gamedeveloper.com/design/how-early-access-shaped-the-narrative-structure-of-i-we-happy-few-i-](https://www.gamedeveloper.com/design/how-early-access-shaped-the-narrative-structure-of-i-we-happy-few-i-)
48. **Wikipedia (2026).** *Kerbal Space Program 2* (Feb 24, 2023 EA, Intercept Games closed Jun 2024, last update Jun 2024). [https://en.wikipedia.org/wiki/Kerbal_Space_Program_2](https://en.wikipedia.org/wiki/Kerbal_Space_Program_2)

[← Topic Index](../README.md) | [← Previous](./16_crowdfunding_pledge_managers_and_community_funding.md) | [Next →](./18_regional_market_playbooks_china_apac_and_ppp.md)
