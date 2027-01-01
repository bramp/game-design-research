[← Topic Index](../README.md) | [← Previous](./23_match_factory_color_block_jam_and_pixel_flow.md) | [Next →](./25_board_algorithms_rng_solvability_and_dda.md)

# Chapter 4: "Juice," Game Feel & Synesthetic Reward Loops — Hitstop, Anticipation Zooms, Pitch-Escalating Combos & Celebration Pacing

*A casual puzzle game succeeds or fails inside the 300 milliseconds after the player lets go of a mouse button or lifts a thumb. Strip away particle bursts, micro-pauses, ascending chimes, and anticipation zooms, and Bejeweled collapses into a spreadsheet, Peggle becomes a jittery bouncing-circle demo, and Royal Match loses its kinetic edge over slower clones. Yet excess "juice" is equally fatal: bloated victory animations throttle session throughput, screen shake ruins aiming accuracy, and runaway particle noise blinds players mid-cascade.*

Across the 48 titles surveyed in [Chapter 3](./03_critical_game_compendium.md) and the 16 deep-dive case studies ([*Tetris*](./04_tetris.md) through [*Peglin*](./20_peglin.md)), audiovisual feedback is not cosmetic frosting added during the final sprint. It is **core product architecture**—directly driving retention, perceived fairness, clip virality, and (in free-to-play live-ops) the emotional hook of a near miss. This chapter formalizes the craft of casual puzzle "juice" from foundational game-feel theory through concrete timing budgets, audio-scale harmony, haptic actuation, and sensory-fatigue guardrails.

---

## 1. Foundations: Distinguishing "Game Feel" from "Juice"

