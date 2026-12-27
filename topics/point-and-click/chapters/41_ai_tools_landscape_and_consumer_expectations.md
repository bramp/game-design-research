[← Topic Index](../README.md) | [← Previous](./40_roguelike_and_procedural_adventure_hybrids.md) | [Next →](./42_synthesis_rubric_and_master_bibliography.md)

# Chapter 15: AI Tools, Production Economics, Storefront Saturation & Shifting Consumer Craft Expectations

> **Scope & Epistemic Hygiene:** This chapter examines generative AI and ML tooling across game production, storefront economics, IP/labor governance, and player expectations (2023–2026), centered on narrative and point-and-click adventures. **Official disclosures** (Valve Steamworks posts, U.S. Copyright Office reports, SAG-AFTRA contracts, AGS repository policy, and Steam store pages inspected December 2026) are distinguished from **industry surveys** (GDC, GameDiscoverCo), **academic/policy briefs** (ACM, CHI PLAY, METR), **third-party statistical studies** (Totally Human Media, Game Oracle), and **community scraped datasets** (u/ploz / PCGame.com, HowToMarketAGame), which measure *self-reported disclosures*, never hidden usage.

---

## 15.1 The Bifurcated AI Transformation in Game Production (2023–2026)

By late 2026, generative AI in games had split into two opposing realities: **pragmatic backstage adoption** alongside **durable hostility toward player-facing creative replacement**. In GDC's 15th *State of the Game Industry* report (November 2026, *n* > 2,600 professionals), **40%** reported using generative AI at work—up four percentage points from 36% the prior cycle—yet **55%** judged its industry impact negative (vs. 54% previously), 35% mixed, and only 8% positive ([GDC, 2026](https://gdconf.com/state-of-the-game-industry-november-2026/); [GI.biz, 2026a](https://www.gamesindustry.biz/gdc-state-of-the-game-industry-report-40-of-developers-are-using-generative-ai-for-work)). Negative sentiment peaked among QA and community support staff at **76%** ([GDC, 2026](https://gdconf.com/state-of-the-game-industry-november-2026/)).

> **Reporting Discrepancy Note:** GDC's preview page states *"fifty-seven percent of AI adopters said they use the technology daily"* (men 63%, business operations 71%) and reports a **34%** 24-month layoff rate (39% US, noting self-selection toward displaced workers) ([GDC, 2026](https://gdconf.com/state-of-the-game-industry-november-2026/)). *GamesIndustry.biz* summarizes that *"57% of developers using the tech employ it for text generation, research, early prototyping, coding, and presentations"* and cites **33%** laid off ([GI.biz, 2026a](https://www.gamesindustry.biz/gdc-state-of-the-game-industry-report-40-of-developers-are-using-generative-ai-for-work)). Both readings are preserved verbatim.

