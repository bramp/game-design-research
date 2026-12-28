[← Topic Index](../README.md) | [← Previous](./11_self_publishing_vs_indie_publishers.md) | [Next →](./13_pricing_discounting_localization_and_platforms.md)

# Chapter 12: Anatomy of a Publishing Contract — Recoup Waterfalls, No-Recoup Alternatives, IP Retention & 12 Predatory Red Flags

> **Educational Disclaimer**: Nothing in this chapter constitutes legal advice or creates an attorney-client relationship. Publishing agreements govern years of intellectual property control, studio cash flow, and personal solvency across competing national jurisdictions. **Always retain an independent, specialized video game attorney**—not a generalist corporate lawyer and never counsel recommended solely by the publisher—before signing a term sheet, Letter of Intent (LOI), or long-form publishing agreement ([Odin Law & Media, 2026](https://odinlaw.com/who-we-work-with/video-game-developers/)).

Most indie founders negotiate the wrong line of a publishing contract. They obsess over the headline **post-recoup royalty split**—pushing a publisher from 50/50 to 60/40—while glossing over the definitions of *Net Revenue*, *Recoupable Expenses*, *Approval Standards*, *Right of First Refusal*, and *Term Auto-Renewal*. In practice, those buried paragraphs determine whether a team receives **\$18,000 or \$409,500** during the critical first year after launching a \$1 million gross game, and whether the studio still owns its sequel rights if the publisher stops answering emails.

Over the last six years, a transparency wave led by **Raw Fury** (2020), **Neon Doctrine** (2021), **Whitethorn Games** (2022), **Hooded Horse** (public no-recoup terms), **Indie Fund**, and **Outersloth** (full contract released March 2026) has replaced rumor with readable benchmarks. Combined with **Voyer Law's** empirical dataset of more than 100 indie publishing contracts signed between 2017 and 2025 (`Disclosed Actual` legal survey summary) ([GameDev Reports, 2025](https://gamedevreports.substack.com/p/voyer-law-publishing-agreements-in)), developers can now evaluate any term sheet against real market medians rather than guesswork.

---

## 12.1 Public Contract Benchmarks Side by Side

Before modeling individual clauses, anchor expectations against five publicly disclosed partner structures. Note the crucial economic distinction between **full-service funded publishing** (carrying 12–24 months of studio payroll risk), **recoup-only game funds** (cash without PR/QA/porting execution), and **no-recoup marketing-only publishing** (no development advance risk).

| Partner / Benchmark | Type | Recoup Mechanism & Markup | Post-Recoup Split (Dev / Pub) | Term & IP Ownership | Public Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Raw Fury** (public template) | Full-service publisher (advance + services) | **100% recoup** of dev funding **+ 15% markup**, plus external invoiced marketing/localization/porting/QA; internal staff hours excluded. | **50% / 50%** net revenue | Dev retains IP; ROFR on sequels/DLC (with 5% perpetual gross exit option if opting out). | [Raw Fury, 2020](https://rawfury.com/why-we-are-publishing-raw-furys-publishing-agreement/); [GamesIndustry.biz, 2021](https://www.gamesindustry.biz/a-closer-look-at-raw-furys-publisher-agreement); [Virtual Econ Cast, 2020](https://virtualeconcast.com/news/raw-fury-pulls-back-curtain-on-publishing-contracts/) |
| **Whitethorn Games** (public template) | Full-service indie publisher | Transparent recoup schedule disclosed alongside annual transparency breakdown; downloadable contract template. | Negotiated per tier (public transparency docs updated 2022+) | Dev-friendly transparency positioning; no hidden IP seizure. | [Whitethorn Transparency](https://whitethorngames.com/transparency); [GamesIndustry.biz, 2022](https://www.gamesindustry.biz/whitethorn-games-shares-updated-publishing-agreement-and-transparency-breakdown) |
| **Neon Doctrine** (public 2021 sample) | Full-service PC/Asia-focused publisher | **70% Pub / 30% Dev** split recoup; out-of-pocket marketing capped at pre-agreed budget. | **50%–70% Dev / 30%–50% Pub** | **3-year term** in public sample; dev keeps IP. | [GamesIndustry.biz, 2023](https://www.gamesindustry.biz/taiwanese-publisher-neon-doctrine-talks-community-collaboration-and-conflict); [Trapster, 2026](https://www.trapster.gg/blog/publisher-vs-self-publishing) |
| **Hooded Horse** (standard marketing/ops) | Genre-specialist strategy publisher | **None (0% recoup)** on standard marketing & distribution deals (developer self-/grant-funds production). | **65% Dev / 35% Pub**, fixed from dollar one | Dev retains IP; flat aligned incentives post-launch. | [Game Developer, 2024](https://www.gamedeveloper.com/business/hooded-horse-co-founder-says-publishers-should-ditch-horrible-recoup-clauses-to-help-devs) |
| **Outersloth** (public Mar 2026 contract) | Developer-run game fund (no PR/QA ops) | **50% / 50%** split during recoup of advance. | **85% Dev / 15% Outersloth** | **7 years post-release** (expires regardless of recoup); dev keeps IP. | [Innersloth, 2026](https://www.innersloth.com/the-outersloth-contract/); [Trapster, 2026](https://www.trapster.gg/blog/publisher-vs-self-publishing) |
| **Indie Fund** (public contract) | Developer investment syndicate | **100% recoup**, then **25%** rev share until **2× return** or **2 years** post-launch. | **100% Dev** once 2× hit or 24 mo expires | Hard 2-year cap; zero perpetual tail; dev keeps IP. | [Indie Fund — About, 2026](https://indie-fund.com/about) |
| **Voyer Law Market Dataset** (100+ deals, 2017–2025) | Empirical industry baseline | **93.9%** recoup advance from dev share; **48.4%** require full recoup before first dev dollar; **79.7%** milestone-based. | With advance: **58.2%** mean (**50%** median). No advance: **67.9%** mean (**70%** median). Console-only: **63.1%** mean. | **96.4%** dev keeps IP; **49.2%** auto-renew; **15%** perpetual/no end date; avg term ~6 yrs. | [GameDev Reports, 2025](https://gamedevreports.substack.com/p/voyer-law-publishing-agreements-in); [Trapster, 2026](https://www.trapster.gg/blog/publisher-vs-self-publishing) |

Two empirical surprises stand out from Voyer Law's sample. First, **losing IP ownership is *not* standard**: developers kept their IP in **96.4%** of advance-funded deals ([Trapster, 2026](https://www.trapster.gg/blog/publisher-vs-self-publishing)). Any indie publisher demanding full IP assignment for a sub-\$1 million advance is operating dramatically outside market norms. Second, **audit rights vanish when deals omit advances**: 83.3% of advance deals included audit rights, yet only **47.1%** of no-advance deals did ([Trapster, 2026](https://www.trapster.gg/blog/publisher-vs-self-publishing))—leaving self-funded developers blind to marketing chargebacks and platform reporting adjustments.

---

## 12.2 The Net-Revenue Waterfall: Where Gross Sales Disappear

Before a single dollar of recoup or royalty is calculated, revenue drops through a cascade of statutory, platform, and contractual deductions. In legal prose, confusing **Gross Revenue** (what players pay at checkout) with **Net Revenue** (the pool actually split between developer and publisher) creates disastrous financial miscalculations.

```mermaid
flowchart TD
    G["Gross Consumer Spend ($1.00)"] --> T["Minus VAT / GST / Sales Tax, Refunds & Chargebacks (~10% Illustrative)"]
    T --> AG["Adjusted Gross Store Receipts ($0.90)"]
    AG --> PF["Minus Platform Fee: Steam 30% / Console 30% / Epic 0%-12% ($0.27)"]
    PF --> NR["Net Distributable Revenue ($0.63 — Royalty Pool)"]
    NR --> EX{"Contractual Off-Top Deductions? (Watch Carefully!)"}
    EX -- "External Loc / QA / Porting / Paid Ads" --> REC["Recoup Pool (Dev Advance + Approved External Spend + Any Markup)"]
    EX -- "Predatory Trap: Internal Salaries / Travel / Overhead" --> BLEED["Inflated Recoup Trap! Delays Break-Even"]
    REC --> MODE{"Recoup Structure"}
    MODE -- "Hard 100% Recoup" --> A["0% Dev Until 100% Repaid, Then 60/40 or 50/50"]
    MODE -- "Soft Split Recoup" --> B["20%-30% Dev During Recoup, Then 60/40"]
    MODE -- "No-Recoup Share" --> C["Fixed 65/35 or 50/50 From Dollar One"]
    A --> LAG["Cash Timing Lag: 30-60d Storefront + 30-60d Publisher = 60-120 Days"]
    B --> LAG
    C --> LAG
```

### Critical Accounting Friction Points

1. **Deduction Order — "Off-the-Top" vs. "From Developer's Share"**: Suppose external marketing spend is \$100,000 and the split is 50/50. If the contract recoups marketing **off the top** from Net Revenue before splitting, both parties effectively share the risk (\$50K each out of foregone net revenue). If the contract recoups **exclusively from the developer's share** (`93.9%` of advances in Voyer Law's sample work this way for advances, per [Trapster, 2026](https://www.trapster.gg/blog/publisher-vs-self-publishing)), the publisher receives its split *plus* 100% repayment of the marketing spend from the developer's half—effectively doubling the time required for the developer to see post-launch income.
2. **Payment Latency (60–120 Days)**: As documented in legal reviews of Raw Fury's public contract, developers rarely see launch-day cash immediately ([Virtual Econ Cast, 2020](https://virtualeconcast.com/news/raw-fury-pulls-back-curtain-on-publishing-contracts/)). Valve pays ~30 days after month-end; publishers then reconcile regional VAT, FX, refunds, and quarterly accounting before wiring developer royalties—producing a **60-to-120-day cash lag** even on a smash hit. Teams must budget post-launch working capital accordingly.
3. **Internal Overhead & "Soft" Expense Padding**: Raw Fury explicitly excludes internal staff hours from recoupable budgets, charging *only externally invoiced third-party costs* ([Raw Fury, 2024](https://rawfury.com/how-to-pitch-to-raw-fury/); [GamesIndustry.biz, 2021](https://www.gamesindustry.biz/a-closer-look-at-raw-furys-publisher-agreement)). By contrast, loosely drafted contracts allow publishers to bill "marketing support," internal QA hours, PR retainers, GDC hotel rooms, booth travel, and "corporate overhead" into recoup with zero hard cap—turning a \$100K spend commitment into an un-auditable \$350K black hole.

---

## 12.3 Worked Numerical Comparison: Hard Recoup vs. Soft Recoup vs. No-Recoup (`Illustrative Model`)

To make the cash-flow mechanics unmistakable, consider a single realistic indie PC/console game funded with a **\$500,000 development advance** and **\$100,000 in approved external marketing spend** (**\$600,000 total publisher cash outlay**), tested across four gross consumer sales outcomes: **\$400,000 (modest miss)**, **\$1,000,000 (solid indie)**, **\$2,000,000 (strong hit)**, and **\$5,000,000 (breakout)**.

### Baseline Revenue Conversion Assumptions

Using a transparent 30% standard storefront fee after 10% blended VAT/refund/FX deductions (`0.90 × 0.70 = 0.63` of Gross Consumer Spend):

| Gross Consumer Spend | Less 10% VAT / Refunds / FX | Less 30% Storefront Fee | **Net Distributable Revenue** |
| :--- | :--- | :--- | :--- |
| **\$400,000** | -\$40,000 | -\$108,000 | **\$252,000** |
| **\$1,000,000** | -\$100,000 | -\$270,000 | **\$630,000** |
| **\$2,000,000** | -\$200,000 | -\$540,000 | **\$1,260,000** |
| **\$5,000,000** | -\$500,000 | -\$1,350,000 | **\$3,150,000** |

*Formula*:
$$\text{Net Revenue} = \text{Gross Spend} \times 0.90 \times 0.70 = 0.63 \times \text{Gross Spend}$$

### Four Deal Models Compared

- **Model A (Standard 100% Hard Recoup, then 60% Dev / 40% Pub)**: Publisher captures **100%** of Net Revenue until \$600,000 (\$500K advance + \$100K mktg) is recovered; thereafter **60% Dev / 40% Pub**.
- **Model A′ (Raw Fury Public Benchmark Calibration: +15% Markup, then 50% / 50%)**: Same \$500K advance **+ 15% markup (+\$75K)** + \$100K external marketing = **\$675,000** recoup at 100%, then **50% Dev / 50% Pub** ([GamesIndustry.biz, 2021](https://www.gamesindustry.biz/a-closer-look-at-raw-furys-publisher-agreement)). Note: publisher's actual cash outlay remains \$600K; the \$75K markup is a financing premium.
- **Model B (Soft / Split Recoup — 80% Pub / 20% Dev, then 60% / 40%)**: Developer immediately earns **20%** of Net Revenue from dollar one while the publisher collects **80%** until \$600,000 is recovered (which finishes at **\$750,000 Net Revenue**); thereafter **60% Dev / 40% Pub**.
- **Model C1 (Hooded Horse-Style No-Recoup Marketing-Only: 65% Dev / 35% Pub, \$0 Advance)**: Developer self-funds or grant-funds the \$500K production budget; publisher contributes \$100K marketing + full publishing ops at **65% Dev / 35% Pub, zero recoup** ([Game Developer, 2024](https://www.gamedeveloper.com/business/hooded-horse-co-founder-says-publishers-should-ditch-horrible-recoup-clauses-to-help-devs)).
- **Model C2 (Funded No-Recoup Alternative: 50% Dev / 50% Pub, \$500K Advance + \$100K Mktg)**: Hypothetical illustration of Hooded Horse CEO Tim Bender's contract-theory challenge—replacing 100% recoup with a higher flat split from dollar one so the *portfolio-bearing* publisher shoulders single-game downside while preserving post-launch studio cash flow ([Game Developer, 2024](https://www.gamedeveloper.com/business/hooded-horse-co-founder-says-publishers-should-ditch-horrible-recoup-clauses-to-help-devs)).

### Table 1: Developer **Post-Launch Royalties** (Operating Survival Cash Flow)

| Gross Sales (Net Revenue) | Model A: 100% Recoup → 60/40 | Model A′: +15% Markup → 50/50 | Model B: 80/20 Soft Recoup → 60/40 | Model C1: No-Recoup 65/35 (\$0 Adv.) | Model C2: No-Recoup 50/50 (\$500K Adv.) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **\$400K** (\$252K Net) | **\$0** *(Valley of Death)* | **\$0** *(Valley of Death)* | **\$50,400** | **\$163,800** | **\$126,000** |
| **\$1.0M** (\$630K Net) | **\$18,000** | **\$0** *(\$45K unrecouped!)* | **\$126,000** *(7× Model A!)* | **\$409,500** | **\$315,000** |
| **\$2.0M** (\$1,260K Net) | **\$396,000** | **\$292,500** | **\$456,000** | **\$819,000** | **\$630,000** |
| **\$5.0M** (\$3,150K Net) | **\$1,530,000** | **\$1,237,500** | **\$1,590,000** | **\$2,047,500** | **\$1,575,000** |

### Table 2: **Total Cash Position** (Developer incl. \$500K Advance / Publisher Net Gain or Loss vs. Outlay)

| Gross Sales (Net Revenue) | Model A (Dev / Pub Net) | Model A′ (Dev / Pub Net) | Model B (Dev / Pub Net) | Model C1, \$0 Adv. (Dev\* / Pub Net) | Model C2 (Dev / Pub Net) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **\$400K** (\$252K Net) | \$500,000 / -\$348,000 | \$500,000 / -\$348,000 | \$550,400 / -\$398,400 | \$163,800\* / -\$11,800 | \$626,000 / -\$474,000 |
| **\$1.0M** (\$630K Net) | \$518,000 / +\$12,000 | \$500,000 / +\$30,000 | \$626,000 / -\$96,000 | \$409,500\* / +\$120,500 | \$815,000 / -\$285,000 |
| **\$2.0M** (\$1,260K Net) | \$896,000 / +\$264,000 | \$792,500 / +\$367,500 | \$956,000 / +\$204,000 | \$819,000\* / +\$341,000 | \$1,130,000 / +\$30,000 |
| **\$5.0M** (\$3,150K Net) | \$2,030,000 / +\$1,020,000 | \$1,737,500 / +\$1,312,500 | \$2,090,000 / +\$960,000 | \$2,047,500\* / +\$1,002,500 | \$2,075,000 / +\$975,000 |

*\*In Model C1, the developer spent its own \$500K (or non-dilutive grants) to make the game, so Net Profit after dev cost is \$163.8K - \$500K = -\$336.2K at \$400K gross, -\$90.5K at \$1M gross, +\$319K at \$2M gross, and +\$1,547.5K at \$5M gross. If the \$500K came from a non-repayable grant (Chapter 11), the developer keeps the entire post-launch royalty column free and clear!*

```mermaid
xychart-beta
    title "Developer Post-Launch Royalties by Deal Model (USD Thousands, Illustrative Model)"
    x-axis ["$400K Gross", "$1M Gross", "$2M Gross", "$5M Gross"]
    y-axis "Post-Launch Dev Cash (USD K)" 0 --> 2200
    line [0, 18, 396, 1530]
    line [50.4, 126, 456, 1590]
    line [126, 315, 630, 1575]
    line [163.8, 409.5, 819, 2047.5]
```

*Series legend (bottom to top at \$1M Gross): Line 1 = Model A (100% Hard Recoup → 60/40); Line 2 = Model B (80/20 Soft Recoup → 60/40); Line 3 = Model C2 (No-Recoup 50/50, \$500K Advance); Line 4 (top) = Model C1 (No-Recoup 65/35, \$0 Advance / Self- or Grant-Funded).*

### Three Strategic Insights Hidden in That Table

1. **The "Zero Cash Flow Valley of Death" Is Fatal to Post-Launch Patches**: Under Model A and Model A′, a game that grosses a respectable **\$1,000,000** sends **\$0 to \$18,000** to the developer post-launch! Yet Steam's long-tail algorithm rewards studios that ship rapid bugfixes, balance updates, and DLC for 6–18 months after 1.0. As Hooded Horse co-founder Tim Bender—himself a former lawyer—argued to *Game Developer* in May 2024, hard recoup destroys both developer solvency and player outcomes because *"so many wonderful game projects that could have still done well after release were buried under a recoup term that wouldn't go away"* ([Game Developer, 2024](https://www.gamedeveloper.com/business/hooded-horse-co-founder-says-publishers-should-ditch-horrible-recoup-clauses-to-help-devs)).
2. **Soft Recoup Fixes Cash Flow at Minimal Portfolio Cost**: Moving from Model A (100% hard recoup) to Model B (80/20 soft recoup) puts **\$50,400** into the studio at \$400K gross and **\$126,000** (7× more!) at \$1M gross—buying crucial post-launch patching months—while shifting the publisher's \$5M-gross breakout profit by just **\$60,000** (\$960K vs. \$1,020K, less than 6%!).
3. **Why Bender's No-Recoup Math Works — And Where Publishers Push Back**: Look at Model C2 (50/50 no-recoup with \$500K advance) versus Model A (100% recoup → 60/40) at **\$5M gross**: the publisher makes **\$975K** net profit under C2 versus **\$1,020K** under Model A—almost identical upside!—while giving the studio **\$315K vs. \$18K** at \$1M gross. Why don't more publishers offer Model C2? Because on a **\$400K flop**, the publisher loses **\$474K** under C2 versus **\$348K** under A (+\$126K extra downside risk). For a *portfolio* publisher managing 15–30 bets, smoothing that risk across hits is rational; for a cash-strapped single-title label, hard recoup protects survival. Meanwhile, under **Model C1** (zero dev advance, \$100K marketing), the publisher's downside at \$400K gross is just **\$11,800**—making 65/35 no-recoup extraordinarily attractive for both sides whenever the studio can self- or grant-fund development!

---

## 12.4 Core Non-Financial Clauses That Define Control

Financial waterfalls only work if the underlying rights, duration, and exit clauses protect both parties when plans change.

### 1. IP Ownership, Exclusive Licenses & the Co-Ownership Trap
- **Developer-Owned IP + Narrow Exclusive License**: Standard indie norm (`96.4%` in Voyer Law's sample) ([Trapster, 2026](https://www.trapster.gg/blog/publisher-vs-self-publishing)). Grant an exclusive *publishing* license limited to **this specific game**, defined platforms/territories, and a defined term—**never** "the universe, characters, lore, and derivative works."
- **Why "50/50 Co-Ownership" Is a Trap**: At GDC 2023, game lawyer Kellen Voyer warned that under North American copyright law, **co-ownership of IP typically lets *either* joint owner independently exploit the IP**—meaning a publisher holding 50% IP ownership could potentially license merchandise, mobile spin-offs, or sequels without paying you (subject only to duty to account depending on jurisdiction) ([Trapster, 2026](https://www.trapster.gg/blog/publisher-vs-self-publishing)). Retain 100% sole IP ownership.

### 2. Sequels, DLC, Remakes & Spin-Offs (ROFN vs. ROFR vs. Matching Rights)
Publishers invest heavily to build an audience for *Game 1*, so wanting a seat at the table for *Game 2* is commercially understandable—**how** that clause is drafted makes all the difference ([Odin Law & Media, 2017](https://odinlaw.com/category/video-game-law/page/14/)):
- **ROFN (Right of First Negotiation)** — *Developer-Preferred*: Before pitching *Game 2* elsewhere, you talk exclusively with your publisher for 30–60 days. If you cannot agree on terms, you walk away free with zero lingering obligation.
- **ROFR (Right of First Refusal) & Last-Matching Rights** — *Proceed Carefully*: You must show your publisher any competing third-party term sheet, and they can **match** it to seize the sequel. Many rival publishers *refuse* to waste weeks bidding on a sequel knowing the incumbent publisher can snipe the deal at the finish line—chilling your market value! Always cap any ROFR/matching window (e.g., 30 days, expires 18–24 months post-launch, waived if Game 1 underperformed a revenue threshold). Notice Raw Fury's public template explicitly includes an exit valve allowing a developer to bypass its ROFR in exchange for a perpetual 5% gross royalty ([Virtual Econ Cast, 2020](https://virtualeconcast.com/news/raw-fury-pulls-back-curtain-on-publishing-contracts/))—a transparent clause to price carefully with your lawyer!
- **Paid vs. Unpaid DLC Obligations**: Specify *who funds* DLC, console ports, and post-launch updates. Never sign a clause obligating the developer to create "DLC and ongoing live-ops" at its own expense while the publisher collects 40%–50%.

### 3. Term Length, Auto-Renewal & Rights Reversion
In Voyer Law's 2017–2025 sample, **49.2% of contracts auto-renewed** and **15% had no end date at all** ([Trapster, 2026](https://www.trapster.gg/blog/publisher-vs-self-publishing)), with an average stated term around **6 years** ([GameDev Reports, 2025](https://gamedevreports.substack.com/p/voyer-law-publishing-agreements-in)). Compare that with **Indie Fund (2 years)**, **Neon Doctrine's sample (3 years)**, and **Outersloth (7 years hard cap)** ([Trapster, 2026](https://www.trapster.gg/blog/publisher-vs-self-publishing)).
- **Best Practice**: Negotiate a **fixed 5-to-7-year post-launch term** (counted from commercial 1.0 launch, *not* signing date), **no silent auto-renewal**, and an **active-exploitation reversion clause**: if annual gross revenue falls below a minimal floor (e.g., \$5,000/yr) or the game is delisted/unsupported for 90 days after notice, publishing rights and Steam App ID transfer back to the developer.
- **Change-of-Control / Insolvency Reversion**: After Humble Games' 2024 staff layoff and Ziff Davis's prolonged divestiture ([Game Developer, 2026](https://www.gamedeveloper.com/business/good-games-group-acquires-ziff-davis-publishing-business-to-launch-balor-games)), *explicitly negotiate* whether publishing rights revert if the publisher enters bankruptcy, ceases active publishing operations, lays off dedicated project staff without replacement, or is acquired by an unapproved entity.

### 4. Termination Rights, Kill Fees & Minimum Marketing Spend Covenants
- **Termination for Convenience (Developer Must Strike or Gate with Kill Fee!)**: If a publisher can cancel mid-production "at its sole convenience" because corporate strategy shifted, your studio faces instant payroll collapse. If unavoidable, require a **kill fee** (e.g., 2–3 months of studio burn rate + full un-repayable ownership of already-paid advances + immediate reversion of all rights/IP).
- **Termination for Breach**: Study Raw Fury's public breakdown carefully: if the developer breaches uncured after 30 days, advances become repayable or Raw Fury may hire another studio to finish; if *the publisher* breaches, all rights revert to the developer, with the publisher recouping paid advances only at 50% of gross ([Virtual Econ Cast, 2020](https://virtualeconcast.com/news/raw-fury-pulls-back-curtain-on-publishing-contracts/)). Check **asymmetry**: many bad contracts forgive publisher breach silently while punishing minor developer delays with immediate full advance clawbacks!
- **Minimum Marketing Spend Covenant**: Never sign a deal saying "Publisher shall use *commercially reasonable efforts* to market the Game." That phrase is legally toothless. Require a binding **minimum external marketing spend** (dollar floor), committed beat schedule (trailer, festival submission, Steam Next Fest, creator embargo), and remedies if the publisher fails to spend it.

### 5. Milestone Approvals & Subjective "Satisfactory" Rejections
With **79.7%–84%** of indie deals paying advances against milestones ([Game Growth Advisor, 2026](https://gamegrowthadvisor.com/blog/2026-11-12-game-publishing-advance-milestone-payments-explained-2026/)), a weaponized milestone clause lets a cash-strapped publisher freeze payroll legally:
- **Ban "Sole Discretion" / "Satisfactory" Standards**: Replace *"acceptable to Publisher in its sole discretion"* with *"objectively conforms in all material respects to the attached written Milestone Schedule, approval not to be unreasonably withheld, conditioned, or delayed."*
- **Deemed Approval Timer & Cure Process**: Require the publisher to deliver *specific, itemized written defects* within **10 business days**—otherwise the milestone is **deemed approved** and payable! Add a 15–30 day cure period for resubmission and **zero right to reject** features outside the written Milestone Schedule.

### 6. Audit Rights & Royalty Statements
Demand **quarterly itemized royalty statements** broken down by storefront, SKU, currency, gross units, refunds, taxes, platform fees, and *every single recoupable third-party invoice*. Include the right to audit books once per calendar year with an independent CPA; if underpayment exceeds **5%**, the publisher must reimburse full audit/legal costs plus statutory interest (matching Raw Fury's 5% threshold + 5% annual interest clause) ([Virtual Econ Cast, 2020](https://virtualeconcast.com/news/raw-fury-pulls-back-curtain-on-publishing-contracts/)).

### 7. Generative AI & Human-Craft Clauses (2025–2026 Contract Battleground)
By 2026, generative AI representations have become **boilerplate in Western game publishing agreements**. As video game attorneys reported to *PC Gamer* in August 2026, publishers now routinely insert **"no-AI" / human-craft warranties** declaring *"it's not worth the legal liability"* to publish unvetted AI-generated assets ([PC Gamer, 2026](https://www.pcgamer.com/gaming-industry/game-development/videogame-lawyer-says-its-become-just-boilerplate-this-year-to-include-no-ai-clauses-in-contracts-its-not-worth-the-legal-liability/)). Three converging legal and commercial pressures drive this clause:
1. **Copyrightability & Warranty Risk**: Jurisdictions including the U.S. restrict copyright protection for purely AI-generated output, threatening chain-of-title warranties required for licensing, ports, and merchandising, alongside Steam's mandatory AI-content disclosure policy ([Game Growth Advisor — Steam AI Disclosure 2026](https://gamegrowthadvisor.com/blog/2026-10-06-ai-generated-game-content-copyright-disclosure-risk-2026/)).
2. **Voice & Performer Digital-Replica Protections**: SAG-AFTRA's ratified **2025 Interactive Media Video Game Agreement** introduced consent and disclosure guardrails for AI digital replicas ([SAG-AFTRA, 2025](https://www.sagaftra.org/contracts-industry-resources/interactive/2025-interactive-media-video-game-agreement); [Davis+Gilbert LLP, 2025](https://www.dglaw.com/sag-aftras-new-video-game-agreement/)).
3. **Reciprocal Protection for Developers**: Developers must read AI clauses *both ways*! First, distinguish **code-completion/research tools** or **non-generative spellcheck/ML upscaling** from *shipped generative art, audio, or narrative assets* so an innocent IDE plugin cannot trigger a technical contract breach. Second, add a **reciprocal publisher covenant**: prohibit the publisher from feeding your game's art, scripts, code, or voice recordings into generative AI training datasets—or using AI-translated text for localization without your written consent (see Chapter 13 on player backlash!).

---

## 12.5 The 12 Predatory Publishing Contract Red Flags

If you encounter **two or more** of the clauses below in a draft agreement—and the publisher resists reasonable redlines—treat the offer as a walk-away signal ([Odin Law & Media, 2026](https://odinlaw.com/blog-post-game-publishing-agreement-templates/); [Trapster, 2026](https://www.trapster.gg/blog/publisher-vs-self-publishing); [Game Developer, 2024](https://www.gamedeveloper.com/business/hooded-horse-co-founder-says-publishers-should-ditch-horrible-recoup-clauses-to-help-devs)).

1. **IP Assignment or 50/50 Co-Ownership**: Transferring permanent ownership (or joint ownership) of your title, characters, code, or brand in exchange for a limited-scope advance. *(Market norm: 96.4% of devs keep IP.)*
2. **Cross-Collateralization Across Multiple Titles**: Tying *Game 2*'s royalties to pay off *Game 1*'s unrecouped balance (or vice versa). One commercial miss should never trap your next studio project in debt forever.
3. **Perpetual Term with Silent Auto-Renewal & No Reversion**: Granting publishing rights "in perpetuity throughout the universe" (or 10+ year auto-renewing terms) with zero minimum-revenue escape hatch if the publisher stops promoting the game.
4. **Uncapped Internal Overhead & Salary Padding in Recoup**: Charging the publisher's internal staff salaries, executive travel, office rent, or undefined "general marketing overhead" against your recoup balance instead of pre-approved, capped, third-party external invoices.
5. **"Net Revenue" Defined Without Transparent Caps or Platform-Fee Protection**: Permitting double-dipping—such as deducting a flat "distribution/admin fee" (10%–20%) *on top* of Steam's 30% platform cut, or deducting *gross* refunds and unitemized reserves indefinitely.
6. **100% Hard Recoup *Plus* Aggressive Hidden Markups & Interest**: Combining 0% post-launch cash flow with punitive 25%–50%+ financing markups, compounding interest on advances, *and* post-recoup splits below 50% for the developer.
7. **Unrestricted Termination for Convenience (No Kill Fee)**: Allowing the publisher to cancel the contract mid-development for strategic reasons, halt payroll, retain liens on your game, or demand partial repayment of spent advances.
8. **Subjective "Sole Discretion" Milestone Rejection (No Deemed Approval)**: Paying 80%+ of your advance on milestones that the publisher can reject indefinitely without written objective criteria or a 10-business-day response clock.
9. **Broad Sequel/Spin-Off/Transmedia Lock-In (Uncapped Matching Rights)**: Locking up all future studio games, DLC, tabletop adaptations, film/TV rights, or non-competing prototypes under perpetual ROFR or full-match clauses—even if *Game 1* flops.
10. **Zero Minimum Marketing Spend Covenant**: Promising vague *"commercially reasonable efforts"* to market your title without committing a binding dollar floor, trailer/PR deliverables, or consequence if the publisher shelves your game.
11. **Missing, Restricted, or Unenforceable Audit Rights**: Omitting annual CPA audit rights, limiting audits to *only* a summary spreadsheet, forcing the dev to bear costs even when massive underpayment is proven, or capping error claims at 6 months.
12. **Asymmetric Liability, Unbounded AI Training Rights, or Pressure-Cooker Deadlines**: Requiring developers to give unlimited personal guarantees/indemnities, permitting the publisher to train AI on studio assets (or ship raw machine-translated localization), locking the **Steam App ID** irreversibly under the publisher's sole account without reversion escrow, or imposing an "exploding 48-hour take-it-or-leave-it" signing deadline.

---

## 12.6 Pre-Signing Checklist: 12 Questions to Ask Your Video Game Lawyer

Before paying your attorney to draft redlines (budget roughly **\$3,000–\$10,000+ USD** for full term-sheet and long-form review—never skip this to "save money" on a \$500,000 deal!), send them this briefing sheet alongside the publisher's **Word `.docx` draft** (never accept a locked PDF for redlining):

1. **Entity & Tax Withholding**: Is our studio structured cleanly (LLC/Ltd/GmbH) to avoid double withholding tax across the publisher's country, U.S. treaty rates, and Steam payouts?
2. **Grant of Rights Boundary**: Does the exclusive license cover *only* the specified title on specified platforms for a fixed 5–7 year term—with zero capture of characters, universe, engine, or unrelated tools?
3. **Steam App ID & Store Page Control**: Whose Steamworks account holds the game, and is there a binding contractual obligation + Valve transfer mechanism to revert the Steam App ID and community reviews upon expiration or publisher insolvency?
4. **Recoup Auditability**: What exact line items enter the recoup pool? Is there a hard dollar cap per category (dev, external mktg, loc, QA, porting), explicit exclusion of internal salaries, and zero cross-collateralization?
5. **Post-Launch Cash Flow Modeling**: Using realistic pessimistic/base/upside sales cases, when does the developer see its *first* post-launch royalty dollar, and can we convert 100% hard recoup to an **80/20 soft recoup** (or no-recoup split if self-funded)?
6. **Advance Repayment & Failure Scenario**: If the game finishes faithfully, ships, and loses money (as most games do), is the unrecouped advance **100% non-recourse** (i.e., we owe **\$0** back)?
7. **Milestone Mechanics**: Are acceptance criteria objectively measurable against the Schedule, with a 10-business-day deemed-approval timer, itemized cure process, and no withholding for non-material bugs?
8. **Marketing & Localization Commitments**: Is there a binding external marketing floor, localized language list, and human-localization quality standard (no unapproved raw AI translation)?
9. **Termination, Insolvency & Change of Control**: What happens if the publisher is sold, fires our producer (like Humble Games 2024 or Annapurna 2024), or terminates for convenience? Are advances non-refundable and rights immediately reverted?
10. **Sequel & DLC Freedom**: Are sequel obligations capped at a time-limited **ROFN** (not a perpetual ROFR/matching right), and is any publisher-requested DLC funded strictly by a separate signed addendum?
11. **AI Representations (Two-Way)**: Does the anti-AI clause accurately distinguish code-assist/productivity tools from shipped generative assets, *and* forbid the publisher from training AI models on our source code, art, or audio?
12. **Governing Law & Dispute Resolution**: Which country's law governs the contract, and can a small indie realistically afford to litigate or arbitrate in that venue if royalties stop arriving? *(Tip: watch out for arbitration clauses in expensive foreign capitals that price small studios out of enforcement!)*

Once the contract protects your downside and preserves your post-launch cash flow, commercial success shifts to **how you price, discount, bundle, localize, and distribute the game** across Steam, consoles, mobile, and subscriptions—the focus of **Chapter 13**.

---

## Key Takeaways

- **Headline split ≠ real cash flow**: In Voyer Law's 100+ deal dataset (2017–2025), 93.9% of advances recoup from developer share and 48.4% require 100% full recoup first—creating a "zero cash flow valley of death" where a \$1M gross game under a \$600K recoup pool pays the developer just \$18K (or \$0 under a 15% markup) post-launch.
- **Soft recoup and no-recoup models align incentives**: Shifting from 100% hard recoup to 80/20 soft recoup delivers 7× more post-launch survival cash at \$1M gross (\$126K vs. \$18K) while costing the publisher under 6% of profit on a \$5M breakout. No-recoup 65/35 marketing-only deals (Hooded Horse) excel whenever studios self- or grant-fund development.
- **IP retention is the overwhelming norm**: 96.4% of advance-funded deals leave IP with the developer; reject IP assignment, 50/50 co-ownership, and cross-collateralization.
- **Protect against counterparty & AI risks**: Modern 2026 redlines *must* include change-of-control/insolvency reversion, objective milestone approval with deemed-approval timers, binding minimum marketing spend, annual CPA audit rights with 5% fee-shifting, and *two-way* generative AI warranties.
- **Hire specialized counsel before signing anything**: Spending \$3K–\$10K on an experienced video game lawyer routinely saves hundreds of thousands in hidden recoup bloat or lost sequel rights.

---

## References

1. Odin Law & Media (2026). *Video Game Lawyer — Developers*. https://odinlaw.com/who-we-work-with/video-game-developers/
2. Odin Law & Media (2026). *Game Publishing Agreement Templates: Faster Deals*. https://odinlaw.com/blog-post-game-publishing-agreement-templates/
3. Odin Law & Media (2017). *Video Game Law Archives — Sequels, DLC & Expansions*. https://odinlaw.com/category/video-game-law/page/14/
4. GameDev Reports (2025). *Voyer Law: Publishing Agreements in 2025*. https://gamedevreports.substack.com/p/voyer-law-publishing-agreements-in
5. Trapster (2026). *Publisher vs Self-Publishing Your Indie Game: Real Deal Terms*. https://www.trapster.gg/blog/publisher-vs-self-publishing
6. Raw Fury (2020). *Why we are publishing Raw Fury's publishing agreement*. https://rawfury.com/why-we-are-publishing-raw-furys-publishing-agreement/
7. Raw Fury (2024). *How to Pitch to Raw Fury*. https://rawfury.com/how-to-pitch-to-raw-fury/
8. GamesIndustry.biz (2021). *A closer look at Raw Fury's publishing contract*. https://www.gamesindustry.biz/a-closer-look-at-raw-furys-publisher-agreement
9. Virtual Econ Cast (2020). *Raw Fury Pulls Back Curtain on Publishing Contracts*. https://virtualeconcast.com/news/raw-fury-pulls-back-curtain-on-publishing-contracts/
10. Whitethorn Games (2026). *Transparency & Public Publishing Agreement Template*. https://whitethorngames.com/transparency
11. GamesIndustry.biz (2022). *Whitethorn Games shares updated publishing agreement and transparency breakdown*. https://www.gamesindustry.biz/whitethorn-games-shares-updated-publishing-agreement-and-transparency-breakdown
12. GamesIndustry.biz (2023). *Taiwanese publisher Neon Doctrine talks community, collaboration and conflict*. https://www.gamesindustry.biz/taiwanese-publisher-neon-doctrine-talks-community-collaboration-and-conflict
13. Game Developer (2024). *Hooded Horse co-founder says publishers should ditch 'horrible' recoup clauses to help devs*. https://www.gamedeveloper.com/business/hooded-horse-co-founder-says-publishers-should-ditch-horrible-recoup-clauses-to-help-devs
14. Innersloth (2026). *The Outersloth Contract*. https://www.innersloth.com/the-outersloth-contract/
15. Indie Fund (2026). *About Indie Fund*. https://indie-fund.com/about
16. Game Growth Advisor (2026). *Game Publishing Advance: Milestones, Slips and Cash Flow*. https://gamegrowthadvisor.com/blog/2026-11-12-game-publishing-advance-milestone-payments-explained-2026/
17. Game Developer (2026). *Good Games Group acquires Ziff Davis' publishing business to launch Balor Games*. https://www.gamedeveloper.com/business/good-games-group-acquires-ziff-davis-publishing-business-to-launch-balor-games
18. PC Gamer (2026). *Videogame lawyer says it's become 'just boilerplate' this year to include no-AI clauses in contracts*. https://www.pcgamer.com/gaming-industry/game-development/videogame-lawyer-says-its-become-just-boilerplate-this-year-to-include-no-ai-clauses-in-contracts-its-not-worth-the-legal-liability/
19. Game Growth Advisor (2026). *Steam AI Disclosure Policy 2026: AI Game Content Copyright*. https://gamegrowthadvisor.com/blog/2026-10-06-ai-generated-game-content-copyright-disclosure-risk-2026/
20. SAG-AFTRA (2025). *2025 Interactive Media Video Game Agreement*. https://www.sagaftra.org/contracts-industry-resources/interactive/2025-interactive-media-video-game-agreement
21. Davis+Gilbert LLP (2025). *SAG-AFTRA's New Video Game Agreement*. https://www.dglaw.com/sag-aftras-new-video-game-agreement/

---

[← Topic Index](../README.md) | [← Previous](./11_self_publishing_vs_indie_publishers.md) | [Next →](./13_pricing_discounting_localization_and_platforms.md)
