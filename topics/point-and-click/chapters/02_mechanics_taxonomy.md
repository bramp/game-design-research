[← Topic Index](../README.md) | [← Previous](./01_history_of_genre.md) | [Next →](./03_critical_game_compendium.md)

# Chapter 2: Taxonomy of Adventure Game Mechanics — What Worked, What Failed, and Why

If Chapter 1 charted *when* and *why* the point-and-click adventure rose, crashed, and mutated, Chapter 2 dissects the **mechanical grammar** beneath those cycles. Unlike systemic genres—strategy games, roguelikes, or physics sandboxes—where designers can iterate by playing their own emergent rulesets, graphic adventures are built from hand-authored state machines and bespoke narrative clues. As Jimmy Maher observes, *"A designer of an adventure game, who knows all of the puzzles already, cannot"* play her own game to judge fairness, making adventures uniquely vulnerable to accidental hostility whenever schedules slip ([The Digital Antiquarian, 2015a](https://www.filfre.net/2015/07/the-14-deadly-sins-of-graphic-adventure-design/)). Every interaction verb, camera perspective, inventory abstraction, dialogue architecture, and puzzle gate constitutes an implicit **usability contract** between author and player. Reducing extraneous cognitive load—solving Donald Norman's *"tyranny of the blank screen"* via Ben Shneiderman's **direct manipulation** ([Fernández-Vara, 2008](https://clarafv.com/wp-content/uploads/2014/07/extending-experiences-book-chapter.pdf))—preserves mental bandwidth for insight. Conflating opacity, tedium, or silent punishment with intelligence shatters player trust.

This chapter classifies adventure mechanics across five structural axes—**(a) interaction verbs and cursor models**, **(b) movement and camera models**, **(c) inventory and combinatorics**, **(d) dialogue architectures**, and **(e) puzzle archetypes, theoretical frameworks, and failure modes**—synthesizing empirical history with canonical design scholarship from Ron Gilbert, Graham Nelson, Andrew Plotkin, Clara Fernández-Vara, and Jimmy Maher.

---

## Structural Taxonomy Diagram

```mermaid
flowchart TD
    Root["Adventure Game Mechanics Taxonomy"]
    Root --> V["(a) Interaction Verbs & Cursors"]
    Root --> M["(b) Movement & Camera Models"]
    Root --> I["(c) Inventory & Combinatorics"]
    Root --> D["(d) Dialogue Architectures"]
    Root --> P["(e) Puzzles & Failure Modes"]

    V --> V1["Text Parser (Zork, AGI)"]
    V --> V2["Verb List / Matrix (SCUMM, MacVenture)"]
    V --> V3["Verb Coin / 3-Icon (Full Throttle, CoMI)"]
    V --> V4["Context-Sensitive (KQ7, Broken Sword, TLJ)"]
    V --> V5["Diegetic / Non-Verbal (Loom, Machinarium)"]

    M --> M1["Flip-Screen 2D (AGI, early SCUMM)"]
    M --> M2["Scrolling 2D (late SCUMM, Wadjet Eye)"]
    M --> M3["First-Person Node (MacVenture, Myst, Riven)"]
    M --> M4["Tank 3D (Grim Fandango)"]
    M --> M5["Direct Navmesh / Grid (Disco Elysium, Blue Prince)"]

    I --> I1["Flat Bag (Classic Sierra & LucasArts)"]
    I --> I2["Spatial / Drag-Drop (MacVenture, CoMI, RtMI)"]
    I --> I3["Crafting & Close-Up (TLJ, Broken Sword)"]
    I --> I4["Zero-Inventory / Log (Myst, Obra Dinn, Golden Idol)"]

    D --> D1["Topic Icons (Broken Sword)"]
    D --> D2["Branching Trees (Monkey Island)"]
    D --> D3["Timed & Silence (Telltale Walking Dead)"]
    D --> D4["Skill-Check RPG (Disco Elysium)"]
    D --> D5["Cross-Examination (Ace Attorney, Hotel Dusk)"]

    P --> P1["Contracts (Gilbert, Nelson, Plotkin, Maher)"]
    P --> P2["Failures (Moon Logic, Pixel Hunt, Dead Ends)"]
    P --> P3["Hazards (Mazes, Arcade, Slider Minigames)"]
    P --> P4["Deduction Matrices (Obra Dinn, Golden Idol, Roottrees)"]
```

---

## 2.1 Interaction Verbs and Cursor Models

The defining UI arc of the adventure genre runs from **open-ended linguistic recall** to **constrained visual recognition**, punctuated by bold non-verbal experiments.

### Text Parsers (*Colossal Cave*, Infocom, Sierra AGI/SCI0)
Text parsers maximized expressive range. Infocom's Z-machine processed complex multi-clause English sentences, enabling nuanced spatial actions and `ASK X ABOUT Y` NPC queries pioneered by *Deadline* (1982) ([Wikipedia, Zork](https://en.wikipedia.org/wiki/Zork); [Wikipedia, Adventure game](https://en.wikipedia.org/wiki/Adventure_game)). Clara Fernández-Vara frames parser play through Nick Montfort's **diegetic, hypodiegetic, and extradiegetic** levels and four-voice interactive-fiction polyphony—player command, parser echo, narrator prose, and system messages—creating a dense literary dialogue ([Fernández-Vara, 2008](https://clarafv.com/wp-content/uploads/2014/07/extending-experiences-book-chapter.pdf)). Yet commercial parsers imposed corrosive **guess-the-verb** friction. Ron Gilbert famously vented over *King's Quest*-era parsers failing to reconcile *bush*, *plant*, and *shrubbery* ([The Digital Antiquarian, 2015b](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/)), motivating his Rule #10: *"Reward intent"* rather than forcing players to *"second-guess the parser"* ([Gilbert, 1989/2004](https://grumpygamer.com/why_adventure_games_suck/)). When grafted onto bitmap rooms—*Mystery House*'s rigid `MOVE` cabinet expectation or *Space Quest*'s hybrid AGI parser—the mismatch worsened, exposing an ironic gap between visible artwork and hidden internal noun dictionaries ([The Digital Antiquarian, 2011b](https://www.filfre.net/2011/10/mystery-house-part-2/); [The Digital Antiquarian, 2015a](https://www.filfre.net/2015/07/the-14-deadly-sins-of-graphic-adventure-design/)).

### Verb Lists and Permanent Matrices (MacVenture, SCUMM)
Replacing typing with clickable verbs—eight verbs in ICOM's *Uninvited* (1986) or the persistent lower-screen verb matrix in Lucasfilm's *Maniac Mansion* (1987)—cured blank-screen paralysis by rendering the **action grammar continuously visible** ([Wikipedia, SCUMM](https://en.wikipedia.org/wiki/SCUMM); [The Digital Antiquarian, 2015b](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/)). Even fixed lists failed when authored carelessly: Maher notes *Uninvited* inflicted clickable "guess-the-verb" when bathroom water taps rejected `OPERATE` and demanded `OPEN` or `CLOSE` (later patched) ([The Digital Antiquarian, 2015a](https://www.filfre.net/2015/07/the-14-deadly-sins-of-graphic-adventure-design/)). Worse, permanent verb matrices claimed substantial vertical real estate on low-resolution 320×200 CRTs, sacrificing cinematic composition for grammatical clarity.

### Verb Coins and Minimal Icon Wheels (*Full Throttle*, *Curse of Monkey Island*)
To reclaim 100% full-screen animation during the CD-ROM boom, LucasArts collapsed static verb bars into **on-demand radial menus**. *Full Throttle* (1995) reduced protagonist Ben's actions to three biker icons—a **skull** (eyes/mouth: look or talk), a **raised fist** (manipulate/punch), and a **leather boot** (kick)—teaching tone on screen one when kicking down a locked bar door replaces traditional cleverness ([The Digital Antiquarian, 2021a](https://www.filfre.net/2021/07/full-throttle/)). *The Curse of Monkey Island* (1997) refined that chassis into the gold **verb coin**—hand, skull, and parrot—popping open over hotspots while reserving right-click as a single-tap shortcut to the most obvious default action ([Wikipedia, The Curse of Monkey Island](https://en.wikipedia.org/wiki/The_Curse_of_Monkey_Island)). Verb coins hit an enviable Pareto frontier: full-bleed artwork, minimal cursor travel, and preserved multi-verb comedy. Their chief liability surfaced on touchscreens lacking cursor-hover states.

### Context-Sensitive 1-Click and 2-Button Cursors (*KQ7*, *Broken Sword*, *TLJ*, *RtMI*)
From 1994 onward, mainstream studios moved verbs off menus and **directly onto hotspots**. *King's Quest VII* (1994) adopted a one-click smart cursor ([The Digital Antiquarian, 2021b](https://www.filfre.net/2021/08/making-sierra-pay/)). *Broken Sword* (1996) codified Europe's two-button contextual idiom ([Wikipedia, Broken Sword](https://en.wikipedia.org/wiki/Broken_Sword:_The_Shadow_of_the_Templars)). *The Longest Journey* (1999) added explicit color signposting: a default arrow turned **red** for room exits and **light blue** for multi-action hotspots presenting Eye, Mouth, or Hand icons ([Wikipedia, The Longest Journey](https://en.wikipedia.org/wiki/The_Longest_Journey_(video_game))). Later, *Return to Monkey Island* (2022) coupled contextual pointers with explicit **action tooltips** previews ([Wikipedia, Return to Monkey Island](https://en.wikipedia.org/wiki/Return_to_Monkey_Island)), while *Disco Elysium* (2019) surfaced interactables outright via glowing green orb hotspots and object outlines. Context-sensitive cursors dramatically accelerate onboarding and gamepad/mobile parity—but impose an acknowledged trade-off: **collapsing verb permutations reduces comedic sandbox surprise** and occasionally telegraphs whether a prop currently matters.

### Diegetic & Non-Verbal Grammars (*Loom*, *Machinarium*)
Two celebrated outliers bypassed linguistic verbs entirely:
- **Musical Distaff (*Loom*, 1990):** Brian Moriarty replaced verbs and inventories with **four-note musical drafts** played on a distaff—spells invertible in pitch order to reverse effects (e.g., *Open* backward becomes *Close*). Standard mode displayed notes visually; Expert forced play strictly by ear ([Wikipedia, Loom](https://en.wikipedia.org/wiki/Loom_(video_game))). Product lesson: extraordinary thematic unity, paired with real accessibility friction for non-musical or tone-deaf players.
- **Thought Bubbles (*Machinarium*, 2009):** Amanita Design removed *both* verbs and written dialogue, substituting **animated thought bubbles** and a **strict reach-radius rule** (distant props do not respond until Josef walks close or extends his body) ([Wikipedia, Machinarium](https://en.wikipedia.org/wiki/Machinarium)). The payoff was global, zero-localization reach (>4M sold); the cost was occasional uncertainty over whether silent props were unreachable or merely decorative.

---

## 2.2 Movement and Camera Models

Locomotion governs how cleanly players construct cognitive maps—and how much mechanical tax separates insight from execution.

- **Flip-Screen 2D (AGI, SCI0, early SCUMM):** Static, single-frame rooms kept AGI vector storage tiny (0.5–2.5 KB per screen, depth-sorted across 15 Z-axis priority planes) and displayed every exit simultaneously ([The Digital Antiquarian, 2013](https://www.filfre.net/2013/07/the-unmaking-and-remaking-of-sierra-on-line/)). Failures arose from perspective death traps (*King's Quest*'s castle moat edge) or non-Euclidean cuts (*Mystery House*) ([The Digital Antiquarian, 2011b](https://www.filfre.net/2011/10/mystery-house-part-2/)).
- **Scrolling 2D & Parallax (late SCUMM, Daedalic, Wadjet Eye):** Wider illustrated vistas reduced abrupt transitions and elevated visual staging (*Curse of Monkey Island*, *Broken Sword*), though oversized rooms risked backtracking fatigue—remedied today via double-click instant exits and fast-walk toggles.
- **First-Person Node Navigation (MacVenture, *Myst*, *Riven*):** Pre-rendered static frames eliminated avatar animation cost, allowing five core creators on *Myst* to build monumental worlds ([The Digital Antiquarian, 2020](https://www.filfre.net/2020/02/myst-or-the-drawbacks-to-success/)). Discontinuous camera jumps, however, disorient mental maps and conceal levers just outside single sightlines. *Riven* largely conquered this via disciplined sightlines and recurring geographic landmarks ([The Digital Antiquarian, 2024](https://www.filfre.net/2024/05/riven/)).
- **Tank 3D Controls (*Grim Fandango*, 1998):** Seeking authored fixed-camera noir inside real-time 3D geometry, *Grim Fandango* imposed character-relative turning—alienating mouse-and-keyboard adventure audiences ([Wikipedia, Grim Fandango](https://en.wikipedia.org/wiki/Grim_Fandango)). Double Fine's 2015 remaster tacitly validated that critique by integrating modder Tobias Pfaff's point-and-click scheme. Yet its **head-turning object gaze**—Manny glancing subtly at nearby interactables—remains a textbook diegetic affordance.
- **Direct Navmesh & Spatial Drafting (*Disco Elysium*, *Blue Prince*):** Elevated isometric navmeshes dissolve occlusion errors and awkward steering ([Wikipedia, Disco Elysium](https://en.wikipedia.org/wiki/Disco_Elysium)). *Blue Prince* (2025) pushed further by turning navigation itself into a **resource-drafting puzzle**: mapping a 9×5 mansion grid where unopened doors draft floorplans inside a daily 50-step budget ([Wikipedia, Blue Prince](https://en.wikipedia.org/wiki/Blue_Prince)).

---

## 2.3 Inventory and Combinatorics

Inventory scale controls combinatorial explosion. Fernández-Vara calls classic inventories a *"festival of combinatorics"* ([Fernández-Vara, 2008](https://clarafv.com/wp-content/uploads/2014/07/extending-experiences-book-chapter.pdf)): carrying **N** items in a room with **M** hotspots creates roughly **N × M** world pairings plus **N(N−1)/2** intra-inventory combines. Holding 10 items amid 15 hotspots yields **195 potential brute-force trials in one room alone**—explaining why distrustful players quickly devolve into mindless "try everything on everything."

- **Flat Bags & Clutter Traps:** Maher's Sin #2 spotlights *Uninvited*'s toxic union of a **limited-capacity bag with mountains of takeable junk**: because nonsensical solutions erased trust, players shuttled back and forth carrying rotating debris loads ([The Digital Antiquarian, 2015a](https://www.filfre.net/2015/07/the-14-deadly-sins-of-graphic-adventure-design/)). LucasArts prevented bloat by consuming spent items cleanly and scheduling **inventory-culling bottleneck gates** in dependency charts ([Gilbert, 2014](https://grumpygamer.com/puzzle_dependency_charts/)).
- **Spatial, Drag-Drop & Nested Containers:** MacVenture popularized Finder-style draggable items, hollow nested containers, and a "SELF" target window ([Wikipedia, MacVenture](https://en.wikipedia.org/wiki/MacVenture)). *Curse of Monkey Island* employed a chest overlay ([Wikipedia, The Curse of Monkey Island](https://en.wikipedia.org/wiki/The_Curse_of_Monkey_Island)), streamlined in *Return to Monkey Island* ([Wikipedia, Return to Monkey Island](https://en.wikipedia.org/wiki/Return_to_Monkey_Island)). Tactile affordances boost physical charm, though forgotten items buried inside unopened envelopes create needless friction.
- **Crafting & Close-Up Inspection:** *The Longest Journey* added dedicated **close-up inspection views** (revealing hidden latches inside props) and flashed matching items when hovering valid targets—trading purist discovery for faster pace ([Wikipedia, The Longest Journey](https://en.wikipedia.org/wiki/The_Longest_Journey_(video_game))). Multi-step crafting delights when physically grounded (diamond + band = ring in *Curse*) yet collapses into parody in *Gabriel Knight 3*'s tape-syrup-cat-hair mustache chain ([Wolpaw, 2000b](https://www.oldmanmurray.com/features/78.html)).
- **Zero-Inventory & Epistemic Deduction UIs:** *Myst* and *Loom* discarded pockets altogether ([The Digital Antiquarian, 2020](https://www.filfre.net/2020/02/myst-or-the-drawbacks-to-success/); [Wikipedia, Loom](https://en.wikipedia.org/wiki/Loom_(video_game))). Contemporary deduction hits (*Obra Dinn*, *Golden Idol*, *Roottrees*) replace material pockets with **knowledge inventories**—word banks, passenger manifests, and search-engine transcripts—reframing the loop from *"what can I carry?"* to *"what can I prove?"* ([Wikipedia, Return of the Obra Dinn](https://en.wikipedia.org/wiki/Return_of_the_Obra_Dinn); [Wikipedia, The Case of the Golden Idol](https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol); [Wikipedia, The Roottrees are Dead](https://en.wikipedia.org/wiki/The_Roottrees_are_Dead)).

---

## 2.4 Dialogue Architectures

As voice acting and mature writing eclipsed simple treasure hunts, conversation evolved from expository lore into core gameplay:

1. **Topic Icons (*Broken Sword*, 1996):** Screen-edge thumbnail glyphs eliminated reading-then-hearing redundancy on CD talkies and preserved comic surprise in George Stobbart's spoken lines—failing only when vague icons masked tonal intent ([Wikipedia, Broken Sword](https://en.wikipedia.org/wiki/Broken_Sword:_The_Shadow_of_the_Templars)).
2. **Branching Trees & Verb Puzzles (*Monkey Island*):** Stateful LucasArts dialogue trees doubled as memory puzzles. Fernández-Vara highlights *The Secret of Monkey Island*'s **insult sword fighting** as a landmark dialogue-learning system: losing teaches witty barbs players later match against rivals' comebacks ([Fernández-Vara, 2008](https://clarafv.com/wp-content/uploads/2014/07/extending-experiences-book-chapter.pdf)). Wordplay poses acute localization risks—non-English versions of *Curse of Monkey Island* deleted the entire *"A Pirate I Was Meant to Be"* song because the un-rhymeable word *orange* broke across languages ([Wikipedia, The Curse of Monkey Island](https://en.wikipedia.org/wiki/The_Curse_of_Monkey_Island)).
3. **Timed Choices & Silence (Telltale, 2012):** *The Walking Dead* paired shrinking countdown bars with an explicit silence (`...`) option and determinant *"will remember that"* memory flags ([Wikipedia, The Walking Dead](https://en.wikipedia.org/wiki/The_Walking_Dead_(video_game))). *Worked well*: fierce emotional immediacy without exponential branch budgets. *Failed when*: converging plot endpoints bred replay cynicism over the illusion of choice.
4. **Skill-Check RPG Interiority (*Disco Elysium*, 2019):** Fragmenting Harry Du Bois's mind into **24 competing internal voices** across four attributes, passive checks, **2d6 active rolls**, and the Thought Cabinet pioneered **failing forward**—botching a check often unleashed richer, funnier branches across >1.2M voiced words ([Wikipedia, Disco Elysium](https://en.wikipedia.org/wiki/Disco_Elysium)). Remaining friction: compulsive save-scumming on high-stakes red checks and sheer reading volume.
5. **Contradiction & Cross-Examination (*Ace Attorney*, *Hotel Dusk*):** Shu Takumi's *Press / Present* courtroom loop turned testimony into crisp evidence auditing under a five-exclamation penalty bar ([Wikipedia, Phoenix Wright: Ace Attorney](https://en.wikipedia.org/wiki/Phoenix_Wright:_Ace_Attorney)); *Hotel Dusk* layered an emotional **anger meter** that forced restarts if players pushed too aggressively ([Wikipedia, Hotel Dusk: Room 215](https://en.wikipedia.org/wiki/Hotel_Dusk:_Room_215)). Weakness: rigid statement flagging when valid proof logically contradicts an adjacent sentence.

---

## 2.5 Theoretical Frameworks & Design Contracts

Four landmark frameworks codify what separates fair intellectual play from abusive design:

### Ron Gilbert's 12 Rules of Thumb (1989/2004) & Dependency Charts (2014)
Targeting "Hollywood Envy" and bloated \$40–\$50 padding (preferring focused 4–5 hour stories), Gilbert enumerated twelve rules ([Gilbert, 1989/2004](https://grumpygamer.com/why_adventure_games_suck/)): **(1)** clear end objective; **(2)** obvious sub-goals; **(3)** live and learn (no learn-by-death); **(4)** avoid backwards puzzles (crevice before rope); **(5)** eliminate *"I forgot to pick it up"* treks; **(6)** puzzles must advance story; **(7)** replace real time with **"Hollywood time"** (10% breeze, 10% fail, 80% nick-of-time); **(8)** incremental reward; **(9)** ban arbitrary puzzles; **(10)** reward intent; **(11)** no unconnected off-screen events; and **(12)** give options rather than *"caging the player."*

In 2014, Gilbert published his **Puzzle Dependency Chart** method (honed on *Indiana Jones and the Last Crusade* with David Fox and Noah Falstein, and perfected on *Monkey Island*): directed acyclic **dependency graphs**—not prose flowcharts—built *backward* from the climax left-to-right ([Gilbert, 2014](https://grumpygamer.com/puzzle_dependency_charts/)). Healthy acts trace a **diamond topology**, fanning out into parallel goals (satisfying Rule #12) before converging through a tight bottleneck gate that resets stakes and culls spent inventory.

### Graham Nelson's Player's Bill of Rights (1990s)
Via Laralyn McWilliams's 2013 adaptation from *The Craft of Adventure*, twelve rights forbid: unwarned death; unclear direction or bizarre unlikely tasks (McWilliams cites *Kyrandia 3*'s eel-fertilized sesame seeds); requiring past-life experience; unwarned lock-out; boring busywork; unspecified interactions/synonyms; poor UI; heavy luck; failing to **understand a puzzle once solved**; cruel dead ends/red herrings; hidden progress; and poor value—noting Nelson dropped an older *"not to need to be American"* clause ([McWilliams, 2013](https://www.gamedeveloper.com/design/the-player-s-bill-of-rights)).

### Andrew Plotkin's Zarfian Cruelty Scale (1996; rev. 2019)
Crucially separating **puzzle difficulty** from **state-management forgiveness**, Plotkin grades games across five tiers ([Plotkin, 2019](https://eblong.com/zarf/essays/cruelty-revisited.html)): **Merciful** (unwinnable states impossible), **Polite** (loss only via instant, unmistakable death/ending), **Tough** (delayed loss caused by visibly risky choices), **Nasty** (subtle errors lock victory later—survivable with saves), and **Cruel** (innocent early actions silently doom play hours ahead). His 2019 revisit emphasized how ubiquitous `UNDO`, Twine/choice fiction, and **diegetic time loops** (*Spider and Web*, *Outer Wilds*, *Hadean Lands*'s `GO TO` recall) transformed resets into expressive mechanics.

### Jimmy Maher's 14 Deadly Sins (2015)
Auditing *Space Quest* and *Uninvited* (1986), Maher grouped classic failures across four domains ([The Digital Antiquarian, 2015a](https://www.filfre.net/2015/07/the-14-deadly-sins-of-graphic-adventure-design/)): *Puzzle Fairness* (brute-force solutions, junk clutter, misleading prompts like *Uninvited*'s bobbing head); *State & Time Traps* (unforeshadowed deaths, hidden lock-outs, hard simulation timers, missable dynamic NPCs like *Space Quest*'s scientist, RNG gambling slots); *Interface & Tone* (hunt-the-pixel, clickable guess-the-verb, rigid `XX-XX-XX` formats, insulting death messages); and *Process Failure* (competitor phobia and **skipping playtesting**—contrasting Sierra's pre-1987 zero-tester norm against Infocom's ~10 internal plus 15–20 external testers).

---

## 2.6 Puzzle Archetypes and Failure Modes

- **"Moon Logic":** Private associative leaps obliterate holistic trust—Maher insists *"an adventure can only be as good as its worst puzzle"* ([The Digital Antiquarian, 2015a](https://www.filfre.net/2015/07/the-14-deadly-sins-of-graphic-adventure-design/)). Classic offenders (*Uninvited*'s spider-phobic ghost; *Gabriel Knight 3*'s cat-hair mustache to mimic clean-shaven Detective Mosely) permanently taint every subsequent scene with suspicion ([Wolpaw, 2000b](https://www.oldmanmurray.com/features/78.html)).
- **Pixel Hunting & Angle Sensitivity:** High-detail 1990s VGA/SVGA art concealed critical tiny hotspots, spawning mouse-sweeping "lawnmowering." Even blocky 1986 AGI suffered its cousin: *Space Quest*'s escape capsule yielded its clue only from a **specific standing angle** ([The Digital Antiquarian, 2015a](https://www.filfre.net/2015/07/the-14-deadly-sins-of-graphic-adventure-design/)). Modern hotspot-highlight keys cleanly extinguish this defect.
- **Backwards Puzzles & Dead Ends:** Demanding items before showing obstacles (*Space Quest*'s skimmer/jetpack refusal; *Uninvited*'s front door locking behind the missed mailbox) inflicts Zarfian *Cruelty* ([The Digital Antiquarian, 2015a](https://www.filfre.net/2015/07/the-14-deadly-sins-of-graphic-adventure-design/)). By contrast, demanding puzzles like *Riven*'s base-25 number system stay *Merciful* because every rule is diegetically taught in-world ([The Digital Antiquarian, 2024](https://www.filfre.net/2024/05/riven/)).
- **Forced Timing & Pseudo-Action Sequences:** Maher exposes *Full Throttle*'s INSANE bike combat and demolition derby as **disguised puzzles players could fail mechanically even after deducing the solution**—compounded by a cliff-edge cargo-plane timer ([The Digital Antiquarian, 2021a](https://www.filfre.net/2021/07/full-throttle/)). Optional skips (*Curse of Monkey Island*'s crew-assisted sea battles) or Hollywood-time checkpoints prevent genre whiplash ([Wikipedia, The Curse of Monkey Island](https://en.wikipedia.org/wiki/The_Curse_of_Monkey_Island)).
- **Mazes:** Imported from caving heritage and disk limits (*Colossal Cave*, *Mystery House*, *King's Quest*'s beanstalk), repetitive blank mazes waste time without insight—redeemed only when rebuilt as explicit spatial strategy (*Blue Prince*) ([The Digital Antiquarian, 2011a](https://www.filfre.net/2011/05/will-crowthers-adventure-part-1/); [The Digital Antiquarian, 2011b](https://www.filfre.net/2011/10/mystery-house-part-2/); [Wikipedia, Blue Prince](https://en.wikipedia.org/wiki/Blue_Prince)).
- **Slider / Towers of Hanoi / Embedded Minigames:** Abstract logic boards (*The 7th Guest*'s 21 puzzles, Sierra's RNG slots) sever mechanics from drama, violating Gilbert Rule #6 ([Gilbert, 1989/2004](https://grumpygamer.com/why_adventure_games_suck/); [Wikipedia, The 7th Guest](https://en.wikipedia.org/wiki/The_7th_Guest)). They succeed only when the anthology *is* the product promise (*Professor Layton*, >20M units, cushioned by hint coins and Granny Riddleton) or when paired with **built-in scaffolding valves**—*The 7th Guest*'s three-consult auto-solve book, *Machinarium*'s sketch walkthrough minigame, or *Return to Monkey Island*'s progressive hint book ([Wikipedia, Professor Layton](https://en.wikipedia.org/wiki/Professor_Layton); [Wikipedia, Machinarium](https://en.wikipedia.org/wiki/Machinarium); [Wikipedia, Return to Monkey Island](https://en.wikipedia.org/wiki/Return_to_Monkey_Island)).
- **Deduction Matrices (The Modern Gold Standard):** Contemporary breakthroughs deliver genuinely *hard* reasoning inside 100% *Merciful* containers by blocking brute-force guessing mathematically:
  - ***Return of the Obra Dinn* (2018):** Locks identities strictly in **trios** (two near the end)—turning random guessing across 60 souls exponentially futile while delivering unmistakable confirmation ([Wikipedia, Return of the Obra Dinn](https://en.wikipedia.org/wiki/Return_of_the_Obra_Dinn)).
  - ***The Case of the Golden Idol* (2022):** Separates **Exploring** from **Thinking**, validating fill-in-the-blank scenes with tiered error counts (*zero*, *≤2*, or *>2* errors) so players localize flaws without spoilers ([Wikipedia, The Case of the Golden Idol](https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol)).
  - ***The Roottrees are Dead* (2025):** Extends batched validation to 1998-era archival research across a sprawling family tree ([Wikipedia, The Roottrees are Dead](https://en.wikipedia.org/wiki/The_Roottrees_are_Dead)).

### Built-In Hint & Accessibility Scaffolding
Historically, third-party hint books and magazine hotlines turned puzzle friction into ancillary revenue—incentivizing obscurity rather than clarity. Modern product practice treats **gradual in-game scaffolding** as a core retention mechanism that keeps stuck players inside the authored experience rather than bouncing to full-spoiler walkthroughs. Four distinct patterns proved effective:

- **Progressive Tiered Reveal (*Return to Monkey Island*, 2022):** An in-fiction hint book layers gentle nudges into explicit answers on demand, letting players stop at the exact abstraction level needed—alongside a toggleable Casual Mode trimming multi-step puzzles ([Wikipedia, Return to Monkey Island](https://en.wikipedia.org/wiki/Return_to_Monkey_Island)).
- **Auto-Solve Safety Valve (*The 7th Guest*, 1993):** Consulting the mansion's library book three times skipped intractable board puzzles outright, preventing narrative abandonment on frustrating logic spikes ([Wikipedia, The 7th Guest](https://en.wikipedia.org/wiki/The_7th_Guest)).
- **Earned Diegetic Hints (*Machinarium*, 2009; *Professor Layton*, 2007):** *Machinarium* gated its hand-drawn room walkthrough behind a quick horizontal-shooter minigame, imposing mild playful friction against reflexive peeking ([Wikipedia, Machinarium](https://en.wikipedia.org/wiki/Machinarium)). *Professor Layton* converted exploration into economy—rewarding attentive tapping with collectible **hint coins** spendable across escalating clues ([Wikipedia, Professor Layton](https://en.wikipedia.org/wiki/Professor_Layton)).
- **Error-Count Localization (*Golden Idol*, 2022):** Rather than naming answers, color-coded validation counts (*0*, *≤2*, *>2* errors) preserve the satisfaction of self-correction while preventing aimless frustration ([Wikipedia, The Case of the Golden Idol](https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol)).

### Synthesis of Canonical Theoretical Frameworks

| Framework | Primary Author / Year | Core Analytical Unit | Primary Diagnostic Target | Blind Spot / Trade-Off |
| :--- | :--- | :--- | :--- | :--- |
| **12 Rules of Thumb** | Ron Gilbert (1989/2004) | Story-puzzle contract | Unfair death, backwards gating, parser friction, "Hollywood Envy" padding | Favors tight comedic arcs; less tailored to hostile survival fiction |
| **Puzzle Dependency Charts** | Ron Gilbert (2014) | Directed acyclic graph (diamond acts) | Dead ends, inventory bloat, linear "caging" bottlenecks | Static graph assumes authored solutions; less suited to sandbox emergence |
| **Player's Bill of Rights** | Graham Nelson / McWilliams (2013) | 12 player fairness entitlements | Unlikely leaps (*Kyrandia 3*), busywork, lock-outs, cultural assumptions | Subjective boundary between "hard but fair" and "unlikely" |
| **Zarfian Cruelty Scale** | Andrew Plotkin (1996/2019) | 5 save/recovery tiers (*Merciful*→*Cruel*) | Soft-locks, delayed unrecoverable failures, reset ergonomics | Does not evaluate puzzle quality or writing clarity independently |
| **14 Deadly Sins** | Jimmy Maher (2015a) | Design + QA production audit | *Space Quest*/*Uninvited* flaws; zero-playtest studio culture | Polemical tone occasionally discounts nostalgic comedy deaths |
| **Direct Manipulation & Diegetic Layers** | Clara Fernández-Vara (2008) | UI abstraction & Montfort narrative levels | Blank-screen paralysis, combinatorics explosion, four-voice polyphony | Literary/HCI focus under-indexes commercial unit economics |

Together, these frameworks expose a striking historical convergence: **fairness is not ease**. Both *Riven*'s demanding base-25 arithmetic and *Obra Dinn*'s 60-person maritime ledger achieve legendary difficulty precisely because they uphold Nelson's retrospective comprehension, Plotkin's *Merciful* state graph, and Maher's demand that every clue live visibly inside the game world ([The Digital Antiquarian, 2024](https://www.filfre.net/2024/05/riven/); [Wikipedia, Return of the Obra Dinn](https://en.wikipedia.org/wiki/Return_of_the_Obra_Dinn)).

---

## Comparative Matrix: Worked Well vs. Failed & Why

| Category | Pattern | Worked Well (Why) | Failed & Why | Exemplars |
| :--- | :--- | :--- | :--- | :--- |
| **Verbs** | Text Parser | Deep prose agency; `ASK X ABOUT Y` nuance | Blank-screen paralysis; *bush/plant/shrubbery* synonym traps | *Zork*, *Deadline*, *King's Quest* |
| **Verbs** | Verb Matrix / Coin | Exposes grammar; coin frees 100% viewport | Space loss (matrix); touch/hover friction; bad labels (*OPERATE*) | *Maniac Mansion*, *Full Throttle*, *CoMI* |
| **Verbs** | Context-Sensitive | Fast onboarding; mobile/gamepad friendly; tooltips | Collapses comedic verb play; telegraphs hotspot state | *KQ7*, *Broken Sword*, *TLJ*, *RtMI* |
| **Verbs** | Non-Verbal / Diegetic | Zero translation cost (>4M sold); total thematic unity | Pitch-accessibility barrier; unclear non-reactive props | *Loom*, *Machinarium* |
| **Camera** | Flip-Screen / Scroll 2D | Clear framing; cheap assets; fast scene read | Perspective deaths; wide-room backtracking fatigue | *King's Quest*, *Old Skies* |
| **Camera** | First-Person Node | High visual return per dollar (5-person *Myst*) | Disorienting cuts; hidden switches outside angle | *Myst*, *Riven*, *MacVenture* |
| **Camera** | Tank 3D | Preserved authored 3D cinematography | Awkward steering; patched out in 2015 remaster | *Grim Fandango* |
| **Camera** | Navmesh / Grid Draft | Smooth flow; navigation becomes core strategy | Higher 3D/pathing or balance-testing overhead | *Disco Elysium*, *Blue Prince* |
| **Inventory** | Flat Bag + Clutter | Simple for tight item counts (<10) | N × M brute-force tedium; capacity juggling | *Uninvited*, *Space Quest* |
| **Inventory** | Spatial / Drag-Drop | Tactile physical feel; clear pairing feedback | Hidden items forgotten inside nested containers | *MacVenture*, *CoMI*, *RtMI* |
| **Inventory** | Zero-Inv / Knowledge Log | Replaces hoarding with empirical deduction | Less suited to slapstick tool improvisation | *Myst*, *Obra Dinn*, *Golden Idol* |
| **Dialogue** | Topic Icons | Avoids read-then-hear redundancy; keeps surprise | Ambiguous glyph tone risks unintended branches | *Broken Sword* |
| **Dialogue** | Branching / Verb Duels | Rich lore; insult combat turns talk into fair puzzle | Costly VO; untranslatable puns cut abroad (*orange*) | *Monkey Island*, *TLJ* |
| **Dialogue** | Timed / Silence Flags | High dramatic tension on lean branch budgets | Illusion-of-choice cynicism upon replay | *Telltale Walking Dead* |
| **Dialogue** | Skill-Check RPG | Failing forward fuels reactivity (>5M sold) | Save-scumming temptation; >1.2M-word writing cost | *Disco Elysium* |
| **Dialogue** | Cross-Examination | Crisp logical payoff & courtroom drama | Brittle flagging on adjacent testimony lines | *Ace Attorney*, *Hotel Dusk* |
| **Puzzles** | Moon Logic / Backwards | Rare surreal comedy value only | Destroys player trust holistically (*GK3* mustache) | *Gabriel Knight 3*, *Kyrandia 3* |
| **Puzzles** | Dead Ends / Death | Tension *only* with instant rewind or time loops | *Cruel* soft-locks ruin hours; compels save-scumming | *Space Quest*, *Uninvited* |
| **Puzzles** | Arcade / Pseudo-Action | Fine as optional skippable set-pieces | Mechanical fail after solving puzzle; RNG tedium | *Full Throttle*, *Space Quest* slots |
| **Puzzles** | Pixel Hunts / Mazes | Only when transformed into systemic drafting | Pure eye-strain / mapping busywork | *Mystery House*, *Space Quest* |
| **Puzzles** | Standalone Minigames | Anthology works (*Layton* >20M) w/ hint valves | Breaks story cohesion (Rule #6) when bolted on | *The 7th Guest*, *Professor Layton* |
| **Puzzles** | Deduction Matrices | Hard yet *Merciful*; defeats brute-forcing | High authoring rigor; zero tolerance for clue ambiguity | *Obra Dinn*, *Golden Idol*, *Roottrees* |

---

## Concluding Product Principles

1. **Cut Extraneous Friction, Preserve Cognitive Friction:** Automate hotspot highlights, tooltips, checkpoints, and double-click travel so player bandwidth remains on genuine inference rather than pixel sweeping or UI wrestling.
2. **Mandate Cold Playtesting:** Because designers cannot un-know solutions, treat outside testers as non-negotiable infrastructure—emulating Infocom's ten-tester department rather than Sierra's pre-1987 shortcut ([The Digital Antiquarian, 2015a](https://www.filfre.net/2015/07/the-14-deadly-sins-of-graphic-adventure-design/)).
3. **Graph Dependencies Before Writing:** Author acts with Gilbert's backward-derived diamond dependency charts so players juggle parallel goals while spent inventory clears cleanly at act gates ([Gilbert, 2014](https://grumpygamer.com/puzzle_dependency_charts/)).
4. **Embed Gradual Scaffolding In-Fiction:** Progressive hint books (*Return to Monkey Island*), sketch guides (*Machinarium*), hint coins (*Professor Layton*), and tiered validation (*Golden Idol*) retain players inside the fiction instead of surrendering them to external walkthroughs.
5. **Unify Mechanic and Theme:** Never bolt untested rail-shooters, RNG gambling traps, or opaque sliding boards onto an intellectual mystery. Every puzzle verb should express the fiction—whether a four-note distaff, a whispered *Volition* check, or a ledger awaiting three verified deaths.

---

### References & Primary Sources

1. Fernández-Vara, C. (2008). *Extending Experiences*, pp. 210–227. https://clarafv.com/wp-content/uploads/2014/07/extending-experiences-book-chapter.pdf
2. Gilbert, R. (1989/2004). *Why Adventure Games Suck*. https://grumpygamer.com/why_adventure_games_suck/
3. Gilbert, R. (2014). *Puzzle Dependency Charts*. https://grumpygamer.com/puzzle_dependency_charts/
4. Maher, J. (2011a). *Will Crowther's Adventure, Part 1*. https://www.filfre.net/2011/05/will-crowthers-adventure-part-1/
5. Maher, J. (2011b). *Mystery House, Part 2*. https://www.filfre.net/2011/10/mystery-house-part-2/
6. Maher, J. (2013). *The Unmaking and Remaking of Sierra On-Line*. https://www.filfre.net/2013/07/the-unmaking-and-remaking-of-sierra-on-line/
7. Maher, J. (2015a). *The 14 Deadly Sins of Graphic-Adventure Design*. https://www.filfre.net/2015/07/the-14-deadly-sins-of-graphic-adventure-design/
8. Maher, J. (2015b). *A New Force in Games, Part 3: SCUMM*. https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/
9. Maher, J. (2020). *Myst (or, The Drawbacks to Success)*. https://www.filfre.net/2020/02/myst-or-the-drawbacks-to-success/
10. Maher, J. (2021a). *Full Throttle*. https://www.filfre.net/2021/07/full-throttle/
11. Maher, J. (2021b). *Making Sierra Pay*. https://www.filfre.net/2021/08/making-sierra-pay/
12. Maher, J. (2024). *Riven*. https://www.filfre.net/2024/05/riven/
13. McWilliams, L. (2013). *The Player's Bill of Rights*. https://www.gamedeveloper.com/design/the-player-s-bill-of-rights
14. Plotkin, A. (2019; orig. 1996). *The Zarfian Cruelty Scale, Revisited*. https://eblong.com/zarf/essays/cruelty-revisited.html
15. Wolpaw, E. (2000b). *Death of Adventure Games, Page 2*. https://www.oldmanmurray.com/features/78.html
16. Wikipedia — *Adventure game*: https://en.wikipedia.org/wiki/Adventure_game
17. Wikipedia — *Blue Prince*: https://en.wikipedia.org/wiki/Blue_Prince
18. Wikipedia — *Broken Sword: The Shadow of the Templars*: https://en.wikipedia.org/wiki/Broken_Sword:_The_Shadow_of_the_Templars
19. Wikipedia — *The Case of the Golden Idol*: https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol
20. Wikipedia — *The Curse of Monkey Island*: https://en.wikipedia.org/wiki/The_Curse_of_Monkey_Island
21. Wikipedia — *Disco Elysium*: https://en.wikipedia.org/wiki/Disco_Elysium
22. Wikipedia — *Grim Fandango*: https://en.wikipedia.org/wiki/Grim_Fandango
23. Wikipedia — *Hotel Dusk: Room 215*: https://en.wikipedia.org/wiki/Hotel_Dusk:_Room_215
24. Wikipedia — *The Longest Journey (video game)*: https://en.wikipedia.org/wiki/The_Longest_Journey_(video_game)
25. Wikipedia — *Loom (video game)*: https://en.wikipedia.org/wiki/Loom_(video_game)
26. Wikipedia — *Machinarium*: https://en.wikipedia.org/wiki/Machinarium
27. Wikipedia — *MacVenture*: https://en.wikipedia.org/wiki/MacVenture
28. Wikipedia — *Phoenix Wright: Ace Attorney*: https://en.wikipedia.org/wiki/Phoenix_Wright:_Ace_Attorney
29. Wikipedia — *Professor Layton*: https://en.wikipedia.org/wiki/Professor_Layton
30. Wikipedia — *Return of the Obra Dinn*: https://en.wikipedia.org/wiki/Return_of_the_Obra_Dinn
31. Wikipedia — *Return to Monkey Island*: https://en.wikipedia.org/wiki/Return_to_Monkey_Island
32. Wikipedia — *The Roottrees are Dead*: https://en.wikipedia.org/wiki/The_Roottrees_are_Dead
33. Wikipedia — *SCUMM*: https://en.wikipedia.org/wiki/SCUMM
34. Wikipedia — *The 7th Guest*: https://en.wikipedia.org/wiki/The_7th_Guest
35. Wikipedia — *The Walking Dead (video game)*: https://en.wikipedia.org/wiki/The_Walking_Dead_(video_game)
36. Wikipedia — *Zork*: https://en.wikipedia.org/wiki/Zork

---

[← Topic Index](../README.md) | [← Previous](./01_history_of_genre.md) | [Next →](./03_critical_game_compendium.md)
