[← Topic Index](../README.md) | [← Previous](./23_menace.md) | [Next →](./25_action_economies_turn_structures_and_alpha_strike_control.md)

# Chapter 4: RNG vs. Determinism, Hit-Chance Psychology ("The 95% Miss") & Telegraphed Intent Architecture

> **Core Thesis:** A turn-based tactics game does not primarily sell arithmetic—it sells *perceived fairness under lethal risk*. Because human decision makers systematically violate expected-utility theory by underweighting near-certainty, overweighting rare catastrophes, and encoding stinging losses far more vividly than routine successes, a strictly honest `1d100` roll reliably feels rigged to mainstream audiences. Over nearly four decades, designers have engineered four distinct responses to this psychological gap: **deceptive smoothing** (*Fire Emblem* 2RN/Hybrid curves, *XCOM* hidden aim-assist), **radical transparency and asymmetric crits** (*Battle Brothers*, *MENACE* 2026), **physicalized or obscured odds** (*Phoenix Point*, *Jagged Alliance 3*), and **stochastic relocation** (*Into the Breach*, *Tactical Breach Wizards*, *Marvel's Midnight Suns*, *Fights in Tight Spaces*), which eliminate roll-to-hit failure entirely and move variance into enemy spawning, intent generation, or card draws.

---

## 1. Executive Summary: Why "Honest Math" Loses Arguments on Steam Forums

No single UI number in strategy games generates more folklore, review bombing, or design folklore than a displayed `95%` hit chance followed by a crisp "MISS." Across *XCOM: Enemy Unknown* (2012), *XCOM 2* (2016), *Battle Brothers* (2017), and *Fire Emblem: Fortune's Weave* (2026), players routinely flood community forums swearing that the random number generator is sabotaging them—often in the very games whose code secretly *cheats in their favor* ([Game Developer, 2016](https://www.gamedeveloper.com/design/jake-solomon-explains-the-careful-use-of-randomness-in-i-xcom-2-i-); [Reddit r/FE_Fortunes_Weave, 2026](https://www.reddit.com/r/FE_Fortunes_Weave/comments/1xdolwo/definitely_something_is_wrong_with_hit_rates/)).

For a Senior Product Manager scoping a squad tactics product in 2026, outcome resolution is not a balance knob left to beta tuning. It is a **positioning, audience-retention, and production-scope commitment**:

- **Cognitive Reality:** Under Kahneman and Tversky's prospect theory (1979), a `5%` miss probability feels far worse than a `95%` hit feels good, creating an asymmetric emotional tax on every tactical campaign ([MIT / Econometrica PDF, 1979](https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Behavioral_Decision_Theory/Kahneman_Tversky_1979_Prospect_theory.pdf); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Prospect_theory)).
- **Four Architectural Camps:** Studios can (a) **bend the curve** silently (2RN, Hybrid RN, miss-streak pity timers), (b) **show raw dice** and teach risk mitigation through log transparency or asymmetric critical-hit rules, (c) **simulate physics or hide percentages** to replace discrete lottery frustration with spatial intuition, or (d) **abolish hit rolls** altogether through telegraphed intent and guaranteed displacement.
- **Commercial Impact:** Moving from raw RNG to deterministic intent dramatically expands addressable audience among puzzle, roguelite, and deckbuilder players (**Profiles A, B, and C**), whereas preserving raw, brutal probability (*Battle Brothers*, *Xenonauts 2*, *Jagged Alliance 2*) anchors durable "Ironman war-story" communities and streamer virality (**Profiles D and E**).

As *XCOM 2* lead designer Jake Solomon put it to *Game Developer*, *"Accounting for player emotion is as much the job of a game designer as building a system of mechanics"* ([Game Developer, 2016](https://www.gamedeveloper.com/design/jake-solomon-explains-the-careful-use-of-randomness-in-i-xcom-2-i-)).

---

## 2. Behavioral Economics of "That's XCOM, Baby!"

### 2.1 Prospect Theory, the Certainty Effect & Asymmetric Loss Aversion

Standard expected-utility theory assumes a rational commander evaluates a `90%` shot at `10` damage as worth `9.0` expected damage, indifferent in expectation to a `100%` shot at `9` damage. Daniel Kahneman and Amos Tversky's landmark 1979 *Econometrica* paper refuted that assumption experimentally, replacing linear utility and objective probability with **reference-dependent value** and **non-linear decision weights** ([MIT / Econometrica PDF, 1979](https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Behavioral_Decision_Theory/Kahneman_Tversky_1979_Prospect_theory.pdf); [EconLearn, 2026](https://www.econlearn.org/blog/prospect-theory-and-loss-aversion-explained)).

Four empirical biases collide simultaneously when a squad tactics player clicks **FIRE**:

1. **The Certainty Effect:** Humans disproportionately value guaranteed outcomes over merely probable ones. Moving a shot from `90%` to `100%` feels psychologically far larger than moving it from `50%` to `60%`—and conversely, falling short of certainty by `5%` transforms a routine tactical step into an anxiety spike ([Jason Collins Blog, 2025](https://cfdm.jasoncollins.blog/prospect-theory); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Prospect_theory)).
2. **The Possibility Effect (Low-Probability Overweighting):** At the opposite extreme, players inflate small non-zero threats (`1%–10%`) relative to `0%`. An enemy Sectoid taking a `6%` desperate pistol shot behind full cover induces outsized dread precisely because a catastrophic critical hit remains *possible*.
3. **Loss Aversion ($\lambda \approx 2.0\text{–}2.25$):** In empirical estimates synthesized around cumulative prospect theory, losses hurt roughly **2× to 2.25×** as intensely as equal-magnitude gains satisfy ([EconLearn, 2026](https://www.econlearn.org/blog/prospect-theory-and-loss-aversion-explained)). In a permadeath tactics game, the "reference point" is not *mission victory*; it is *all four soldiers alive and healthy after clearing this pod*. When a `95%` finishing shot misses, the enemy lives, flanks a Sergeant, and kills them—inflicting a **compounded campaign loss** rather than a mere missed turn.
4. **Availability Heuristic & Compound Failure Blindness:** A player who fires twenty `90%` shots during a 45-minute mission should expect **two misses** on average, and over ten missions (200 shots) will routinely witness streaks of two or even three consecutive misses. Yet the nineteen routine hits blur into background noise while the single `95%` whiff that wiped a Veteran is replayed mentally—and clipped on Twitch—forever. Worse, players fail to compound sequential probabilities intuitively: two `85%` shots and a `70%` finishing shot yield a `0.85 × 0.85 × 0.70 = 50.6%` probability that *all three connect*, meaning nearly half the time the "solid plan" breaks down ([Reddit r/XCOM2, 2016](https://www.reddit.com/r/XCOM2/comments/452yeb/some_useful_maths_for_xcom_2/)).

![XCOM: Enemy Unknown night urban aiming screen showing a Sectoid aiming its plasma pistol at a Chryssalid with 100% to hit and 0% critical displayed above the action bar, Mind Controller status on the left, and a police car and bus in the background](../screenshots/xcom_enemy_unknown_03.jpg)
*Figure 4.1: **XCOM: Enemy Unknown** (Firaxis Games, 2012) distills probability resolution into a minimal, high-emotion telemetry bar: **`100% to hit`**, **`0% critical`**, and **`Does up to 4 damage`** (`Fire (Sectoid Plasma Pistol)`). Stripping away modifier clutter heightens clarity—but also focuses all player emotion onto a single headline percentage when that number drops from `100%` to `85%` or `95%`.*

### 2.2 The Expectation–Design Mismatch

Jake Solomon summarized the UI trap crisply: *"If you see an 85 percent chance to hit, you're not looking at that as a 15 percent chance of missing... Instead, you see an 85 percent chance, and you think, 'That's close to a hundred; that basically should not miss'"* ([Game Developer, 2016](https://www.gamedeveloper.com/design/jake-solomon-explains-the-careful-use-of-randomness-in-i-xcom-2-i-)). Crucially, a `95%` ceiling *also* teaches veterans a counter-intuitive discipline: if a turn plan collapses when one `95%` shot misses, the plan was flawed—true mastery relies on **guaranteed damage** (grenades, Combat Protocol, flanking backup actions) and **defensive contingency** ([Reddit r/JaggedAlliance, 2023](https://www.reddit.com/r/JaggedAlliance/comments/168jys4/i_want_to_buy_jagged_alliance_3_but_it_depends_on/)). The design crisis occurs when games **show exact percentages** while **denying players reliable zero-RNG backups** early in the campaign, forcing newcomers onto the mercy of binary dice rolls before their toolkit matures.

Note a subtle distinction between *displayed probability* and *outcome severity*. A `95%` miss in *Final Fantasy Tactics* merely forces a follow-up swing next CT tick; a `95%` miss in *XCOM: Enemy Unknown* or *Fire Emblem* can permanently erase a 15-hour character investment. High **variance × high lethality** produces the exact "That's XCOM, baby!" volatility—unforgettable for Ironman stories, toxic for casual retention without a cushion.

---

## 3. Deceptive Smoothing: *Fire Emblem* 2RN, Hybrid RN & *XCOM*'s Hidden Aim-Assist

### 3.1 *Fire Emblem*'s Three Probability Regimes (1RN, 2RN "True Hit", and Hybrid RN)

As established in [Part I Chapter 2](./02_mechanics_taxonomy.md) and [Case Study 2: *Fire Emblem*](./05_fire_emblem_shadow_dragon_and_mystery.md), Intelligent Systems pioneered silent probability reshaping two decades before Firaxis revived *X-COM*. Across 36 years of *Fire Emblem* releases (1990–2026), three mathematically distinct regimes govern whether displayed `Hit` connects ([Fire Emblem Wiki, 2026](https://fireemblemwiki.org/wiki/True_hit); [fe3h.com, 2026](https://www.fe3h.com/true_hit)):

1. **1RN (Raw Uniform, *FE1–FE5*):** A single integer `r` is rolled uniformly in `[0, 99]`; the attack lands if `r < h`. Displayed hit equals actual hit everywhere. In *Thracia 776* (1999) and *Shadow Dragon* (1990), `90%` truly misses once every ten swings, and `10%` hits once every ten swings.
2. **2RN ("True Hit", *FE6 Binding Blade*–*FE13 Awakening* and *Three Houses*):** Two independent integers `r1, r2` in `[0, 99]` are averaged; the attack lands if `(r1 + r2) / 2 < h` (equivalently `r1 + r2 < 2h`). Because averaging two independent uniform variables yields a symmetric triangular (Bates $n = 2$) distribution over `10,000` ordered pairs, probabilities above `50%` **bend upward toward 100%**, while probabilities below `50%` **bend downward toward 0%** ([Fire Emblem Wiki, 2026](https://fireemblemwiki.org/wiki/True_hit); [fe3h.com, 2026](https://www.fe3h.com/true_hit)). In the continuous limit, $P_{\text{2RN}}(p) = 2p^2$ for $p \le 0.5$ and $1 - 2(1 - p)^2$ for `p > 0.5`. Note the famous historical quirk in *The Binding Blade* (FE6), where an off-by-one RNG comparison slightly depressed actual rates—even permitting misses at displayed `100%`!
3. **Hybrid RN (*Fates*, *Shadows of Valentia*, *Engage*, and *Fortune's Weave* 2026):** Pure 2RN inadvertently over-buffed player "dodge-tank" units (turning an enemy's displayed `15%` hit into a harmless `4.65%`, and `7%` into `1.05%`), flattening tension on defensive phases ([Reddit r/fireemblem, 2026](https://www.reddit.com/r/fireemblem/comments/1wr6pol/early_testing_of_fortunes_weaves_hit_calculation/)). Starting with *Fates* (2015) and continuing through *Engage* (2023) and *Fortune's Weave* (2026), Intelligent Systems split the curve at `50%`: **pure 1RN below 50%** (so dodging stays honestly risky), and a **sine-bowed single-roll transform at 50% and above** ([Fire Emblem Wiki, 2026](https://fireemblemwiki.org/wiki/True_hit)):

$$T_{\text{hybrid}}(h) = 100h + \frac{40}{3} \cdot h \cdot \sin\!\left((0.02h - 1) \cdot 180^\circ\right), \quad h \ge 50$$

An attack lands if a single roll uniformly sampled from `[0, 9999]` is strictly less than $T_{\text{hybrid}}(h)$. *(Note: `40/3` is approximated as `13.333` in Fates/Shadows of Valentia and `13.33333` in Engage.)*

### 3.2 *XCOM EU/EW* and *XCOM 2*: Hidden Aim-Assist, Miss-Streak Pity & Single-Roll Crits

While *Fire Emblem* applies a **static symmetric curve** to *both* sides of the conflict, Firaxis took an **asymmetric, stateful** approach in *XCOM: Enemy Unknown* (2012) and *XCOM 2* (2016)—documented across `DefaultGameCore.ini` modding disclosures and Jake Solomon's 2016 *Game Developer* interview ([Game Developer, 2016](https://www.gamedeveloper.com/design/jake-solomon-explains-the-careful-use-of-randomness-in-i-xcom-2-i-); [Reddit r/Xcom, 2016a](https://www.reddit.com/r/Xcom/comments/45pyms/can_someone_break_down_the_differences_in_the/); [XCOM Wiki, 2026](https://xcom.fandom.com/wiki/PC_Tweaks_(XCOM:_Enemy_Unknown))).

In *XCOM 2*, **four distinct hidden modifiers** operate below Legend difficulty (names and community-verified `DefaultGameCore.ini` values from modding breakdowns; exact internal patch drift may exist across *WotC* builds):

- **Static Player Aim Bonus:** Rookie (Easy) grants a flat hidden **+20%** Aim on player shots; Veteran (Normal) grants **+10%**; Commander and Legend grant **+0%**.
- **Miss-Streak Pity Bonus (`ReasonableShotMinimumToEnableAimAssist = 50`, `MaxAimAssistScore = 95`):** Whenever a player misses a shot on Rookie/Veteran, the next shot displayed at `>= 50%` receives a stacking hidden **+10** Aim bonus until a shot hits (capped at `95%` effective total); on Commander, each miss grants **+15** until a hit lands. On **Legend**, all aim-assist cheats are switched off completely ([Reddit r/Xcom, 2016a](https://www.reddit.com/r/Xcom/comments/45pyms/can_someone_break_down_the_differences_in_the/)).
- **Enemy Hit-Streak Throttle:** On Rookie, whenever an enemy *hits* an XCOM operative, all enemies suffer a stacking **-10** Aim penalty until an enemy misses—preventing catastrophic back-to-back alien bursts from wiping a learning squad.
- **Casualty Rubber-Banding:** On Rookie and Veteran, if a friendly soldier dies, remaining operatives receive a hidden aim boost and aliens receive a hidden aim penalty for the remainder of the mission.

| Displayed Hit (%) | 1RN Raw (*FE1–5*, *Battle Bros*, *XCOM 2* Legend) | 2RN True Hit (*FE6–13*, *3H*) | Hybrid RN (*Fates*, *SoV*, *Engage*, *Fortune's Weave*) | *XCOM 2* Veteran (0 Misses, flat +10)* | *XCOM 2* Veteran (1 Prior Miss, +20, cap 95)* |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **10%** | 10.00% | 2.10% | 10.00% | 10.00% | 10.00% |
| **25%** | 25.00% | 12.75% | 25.00% | 25.00% | 25.00% |
| **40%** | 40.00% | 32.40% | 40.00% | 40.00% | 40.00% |
| **50%** | 50.00% | 50.50% | 50.00% | 60.00% | 70.00% |
| **65%** | 65.00% | 75.85% | 72.01% | 75.00% | 85.00% |
| **75%** | 75.00% | 87.75% | 85.00% | 85.00% | 95.00% |
| **85%** | 85.00% | 95.65% | 94.17% | 95.00% | 95.00% |
| **90%** | 90.00% | 98.10% | 97.05% | 95.00% | 95.00% |
| **95%** | 95.00% | 99.55% | 98.91% | 95.00% | 95.00% |

*\*Illustrative application of the community-documented `DefaultGameCore.ini` rules (`ReasonableShotMinimumToEnableAimAssist = 50`, `MaxAimAssistScore = 95`, Veteran base multiplier `+10` / miss-streak `+10`); note that XCOM 2's flat Veteran multiplier applies to base shots at or above `50%` and caps Aim Assist contribution at `95%` (it does not downgrade a genuine `96–100%` shot). Actual values below `50%` receive no miss-streak aid ([Reddit r/Xcom, 2016a](https://www.reddit.com/r/Xcom/comments/45pyms/can_someone_break_down_the_differences_in_the/)).*

```mermaid
xychart-beta
    title "Displayed vs. Actual Hit Probability: 1RN, 2RN, Hybrid RN & XCOM 2 Veteran (1 Miss)"
    x-axis "Displayed Hit (%)" ["0%", "10%", "25%", "40%", "50%", "65%", "75%", "85%", "90%", "95%", "100%"]
    y-axis "Actual Hit (%)" 0 --> 100
    line [0, 10, 25, 40, 50, 65, 75, 85, 90, 95, 100]
    line [0, 2.1, 12.75, 32.4, 50.5, 75.85, 87.75, 95.65, 98.1, 99.55, 100]
    line [0, 10, 25, 40, 50, 72.01, 85.0, 94.17, 97.05, 98.91, 100]
    line [0, 10, 25, 40, 70, 85, 95, 95, 95, 95, 100]
```

*Series order (bottom-to-top in the mid-right band, noting the 100% cap behavior for shots ≥95%): Line 1 = **1RN Raw** (`Battle Brothers`, `FE1–5`, `XCOM 2 Legend`); Line 2 = **2RN True Hit** (`FE6–13`, `Three Houses`); Line 3 = **Hybrid RN** (`Fates`, `SoV`, `Engage`, `Fortune's Weave`); Line 4 = **XCOM 2 Veteran Aim Assist (1 prior miss, capped at 95%)**.*

#### The Infamous *XCOM 2* Single-Roll Crit–Hit–Dodge Bug/Quirk

Even more consequential for probability architecture than hidden aim-assist is *how* multiple outcomes share a roll. In *XCOM: Enemy Unknown* (2012), hit and critical hit used **two separate rolls**: first determine whether a shot hits; only *then* roll whether that hit becomes a critical ([Reddit r/Xcom, 2016b](https://www.reddit.com/r/Xcom/comments/45aac0/psa_crit_mechanics_changed_in_xcom2_50_hit_50/)). A flashed Advent Trooper with `10%` Hit and `10%` Crit had a `10% × 10% = 1%` chance to critically wound a soldier behind full cover.

*XCOM 2* (2016) replaced sequential rolls with a **single-roll segmented bar** (`0–100`), stacking Dodge (as a percentage *of Hit*), Crit (absolute percentage overwriting Hit *from the top down* below Dodge), and normal Hit onto the same `rand(0, 100)` threshold ([Reddit r/Xcom, 2016c](https://www.reddit.com/r/Xcom/comments/47tvvi/a_comprehensive_and_hopefully_accessible_guide_to/); [GitHub LWOTC Issue #132, 2019](https://github.com/long-war-2/lwotc/issues/132)). The mathematical side effect shocked veterans:

- **Low-Hit "Always-Crit" Paradox:** If an enemy shoots through smoke and flashbangs with `10%` Hit and `10%` Crit (zero Dodge), **every single successful hit (`10%`) is a guaranteed critical hit (`10%` crit, `0%` normal hit, `90%` miss)**—a **10× jump** in lethal crit frequency compared to *Enemy Unknown*!
- **Over-100% Crit Erasure:** Because Dodge and Crit sit anchored at the rightmost edge of the uncapped Hit range (even past `100`), a player stacking Aim to `140%` can paradoxically shove `Crit` partially beyond `100`, turning `100% Hit / 100% Crit` displays into mixed normal hits ([Reddit r/Xcom, 2016c](https://www.reddit.com/r/Xcom/comments/47tvvi/a_comprehensive_and_hopefully_accessible_guide_to/)).
- **Modding Correction (*EU Aim Rolls* & *Long War 2* Graze Band):** Thousands of players installed *EU Aim Rolls* to decouple Hit, Crit, and Dodge into independent checks, while Pavonis Interactive's *Long War 2* introduced a `±10%` **graze band** turning "near misses" and "bare hits" into half-damage grazes—softening binary all-or-nothing volatility ([Reddit r/Xcom, 2017](https://www.reddit.com/r/Xcom/comments/5otoft/lw2_visualization_of_how_hit_chance_crit_chance/); [GitHub LWOTC Issue #132, 2019](https://github.com/long-war-2/lwotc/issues/132)).

```mermaid
flowchart LR
    subgraph EU["Two-Roll Sequential Model (XCOM EU, Battle Brothers)"]
        direction LR
        E1["Roll 1: Hit? (e.g., 10%)"] -->|"Hit (10%)"| E2["Roll 2: Crit/Head? (e.g., 10%)"]
        E2 --> E3["1% Crit, 9% Normal Hit"]
        E1 -->|"Miss (90%)"| E4["90% Miss"]
    end

    subgraph X2["Single-Roll Stacked Table (Vanilla XCOM 2, 0% Dodge)"]
        direction LR
        X1["Single Roll r in [0, 100)"] -->|"r < 10 (Crit eats Hit)"| X2out["10% Crit (0% Normal!)"]
        X1 -->|"r >= 10"| X2miss["90% Miss"]
    end

    subgraph LW2["Graze-Band Model (Long War 2)"]
        direction LR
        L1["Roll 1: Hit vs. +/-10 Graze"] --> L2["Miss / Graze (50% dmg) / Solid Hit"]
        L2 --> L3["Separate Crit Upgrade & Dodge Downgrade"]
    end
```

**Engineering Lesson:** Never compress orthogonal mechanics (accuracy, lethality, evasion) onto a single `[0, 100)` roll interval unless every boundary interaction (`Crit > Hit`, `Hit > 100`, `Dodge + Crit > Hit`) is explicitly communicated in the shot preview UI.

---

## 4. Radical Honesty, Asymmetric Crits & Hidden Numeric Odds

### 4.1 *Battle Brothers*: Raw `1–100` Transparency & Combat-Log Verification

Overhype Studios chose the polar opposite of Firaxis's deceptive smoothing for *Battle Brothers* (2017). Every regular attack clamps hit probability between **`5%` and `95%`** and executes a **raw, unmodified uniform roll** (`rand(1, 100) <= hit_chance`) on Veteran and Expert combat difficulty ([Battle Brothers Wiki — Hit Chance, 2026](https://battlebrothers.fandom.com/wiki/Hit_Chance)). Only *Beginner* combat difficulty bends rolls in the player's favor.

Crucially, *Battle Brothers* pairs raw RNG with **radical auditability** and **partial failure states**:

- **Exposed Dice Logs:** Opening the tactical combat log reveals the exact integer roll alongside the threshold (e.g., `"rolled 42, needed 61 or less"`) ([Reddit r/BattleBrothers, 2024](https://www.reddit.com/r/BattleBrothers/comments/1ecc8rx/please_help_me_not_suck/)). Exposing the die creates *tabletop psychological consent*: players accept a `95` roll missing a `95%` cap much like rolling a natural `1` on a physical d20.
- **Secondary Headshot & Scatter Outcomes:** Upon hitting, a second `d100` checks head hit location (default `25%`, raised by Flails `+10%`/`+15%`), while *missed* ranged projectiles beyond 2 tiles can **scatter** and strike adjacent hexes—including unshielded targets or unintended bystanders ([Battle Brothers Wiki — Hit Chance, 2026](https://battlebrothers.fandom.com/wiki/Hit_Chance)).
- **Asymmetric Crit Evolution in *MENACE* (2026 EA):** Overhype refined this philosophy further for its 2026 sci-fi follow-up *MENACE* (EA Feb 5, 2026; `v0.8.0` Dec 9, 2026). As disclosed in `Dev Diary #41`, player units gain up to **`25%` critical chance (`+50%` damage)** from *Precision*, **whereas enemy units can never land critical hits on player squads** ([Dev Diary #41 via ePrison, 2025](https://www.eprison.de/spiele/menace/steam-news/1818118366176533/7763/111106.html); see [Case Study 20: *MENACE*](./23_menace.md)). That single asymmetry preserves thrilling player spike highs while completely deleting the genre's #1 rage-quit trigger: losing a veteran squad leader behind full cover to a random enemy crit!

### 4.2 *Jagged Alliance 3*: Hiding Numeric Percentages — And Shipping the Official Opt-In Mod

Haemimont Games tackled "the `95%` miss" from a completely different angle in *Jagged Alliance 3* (2023): **withholding numeric hit percentages from the default UI entirely** ([Pixelkin, 2023](https://pixelkin.org/2023/08/19/jagged-alliance-3-review/); [note.com / JA3 Design Essay, 2026](https://note.com/pogelwerfer/n/n582fcbc92f4e?hl=en)). Players instead evaluate shots qualitatively through target-silhouette framing, weapon range cues, cover icons, body-part targeting icons (Head/Torso/Arms/Legs), and shrinking reticle feedback as extra AP is invested in careful aiming.

The stated philosophy was **anti-spreadsheet immersion**: if a UI flashes `84%` vs `88%`, players stop reading the firefight and play an Excel optimizer—and rage whenever `92%` whiffs ([note.com, 2026](https://note.com/pogelwerfer/n/n582fcbc92f4e?hl=en)). Yet the market verdict delivered a textbook Senior PM lesson:

- **Launch Friction:** Many *XCOM*-conditioned buyers perceived omitted percentages as a missing *basic UX feature* rather than an auteur choice, generating vocal early negative Steam reviews and reviewer complaints—especially because spending AP blindly to "aim twice" or risk a stealth opener without numeric feedback felt punitive ([Pixelkin, 2023](https://pixelkin.org/2023/08/19/jagged-alliance-3-review/); [Steam Discussions, 2024](https://steamcommunity.com/app/1084160/discussions/0/4294818447588353951/)).
- **The Pragmatic Valve:** Anticipating the backlash, Haemimont itself authored and released the official **`ShowChanceToHit`** Steam Workshop mod immediately around launch, exposing exact body-part percentages for players who wanted them ([Steam Discussions, 2025](https://steamcommunity.com/app/1084160/discussions/0/604168947372199558/); [note.com, 2026](https://note.com/pogelwerfer/n/n582fcbc92f4e?hl=en)).

**PM Rule:** *Hiding* numeric odds only succeeds without backlash when **either** (a) physics/geometry is visually self-evident (see *Phoenix Point* below), or (b) the numeric preview exists as a first-class **Accessibility / UI Options toggle** in the base settings menu rather than hidden in Workshop modding.

---

## 5. Physicalized Ballistics: *Phoenix Point* & 2D Ricochet Alternatives

Snapshot Games (*Phoenix Point*, 2019, led by original *X-COM* creator Julian Gollop) attempted to reconcile honest odds with *visual truth* by **eliminating abstract hit-chance tables in favor of real 3D projectile raycasts** ([Snapshot Games Forums, 2020a](https://forums.snapshotgames.com/t/a-comprehensive-guide-for-playing-phoenix-point-or-an-attempt-at-one/10188); [Snapshot Games Forums, 2020b](https://forums.snapshotgames.com/t/a-comprehensive-guide-for-playing-phoenix-point-or-an-attempt-at-one/10188?page=2)).

In *Phoenix Point*'s free-aim ballistic cone:

- Every weapon fires physical projectiles sampled inside two concentric reticle rings: roughly **50% of shots land inside the inner circle**, and **100% land inside the outer circle**—governed by a random angle `1°–360°` paired with a Gaussian radial distribution biased toward the inner ring boundary, as explained in Snapshot developer discussions ([Snapshot Games Forums, 2020b](https://forums.snapshotgames.com/t/a-comprehensive-guide-for-playing-phoenix-point-or-an-attempt-at-one/10188?page=2)).
- Instead of "hit enemy or miss into void," bullets collide with **actual 3D meshes and destructible body parts** (arms, carapace, weapon mounts, legs, head). A burst from an Ares AR-1 (`30 × 6` pellets) can clip three armor-shredding shots into a crabman's claw, miss one through the gap between its legs, and smash two rounds into a cover pillar behind it!

![Phoenix Point tactical mission showing Biff Kowalski (HP 230/230, AP 4/4, WP 8/8) aiming an Ares AR-1 rifle (Damage 30x6, Shred 1x6, Ammo 36/36) with squadmates facing a massive armored Pandoran Scylla amidst alien biomass terrain](../screenshots/phoenix_point_01.jpg)
*Figure 4.2: **Phoenix Point** (Snapshot Games, 2019) replaces single-number hit percentages with multi-projectile ballistic simulation. Here, assault soldier `Biff Kowalski` (`AP 4/4`, `WP 8/8`) carries an **`ARES AR-1`** firing **`6` physical rounds** (`30` damage, `1` shred each) against a towering armored Pandoran Scylla—whose discrete carapace shells, claws, and limb hitboxes absorb individual rays rather than rolling one binary hit/miss coin.*

**Why Physicalized Cones Still Produce "Unfair" Moments:** Physical simulation solves the *"point-blank barrel misses sideways"* absurdity of abstract XCOM shots, yet introduces three subtle traps:
1. **Silhouette Gap Confusion:** Shooting at idle-animated enemies causes rays to slip *between* bobbing limbs or through tiny negative-space gaps players visually assumed were solid ([Snapshot Games Forums, 2020a](https://forums.snapshotgames.com/t/a-comprehensive-guide-for-playing-phoenix-point-or-an-attempt-at-one/10188)).
2. **Animation-Time Cost:** Players must manually zoom into first-person Free Aim to line up pixel-perfect shots on weak points, multiplying per-turn execution time relative to one-click cover shooters.
3. **Engineering & Balance Overhead:** Every weapon spread, cover mesh, and enemy idle rig simultaneously affects game balance. Notably, *SteamWorld Heist II* (2024) captures 80% of physicalized aiming's joy **in 2D** at a fraction of AA cost: manual player-aimed ricochet lines swap *probability* for *kinesthetic skill*, eliminating "RNG stole my shot" blame entirely.

---

## 6. Deterministic Intent & Zero-RNG Tactics: *Into the Breach* and *Tactical Breach Wizards*

### 6.1 *Into the Breach*: Relocating Variance from Resolution to Setup

Subset Games' *Into the Breach* (2018; *Advanced Edition* 2022) executed the most influential paradigm shift in 21st-century turn-based tactics (**Profile A**). Reacting directly to player frustration with *FTL*'s volatile events and *XCOM*'s missed shots, designers Matthew Davis and Justin Ma removed hit-chance rolls from tactical combat completely and **telegraphed every single Vek enemy's exact next-turn attack, target tile, and resolution order** before the player moves a muscle ([PC Gamer, 2018](https://www.pcgamer.com/into-the-breach-preview/); [GDC Vault, 2019](https://gdcvault.com/free/gdc-19/); [procedural-generation-guidelines / Into the Breach, 2026](https://github.com/depuschm/procedural-generation-guidelines/blob/main/examples/into-the-breach/README.md)).

![Into the Breach 8x8 tactical island diorama showing red-striped hazard tiles, orange and pink Vek attack arrows, Attack Order badge, Reset Used button, Power Grid (3/7 orange bars), Grid Defense 17%, Scarab enemy portrait, bonus objectives including Destroy the Dam and Protect the Time Pod, and a Chasm Tile instant-kill tooltip](../screenshots/into_the_breach_01.jpg)
*Figure 4.3: **Into the Breach** (Subset Games, 2018) turns an 8×8 grid into a **100% deterministic intent puzzle**. Hazard hatching and directional arrows telegraph exact Vek targets, the `Chasm Tile` tooltip states a crisp binary rule ("Ground units pushed in will be destroyed"), and **`ATTACK ORDER`** resolves sequential enemy-on-enemy friendly fire. Notice the sole vestige of combat RNG in the top bar: **`GRID DEFENSE 17%`**—a deliberate, strictly *player-favorable* emergency shield roll when a building would otherwise take damage.*

Two structural principles explain why deterministic intent *still* feels thrilling rather than sterile:

1. **Displacement Multiplies Puzzle Richness:** Because every punch, artillery shell, and grapple **always connects**, raw HP trading would become trivial. Making **tile displacement** (pushing, pulling, swapping, flipping) the primary verb turns one enemy attack arrow into *three* potential solutions: kill the bug, push it into a chasm, or nudge it one tile left so it shoots *another* Vek—while `ATTACK ORDER` turns timing into weaponized choreography ([PC Gamer, 2018](https://www.pcgamer.com/into-the-breach-preview/)).
2. **Variance Moves Upstream (and One-Way Positive):** *Into the Breach* is *not* free of randomness—it **relocates variance** to (a) island order and Vek species rosters, (b) turn-by-turn spawn emergence locations and mission modifiers (tsunamis, A.C.I.D. storms), (c) weapon/pilot shop drops, and (d) **`Grid Defense`** (starting at `15%`, upgradable slightly), which *only* ever triggers to *save* a doomed building, never to spoil a player's solved combo ([procedural-generation-guidelines, 2026](https://github.com/depuschm/procedural-generation-guidelines/blob/main/examples/into-the-breach/README.md)). In behavioral economics terms, Subset kept the **delightful surprise** of a low-probability jackpot while erasing the **loss-averse gut punch** of a `95%` miss.

### 6.2 *Tactical Breach Wizards*: Rewindable Determinism & Zero-Penalty Experimentation

Suspicious Developments' *Tactical Breach Wizards* (August 22, 2024; **Profile C**) pushed deterministic intent one step further: pairing **guaranteed hits, explicit knockback previews, and telegraphed enemy sightlines** with **infinite free-turn Rewind** ([Tom Francis Blog, 2018](https://www.pentadact.com/2018-02-02-pitch-tactical-breach-wizards/); [Game Developer, 2024](https://www.gamedeveloper.com/design/tactical-breach-wizards-shows-how-strategy-games-can-tickle-the-funny-bone); [Indie Maker List, 2026](https://indiemakerlist.com/p/tom-francis/)).

As Tom Francis articulated in his 2018 pitch, *"you can play out a turn as many times as you like before you commit – you can keep rewinding and changing your orders until you're happy with the result"* ([Tom Francis Blog, 2018](https://www.pentadact.com/2018-02-02-pitch-tactical-breach-wizards/)). Crucially, infinite rewind **kills analysis paralysis** *and* **prevents save-scumming**, because experimenting with a hilarious chain-lightning defenestration combo carries zero load-screen penalty! The trade-off—honestly surfaced by *Mode 7* in the *Frozen Synapse* postmortem—is that **deterministic perfectionism can become mentally exhaustive** when every mistake is provably the player's fault ([Game Developer, 2012](https://www.gamedeveloper.com/audio/postmortem-mode-7-games-i-frozen-synapse-i-)). *Tactical Breach Wizards* neutralizes that tension with optional "Confidence Goal" bonus objectives, snappy rewind ergonomics, and warm comedic dialogue rather than lethal campaign permadeath (see [Case Study 19](./22_tactical_breach_wizards.md)).

---

## 7. Input Randomness vs. Output Randomness: Tactical Deckbuilders (*Midnight Suns* & *Fights in Tight Spaces*)

Game-design theorist Keith Burgun's classic distinction—**input randomness** (randomizing the *problem state* before the player decides) versus **output randomness** (randomizing *whether the player's chosen action works* after they decide)—explains the explosive rise of tactical card-grid hybrids from 2021–2026 (**Profile B**).

Both Firaxis's *Marvel's Midnight Suns* (2022) and Ground Shatter's *Fights in Tight Spaces* (2021; followed by *Knights in Tight Spaces* in 2025) deliberately **abolish output hit-chance RNG** while injecting massive **input variance via shuffled card hands** ([Rock Paper Shotgun, 2022](https://www.rockpapershotgun.com/marvels-midnight-suns-review); [Wikipedia — *Midnight Suns*, 2026](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns); [GlyphShuffle, 2026](https://glyphshuffle.com/blog/best-tactical-deckbuilders-positioning)):

| Dimension | Hit-Roll Variance (*XCOM*, *Battle Bros*) | Deck-Draw Input Variance (*Midnight Suns*, *Fights in Tight Spaces*) | Deterministic Intent (*Into the Breach*, *TBW*) |
| :--- | :--- | :--- | :--- |
| **When RNG fires** | **After** player commits the turn (*output*) | **Before** player commits the turn (*input*) | Between turns/missions (*spawns/drafts*) |
| **Failure Attribution** | "The dice screwed my perfect plan!" | "I had to improvise with a clunky hand" | "I missed a line on the board" |
| **Heroic Fantasy Fit** | Gritty soldiers, expendable rookies | Superheroes (*Midnight Suns*), action choreographer (*John Wick* brawl) | Elite chess-puzzle squad / spec-ops wizards |
| **Mitigation Mechanics** | High ground, flanking, aim-assist, grenades | **Redraws**, cycling/exhausting cards, knockback hazards, Shoves | Push/pull/swap, smoke, **Rewind / Reset Turn** |
| **Replayability Engine** | Emergent war stories from crits & misses | Buildcrafting synergies & fresh turn-1 hands | Squad unlocks, random squads, bonus goals |
| **Core Failure Mode** | Perceived unfairness & save-scumming | **Dead hands** (drawing 3× defensive cards when lethal is needed) | Solvability burnout & low long-term surprise |

In *Midnight Suns*, Firaxis explicitly abandoned XCOM percentages because **missing a point-blank punch as Wolverine or Iron Man shatters the superhero fantasy** ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns)). As *Rock Paper Shotgun* cheered, *"Percentages be damned: this is a guaranteed hit"* ([Rock Paper Shotgun, 2022](https://www.rockpapershotgun.com/marvels-midnight-suns-review)). Players never miss; instead, tactical tension flows from drawing `6` cards per turn, spending limited **Redraws** to dig for knockback or Heroism generators, and lining up **environmental KOs**. Notice the exact same principle in *Fights in Tight Spaces*: every kick, slip, and shove executes deterministically against telegraphed enemy attack intents, so a player feels like a martial-arts choreographer adapting to whichever moves surface in the hand—rather than watching a secret agent inexplicably whiff a punch from one tile away ([GlyphShuffle, 2026](https://glyphshuffle.com/blog/best-tactical-deckbuilders-positioning)).

---

## 8. Decision Framework & Product-Profile Recommendations

How should a tactics PM choose an outcome-resolution architecture before writing a line of combat code? Trace your fantasy, lethality model, and target audience through the decision tree below:

```mermaid
flowchart TD
    Q1{"Do actions miss in the power fantasy?"}
    Q1 -->|"No - Heroes, Mechs, Wizards"| Q2{"Want 100+ hr deck/build replayability?"}
    Q2 -->|"Yes"| B["Input Variance: Card Draw + Deterministic Hits - Profile B (Midnight Suns / Fights in Tight Spaces)"]
    Q2 -->|"No - Tight 10-30h puzzles"| Q3{"High run turnover or authored story?"}
    Q3 -->|"Run turnover (30-60 min)"| A["Deterministic Intent + Random Spawns - Profile A (Into the Breach)"]
    Q3 -->|"Authored campaign (12-18 hr)"| C["Deterministic Intent + Infinite Rewind - Profile C (Tactical Breach Wizards)"]

    Q1 -->|"Yes - Gritty firefights & friction"| Q4{"Should odds be transparent & auditable?"}
    Q4 -->|"Yes - Raw tabletop trust"| Q5{"Lethal permadeath active?"}
    Q5 -->|"Yes"| D["Raw 1d100 + Visible Dice Log + Partial Graze/Armor - Profile D (Battle Brothers / Xenonauts 2)"]
    Q5 -->|"Softened / asymmetric"| E1["Asymmetric Crits (No Enemy Crits) - MENACE 2026 / Profile E"]
    Q4 -->|"No - Prioritize cinematic feel"| Q6{"Want raycast physics or UI simplicity?"}
    Q6 -->|"Spatial intuition"| P["Physicalized Ballistic Cone + Limb Hitboxes (Phoenix Point / 2D SteamWorld Heist)"]
    Q6 -->|"Mass-market AA"| E2["Smoothed 2RN / Hybrid RN or Optional Aim-Assist + Decoupled Crit Roll (Fire Emblem / XCOM 2+)"]
```

### Concrete Architectural Rules by Product Profile

| Product Profile | Recommended Probability Stack | Anti-Frustration Guardrail | Mandatory Telemetry / UI Proof |
| :--- | :--- | :--- | :--- |
| **Profile A** (Micro 1–3 devs, \$50K–\$150K — *Into the Breach*) | 100% deterministic attacks; RNG *only* in spawns, loot, and island drafting | Optional strictly *positive* roll (like `Grid Defense`) + 1 `Reset Turn` per battle | Exact intent arrows, attack-order numbers, push collision preview |
| **Profile B** (Micro–Lean 2–4 devs, \$120K–\$300K — *Fights in Tight Spaces*) | 100% deterministic card execution; RNG in deck shuffle & enemy packs | Minimum `1–2` Redraws/turn or Move token so bad hands stay playable | Hover damage/knockback preview + deck/discard inspection |
| **Profile C** (Lean Boutique 3–6 devs, \$250K–\$650K — *Tactical Breach Wizards*) | 100% deterministic spells & sightlines; zero combat RNG | **Infinite free-turn Rewind** + non-lethal KO framing | Live trajectory line, window-break chain preview, undo stack |
| **Profile D** (Lean Boutique 3–6 devs, \$300K–\$750K — *Battle Brothers*) | Honest raw `1d100` clamped `5%–95%` (optional Beginner boost) | **Zero hidden cheating on standard+**, armor ablation softens 1-shot spikes | Explicit modifier breakdown tooltip + **live dice roll combat log** |
| **Profile E** (AA 12–25 devs, \$1.8M–\$5.0M — *XCOM 2*, *MENACE*, *JA3*) | Decoupled `Hit → Crit → Graze` OR *MENACE*-style **no-enemy-crit** asymmetry; *Hybrid RN* or *optional* Aim-Assist toggle | **Never** ship hidden single-roll crit bugs; disclose Aim-Assist or offer "Honest Dice" toggle at campaign start | Breakdown bars showing exact modifiers, dodge/graze range, and optional numeric `%` toggle (avoiding *JA3* launch backlash) |

### Three Non-Negotiable Production Rules (2026)

1. **Decouple Hit, Crit, and Dodge:** Never pack accuracy, lethality, and mitigation onto a single `[0, 100)` roll interval. Sequential checks (or *Long War 2*'s separate graze band) prevent the low-probability "always-crit through smoke" bug that eroded trust in vanilla *XCOM 2*.
2. **Never Hide Odds Without a Built-In Toggle:** If your creative vision prefers diegetic uncertainty (*Jagged Alliance 3*), include an in-menu `Show Hit Percentages` checkbox on day one rather than relying on post-launch Workshop patches.
3. **Never Lie *Silently* on "Ironman / Veteran":** Community dataminers unpack Unity/Unreal tables within **48 hours** of launch—and Steam review sentiment turns sharply cynical when studios claim tactical realism while secretly fudging rolls. Either be openly **transparent and player-friendly** (*MENACE* disclosing zero enemy crits in `Dev Diary #41`), **mathematically honest** (*Battle Brothers* dice log), or **deterministically explicit** (*Into the Breach*, *Tactical Breach Wizards*).

---

## References

1. Battle Brothers Wiki (2026). *Hit Chance*. [https://battlebrothers.fandom.com/wiki/Hit_Chance](https://battlebrothers.fandom.com/wiki/Hit_Chance)
2. EconLearn (2026). *Prospect Theory and Loss Aversion Explained: The Value Function, Framing and the Endowment Effect*. [https://www.econlearn.org/blog/prospect-theory-and-loss-aversion-explained](https://www.econlearn.org/blog/prospect-theory-and-loss-aversion-explained)
3. ePrison.de / Overhype Studios (2025). *MENACE — Dev Diary #41 (Combat Precision & Critical Hits)*. [https://www.eprison.de/spiele/menace/steam-news/1818118366176533/7763/111106.html](https://www.eprison.de/spiele/menace/steam-news/1818118366176533/7763/111106.html)
4. fe3h.com / Triangle Attack (2026). *True Hit Guide — Fire Emblem: Three Houses*. [https://www.fe3h.com/true_hit](https://www.fe3h.com/true_hit)
5. Fire Emblem Wiki (2026). *True hit (1RN, 2RN, and Hybrid RN Formula)*. [https://fireemblemwiki.org/wiki/True_hit](https://fireemblemwiki.org/wiki/True_hit)
6. Francis, T. (2018). *Pitch: Tactical Breach Wizards*. [https://www.pentadact.com/2018-02-02-pitch-tactical-breach-wizards/](https://www.pentadact.com/2018-02-02-pitch-tactical-breach-wizards/)
7. Game Developer (2012). *Postmortem: Mode 7 Games' Frozen Synapse*. [https://www.gamedeveloper.com/audio/postmortem-mode-7-games-i-frozen-synapse-i-](https://www.gamedeveloper.com/audio/postmortem-mode-7-games-i-frozen-synapse-i-)
8. Game Developer (2016). *Jake Solomon explains the careful use of randomness in XCOM 2*. [https://www.gamedeveloper.com/design/jake-solomon-explains-the-careful-use-of-randomness-in-i-xcom-2-i-](https://www.gamedeveloper.com/design/jake-solomon-explains-the-careful-use-of-randomness-in-i-xcom-2-i-)
9. Game Developer (2024). *Tactical Breach Wizards shows how strategy games can tickle the funny bone*. [https://www.gamedeveloper.com/design/tactical-breach-wizards-shows-how-strategy-games-can-tickle-the-funny-bone](https://www.gamedeveloper.com/design/tactical-breach-wizards-shows-how-strategy-games-can-tickle-the-funny-bone)
10. GDC Vault (2019). *Into the Breach Design Postmortem (GDC 2019 Free Content Index)*. [https://gdcvault.com/free/gdc-19/](https://gdcvault.com/free/gdc-19/)
11. GitHub — depuschm/procedural-generation-guidelines (2026). *Into the Breach Analysis & References*. [https://github.com/depuschm/procedural-generation-guidelines/blob/main/examples/into-the-breach/README.md](https://github.com/depuschm/procedural-generation-guidelines/blob/main/examples/into-the-breach/README.md)
12. GitHub — long-war-2/lwotc (2019). *Issue #132: Restore the graze band (EU Aim Rolls vs. LW2 Calculations)*. [https://github.com/long-war-2/lwotc/issues/132](https://github.com/long-war-2/lwotc/issues/132)
13. GlyphShuffle (2026). *Best Tactical Deckbuilders Where Positioning Actually Matters*. [https://glyphshuffle.com/blog/best-tactical-deckbuilders-positioning](https://glyphshuffle.com/blog/best-tactical-deckbuilders-positioning)
14. Indie Maker List (2026). *Tom Francis — Creator of Tactical Breach Wizards*. [https://indiemakerlist.com/p/tom-francis/](https://indiemakerlist.com/p/tom-francis/)
15. Jason Collins Blog (2025). *Chapter 7: Prospect Theory (Possibility & Certainty Effects)*. [https://cfdm.jasoncollins.blog/prospect-theory](https://cfdm.jasoncollins.blog/prospect-theory)
16. Kahneman, D. & Tversky, A. (1979). *Prospect Theory: An Analysis of Decision under Risk*, Econometrica 47(2), 263–292 (MIT PDF archive). [https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Behavioral_Decision_Theory/Kahneman_Tversky_1979_Prospect_theory.pdf](https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Behavioral_Decision_Theory/Kahneman_Tversky_1979_Prospect_theory.pdf)
17. note.com (2026). *How to get along with a developer's vision: A look at Jagged Alliance 3*. [https://note.com/pogelwerfer/n/n582fcbc92f4e?hl=en](https://note.com/pogelwerfer/n/n582fcbc92f4e?hl=en)
18. PC Gamer (2018). *Everything you need to know about Into the Breach, the next game from the developers of FTL*. [https://www.pcgamer.com/into-the-breach-preview/](https://www.pcgamer.com/into-the-breach-preview/)
19. Pixelkin (2023). *Jagged Alliance 3 Review*. [https://pixelkin.org/2023/08/19/jagged-alliance-3-review/](https://pixelkin.org/2023/08/19/jagged-alliance-3-review/)
20. Reddit r/BattleBrothers (2024). *Please help me not suck (Combat Log & Accuracy Breakdown)*. [https://www.reddit.com/r/BattleBrothers/comments/1ecc8rx/please_help_me_not_suck/](https://www.reddit.com/r/BattleBrothers/comments/1ecc8rx/please_help_me_not_suck/)
21. Reddit r/FE_Fortunes_Weave (2026). *Definitely something is wrong with hit rates*. [https://www.reddit.com/r/FE_Fortunes_Weave/comments/1xdolwo/definitely_something_is_wrong_with_hit_rates/](https://www.reddit.com/r/FE_Fortunes_Weave/comments/1xdolwo/definitely_something_is_wrong_with_hit_rates/)
22. Reddit r/fireemblem (2026). *Early testing of Fortune's Weave's hit calculation system*. [https://www.reddit.com/r/fireemblem/comments/1wr6pol/early_testing_of_fortunes_weaves_hit_calculation/](https://www.reddit.com/r/fireemblem/comments/1wr6pol/early_testing_of_fortunes_weaves_hit_calculation/)
23. Reddit r/JaggedAlliance (2023). *I want to buy Jagged Alliance 3, but it depends on one factor: Combat*. [https://www.reddit.com/r/JaggedAlliance/comments/168jys4/i_want_to_buy_jagged_alliance_3_but_it_depends_on/](https://www.reddit.com/r/JaggedAlliance/comments/168jys4/i_want_to_buy_jagged_alliance_3_but_it_depends_on/)
24. Reddit r/Xcom (2016a). *Can someone break down the differences in the four difficulty levels? (AimAssist INI Values)*. [https://www.reddit.com/r/Xcom/comments/45pyms/can_someone_break_down_the_differences_in_the/](https://www.reddit.com/r/Xcom/comments/45pyms/can_someone_break_down_the_differences_in_the/)
25. Reddit r/Xcom (2016b). *[PSA] Crit mechanics changed in XCOM2 — "50% hit 50% crit" means "always crit if you hit"*. [https://www.reddit.com/r/Xcom/comments/45aac0/psa_crit_mechanics_changed_in_xcom2_50_hit_50/](https://www.reddit.com/r/Xcom/comments/45aac0/psa_crit_mechanics_changed_in_xcom2_50_hit_50/)
26. Reddit r/Xcom (2016c). *A comprehensive and (hopefully!) accessible guide to hits, crits, and dodge*. [https://www.reddit.com/r/Xcom/comments/47tvvi/a_comprehensive_and_hopefully_accessible_guide_to/](https://www.reddit.com/r/Xcom/comments/47tvvi/a_comprehensive_and_hopefully_accessible_guide_to/)
27. Reddit r/Xcom (2017). *LW2: Visualization of how Hit Chance, Crit Chance, and Graze Work*. [https://www.reddit.com/r/Xcom/comments/5otoft/lw2_visualization_of_how_hit_chance_crit_chance/](https://www.reddit.com/r/Xcom/comments/5otoft/lw2_visualization_of_how_hit_chance_crit_chance/)
28. Reddit r/XCOM2 (2016). *Some useful maths for XCOM 2*. [https://www.reddit.com/r/XCOM2/comments/452yeb/some_useful_maths_for_xcom_2/](https://www.reddit.com/r/XCOM2/comments/452yeb/some_useful_maths_for_xcom_2/)
29. Rock Paper Shotgun (2022). *Marvel's Midnight Suns review: the best Marvel game yet*. [https://www.rockpapershotgun.com/marvels-midnight-suns-review](https://www.rockpapershotgun.com/marvels-midnight-suns-review)
30. Snapshot Games Forums (2020a). *A comprehensive guide for playing Phoenix Point*. [https://forums.snapshotgames.com/t/a-comprehensive-guide-for-playing-phoenix-point-or-an-attempt-at-one/10188](https://forums.snapshotgames.com/t/a-comprehensive-guide-for-playing-phoenix-point-or-an-attempt-at-one/10188)
31. Snapshot Games Forums (2020b). *A comprehensive guide for playing Phoenix Point — Page 2 (Gaussian Aiming Distribution)*. [https://forums.snapshotgames.com/t/a-comprehensive-guide-for-playing-phoenix-point-or-an-attempt-at-one/10188?page=2](https://forums.snapshotgames.com/t/a-comprehensive-guide-for-playing-phoenix-point-or-an-attempt-at-one/10188?page=2)
32. Steam Community — Jagged Alliance 3 (2024). *Displaying chance to hit — General Discussions*. [https://steamcommunity.com/app/1084160/discussions/0/4294818447588353951/](https://steamcommunity.com/app/1084160/discussions/0/4294818447588353951/)
33. Steam Community — Jagged Alliance 3 (2025). *One question (Official ShowChanceToHit Mod)*. [https://steamcommunity.com/app/1084160/discussions/0/604168947372199558/](https://steamcommunity.com/app/1084160/discussions/0/604168947372199558/)
34. Wikipedia (2026). *Marvel's Midnight Suns*. [https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns)
35. Wikipedia (2026). *Prospect theory*. [https://en.wikipedia.org/wiki/Prospect_theory](https://en.wikipedia.org/wiki/Prospect_theory)
36. XCOM Wiki (2026). *PC Tweaks (XCOM: Enemy Unknown — DefaultGameCore.ini)*. [https://xcom.fandom.com/wiki/PC_Tweaks_(XCOM:_Enemy_Unknown)](https://xcom.fandom.com/wiki/PC_Tweaks_(XCOM:_Enemy_Unknown))

---

[← Topic Index](../README.md) | [← Previous](./23_menace.md) | [Next →](./25_action_economies_turn_structures_and_alpha_strike_control.md)