Practitioner discourse often collapses two distinct engineering disciplines into one buzzword. In *Game Feel: A Game Designer's Guide to Virtual Sensation* (2009), **Steve Swink** defines *game feel* as the real-time, moment-to-moment sensation of controlling a virtual object through three pillars: **real-time control**, **simulated space**, and **polish**—arguing that feel originates in input response, physical metaphors, and ancillary feedback ([Routledge / Swink, 2009](https://www.routledge.com/Game-Feel-A-Game-Designers-Guide-to-Virtual-Sensation/Swink/p/book/9780123743282)). Academic surveys extending Swink's model emphasize that classic game feel encompasses input forgiveness, simulated inertia, and framing alongside audio and visual layers ([arXiv, 2020](https://arxiv.org/html/2011.09201v1); [Encyclopedia of Ludic Terms, 2026](https://eolt.org/articles/game-feel/)).

**Juice**—popularized live on stage by indie developers **Martin Jonasson and Petri Purho** in their GDC Europe / Nordic Game 2012 talk *"Juice It or Lose It"* ([YouTube, 2012](https://www.youtube.com/watch?v=Fy0aCDmgnxg); [GDC Vault, 2012](https://gdcvault.com/play/1016789/Juice-It-or-Lose))—represents the **output amplification layer**: maximum audiovisual and kinesthetic response for minimum player input. Taking a sterile *Breakout* prototype, Jonasson and Purho layered easing curves, squash-and-stretch bounces, persistent decals, particle bursts, micro-screenshake, and pitch-shifted collision audio without changing a single rule. A year later, Vlambeer's **Jan Willem Nijman** codified the action-arcade toolkit in *"The Art of Screenshake"* ([YouTube, 2013](https://www.youtube.com/watch?v=AJdEqssNZ-U)), cataloging roughly thirty micro-feedback tricks including hit flashes, directional camera kick, and **hitstop** (brief simulation freeze-frames on impact).

Crucially, empirical HCI research warns against blindly maxing out every slider. As summarized in the 2020 game-feel survey citing **Hicks et al. (2018)**, **medium and high levels of juiciness outperformed both zero juice and extreme juice** across intrinsic motivation, playtime, and player performance ([arXiv, 2020](https://arxiv.org/html/2011.09201v1)). Over-juicing degrades task clarity—turning what Mark Brown calls "polish that doubles down on what your game is about" ([Game Maker's Toolkit / YouTube, 2015](https://www.youtube.com/watch?v=216_5nu4aVQ)) into sensory clutter.

| Concept | Primary Mechanism | Casual Puzzle Example | Failure Mode When Over-Applied |
| :--- | :--- | :--- | :--- |
| **Input Responsiveness** (Feel) | Frame-accurate snap, drag easing, buffering | [*Royal Match*](./17_royal_match.md) fluid tile swaps; [*Tetris*](./04_tetris.md) instant hard-drop | Jittery over-sensitivity causing accidental misdrops |
| **Hitstop / Freeze-Frame** | 2–6 frame (33–100 ms) pause on high-value contact | [*Grindstone*](./16_grindstone.md) heavy creep cleaves; [*Peggle*](./10_peggle.md) final-peg pause | Sluggish "laggy" feel on routine low-value matches |
| **Squash, Stretch & Tween** | Cubic/back-ease overshoot on spawn & merge | [*Suika Game*](./19_suika_game.md) fruit bounce on merge; [*Threes!*](./14_threes_and_2048.md) tactile card slide | Ambiguous hitbox position during physics drops |
| **Screenshake** | Damped positional/rotational camera impulse | [*Ballionaire*](./20_peglin.md) jumbo triggers; [*Tetris*](./04_tetris.md) hard-drop micro-thump | Motion sickness; breaks aim alignment in trajectory games |
| **Pitch-Escalating Audio** | Harmonic scale step per consecutive combo | [*Peggle*](./10_peggle.md) peg scale; [*Bejeweled*](./07_bejeweled.md) cascade chimes | Piercing high-frequency ear fatigue on 15+ chains |
| **Anticipation Zoom** | Camera push-in + slow-motion + drumroll | [*Peggle*](./10_peggle.md) final orange peg approach | False-positive zoom that misses repeatedly ("blue-balling") |
| **Celebration Cascade** | Floating popups, confetti, meter fills | [*Candy Crush Saga*](./13_candy_crush_saga.md) end-of-level Sugar Crush; *Peggle* Fever | Throttles attempts-per-session; triggers quit irritation |

---

## 2. The Synesthetic Feedback Pipeline

In elite puzzle games, visual, auditory, and tactile channels do not fire independently—they lock onto a single **event intensity curve** so a minor swap feels soft and papery while a level-winning cascade lands like a miniature concert finale.

```mermaid
flowchart LR
    A["Player Input (Swap / Drop / Aim Release)"] --> B["Immediate Confirmation (0-50 ms: Tween + Soft Click + Micro-Haptic)"]
    B --> C["State Resolution (Hit / Match / Line Clear)"]
    C --> D{"Event Intensity Tier"}
    D -->|"Low (1x Single / Blue Peg)"| E["Micro Juice (Scale Pop + Root Note + Transient Tap)"]
    D -->|"Mid (3-4x Chain / Special Combo)"| F["Escalating Juice (2-3 Frame Hitstop + Scale +N + Particle Burst)"]
    D -->|"Peak (Final Peg / Zone / Full Clear)"| G["Climax Juice (Slow-Mo Zoom + Chord Resolve + Celebration Budget)"]
    E --> H["Return Control Immediately"]
    F --> H
    G --> I["Skippable / Turbo Tally"]
    I --> H
```

### 2.1 *Peggle*'s Accidental Masterclass: Anticipation Zoom & *Ode to Joy*

Few moments in casual game history rival [*Peggle*](./10_peggle.md)'s final-orange-peg climax. PopCap co-creators **Sukhbir Sidhu** and **Brian Rothstein** originally wanted "wild sounds and visuals" modeled on winning Japanese pachinko parlors ([Wikipedia — Peggle, 2026](https://en.wikipedia.org/wiki/Peggle)). Early in production, they dropped in a simple `"Extreme Fever"` text banner paired with Beethoven's ***Ode to Joy*** (Symphony No. 9) as temporary placeholder music—and discovered playtesters adored the disarming contrast between absurdly grandiose classical triumph and a smiling cartoon unicorn ([Wikipedia — Peggle, 2026](https://en.wikipedia.org/wiki/Peggle); [VGMdb, 2025](https://vgmdb.net/product/21395)).

To stretch that climax, PopCap added the **dynamic anticipation zoom**: when a shot approaches the final remaining orange peg within a lethal trajectory window, the camera pushes tightly onto the ball, time dilates into dramatic slow motion, and audio drops into a suspended heartbeat/drumroll before exploding into fireworks, rainbow Fevermeter lighting, and Beethoven's brass fanfare. Even the routine soundscape was iteratively de-harshified: early cannon-blast and catcher-"plunk" SFX were replaced with an airy pneumatic launch and brief angelic choir so *every* interaction felt harmonically integrated ([Wikipedia — Peggle, 2026](https://en.wikipedia.org/wiki/Peggle)).

![Peggle Deluxe seashell stage showing Flipper Maniac popup and Fevermeter](../screenshots/peggle_02.jpg)
*Figure 4.1: Steam PC capture of **Peggle Deluxe** (originally 2007; [Steam App 3480](https://store.steampowered.com/app/3480/)) on Claude the Lobster's seashell stage (`FLIPPERS 4` active above the portrait ring). Observe the layered reward hierarchy: the glowing `FLIPPER MANIAC! +25,000` style-bonus popup floats directly at the center of player attention over the giant pearl, a crisp `30` pops on an active blue brick, the left `BALL-O-TRON` visually stacks remaining silver balls (`9`), and the right vertical `FEVERMETER` climbs past `x2` toward `x3`, `x5`, and `x10`—turning raw numeric scoring into legible spatial progress.*

Note one crucial design guardrail for anticipation zooms: **false-positive fatigue**. When a zoom triggers because a ball grazed near the final peg and bounced *away*, the first miss elicits laughter and "ooh, so close!" tension—the exact viral clip generator that powered *Peggle* (over 50 million downloads reported; *Disclosed/Press Historical Figure*, [Wikipedia, 2026](https://en.wikipedia.org/wiki/Peggle)). By the fifth consecutive missed zoom on the same stage, however, anticipation curdles into mockery. Production rule: trigger anticipation zooms only on **high-probability collision cones** (and dampen audio drumroll intensity on repeated misses within one shot).

### 2.2 Pitch-Escalating Audio Scales & Quantized Synesthesia (*Lumines* & *Tetris Effect*)

The oldest "free juice" hack in puzzle design is **pitch-escalating combo audio**. Mapping consecutive matches (`n = 1, 2, 3...`) onto a **major pentatonic or diatonic scale** guarantees that any chain—even a chaotic accidental cascade—resolves harmoniously rather than clashing atonally. Every ascending semitone or scale degree communicates "your combo is growing" without forcing the player's eyes off the board to read a multiplier badge.

Tetsuya Mizuguchi's Enhance studio pushed this principle to its philosophical ceiling across [*Lumines*](./09_lumines.md) (2004) and [*Tetris Effect: Connected*](./15_tetris_effect.md) (2018/2020). Internally, Mizuguchi summarizes Enhance's design triad as: *"Experience is king, and synesthesia is queen"*—both subordinated to ***Kando***, the Japanese concept of moving the player emotionally ([Game Developer, 2025](https://www.gamedeveloper.com/production/lumines-arise-developer-enhance-is-forever-chasing-god)). Working with sound collective **Hydelic** (led by Noboru Mutoh, with vocalists Kate Brady and Takako Ishida), Enhance literally wired *Tetris*'s core verbs as musical triggers inside each stage's harmonic key (for instance, tracks locked to **B♭ Phrygian** around `135 BPM` in 4/4 for high-tension stages, or `100–120 BPM` in 6/4 for meditative ones) ([Puzzlebyrinth, 2026](https://puzzlebyrinth.com/en/articles/ost-tetris-effect-connected); [Splice, 2019](https://splice.com/blog/hydelic-q-and-a/)). Rotating a tetromino triggers a pitched percussive/vocal note quantized to the active chord progression; *nothing the player presses can ever sound out of tune*.

![Tetris Effect Connected bioluminescent line-clear particle feedback](../screenshots/tetris_effect_01.jpg)
*Figure 4.2: Steam PC capture of **Tetris Effect: Connected** ([Steam App 1003590](https://store.steampowered.com/app/1003590/)). During a four-line `TETRIS` clear (`LINES 26/30`, `SPEED LV 1`, `AREA SCORE 7,928`), the bottom four rows ignite incandescent white while radiant cyan-and-amber particle streams erupt outward beyond the matrix walls around the eclipsed orbital ring. Crucially, the interior matrix edges remain razor-sharp and free of opaque floating popups—preserving high-speed stacking visibility even at peak synesthetic spectacle.*

Meanwhile, PopCap demonstrated how to preserve rich dynamic music inside tiny mobile download footprints: in a GDC 2015 audio talk on *Peggle Blast*, **RJ Mattingly, Jaclyn Shumate, and Guy Whitmore** explained how combining **MIDI music, procedural synthesis, and interactive audio logic** squeezed **30+ minutes of interactive music and hundreds of dynamic SFX into a 5 MB audio footprint** ([GDC Vault, 2015](https://www.gdcvault.com/play/1022188/Peggle-Blast-Big-Concepts-Small)). That matters enormously for mobile CPI (cost-per-install) efficiency, where heavy WAV/OGG banks bloat APK/IPA download sizes.

### 2.3 Modern "Dopamine-Cascade" Popups & Turbo Controls (*Ballionaire*, *Peglin*)

Between 2022 and 2026, a new wave of physics-roguelite "autobonkers" (*Peglin*, *Ballionaire*, *Luck Be a Landlord* descendants) decoupled juice from real-time aiming precision. Because players in [*Ballionaire*](https://store.steampowered.com/app/2667120/) (newobject / Raw Fury, Dec 2024; [PC Gamer, 2024](https://www.pcgamer.com/games/roguelike/ballionaire-review/)) spend their turns *drafting synergies* rather than dodging bullets, the ball-drop phase becomes a **spectator dopamine slot machine** tuned for Twitch and TikTok clips.

![Ballionaire pyramid board exploding with money popups and particle trails](../screenshots/ballionaire_01.jpg)
*Figure 4.3: Steam PC capture of **Ballionaire** ([Steam App 2667120](https://store.steampowered.com/app/2667120/)) on the Egyptian pyramid board (`$117,784 / $0` scored, `1` ball remaining). Blazing yellow, orange, and crimson flame trails bounce off twin bottom jump pads while giant outlined callouts—`$2400`, `$1200 x 2`, `$150`, `$75 x 8`, and cascading `$600` ticks on the left HUD—flood the playfield alongside a live right-hand trigger ticker. Notice the essential safety valve in the upper-right toolbar: a **dedicated `1x` speed multiplier toggle** so veteran players can fast-forward massive late-run cascades.*

Look closely at Figure 4.3—it exposes the double-edged sword of maximalist juice. On social video, `$2400` and `$1200 x 2` explosions sell the game inside three seconds without narration. Inside hour ten of active play, however, waiting 45 seconds for one ball to finish bonking tests patience—which is why *Ballionaire*, *Peglin*, and modern autobattlers universally expose **`2x`/`4x` turbo toggles** and pitch-clamped audio pools (limiting simultaneous SFX voices so a 100-hit bounce doesn't clip speakers into white noise).

---

## 3. Haptics & Tactile Actuation Across Platforms

Vibration graduated from crude binary rumble to precision spatial sensation between 2017 and 2026:

- **Mobile Linear Actuators (Apple Core Haptics / Taptic Engine):** Unlike legacy eccentric rotating mass (ERM) motors that suffer 100–200 ms spin-up lag and produce only muddy buzzing, Apple's linear resonant actuators driven via **Core Haptics** (`CHHapticEngine`) fire crisp **transient** taps (tile snaps, peg clicks) and **continuous** swells (charging a booster or board-clear rumble) tightly synchronized to audio frames ([Apple Developer Documentation](https://developer.apple.com/documentation/corehaptics); [Apple HIG — Playing Haptics](https://developer.apple.com/design/human-interface-guidelines/playing-haptics)).
- **Console Wideband LRAs (Switch HD Rumble / Switch 2 HD Rumble 2.0 & DualSense):** Nintendo's Joy-Con LRAs and Switch 2's upgraded **HD Rumble 2.0** wideband actuators (Alps Alpine Haptic Reactor) decouple frequency from amplitude, starting and stopping within milliseconds ([MKAU Gaming, 2026](https://www.mkaugaming.com/haptic-heavens-how-the-nintendo-switch-2-joy-cons-redefine-gaming-immersion/)). In tactile games like *Suika Game* or *Tetris Effect*, light micro-ticks on rotation and soft thuds on piece lock anchor phantom physical weight even when players play muted on a train.
- **Haptic Fatigue & Accessibility:** Never buzz continuously on idle UI, never tie mandatory puzzle clues exclusively to vibration, and provide an explicit **Haptics On/Off** toggle separate from SFX (commuters and low-battery mobile users routinely silence vibration independently).

---

## 4. Celebration-Time Budgets: How Long Is Too Long?

Every millisecond spent watching confetti is a millisecond **not** making the next decision—and in mobile F2P, *attempts per session* directly determines both ad/IAP monetization exposure and perceived respect for the player's time. Compare how major franchises budget their celebration cycles (*Illustrative Timing Bands* observed from gameplay walkthroughs alongside analyst commentary):

| Game / Archetype | Mid-Move Clear / Cascade Duration | Input During Cascade? | Victory / End-of-Level Celebration | Skip / Speed-Up Escape Hatch | Commercial / UX Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| ***Royal Match*** (2021) | Ultra-short, fluid (~0.3–0.6 s per beat; *est. observation*) | **Often async / minimal wait** | Punchy coin/rocket convert (~2–5 s) | Tap-to-skip / fast rocket burn | Maximizes **levels attempted per session**; Naavik notes competitors feel "sluggish" by comparison ([Naavik, 2025](https://naavik.co/digest/why-dream-games-success-is-a-challenge-to-replicate/)) |
| ***Candy Crush Saga*** (2012) | Moderate (~0.5–1.0 s + voiceover callouts: "Sweet!", "Divine!") | Locked until settle | Sugar Crush (~5–12+ s converting moves) | Partial skip added in updates; long tails frustrate veterans | Classic dopamine pacing; iconic vocal praise builds brand memory |
| ***Bejeweled 3*** (2010) | Crisp gem drop; Hypercube flash (~0.5–1.2 s) | **Yes in Zen/Lightning** (match during gravity!) | Level-up warp (~3 s) | Instant mode flow in Blitz (60 s cap) | Allowing swaps mid-cascade keeps flow velocity electric |
| ***Suika Game*** (2021/2023) | Instant merge pop (~0.15 s) | **Cooldown ~0.5–0.8 s** between drops | Brief confetti / game-over tally | Instant replay button | Short frictionless loop maximizes "one more try" & streamer banter |
| ***Peggle*** (2007) | Shot-driven (~3–15 s live physics) | Passive watch | *Ode to Joy* Fever (~8–15 s) | **Click to skip** bonus tally; hold button to speed up ball | Deserved payoff after clearing 25 orange pegs; still skippable! |
| ***Ballionaire*** (2024) | 5–45 s chaotic synergy chain | Passive watch | Round payout stamp | **`1x`/`2x`/`4x` speed toggle** | Prevents late-game build success from punishing the player with tedium |

As Harshal Karvande highlights in Naavik's *Royal Match* teardown, Dream Games tuned every animation to be *"short, fluid, and just enough to satisfy players without causing frustrating delays"*—explicitly reducing total time per attempt so players enter a tight flow loop and complete more boards per commute ([Naavik, 2025](https://naavik.co/digest/why-dream-games-success-is-a-challenge-to-replicate/)). When a rival title like *Aqua Match* runs slower cascade calculations and tweens on identical hardware, players do not praise its animations; they churn because it **feels sticky**.

> **The Three Golden Rules of Celebration Budgets**
> 1. **Scale celebration length logarithmically with rarity:** Common match = `0.15–0.35 s`; 4-piece special combo = `0.4–0.8 s`; level clear = `2–4 s` base; milestone/boss clear = `6–12 s` *only* if skippable.
> 2. **Never hold a victorious player hostage on a tap:** Always allow a tap/click/button press to accelerate or skip tally sequences after `0.5 s` (the brief grace window preventing accidental instant dismissal).
> 3. **Suppress repetitive voice/text hype:** Hearing *"Delicious!"* or *"Sweet!"* every 12 seconds desensitizes players into muting audio—and once audio is muted, you lose your entire pitch-escalating reward loop. Reserve announcer barks for top-decile combos.

---

## 5. Particle Fatigue, Photosensitivity & Readability Guardrails

Poorly governed juice creates three tangible production defects:

1. **Board Occlusion During Active Play:** In timed or real-time puzzlers (*Tetris*, *Puzzle Bobble*, *Bejeweled Lightning*, *Zuma*), lingering smoke puffs, opaque starbursts, or thick floating score popups over live tiles cause fatal misreads. *Solution:* Render active gameplay pieces in the top-priority z-layer (or translucent edge-glow particles *behind* piece silhouettes, as [*Tetris Effect*](./15_tetris_effect.md) does inside the matrix), and confine heavy bloom/particle fireworks strictly to the **peripheral margin**.
2. **Audio Voice-Stealing & High-Frequency Fatigue:** In physics-cascade games (*Peggle*, *Peglin*, *Ballionaire*, *Suika*), 30 collisions inside 500 ms will clip audio buses if uncapped. *Solution:* Enforce a **polyphony cap** (e.g., max 4–6 simultaneous peg chimes), apply **minimum retrigger cooldowns** (30–50 ms per SFX channel), clamp maximum pitch transposition (typically `+12` semitones / one octave before rolling timbre up gently or resetting), and route bursts through a subtle master limiter.
3. **Photosensitivity & Motion-Sickness Compliance:** Rapid full-screen white flashes or violent screenshake trigger vestibular discomfort and seizure risk—especially in bright, high-saturation match-3 boards or neon synesthetic puzzlers. Follow **WCAG / Harding flash-safety discipline** (no more than 3 flashes per second over large screen areas) and ship three cheap settings toggles from day one: **Reduced Motion / Screen Shake Slider (0–100%)**, **Reduce Flashing / Particle Intensity**, and **Independent SFX / Music / Voice / Haptics sliders**.

---

## 6. What Worked vs. What Failed & Why

| Dimension | What Worked (Industry Benchmarks) | What Failed (Anti-Patterns) | Why It Matters Commercially |
| :--- | :--- | :--- | :--- |
| **Anticipation Climax** | *Peggle* final-orange-peg slow-mo zoom + *Ode to Joy* brass drop | Unconditional zoom on weak near-misses that miss repeatedly | Iconic climax drives organic clip sharing & nostalgia; false zooms erode trust |
| **Audio Harmony** | *Tetris Effect* key-locked triggers (B♭ Phrygian); *Bejeweled* pentatonic climbs | Fixed unpitched "blip" SFX or loud dissonant chimes on chains | Harmonic progression creates effortless flow; harsh blips cause early mute |
| **Animation Pacing** | *Royal Match* ultra-snappy tweens + free async feel; *Bejeweled* mid-drop input | Bloated 1.5 s+ blocker clears & unskippable 15 s Sugar Crush tails | Shorter dead time boosts attempts/session, D1/D7 retention, and IAP funnel velocity |
| **Dopamine Turbo** | *Ballionaire* / *Peglin* speed multipliers (`1x`/`2x`/`4x`) for big synergies | Forcing players to watch 40-second physics loops at `1x` speed | Protects late-run player euphoria from turning into boredom and uninstalls |
| **Visual Restraint** | *Dorfromantik* soft chime + subtle tile snap; *Tetris Effect* outer-margin particles | Full-screen opaque explosions blocking upcoming tiles/blocks | High-signal readability beats spectacle on repeat hour-50 sessions |
| **Haptic Craft** | Core Haptics transient ticks + HD Rumble 2.0 micro-detents paired to audio | Heavy ERM-style constant buzzing on every minor drag or UI tap | Precision haptics create tactile "toyetic" quality; buzz fatigue kills battery & goodwill |

---

## 7. Senior PM Decision Guidelines

When greenlighting or reviewing a vertical slice for a casual puzzle game, audit "juice" against the following milestone checklist before locking art production:

1. **Graybox Juice Test (Day 30):** Prototype core input + pitch-escalating audio + basic squash/tween *with placeholder rectangles* before funding final VFX. If a blank grey grid does not feel satisfying to swap, drop, or bounce, expensive 3D shaders will not save it.
2. **Define a Per-Event Juice Budget Table:** Require your tech artist and audio designer to document exact millisecond caps (`swap = 120 ms`, `match clear = 220 ms`, `combo hitstop = 0–50 ms`, `level-win banner = <= 3.5 s skippable`) and enforce a **polyphony cap** on collision SFX.
3. **Separate "Clip Juice" from "Hour-10 Juice":** [*Ballionaire*](./20_peglin.md) and [*Peggle*](./10_peggle.md) prove outrageous popups convert viewers on YouTube/TikTok, but always pair maximalist spectacle with **skip controls**, **turbo speed**, and **particle/shake toggles** so power users never churn from fatigue.
4. **Budget Audio Footprint Early for Mobile F2P:** Follow PopCap's *Peggle Blast* discipline—MIDI/modular stems and pitched one-shots keep audio under **5–10 MB**, protecting mobile store download conversion while preserving dynamic musical depth.
5. **Instrument Mute Rate in Soft Launch:** Track the `% of players muting SFX/music by D3`. An abnormal spike (>60% on a sound-forward game) diagnoses harsh pitch scaling, repetitive announcer barks, or audio clipping—cheaper to fix in audio middleware than to compensate with UA spend.

---

## References

- Apple Developer Documentation. (2024–2026). *Core Haptics* & *Human Interface Guidelines: Playing Haptics*. [developer.apple.com/documentation/corehaptics](https://developer.apple.com/documentation/corehaptics) · [developer.apple.com/design/human-interface-guidelines/playing-haptics](https://developer.apple.com/design/human-interface-guidelines/playing-haptics)
- Brown, M. / Game Maker's Toolkit. (2015). *Secrets of Game Feel and Juice*. [youtube.com/watch?v=216_5nu4aVQ](https://www.youtube.com/watch?v=216_5nu4aVQ)
- Encyclopedia of Ludic Terms. (2026). *Game Feel*. [eolt.org/articles/game-feel/](https://eolt.org/articles/game-feel/)
- Game Developer. (2025). *Lumines Arise developer Enhance is forever chasing God*. [gamedeveloper.com/production/lumines-arise-developer-enhance-is-forever-chasing-god](https://www.gamedeveloper.com/production/lumines-arise-developer-enhance-is-forever-chasing-god)
- Jonasson, M., & Purho, P. (2012). *Juice It or Lose It* (Nordic Game / GDC Europe 2012). [youtube.com/watch?v=Fy0aCDmgnxg](https://www.youtube.com/watch?v=Fy0aCDmgnxg) · [gdcvault.com/play/1016789/Juice-It-or-Lose](https://gdcvault.com/play/1016789/Juice-It-or-Lose)
- Karvande, H. / Naavik. (2025). *The Royal Blueprint: Easy to Copy … Or Not?* [naavik.co/digest/why-dream-games-success-is-a-challenge-to-replicate/](https://naavik.co/digest/why-dream-games-success-is-a-challenge-to-replicate/)
- Mattingly, R., Shumate, J., & Whitmore, G. / PopCap. (2015). *Peggle Blast: Big Concepts, Small Project* (GDC Vault). [gdcvault.com/play/1022188/Peggle-Blast-Big-Concepts-Small](https://www.gdcvault.com/play/1022188/Peggle-Blast-Big-Concepts-Small)
- MKAU Gaming. (2026). *Haptic Heavens: How The Nintendo Switch 2 Joy-Cons Redefine Gaming Immersion*. [mkaugaming.com/haptic-heavens-how-the-nintendo-switch-2-joy-cons-redefine-gaming-immersion/](https://www.mkaugaming.com/haptic-heavens-how-the-nintendo-switch-2-joy-cons-redefine-gaming-immersion/)
- Nijman, J. W. / Vlambeer. (2013). *The Art of Screenshake* (INDIGO Classes 2013). [youtube.com/watch?v=AJdEqssNZ-U](https://www.youtube.com/watch?v=AJdEqssNZ-U)
- PC Gamer. (2024). *Ballionaire Review*. [pcgamer.com/games/roguelike/ballionaire-review/](https://www.pcgamer.com/games/roguelike/ballionaire-review/)
- Pichlmair, M., & Johansen, M. (2020). *Designing Game Feel: A Survey*. [arxiv.org/html/2011.09201v1](https://arxiv.org/html/2011.09201v1)
- Puzzlebyrinth. (2026). *Soundtrack: Tetris Effect: Connected — every rotation adds a note to the song*. [puzzlebyrinth.com/en/articles/ost-tetris-effect-connected](https://puzzlebyrinth.com/en/articles/ost-tetris-effect-connected)
- Splice. (2019). *Hydelic on creating music for Tetris Effect, their creative process, and more*. [splice.com/blog/hydelic-q-and-a/](https://splice.com/blog/hydelic-q-and-a/)
- Steam Store. *Peggle Deluxe* ([App 3480](https://store.steampowered.com/app/3480/)), *Tetris Effect: Connected* ([App 1003590](https://store.steampowered.com/app/1003590/)), *Ballionaire* ([App 2667120](https://store.steampowered.com/app/2667120/)).
- Swink, S. (2009). *Game Feel: A Game Designer's Guide to Virtual Sensation*. Routledge / Morgan Kaufmann. [routledge.com/Game-Feel-A-Game-Designers-Guide-to-Virtual-Sensation/Swink/p/book/9780123743282](https://www.routledge.com/Game-Feel-A-Game-Designers-Guide-to-Virtual-Sensation/Swink/p/book/9780123743282)
- VGMdb. (2025). *Peggle Soundtrack Credits*. [vgmdb.net/product/21395](https://vgmdb.net/product/21395)
- Wikipedia. (2026). *Peggle*. [en.wikipedia.org/wiki/Peggle](https://en.wikipedia.org/wiki/Peggle)

[← Topic Index](../README.md) | [← Previous](./23_match_factory_color_block_jam_and_pixel_flow.md) | [Next →](./25_board_algorithms_rng_solvability_and_dda.md)