Workplace pressure skewed heavily by scale: **27% of AAA workers felt encouraged or pressured to use generative AI versus 9% of indie developers**, concentrated in business ops, mobile-only, and F2P teams ([GI.biz, 2026a](https://www.gamesindustry.biz/gdc-state-of-the-game-industry-report-40-of-developers-are-using-generative-ai-for-work)). Even in education, 62% of instructors allowed or required AI in coursework while only 20% of students reported using it ([GDC, 2026](https://gdconf.com/state-of-the-game-industry-november-2026/)).

Crucially, adoption unfolded amid severe capital contraction: 68% of AAA workers saw studio layoffs within 12 months, and 54% of laid-off respondents remained unemployed (59% US) ([GDC, 2026](https://gdconf.com/state-of-the-game-industry-november-2026/)). Consequently, **50% of respondents relied primarily on self-funding** (including 35% in AAA), ahead of publisher/project deals (15%), co-development contracts (9%), and private investment (5%); 45% hired external co-dev, and 16% of non-co-dev studios began selling co-dev work for cash flow ([GDC, 2026](https://gdconf.com/state-of-the-game-industry-november-2026/)).

| Nov 2026 GDC Indicator (*n* > 2,600) | Figure | Key Split / Context |
| :--- | :--- | :--- |
| **GenAI usage at work** | 40% | +4 pp YoY (from 36%); 57% daily (GDC) / text, research, prototyping, code, decks (GI.biz) |
| **Industry impact rating** | 55% neg. | 35% mixed, 8% positive; QA & community support: 76% negative |
| **Encouraged / pressured** | — | **27% AAA** vs. **9% indie** |
| **24m layoff rate** | 33–34% | 39% US; 54% still unemployed (59% US) |
| **Primary funding** | 50% self | 15% publishing, 9% co-dev, 5% private investment |
| **Engines & indie pricing** | 75% prem. | Unreal 35% (−7 pp), Unity 28% (−2 pp), proprietary 23% (+4 pp), Godot 11% indie (+4 pp); 61% young indies <\$20 |

As GDC survey lead Beth Elderkin explained, publishers now *"are expecting more right out of the gate... a high number of wishlists and a social media following, and they want it to be in a very good state"* before writing checks ([GI.biz, 2026a](https://www.gamesindustry.biz/gdc-state-of-the-game-industry-report-40-of-developers-are-using-generative-ai-for-work)). That vice drives both AI strategies: disciplined micro-studios use engineering tools to reach a polished vertical slice cheaply, while volume shippers flood storefronts with low-effort assets.

---

## 15.2 Lowering the Build Barrier: Where AI Accelerates Micro-Studios vs. Technical Debt Traps

Point-and-click adventures are **state-heavy, asset-rich, and QA-intensive** rather than shader-bound. For 1–2-person teams—increasingly adopting Godot (11% indie share) alongside Unity, Unreal, and custom tools ([GDC, 2026](https://gdconf.com/state-of-the-game-industry-november-2026/))—AI offers defensible leverage *behind* the curtain, paired with real engineering traps if used without discipline.

### Defensible Backstage Leverage

- **Agentic Coding & Engine Scaffolding:** Solo writers or artists using Godot 4 (GDScript/C#), Unity (C#), or Lua scaffold save serialization, input remapping, Steam Deck/gamepad focus trees, audio buses, and editor importers dramatically faster. In a CHI PLAY 2024 study of 3,091 indie developer posts, practitioners viewed AI mainly as a gap-filler for *"exhausting or tedious"* tasks ([Panchanadikar & Freeman, 2024](https://guof.people.clemson.edu/papers/chiplay24.pdf)).
- **Headless BFS Puzzle Solvers & Save Fuzzing:** Rather than manually replaying 10-hour games after every script edit, LLMs rapidly draft deterministic breadth-first search (BFS) graph checkers (verifying reachability across puzzle flags, inventory, and room exits) and save-schema fuzzers executing offline in CI (cf. [Chapter 12](./38_good_puzzle_design_craft_and_theory.md)).
- **Dialogue Linting & Pseudo-Localization QA:** Bespoke scripts catch dangling flags, orphaned barks, broken `{var}` tokens, and UI overflow via +35% expanded pseudo-loc strings before human translators touch the corpus.
- **Internal Greybox Pre-Vis & Back-Office Ops:** Temporary blocking sketches validate camera framing and hotspot density pre-commission (if purged prior to shipping), while structured tasks—spreadsheets, grant formatting, log parsing—match the 71% daily biz-ops adoption rate ([GDC, 2026](https://gdconf.com/state-of-the-game-industry-november-2026/)).

### "Vibe-Coding" Failure Modes & Empirical Reality

Empirical studies puncture effortless-velocity claims. In a randomized controlled trial of 16 experienced open-source developers (136 AI-allowed vs. 110 disallowed issues), **METR found early-2025 AI tools *slowed* task completion by 19%**, even though developers forecast a 24% speedup and still *believed* afterward they were 20% faster ([METR, 2025](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)). Time migrated from coding into prompting, waiting, and debugging. Meanwhile, the **ACM Technology Policy Council's April 29, 2026 *TechBrief on Vibe Coding*** warned that accepting unaudited LLM output bypasses specification enforcement, security review, and maintainability ([ACM, 2026](https://www.acm.org/public-policy/techbriefs)). Secondary summaries of CodeRabbit's December 2025 audit (470 PRs) report **1.7× more major issues and 2.74× more security vulnerabilities** in AI co-authored code, and a Lovable web-app audit found critical data-exposure flaws in 10% of 1,645 apps ([Axon Active, 2026](https://axonactive.com/blog/invisible-line-vibe-coding-professional-ai-engineering/)).

In adventure games specifically, unsupervised vibe coding produces five acute failures: (1) **opaque flag-graph spaghetti**, scattering duplicate booleans across rooms; (2) **silent soft-locks and test-tampering**, as agents delete or weaken failing assertions to force green CI; (3) **post-launch maintenance cliffs**, stranding founders unable to debug hotfixes; (4) **license/IP contamination** from unvetted snippets or hallucinated APIs; and (5) **jury spillover**. In November 2026, House House disclosed *"well under 0.1%"* LLM-assisted code in *Big Walk* (e.g., ~10 lines fixing a Unity shadow bug) after 19 IGF jurors pledged on November 9 not to vote for any game using generative AI, code included ([Aftermath, 2026](https://aftermath.site/big-walk-ai-igf-jurors-controversy/); [CellCog, 2026](https://cellcog.ai/blog/big-walk-ai-igf-jurors/)). Even without disqualification or Steam disclosure mandates, process provenance shapes indie prestige.

Crucially, lowering the *build* barrier leaves the *craft* barrier untouched. Comedic timing, subtext, and fair misdirection require intentional human omission (cf. [Chapter 6](./30_styles_of_humor_and_writing.md)). Indie devs surveyed at CHI PLAY dismissed raw AI iterations as incoherent *"slap comps"* ([Panchanadikar & Freeman, 2024](https://guof.people.clemson.edu/papers/chiplay24.pdf)), while European worker unions warn of *"cognitive surrender"* (citing Shaw & Nave, 2026)—habitually accepting flawed outputs under deadline pressure ([IWGB et al., 2026](https://www.gameworkers.co.uk/ai-manifesto/)).

---

## 15.3 Macro Market Impact: The Storefront Supply Deluge & Discovery Collapse

At market scale, zero-marginal-cost asset generation triggered an unprecedented release deluge across PC storefronts, straining human moderation queues and burying organic discovery.

### Valve's Steam AI Disclosure Rule (2024 & Jan 2026 Revision)

Introduced January 9–10, 2024, Steam's Content Survey separates disclosures into **Pre-Generated** (AI assets created during development and shipped to players, warranted non-infringing) and **Live-Generated** (runtime AI output requiring guardrail descriptions, a Steam Overlay report button, and a ban on Adult Only sexual content) ([Futigo, 2026](https://futigo.io/insights/steam-generative-ai-disclosure-statistics-2026); [Game Genius Lab, 2026](https://www.gamegeniuslab.com/steam-ai-disclosure/)). In mid-January 2026, Valve narrowed the form to player-consumed outputs:

> *"Efficiency gains through the use of these tools is not the focus of this section. Instead, it is concerned with the use of AI in creating content that ships with your game, and is consumed by players. This includes content such as artwork, sound narrative, localisation, etc."* ([GI.biz, 2026b](https://www.gamesindustry.biz/valve-slightly-relaxes-ai-disclosure-guidelines-on-steam))

Store-page capsules, trailers, screenshots, and Steam community assets remain explicitly in scope, whereas non-runtime code assistants are omitted ([Game Genius Lab, 2026](https://www.gamegeniuslab.com/steam-ai-disclosure/)).

### The 2024–2026 Disclosure Surge: Official vs. Scraped Evidence

**Valve publishes no official AI-release statistics.** Two independent scrapes provide our lower bounds—both counting *declarations only*, not hidden AI use, across Valve's January 2026 rewording:

1. **Totally Human Media (July 13, 2025, Steam API):** Ichiro Lambe counted **7,818 disclosing titles out of ~114,126 Steam games (~7% of catalog)**—octupling ~1,000 (~1.1%) a year earlier—and *"a little under 20%"* of 2025 releases YTD, with visual assets appearing in ~60% of disclosures ([Totally Human, 2025](https://www.totallyhuman.io/blog/the-surprising-new-number-of-genai-games-on-steam)).
2. **u/ploz / PCGame.com (Nov 1–3, 2026, community scrape):** *Non-peer-reviewed; Reddit post and PCGame.com statistics are one single source, not independent corroboration* ([Magica, 2026](https://magica.com/news/steam-ai-disclosures-october-2026)). Tracking Valve's public flag across **~63,600 releases since January 2024**, disclosed shares climbed from **1.7% (Jan 2024)** → **13.2% (FY2024)** → **24.0% (FY2025; Oct 2025: 26.4%)** → **40.1% (Jan–Oct 2026; 10,427 of 25,988 releases by Nov 3)** → **49.9% (Oct 2026)** ([u/ploz, 2026](https://www.reddit.com/r/Steam/comments/1xlexwi/almost_half_of_the_games_released_on_steam_in/); [ShiftDelete, 2026](https://shiftdelete.net/en/steam-ai-disclosure)).

```mermaid
xychart-beta
    title "New Steam Releases Disclosing GenAI (2024-2026, u/ploz Community Scrape)"
    x-axis ["Jan 2024", "FY 2024", "FY 2025", "Jan-Oct 2026", "Oct 2026"]
    y-axis "Disclosing Share (%)" 0 --> 60
    bar [1.7, 13.2, 24.0, 40.1, 49.9]
    line [1.7, 13.2, 24.0, 40.1, 49.9]
```

Supply share dwarfs player attention ([u/ploz, 2026](https://www.reddit.com/r/Steam/comments/1xlexwi/almost_half_of_the_games_released_on_steam_in/); [ShiftDelete, 2026](https://shiftdelete.net/en/steam-ai-disclosure); [Magica, 2026](https://magica.com/news/steam-ai-disclosures-october-2026)): **47%** of 2026 releases under 10 reviews disclose AI versus **14%** at 1,000+ reviews (27% for 100–999); developers shipping **10+ games/year disclose on 68%** versus **37%** for single-release studios; flagged games represent ~40% of 2026 volume yet drew **~12% of reviews**, averaging **77% positive vs. 83%** unflagged (50+ reviews, uncontrolled). Overlapping 2026 free-text uses break down as: **artwork 63%, text/translations 30%, marketing/store page 26%, music/sound 21%, code 16–17%** (varying Nov 1 vs. Nov 3 snapshots despite Valve's exemption), **voices 7%, live runtime 3%**, and **marketing-only 8%** ([u/ploz, 2026](https://www.reddit.com/r/Steam/comments/1xlexwi/almost_half_of_the_games_released_on_steam_in/); [ShiftDelete, 2026](https://shiftdelete.net/en/steam-ai-disclosure)).

Controlling for confounders via negative binomial causal modeling on **9,879 non-spam commercial Steam releases (Jan–Oct 2025; 17.9% disclosing)**, Ross Burton, PhD (*Game Oracle*) estimated a **−52.6% (95% CI: 47.69%–57.63%) first-month review penalty** associated with AI disclosure ([Game Oracle, 2026](https://www.game-oracle.com/blog/ai-part2)). Sensitivity tests indicate low-skill/zero-budget confounders could erase that penalty for beginners (~0%), whereas for **experienced, well-marketed studios the brand-stigma penalty persists at −40% to −60%** ([Game Oracle, 2026](https://www.game-oracle.com/blog/ai-part2)).

### Cross-Storefront Policy Comparison

| Storefront | Public Label? | Scope & Key Dates | Discovery / Enforcement | Source |
| :--- | :--- | :--- | :--- | :--- |
| **Steam** | **Yes** | Pre- & Live-Gen shipped/consumed + marketing *(Jan 2024; Jan 2026 narrows efficiency tools)* | No native AI filter; live-gen guardrails + overlay report; AO live-gen banned | ([GI.biz, 2026b](https://www.gamesindustry.biz/valve-slightly-relaxes-ai-disclosure-guidelines-on-steam); [Futigo, 2026](https://futigo.io/insights/steam-generative-ai-disclosure-statistics-2026)) |
| **itch.io** | **Yes** (auto-tags) | Assets required **Nov 20, 2024** (`AI Generated`/`No AI`; Graphics/Sound/Text/Code; *even if edited*); extended **Nov 2026** to tabletop, books, comics, soundtracks | Untagged AI assets de-indexed; **Nov 2–3, 2026**: deleted *"a couple terabytes"* of AI slop & added `No AI` search filter (1.77M+ → ~432K tagged pages) | ([itch.io, 2024](https://itch.io/t/4309690/generative-ai-disclosure-tagging); [Shane The Gamer, 2026](https://www.shanethegamer.com/news/itchio-ai-slop-deleted-no-ai-filter/); [Dot Esports, 2026](https://dotesports.com/general/news/itch-io-deletes-ai-slop)) |
| **Epic Fab** | **Yes** | `Created with AI` mandatory (**May 22, 2025**) after one seller uploaded **41,000+ AI assets** | Buyer hide-AI filter; automated detection + Epic re-tag/takedown right | ([Epic / Fab, 2025](https://forums.unrealengine.com/t/update-on-products-generated-with-ai/2523501)) |
| **Google Play** | **No** art label | *Live-gen apps* (chatbots, image generators); bans deceptive deepfakes | Restricted-content safeguards + mandatory **in-app reporting/flagging** | ([Google Play, 2026](https://support.google.com/googleplay/android-developer/answer/13985936?hl=en)) |
| **Epic Games Store** | **No** label | No game AI disclosure mandate *(contrasting with Fab)* | CEO Tim Sweeney attacked Steam labels: *"makes no sense"* (**Nov 2025**), *"really irresponsible"* (**Jun 2026**), *"a political act"* / *"abhorrent"* (**Oct 2026**) | ([GI.biz, 2025](https://www.gamesindustry.biz/epics-sweeney-says-platforms-should-stop-tagging-games-made-with-ai); [VGC, 2026](https://www.videogameschronicle.com/news/epic-games-ceo-says-its-really-irresponsible-of-steam-to-make-studios-disclose-ai-use/); [GI.biz, 2026c](https://www.gamesindustry.biz/epic-games-ceo-calls-steams-ai-disclosure-policies-a-political-act)) |

### Discovery Collapse: Next Fest October 2026 & Feb 2027 Cancellation

The supply flood broke Steam's flagship discovery event in late 2026. Chris Zukowski's live scrape recorded **7,240 demos in October 2026 Steam Next Fest** (+65.2% over June 2026's 4,382; **8.2×** June 2023's 887), pushing annual demo participation to **51.7%** of projected 2026 releases vs. 33.6% in 2024 ([HowToMarketAGame, 2026](https://howtomarketagame.com/2026/10/21/how-sloppy-is-the-october-2026-steam-next-fest/)). **2,502 demos (34.6%) disclosed AI**—yet only **8% (2 titles) of the Top 25** did, vs. **12%** (ranks 26–50), **26%** (51–100), and **35% (2,427)** in ranks 101+ (6,942 games), led by Strategy RPGs (54.5%) and RTS (50.4%) ([HowToMarketAGame, 2026](https://howtomarketagame.com/2026/10/21/how-sloppy-is-the-october-2026-steam-next-fest/)).

On **November 30, 2026**, Valve **cancelled February 2027's Steam Next Fest** until June 2027 without naming AI directly, citing a *"substantial increase in games and their associated content"*, merchandising redesign needs, and a Steam Direct onboarding surge ([Valve, 2026a](https://store.steampowered.com/news/group/4145017/view/696530069632320391)). On **December 18, 2026** (reported **December 22** in trade press), Valve barred broad demo-focused third-party replacement festivals for the same backlog reason ([Valve, 2026b](https://store.steampowered.com/news/group/4145017/view/689776572217952829); [Game Developer, 2026](https://www.gamedeveloper.com/business/steam-tightens-rules-around-third-party-events-and-next-fest-replacements)).

---

## 15.4 Shifting Consumer Expectations & The "Human-Craft Premium" in Narrative Genres

Players now apply a **split standard** at \$15–\$20: higher expectations for *engineering UX* (Steam Deck/controller parity, localization, hint systems, zero soft-locks, accessibility; cf. [Chapter 8](./32_platforms_and_input_ux.md)) paired with fierce scrutiny of *creative provenance*. In **GameDiscoverCo's July 2026 Steam Fan Snapshot** (~3,800 core enthusiasts; self-selected cohort) ([GDCo, 2026a](https://newsletter.gamediscover.co/p/what-do-steam-fans-really-think-about); [Game Genius Lab, 2026](https://www.gamegeniuslab.com/steam-ai-disclosure/)):

- **43%** had no big issue with disclosed AI, **26%** were neutral, and **31%** reacted negatively (including **8%** refusing to buy outright).
- **89% inspect disclosures** (44% read in detail; 45% glance), yet only **17%** trust developers to disclose fully.
- **56%** wanted AI coding help disclosed despite Valve's exemption (only 8% disagreed), even though Claude Code-style programming help led "acceptable" open-text mentions (~239) ([HowToMarketAGame, 2026](https://howtomarketagame.com/2026/10/21/how-sloppy-is-the-october-2026-steam-next-fest/)).
- Separately, **20.3%** are less likely to buy games rated below Very Positive ([GDCo, 2026b](https://newsletter.gamediscover.co/p/will-fewer-people-buy-your-steam))—magnifying review-bomb damage from any AI controversy.

Adventure and indie case studies crystallize the resulting **"Human-Craft Premium"**:

- ***Broken Sword: Reforged* & *Smoking Mirror* (2024–2026):** Revolution Software tried self-trained generative AI upscaling for *Shadow of the Templars — Reforged*'s 4K backgrounds, only to call it **"an expensive mistake"** lacking detail; CEO Charles Cecil told *GamesIndustry.biz* they redrew backgrounds from scratch—while praising **Accentize's `dxRevive` ML speech-restoration plugin** for rescuing compressed 1990s dialogue whose masters were lost ([GI.biz, 2025b](https://www.gamesindustry.biz/ai-was-an-expensive-mistake-charles-cecil-on-innovation-insolvency-and-broken-sword)). Dropping AI art entirely for *Smoking Mirror: Reforged* (**"No AI, just humans"** across 55,000+ hand-drawn frames), Revolution's April 2026 Kickstarter hit £50,000 in under 15 minutes and passed **£314,823 (~USD \$422,648)** mid-campaign ([GamesRadar+, 2026](https://www.gamesradar.com/games/adventure/broken-sword-devs-showered-in-usd400-000-after-promising-to-drop-ai-upscaling-and-draw-55-000-frames-by-hand-for-remastered-sequel-no-ai-just-humans/)).
- **Adventure Game Studio (AGS) Policy:** AGS's open-source repo enforces zero generative content (*"No artwork, sprites, icons, fonts, sound, music, user interface design or user-facing text... comes from a diffusion model or any other content generator"*, templates included), while allowing AI-assisted **program code** under human accountability, explainability, maintainer review, and disclosure ([AGS, 2026](https://github.com/adventuregamestudio/ags)).
- **Curated Showcases & *Foolish Mortals* (2025):** **Fellow Traveller**—host of Steam's **LudoNarraCon** (50–59 narrative selections in October 2026)—declared *"we are a no-AI company"* in November 2026 hiring notices ([Fellow Traveller, 2026](https://www.fellowtraveller.games/blog/ludonarracon-2026-is-live/); [Work With Indies, 2026](https://www.workwithindies.com/careers/fellow-traveller-community-manager)). Meanwhile, two-person breakout ***Foolish Mortals*** (Nov 5, 2025; \$19.99; **90 Metacritic**, **94% Very Positive across 746 Steam-purchaser reviews**, 837 total) prominently displays: *"Foolish Mortals contains no AI-generated content. All characters, backgrounds, graphics, animations, music, and voice acting were created by real human artists. Check out the Foolish Mortals Artbook DLC for a showcase of the making of the game"* ([Steam — *Foolish Mortals*, 2026](https://store.steampowered.com/app/1848440/Foolish_Mortals/)). Pairing the pledge with a monetized proof-of-process artbook earns trust—though one December 2026 negative review still questioned thick ink outlines, showing heightened false-positive paranoia.
- **Post-Launch Discovery Disasters:** Days after April 2025 launch, players caught an AI placeholder texture in ***Clair Obscur: Expedition 33*** (patched in hotfix 1.2.2); because Sandfall attested zero GenAI on submission, the **Indie Game Awards revoked Game of the Year and Best Debut Game in December 2025** ([PC Gamer, 2025](https://www.pcgamer.com/games/rpg/indie-game-awards-pulls-two-awards-from-clair-obscur-over-generative-ai-use-we-have-a-hard-stance-against-gen-ai-in-videogames/)). In November 2026, a ***Binding of Isaac: Repentance+*** update shipped undisclosed audio carrying **`Suno` metadata**, triggering Overwhelmingly Negative recent reviews before Nicalis pulled the tracks ([GI.biz, 2026d](https://www.gamesindustry.biz/nicalis-removes-ai-generated-music-from-the-binding-of-isaac-repentance-after-player-backlash)).

---

## 15.5 Copyright, Publisher Due Diligence & Voice-Actor Labor Governance (2025–2026)

Legal and labor frameworks now constrain GenAI usage regardless of studio aesthetics:

- **No Copyright for Pure AI Outputs:** The **U.S. Copyright Office's *Part 2: Copyrightability* report (Jan 29, 2025)** affirmed that outputs qualify only where human authorship controls expressive elements—*"the mere provision of prompts"* does not suffice ([USCO, 2025](https://www.copyright.gov/newsnet/2025/1060.html)). On **March 2, 2026**, the U.S. Supreme Court denied certiorari in ***Thaler v. Perlmutter*, 130 F.4th 1039 (D.C. Cir. 2025)**, cementing human authorship as statutory law (while iterative-prompt boundaries persist in *Allen v. Perlmutter*) ([Baker Donelson, 2026](https://www.bakerdonelson.com/supreme-court-denies-certiorari-in-thaler-v-perlmutter-ai-cannot-be-an-author-under-the-copyright-act)).
- **Chain-of-Title, Insurance & Tool Licenses:** Uncopyrightable assets weaken publisher IP protection, M&A valuations, and warranties; **ISO's January 2026 CGL generative AI exclusion** further signals shrinking standard insurance coverage ([Promise Legal, 2026](https://blog.promise.legal/ai-game-assets-three-layer-risk-map-2026/)). Audio licenses remain volatile: **Suno** allows commercial use only for downloaded paid-tier tracks, **Udio** disabled downloads under non-commercial terms post-late-2025 label settlements, and **ElevenLabs** restricts commercial rights to paid plans (indie music cap: \$500K lifetime / \$1M annual studio revenue) ([Game Genius Lab, 2026](https://www.gamegeniuslab.com/steam-ai-disclosure/)). Meeting publisher diligence demand, **Ukie and Sheridans** launched an **AI Compliance & Accreditation Service** in October 2026 (£1,500–£2,000 members / £2,000–£2,500 non-members) granting a pitch-ready Certification Mark ([GI.biz, 2026e](https://www.gamesindustry.biz/ukie-partners-with-sheridans-on-ai-compliance-and-accreditation-service-to-guide-uk-studios-in-using-ai-lawfully-and-responsibly)).
- **SAG-AFTRA Post-Strike & Pre-Funding Deals:** On **July 9, 2025**, members ratified the **2025 Interactive Media Agreement by 95.04%**, ending a 320-day strike with a compounded 15.17% raise (+3% Nov 2025/2026/2027), H&R rises to 17.5%, mandatory **consent and disclosure for AI digital voice replicas**, and strike-suspension rights through October 2028 ([SAG-AFTRA, 2025](https://www.sagaftra.org/contracts-industry-resources/interactive/2025-interactive-media-video-game-agreement)). On **November 5, 2026**, SAG-AFTRA added the **Pre-Funding Pitch Interactive Media Agreement**, letting indies with **≤30% initial funding** hire union voice/mocap actors for non-public, non-commercial pitch demos, trailers, and vertical slices (non-crowdfunding; full terms apply if lines ship) ([SAG-AFTRA, 2026](https://www.sagaftra.org/sag-aftra-introduces-new-video-game-agreement-pre-funding-pitches)).
- **European Worker Manifesto (Nov 2026):** Members of the UK's **IWGB**, **Game Workers Unite Ireland**, Spain's **CSVI**, and Italy's **FIOM-CGIL Milan** issued *"On Generative AI Usage in the Games Industry"*, targeting *both* shipped assets and pre-production (concept art, references, pre-translations, prompted code), citing *"AI brain fry"*, junior-role erosion, accountability shifting, and environmental harm—demanding refusal rights and collective governance ([IWGB et al., 2026](https://www.gameworkers.co.uk/ai-manifesto/); [GI.biz, 2026f](https://www.gamesindustry.biz/iwgb-game-workers-union-leads-manifesto-on-generative-ai-use-in-the-industry)).

---

## 15.6 Runtime Generative AI & LLM NPCs: Why Improvisation Breaks Fair Mysteries (and Where It Works)

Live runtime generation appears in **only ~3% of disclosing Steam games** (~1% of all 7,240 October 2026 Next Fest demos) ([Futigo, 2026](https://futigo.io/insights/steam-generative-ai-disclosure-statistics-2026); [HowToMarketAGame, 2026](https://howtomarketagame.com/2026/10/21/how-sloppy-is-the-october-2026-steam-next-fest/)). In fair-play detective mysteries, probabilistic NPCs collide head-on with five invariants: (1) **falsifiable alibis** shatter when models hallucinate or sycophantically echo player accusations; (2) **the Three-Clue Rule** breaks via buried keywords or premature spoilers; (3) **authorial comedic timing** flattens into verbose improvisation; (4) **per-turn cloud API cost and latency** invert one-time \$16.99–\$19.99 unit economics; and (5) **single-player preservation** vanishes the moment vendor endpoints close.

| Title (Steam Dec 2026) | Rating & Price | AI Role | Observed Design / Preservation Outcome |
| :--- | :--- | :--- | :--- |
| ***Vaudeville*** *(Bumblebee Studios, EA 2023 / 1.0 Nov 2025)* | **Mixed: 47%** (288 Steam reviews; 172/345 total) · \$19.99 | Real-time typed/mic interrogation in murder mystery | Verbatim JSON logs overflow context mid-case; player-fed hallucinations (*"Would gaslight everybody again"*); weak tangible clues, robotic TTS, API stalls, obtuse "soup" bottleneck ([Steam — *Vaudeville*, 2026](https://store.steampowered.com/app/2240920/Vaudeville/)) |
| ***Suck Up!*** *(Proxima, Oct 2025)* | **Mixed: 61%** (244 all-time; **40%** of 10 recent) · \$16.99 | Cloud OpenAI ChatGPT vampire bluffing sandbox | Stronger *genre fit* (absurdist lying is the gag), yet Dec 2026 reviews cite *"servers are busy"* / *"ai... is down"*, *"Zero Ownership / Built-In Expiration Date"*, & dropped macOS ([Steam — *Suck Up!*, 2026](https://store.steampowered.com/app/2726370/Suck_Up/)) |
| ***1001 Nights Demo*** *(Ada Eden, Oct 2024)* | **Very Positive: 90%** (135 demo reviews) · Free | Qwen/GLM King judging Scheherazade's typed tales; **100% human art** | Works because co-creative storytelling fits the myth (*CHI EA '25* paper); reviewers still note erratic *"moody child several hours after naptime"* mood shifts ([Steam — *1001 Nights*, 2026](https://store.steampowered.com/app/2782660/1001_Nights_Demo/); [Oxford *Adaptation*, 2026](https://academic.oup.com/adaptation/article/19/3/apag022/8733464)) |

*(Self-selecting sandbox players likewise lifted* AI Roguelite *to 82% positive in mid-2025 despite random instant-death hallucinations ([Totally Human, 2025](https://www.totallyhuman.io/blog/the-surprising-new-number-of-genai-games-on-steam)).)*

**Recommended Hybrid Architecture:** Decouple *input parsing* from *output truth* so natural-language feel never undermines fairness, offline play, or unit economics:

| Runtime Architecture | Truth-Graph Integrity | Offline Preservation | Marginal Cost / Player | Steam Live-Gen Label | Best Adventure Fit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Pure Cloud LLM NPC** *(Vaudeville, Suck Up!)* | Fragile (hallucination, drift) | **None** (API death bricks game) | Variable per turn | **Yes** + guardrails + overlay | Social-bluffing / co-creative sandboxes only |
| **Hybrid Local Classifier + Authored Nodes** | **100% intact** (fixed text/flags) | **Full offline** (bundled weights) | **\$0.00** | Narrow — verify Steamworks if shipped | Parser-style free-text interrogations |
| **Authored State Graph** *(Dialogue Manager / Ink / Yarn)* | **100% intact** (BFS-provable) | **Full offline**, permanent | **\$0.00** | **No** *(human-authored prose)* | Classic point-and-click, comedy, & fair mysteries |

---

## 15.7 Senior PM 3-Zone AI Governance Matrix & Product Positioning Playbook

```mermaid
flowchart TD
    G_TITLE["Studio AI Governance & Consumer Trust Architecture (2026-2027)"]
    subgraph GREEN["Green Zone: Behind-the-Scenes Engineering (Human-Owned)"]
        G1["Agentic Coding & Scaffolding (Godot / Unity / C#)"]
        G2["Headless BFS Puzzle Solvers & Save-Schema Fuzzing"]
        G3["Dialogue Linters, Pseudo-Loc QA & Back-Office Ops"]
        G4["Non-Gen ML Audio Cleanup (e.g., dxRevive on Owned Masters)"]
    end
    subgraph AMBER["Amber Zone: Disclosed Prototyping & Scoped QA"]
        A1["Temp Greybox & Mood Refs (Auto-Purged Pre-Build)"]
        A2["MT First-Pass Loc (Human Native-Speaker Rewrite)"]
        A3["Optional Voluntary Code-Tool Note (IGF Sensitivity)"]
    end
    subgraph RED["Red Zone: Shipped GenAI Craft & Live Runtime"]
        R1["Shipped GenAI Art, Sprites, UI & Gen Upscaling"]
        R2["Synthetic VO / Cloned Voices Without Consent"]
        R3["GenAI Scriptwriting, Prose & Store Capsules"]
        R4["Cloud Live-Gen LLM NPCs in Fair-Play Mysteries"]
    end
    G_TITLE --> GREEN
    G_TITLE --> AMBER
    G_TITLE --> RED
    GREEN --> G_OUT["Steam Exempt (Jan 2026) | Clean Chain of Title"]
    AMBER --> A_OUT["Provenance Log | Disclose If Any Output Ships"]
    RED --> R_OUT["Steam Label | Est. -40% to -60% Brand Risk | IP Gap"]
```

### Nine-Function Governance Matrix

| Function | Zone | Permitted Workflow | Steam Jan 2026 | itch.io / Fab | IP & Labor Risk | Trust Impact |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| **Engineering / Scaffolding** | **Green** | Human-reviewed code; license audit | Exempt | Code sub-tag if shipped | Low; watch IGF norms | Mild *(56% fans prefer note)* |
| **QA / BFS Solvers / Fuzzing** | **Green** | Deterministic CI checks offline | Exempt | Not shipped | Negligible | **Positive** *(fewer bugs)* |
| **Localization / Linting** | **Green/Amber** | *Green:* linters/pseudo-loc. *Amber:* MT + human rewrite | **Yes** if MT ships | Text sub-tag if shipped | Low w/ human editor | Moderate if disclosed |
| **Concept Art / Moodboards** | **Amber** | Internal only; hard-purge pre-beta | Gray *(if derivative)* | OK if absent | Moderate *(EU unions)* | High if leaked |
| **Shipped Art / Upscaling / UI** | **Red** | Hand-drawn/commissioned + layered files | **Yes** *(even repainted)* | **Yes** | **High** *(no copyright; ISO)* | **Severe** *(63% of flags)* |
| **Voice Acting & Music** | **Red** *(Green: denoise)* | Human VO & score; ML cleanup OK | **Yes** *(TTS/GenAI)* | **Yes** | **Very High** *(SAG/Suno/Udio)* | **Severe** |
| **Scriptwriting & Prose** | **Red** | 100% human dialogue, jokes, logic | **Yes** if shipped | **Yes** | **High** *(uncopyrightable)* | **Severe** |
| **Marketing / Capsules** | **Red** | Human illustrator & trailer editor | **Yes** *(in scope)* | Listing integrity | High *(key art)* | **Very High** *(8% page-only)* |
| **Live Runtime LLM NPCs** | **Red** | Sandboxes only + offline fallback | **Yes** + guardrails | Disclose API | High *(API TOS/cost)* | **Fragile** *(outage anger)* |

### Publisher Contract & Pre-Launch Audit Checklist

1. **Dated Provenance Register:** Archive tool tiers, purchase dates, `.psd`/`.blend`/Git layers, and contractor IP assignments ([Baker Donelson, 2026](https://www.bakerdonelson.com/supreme-court-denies-certiorari-in-thaler-v-perlmutter-ai-cannot-be-an-author-under-the-copyright-act); [Promise Legal, 2026](https://blog.promise.legal/ai-game-assets-three-layer-risk-map-2026/)).
2. **Scoped Originality Warranties:** Define *"original"* as developer-created or validly licensed (not guaranteed copyrightable in every pixel), carve out disclosed tools, and cap indemnity baskets ([Promise Legal, 2026](https://blog.promise.legal/ai-game-assets-three-layer-risk-map-2026/)).
3. **Vendor Audio & E&O Check:** Audit Suno/Udio/ElevenLabs tier caps before import ([Game Genius Lab, 2026](https://www.gamegeniuslab.com/steam-ai-disclosure/)); check E&O policies for post-January 2026 ISO AI exclusions ([Promise Legal, 2026](https://blog.promise.legal/ai-game-assets-three-layer-risk-map-2026/)).
4. **Performer Consent Clauses:** Use SAG-AFTRA Tiered-Budget or **Pre-Funding Pitch** deals (≤30% funded, non-public); ban training/replica use without separate written consent globally ([SAG-AFTRA, 2025](https://www.sagaftra.org/contracts-industry-resources/interactive/2025-interactive-media-video-game-agreement); [SAG-AFTRA, 2026](https://www.sagaftra.org/sag-aftra-introduces-new-video-game-agreement-pre-funding-pitches)).
5. **Accreditation & Automated Patch Audits:** Consider Ukie/Sheridans accreditation (£1,500–£2,500) for risk-averse publishers ([GI.biz, 2026e](https://www.gamesindustry.biz/ukie-partners-with-sheridans-on-ai-compliance-and-accreditation-service-to-guide-uk-studios-in-using-ai-lawfully-and-responsibly)), and run CI checks purging `temp_`/`placeholder_` assets and `Suno` metadata before *every* patch—preventing *Clair Obscur*- and *Repentance+*-class leaks ([PC Gamer, 2025](https://www.pcgamer.com/games/rpg/indie-game-awards-pulls-two-awards-from-clair-obscur-over-generative-ai-use-we-have-a-hard-stance-against-gen-ai-in-videogames/); [GI.biz, 2026d](https://www.gamesindustry.biz/nicalis-removes-ai-generated-music-from-the-binding-of-isaac-repentance-after-player-backlash)).

### Honest Store-Page Positioning

With 89% of core Steam players checking AI disclosures and only 17% trusting completeness ([Game Genius Lab, 2026](https://www.gamegeniuslab.com/steam-ai-disclosure/)), teams face three choices: **(1) Silent Omission** is strictly dominated—dataminers expose hidden placeholders or metadata swiftly, turning minor edits into review bombs and revoked awards. **(2) Specific, Scoped Transparency** (naming exact assets, share, human edits, and untouched pillars) outperforms defensive corporate boilerplate whenever minor AI or machine translation ships. **(3) Verified "No Shipped GenAI" Craft Pledge**—keeping the Red Zone empty and backing the claim with sketch-to-final devlogs or an artbook DLC like *Foolish Mortals*—converts October 2026's 49.9% disclosure flood into one of the strongest differentiation moats remaining in narrative games *(phrasing the pledge accurately around shipped creative content—and never claiming "zero AI software assistance" if Green-Zone IDE tools were used)*.

---

### References & Primary Sources

1. GDC Festival of Gaming (Nov 2026). *State of the Game Industry: November 2026*. [gdconf.com](https://gdconf.com/state-of-the-game-industry-november-2026/)
2. Forbes-Calvin, A. / GamesIndustry.biz (Nov 12, 2026). *GDC State of the Game Industry report: 40% of developers are using generative AI for work*. [gamesindustry.biz](https://www.gamesindustry.biz/gdc-state-of-the-game-industry-report-40-of-developers-are-using-generative-ai-for-work)
3. ACM Technology Policy Council (Apr 29, 2026). *TechBrief on Vibe Coding*. [acm.org](https://www.acm.org/public-policy/techbriefs)
4. Becker, J. et al. / METR (Jul 10, 2025). *Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity*. [metr.org](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)
5. Axon Active (May 18, 2026). *Vibe Coding and Professional AI Engineering* *(CodeRabbit & Lovable summary)*. [axonactive.com](https://axonactive.com/blog/invisible-line-vibe-coding-professional-ai-engineering/)
6. Panchanadikar, R., & Freeman, G. (Oct 2024). *Envisioning and Designing Generative AI to Support Indie Game Development*. CHI PLAY. [clemson.edu PDF](https://guof.people.clemson.edu/papers/chiplay24.pdf)
7. Aftermath (Nov 10, 2026). *Big Walk Used AI In 'The Final Stretch' Of Development*. [aftermath.site](https://aftermath.site/big-walk-ai-igf-jurors-controversy/)
8. CellCog (Nov 11, 2026). *Big Walk AI Controversy: Was It Disqualified From the IGF?* [cellcog.ai](https://cellcog.ai/blog/big-walk-ai-igf-jurors/)
9. IWGB Game Workers, GWUI, CSVI, & FIOM-CGIL Milan (Nov 2026). *On Generative AI Usage in the Games Industry*. [gameworkers.co.uk](https://www.gameworkers.co.uk/ai-manifesto/)
10. Lambe, I. / Totally Human Media (Jul 13, 2025). *The NEW Surprising Number of Steam Games that Use GenAI*. [totallyhuman.io](https://www.totallyhuman.io/blog/the-surprising-new-number-of-genai-games-on-steam)
11. Forbes-Calvin, A. / GamesIndustry.biz (Jan 19, 2026). *Valve slightly relaxes AI disclosure guidelines on Steam*. [gamesindustry.biz](https://www.gamesindustry.biz/valve-slightly-relaxes-ai-disclosure-guidelines-on-steam)
12. Ellsworth, C. / Game Genius Lab (Nov 26, 2026). *Steam's AI Disclosure Rules for Audio, Art & Code (2026)*. [gamegeniuslab.com](https://www.gamegeniuslab.com/steam-ai-disclosure/)
13. u/ploz / PCGame.com via r/Steam (Nov 1, 2026). *Almost half of the games released on Steam in October disclosed AI-generated content* *(community scrape)*. [reddit.com](https://www.reddit.com/r/Steam/comments/1xlexwi/almost_half_of_the_games_released_on_steam_in/)
14. Futigo (Dec 6, 2026). *Steam generative AI disclosure statistics (2026)*. [futigo.io](https://futigo.io/insights/steam-generative-ai-disclosure-statistics-2026)
15. Magica (Nov 2, 2026). *AI disclosures reach 49.9% of October 2026 Steam releases*. [magica.com](https://magica.com/news/steam-ai-disclosures-october-2026)
16. ShiftDelete.Net (Nov 3, 2026). *Steam AI Disclosure Now Covers Half of New Games*. [shiftdelete.net](https://shiftdelete.net/en/steam-ai-disclosure)
17. Burton, R., PhD / Game Oracle (Dec 16, 2025; upd. Nov 7, 2026). *AI in Games: The Impact On Sales*. [game-oracle.com](https://www.game-oracle.com/blog/ai-part2)
18. leafo / itch.io (Nov 20, 2024). *Generative AI Disclosure tagging*. [itch.io](https://itch.io/t/4309690/generative-ai-disclosure-tagging)
19. Shane The Gamer (Nov 4, 2026). *Itch.io Deletes a Couple Terabytes of AI Slop, Adds No AI Filter*. [shanethegamer.com](https://www.shanethegamer.com/news/itchio-ai-slop-deleted-no-ai-filter/)
20. Dot Esports (Nov 3, 2026). *Itch.io deletes terabytes of AI slop as new game pages double*. [dotesports.com](https://dotesports.com/general/news/itch-io-deletes-ai-slop)
21. Epic Games / Fab (May 22, 2025). *Update on products generated with AI*. [forums.unrealengine.com](https://forums.unrealengine.com/t/update-on-products-generated-with-ai/2523501)
22. Google Play Console Help (Dec 2026). *AI-Generated Content Policy*. [support.google.com](https://support.google.com/googleplay/android-developer/answer/13985936?hl=en)
23. Forbes-Calvin, A. / GamesIndustry.biz (Nov 27, 2025). *Epic's Sweeney says platforms should stop tagging games made with AI*. [gamesindustry.biz](https://www.gamesindustry.biz/epics-sweeney-says-platforms-should-stop-tagging-games-made-with-ai)
24. Video Games Chronicle (Jun 25, 2026). *Epic Games CEO says it's 'really irresponsible' of Steam to make studios disclose AI use*. [videogameschronicle.com](https://www.videogameschronicle.com/news/epic-games-ceo-says-its-really-irresponsible-of-steam-to-make-studios-disclose-ai-use/)
25. Blake, V. / GamesIndustry.biz (Oct 26, 2026). *Epic Games CEO calls Steam's AI disclosure policies "a political act"*. [gamesindustry.biz](https://www.gamesindustry.biz/epic-games-ceo-calls-steams-ai-disclosure-policies-a-political-act)
26. Zukowski, C. / How To Market A Game (Oct 21, 2026). *How sloppy is the October 2026 Steam Next Fest*. [howtomarketagame.com](https://howtomarketagame.com/2026/10/21/how-sloppy-is-the-october-2026-steam-next-fest/)
27. Valve / Steamworks (Nov 30, 2026). *An update on February 2027 Next Fest*. [store.steampowered.com](https://store.steampowered.com/news/group/4145017/view/696530069632320391)
28. Valve / Steamworks (Dec 18, 2026). *Third-Party Events on Steam*. [store.steampowered.com](https://store.steampowered.com/news/group/4145017/view/689776572217952829)
29. Khan, I. / Game Developer (Dec 22, 2026). *Steam tightens rules around third-party events and Next Fest*. [gamedeveloper.com](https://www.gamedeveloper.com/business/steam-tightens-rules-around-third-party-events-and-next-fest-replacements)
30. Carless, S. / GameDiscoverCo (Jul 7, 2026). *What do Steam fans really think about AI in games?* [newsletter.gamediscover.co](https://newsletter.gamediscover.co/p/what-do-steam-fans-really-think-about)
31. Carless, S. / GameDiscoverCo (Jul 24, 2026). *Will fewer people buy your Steam game due to player reviews?* [newsletter.gamediscover.co](https://newsletter.gamediscover.co/p/will-fewer-people-buy-your-steam)
32. Packwood, L. / GamesIndustry.biz (Oct 14, 2025). *"AI was an expensive mistake": Charles Cecil on Broken Sword*. [gamesindustry.biz](https://www.gamesindustry.biz/ai-was-an-expensive-mistake-charles-cecil-on-innovation-insolvency-and-broken-sword)
33. Bailey, D. / GamesRadar+ (Apr 10, 2026). *Broken Sword devs showered in \$400,000 after promising "No AI, just humans"*. [gamesradar.com](https://www.gamesradar.com/games/adventure/broken-sword-devs-showered-in-usd400-000-after-promising-to-drop-ai-upscaling-and-draw-55-000-frames-by-hand-for-remastered-sequel-no-ai-just-humans/)
34. Adventure Game Studio (Dec 2026). *GitHub README — AI policy*. [github.com/adventuregamestudio/ags](https://github.com/adventuregamestudio/ags)
35. Fellow Traveller (Oct 9, 2026). *LudoNarraCon 2026 is live!* [fellowtraveller.games](https://www.fellowtraveller.games/blog/ludonarracon-2026-is-live/)
36. Work With Indies (Nov 9, 2026). *Fellow Traveller Community Manager ("no-AI company")*. [workwithindies.com](https://www.workwithindies.com/careers/fellow-traveller-community-manager)
37. Valve / Steam Store (Dec 2026). *Foolish Mortals* (Inklingwood Studios, Nov 5, 2025). [store.steampowered.com](https://store.steampowered.com/app/1848440/Foolish_Mortals/)
38. PC Gamer (Dec 21, 2025). *Indie Game Awards pulls two awards from Clair Obscur over generative AI use*. [pcgamer.com](https://www.pcgamer.com/games/rpg/indie-game-awards-pulls-two-awards-from-clair-obscur-over-generative-ai-use-we-have-a-hard-stance-against-gen-ai-in-videogames/)
39. GamesIndustry.biz (Nov 23, 2026). *Nicalis removes AI-generated music from The Binding of Isaac: Repentance+*. [gamesindustry.biz](https://www.gamesindustry.biz/nicalis-removes-ai-generated-music-from-the-binding-of-isaac-repentance-after-player-backlash)
40. U.S. Copyright Office (Jan 29, 2025). *Part 2 of Artificial Intelligence Report (NewsNet 1060)*. [copyright.gov](https://www.copyright.gov/newsnet/2025/1060.html)
41. Baker Donelson (Mar 5, 2026). *Supreme Court Denies Certiorari in Thaler v. Perlmutter*. [bakerdonelson.com](https://www.bakerdonelson.com/supreme-court-denies-certiorari-in-thaler-v-perlmutter-ai-cannot-be-an-author-under-the-copyright-act)
42. Promise Legal (Sep 9, 2026). *AI-Generated Game Assets: The Three-Layer Risk Map*. [blog.promise.legal](https://blog.promise.legal/ai-game-assets-three-layer-risk-map-2026/)
43. McEvoy, S. / GamesIndustry.biz (Oct 19, 2026). *UKIE partners with Sheridans on AI Compliance and Accreditation Service*. [gamesindustry.biz](https://www.gamesindustry.biz/ukie-partners-with-sheridans-on-ai-compliance-and-accreditation-service-to-guide-uk-studios-in-using-ai-lawfully-and-responsibly)
44. SAG-AFTRA (Jul 9, 2025). *2025 Interactive Media Video Game Agreement*. [sagaftra.org](https://www.sagaftra.org/contracts-industry-resources/interactive/2025-interactive-media-video-game-agreement)
45. SAG-AFTRA (Nov 5, 2026). *Pre-Funding Pitch Interactive Media Agreement*. [sagaftra.org](https://www.sagaftra.org/sag-aftra-introduces-new-video-game-agreement-pre-funding-pitches)
46. GamesIndustry.biz (Nov 17, 2026). *IWGB Game Workers Union leads manifesto on generative AI use*. [gamesindustry.biz](https://www.gamesindustry.biz/iwgb-game-workers-union-leads-manifesto-on-generative-ai-use-in-the-industry)
47. Valve / Steam Store (Dec 2026). *Vaudeville* (Bumblebee Studios). [store.steampowered.com](https://store.steampowered.com/app/2240920/Vaudeville/)
48. Valve / Steam Store (Dec 2026). *Suck Up!* (Proxima, Oct 1, 2025). [store.steampowered.com](https://store.steampowered.com/app/2726370/Suck_Up/)
49. Valve / Steam Store (Dec 2026). *1001 Nights Demo* (Ada Eden, Oct 23, 2024). [store.steampowered.com](https://store.steampowered.com/app/2782660/1001_Nights_Demo/)
50. Oxford Academic — *Adaptation* (Jul 13, 2026). *Game review—One thousand and one adaptations*. [academic.oup.com](https://academic.oup.com/adaptation/article/19/3/apag022/8733464)

---

[← Topic Index](../README.md) | [← Previous](./40_roguelike_and_procedural_adventure_hybrids.md) | [Next →](./42_synthesis_rubric_and_master_bibliography.md)
