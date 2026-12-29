[← Topic Index](../README.md) | [← Previous](./26_art_styles_visual_forensics_and_affordance_budgets.md) | [Next →](./28_platforms_input_ergonomics_and_couch_codetective_ux.md)

# Chapter 7: Deductive UI, Diegetic Notebooks, Rumor Graphs, Non-Spoiling Hint Tiers & Onboarding

## 7.1 Externalized Working Memory: Why Mystery UI *Is* the Core Loop

Human working memory holds roughly four independent chunks at once. A mid-sized deduction game (*Return of the Obra Dinn*, *Outer Wilds*, *The Roottrees are Dead*, *Lorelei and the Laser Eyes*) asks players to juggle **forty to two hundred interlocking facts**—often across sessions separated by days or weeks. Without a well-engineered **epistemic interface**, cognitive friction silently mutates into quit-churn: players do not leave because they are incapable of deduction; they leave because they forgot *which* room held *which* clue from Tuesday night.

In action games, UI stays transparent at the screen edges. In deduction games, **the notebook, rumor board, OS desktop, or word bank *is* the game's core verb engine**. Worse, designing it requires threading a razor needle between two opposite failures:

- **Under-Scaffolding (Busywork Overload):** Forcing players to transcribe raw walls of text into paper notebooks, or failing to flag whether a visited room still holds an unread letter, drives exhausted players straight into **alt-tab Wikipedia/Reddit spoiler traps**.
- **Over-Scaffolding (Automating the Epiphany):** Connecting clue lines *for* the player with glowing yellow arrows or summarizing the deduction outright strips away the exact dopamine spike—the *Aha!* synthesis moment—that players bought the game to experience!

---

## 7.2 Comparative Taxonomy of Six Deductive Knowledge Interfaces

```mermaid
flowchart TD
    RAW["Raw World Clues (Scenes, Audio, Text, Scripts)"] --> UI{"Memory-Offloading Strategy"}
    UI -->|"1. Auto-Synthesizing Graph"| OW["Rumor Mode / Node Map (Outer Wilds)"]
    UI -->|"2. Player-Wired Board"| SB["Red-String Corkboard / Mind Palace (Shadows of Doubt, Frogwares)"]
    UI -->|"3. Diegetic Archive"| DM["Scanned Manual / Photographic Memory (Tunic, Lorelei)"]
    UI -->|"4. Constrained Slot Engine"| WB["Auto-Populating Word Bank & Cloze Ledger (Golden Idol, Obra Dinn)"]
    UI -->|"5. Diegetic OS / Search Engine"| OS["Fake Desktop & Database (Her Story, Hypnospace, Roottrees)"]
    UI -->|"6. Hypothesis Margin Notes"| GN["Tentative Glyph Annotations (Chants of Sennaar)"]
    OW --> DIFF["Low Bookkeeping; Risks Mild Auto-Spoiler Summary"]
    SB --> DIFF2["Peak Roleplay Fantasy; High Controller/Clutter Overhead"]
    DM --> DIFF3["Preserves Pure Inference; Needs Manual Scratchpad"]
    WB --> DIFF4["Eliminates Wording Traps; Constrains Open Theory-Craft"]
    OS --> DIFF5["Ultra-Authentic Investigation; Keyboard & Search Friction"]
    GN --> DIFF6["Supports Provisional Doubt ('GO?') Before Lock"]
```

### 1. Auto-Distilled Rumor Graphs (*Outer Wilds*' Ship Log)

Housed inside the cluttered wooden cockpit of the Hearthian spacecraft (Figure 7.1), *Outer Wilds*' **Ship Log** offers both a planetary list and **Rumor Mode**: a living directed graph of color-coded mystery cards connected by arrows labeled with *why* they relate. Unvisited sites mentioned in Nomai text appear as `?` nodes; visited sites with unread or un-triggered discoveries show a gentle asterisk indicator meaning **"There's more to explore here"** ([r/outerwilds, 2025](https://www.reddit.com/r/outerwilds/comments/1ijcq5s/im_genuiely_so_lost/); [r/outerwilds, 2026](https://www.reddit.com/r/outerwilds/comments/1u1lcjb/i_dont_really_get_the_hype_about_the_game/)).

**Why It Works—and Its Known Gap:** Rumor Mode makes 22-minute loop resets feel *permanently additive* even when every physical switch resets, and lets players returning after a week reorient in 20 seconds. Crucially, however, players of the *Echoes of the Eye* DLC noted its sharp edge case: summarizing visual **slide reels** as brief text bullet points loses pictorial clues, sparking widespread requests for **in-log reel/vision replayability** ([r/outerwilds, 2021](https://www.reddit.com/r/outerwilds/comments/q545up/my_biggest_problem_with_echoes_of_the_eye/)). *Design rule:* distill text into summaries, **always archive exact images/media verbatim!**

![Interior of the Hearthian wooden spaceship in Outer Wilds looking past the cockpit pilot seat and green planet horizon toward jetpack, hanging spacesuit, and tools](../screenshots/outer_wilds_03.jpg)
*Figure 7.1: Outer Wilds' diegetic ship interior—note this screenshot frames the Hearthian cockpit deck (left, facing Giant's Deep's cyan-lit rim) and supply wall (jetpack, spacesuit, straw hat, medkit) rather than the Ship Log screen itself. Placing the Rumor Mode terminal physically inside this home-base cabin fuses exploration, preparation, and knowledge review into one tactile hub. Source: Steam store capture (`outer_wilds_03.jpg`).*

### 2. Red-String Corkboards & Mind Palaces (*Shadows of Doubt*, *Crimes & Punishments*)

Two related UI families literalize the detective's physical wall:
- **Sandbox Evidence Corkboards (*Shadows of Doubt*, *The Roottrees are Dead* wall view):** Players pin suspect mugshots, fingerprint scans, receipts, and call logs manually onto an infinite 2D canvas and draw strings between them. This delivers unmatched **detective roleplay**—you *build* the theory visually—but degrades rapidly into spaghetti clutter or controller drag frustration during large cases (see Chapter 8).
- **Structured Mind Palaces (*Sherlock Holmes: Crimes & Punishments*, *Chapter One*):** Frogwares turns the corkboard into a **combinatorial synapse graph** linking binary evidence nodes into competing *moral/culprit deductions* ([Xbox Wire, 2021](https://news.xbox.com/en-us/2021/11/16/six-tips-to-help-you-be-a-better-detective-in-sherlock-holmes-chapter-one/); [TheSixthAxis, 2015](https://www.thesixthaxis.com/2015/03/10/weview-sherlock-holmes-crimes-punishments/)). Remarkably, *Crimes & Punishments* lets you **deduce and accuse the *wrong* suspect** and live with it—though critics occasionally knocked instances where a player's reasoning felt logically plausible yet clashed with the author's prescribed node links ([WASDuk, 2022](https://wasduk.com/sherlock-holmes-crimes-punishments-review/)).

### 3. Diegetic Manuals & "Photographic Memory" Caches (*Tunic*, *Lorelei*)

Both *Tunic* (2022) and *Lorelei and the Laser Eyes* (2024) reject algorithmic summarization entirely—giving you **exact archival artifacts** and trusting your human brain to connect them:
- ***Tunic*'s Scanned Instruction Manual:** Lead developer Andrew Shouldice literally printed, drew, folded, and **spilled coffee on** a physical manual prototype before scanning it into the game ([GDC Vault Paper, 2025](https://media.gdcvault.com/gdc2025/GNR/Papers/BEN+YU+-+TUNIC+Game+Narrative+Review+SUBMISSION.pdf)). Each torn page acts simultaneously as map, lore, combat tutorial, and Golden Path puzzle piece.
- ***Lorelei*'s Photographic Memory & Mental Notes:** Simogo splits its journal cleanly into **Photographic Memory** (auto-cached exact copies of every document, photo, flyer, and map inspected—justified diegetically by the protagonist's trait!) and **Mental Notes** (a lightweight open-thread checklist of locked doors/boxes encountered) ([Room Escape Artist, 2024](https://roomescapeartist.com/2024/11/08/lorelei-laser-eyes-review/); [Adventure Game Hotspot, 2026](https://adventuregamehotspot.com/review/7110/lorelei-and-the-laser-eyes); [GameSpew, 2024](https://www.gamespew.com/2024/05/lorelei-and-the-laser-eyes-guide/)). Players still keep a physical notepad for scratch math, **but never waste energy copying down a 1963 poster verbatim**.

### 4. Auto-Populating Word Banks & Structured Ledgers (*Golden Idol*, *Obra Dinn*)

*The Case* and *The Rise of the Golden Idol* eliminate spelling/transcription errors by harvesting underlined keywords into a docked **word bank** automatically upon inspection, letting players flip effortlessly between **Explore** and **Thinking** panels ([Steam Community Guide, 2022](https://steamcommunity.com/sharedfiles/filedetails/?l=italian&id=2874703304)). Similarly, *Obra Dinn* unifies roster, deck plans, sketches, chapter timelines, and death transcripts inside **one leather-bound book**—preventing the Alpha build's catastrophic missable-manifest disaster ([Pope Devlog #734, 2017](https://dukope.com/devlogs/obra-dinn/tig-30/)).

### 5. Simulated OS Desktops, Browsers & Archival Databases (*Her Story*, *Hypnospace Outlaw*, *Roottrees*)

Putting the player directly behind a fictional 1990s CRT turns **the UI *into* the entire game world**:
- ***Her Story* (2015):** Part Apple II, part Windows 3.1/98 ([PocketGamer.biz, 2015](https://www.pocketgamer.biz/making-of-her-story/)). Pairs a spoken-word query bar (`L.O.G.I.C. Database`, capping results to 5 clips per search to force sharper queries!) with **user-defined clip tagging** and a **271-slot red/green coverage matrix** ([Wikipedia, Her Story](https://en.wikipedia.org/wiki/Her_Story_(video_game))).
- ***Hypnospace Outlaw* (2019):** Jay Tholen's meticulously crafted 1999 web moderation OS rewards genuine internet-literacy instincts (links, page source, downloads)—yet critics note its sheer density can obscure *what the game wants next*, pushing some players to guides in Act III ([HowLongToBeat Reviews, Hypnospace](https://howlongtobeat.com/game/65593/reviews/latest/1)).
- ***The Roottrees are Dead* (2023 / 2025 Steam):** Combines **both** worlds seamlessly! Look at Figures 7.2 and 7.3 below: the **3D Study Hub** frames a physical corkboard evidence wall and reference poster (`"The Notorious Montjoys"`) right beside the CRT computer, while the bottom radial dock lets you swap instantaneously into **`NetScrape Explorer` / `SpiderSearch`** (1998 web browser), family-tree matrix, clue dossier, and notebook.

![Dimly lit 1998 study in The Roottrees are Dead with a spotlighted wall corkboard holding pinned fragments, Montjoys poster, CRT computer, and bottom circular navigation dock](../screenshots/roottrees_are_dead_01.jpg)
*Figure 7.2: The diegetic 1998 study hub in The Roottrees are Dead (Steam remake). Notice the physical spotlighted corkboard (center wall), historical family-tree poster (right wall), CRT desk, yellow duck, and bottom radial mode switcher linking Evidence Wall, Search/Inspect, PC Desktop, Home, Notebook, Hint/Duck icon, and Settings. Source: Steam store capture (`roottrees_are_dead_01.jpg`).*

![1998 NetScrape Explorer browser inside The Roottrees are Dead showing SpiderSearch query The Roottree Sisters and a quoted fansite blurb describing Rhayna, Rhiley, and Rhose](../screenshots/roottrees_are_dead_02.jpg)
*Figure 7.3: Simulated late-1990s web search inside The Roottrees are Dead (`NetScrape Explorer — Spider Search`, taskbar clock `7:03 PM - 6 Dec, 1998`). Fictional search results compress realistic clue noise—here recounting a teenager's neon-pink fansite quoting birth order (`"Rhayna is the most famous... Rhiley is the smart one. Rhose is a middle child..."`)—without forcing players out of the game window. Source: Steam store capture (`roottrees_are_dead_02.jpg`).*

### 6. Hypothesis Margin-Note Journals (*Chants of Sennaar*)

Most deduction UIs force a binary state: *blank* or *locked answer*. *Chants of Sennaar*'s journal introduces a **third epistemic state**: *provisional hypothesis* (`GO?`, complete with a literal question mark!) that renders inline above world glyphs until verified in clusters of 3–4 sketches ([Otherworlds Market, 2026](https://otherworldsmarket.com/blogs/news/chants-of-sennaar-before-the-words-make-sense)). Allowing players to record **uncertain, editable guesses directly on top of artifacts** eliminates external spreadsheets while preserving intellectual humility.

### Deductive UI Pattern Comparison Matrix

| UI Pattern | Transcription Burden | Supports Provisional Doubt? | Auto-Media Recall | Risk of Solving *Too Much* |
| :--- | :---: | :---: | :---: | :---: |
| **Auto-Distilled Rumor Graph** (*Outer Wilds*) | **Very Low** | No (logs confirmed facts + `?`) | Weak (text summary only; DLC reel gap) | Low–Medium |
| **Freeform Corkboard** (*Shadows of Doubt*) | Medium | Yes (manual pin grouping) | High (pin screenshots/notes) | **None** |
| **Mind Palace Synapse** (*Crimes & Punishments*) | Low | Yes (swappable hypothesis nodes) | Medium | Medium (guided binary links) |
| **Photographic Memory + Checklist** (*Lorelei*) | Low | No (physical notepad still helpful) | **Peak** (exact full documents!) | **None** |
| **Auto-Populating Word Bank** (*Golden Idol*) | **Very Low** | Yes (drag-swap slots) | High (tabbed scene switching) | Low–Medium (color typing narrows pool) |
| **Simulated OS / Search** (*Her Story*, *Roottrees*) | Low–Medium | Yes (user tags / family grid) | High (history/bookmarks) | **None** |
| **Hypothesis Glyph Journal** (*Chants of Sennaar*) | Low | **Peak** (`"GO?"` inline tooltips) | Medium | Low (optional validation!) |

### Passive vs. Active Logbooks & Accessible Typography

Beneath interface layout lies a quieter architectural split: **passive archival logs** versus **active assistive logs**. A passive log records *only* artifacts the player physically touched—scanned pages (*Tunic*), exact flyers (*Lorelei*), or raw transcript excerpts (*Her Story*). It preserves maximum epistemic purity: players never wonder whether the game slipped them a summary they had not truly understood. An active log goes one step further, parsing visited clues into structured cards, relational arrows (*Outer Wilds*), or auto-extracted noun tokens (*Golden Idol*). Active logs dramatically boost 72-hour resume retention and reduce burnout on 15-hour mysteries, yet demand ruthless editorial restraint so card labels never paraphrase away a subtle contradiction or inadvertently highlight the culprit's motive.

Equally decisive—and far easier to overlook during vertical slice—is **typographic and chromatic accessibility inside dense deduction UIs**. Period mysteries love calligraphy, smudged ink, pixel-bitmap ledgers, and color-coded evidence tags. When readability breaks, players cannot distinguish a *hard deduction* from a *legibility barrier*. Obsidian's *Pentiment* (2022) sets the industry gold standard with a launch-time toggle between **Stylized Fonts** and **Easy Read Fonts**, accessible anytime in Settings ([Rock Paper Shotgun, 2022](https://www.rockpapershotgun.com/dont-worry-youll-be-able-to-read-pentiments-dialogue-without-being-a-manuscript-expert)). As director Josh Sawyer explained, *Pentiment*'s hand-stroked medieval scripts encode genuine forensic signals—such as a scribe whose errors betray an impostor or handwriting that evolves as Andreas learns a character's background—*"[b]ut the fonts are only ever offering redundant information, in case you choose to play with Pentiment's more accessible easy reading mode"* ([PC Gamer, 2022](https://www.pcgamer.com/how-pentiments-hand-crafted-fonts-give-pen-and-ink-a-voice/)). Three actionable UI rules follow directly:
1. **Redundant Diegetic Styling:** Never hide the *sole* copy of a clue inside decorative script, audio-only inflection, or hue-only pill shading—pair color-coded word-bank groups with icons, borders, or text labels.
2. **Verbatim Plain-Text Inspection:** Let players toggle any handwritten letter, aged newspaper, or distorted CRT note into high-contrast plain text with adjustable font scale (note Color Gray Games' UI/text scaling work for smaller screens in *Redux* ([Steam News, Redux, 2024](https://store.steampowered.com/news/app/1677770/view/7291982050852709350))).
3. **Preserve Clue Ambiguity:** Plain-text transcripts must faithfully retain deliberate misspellings, redactions, or crossed-out words so Easy Read users solve the *exact* same logical puzzle without getting spoon-fed or stripped of clues.

---

## 7.3 Progressive Non-Spoiling Hint Architectures: From *InvisiClues* to In-Game Tiers

Every deduction game faces a stark behavioral reality: **when a player hits a 30-minute wall, they WILL leave your game to open Google, Reddit, or YouTube**—where a single careless thumbnail, SEO snippet, or forum reply routinely spoils *not just the stuck step, but the entire Act III twist*. Building a great in-game hint system is **anti-spoiler retention engineering**.

### Historical Lineage: *InvisiClues* & The *Universal Hint System*

1. **Infocom's *InvisiClues* (1980s):** Rather than printing flat walkthrough paragraphs, Infocom sold invisible-ink booklets developed with a special marker pen—asking targeted questions (*"How do I cross the flooded room?"*), hiding progressive nudges under blank ink, **and inserting fake decoy questions** so readers couldn't deduce plot twists by scanning headings! Co-creator Mike Dornbrook famously recalled Simon & Schuster's CEO remarking that royalty-per-volume put him *"at Stephen King level!"* ([Wikipedia, InvisiClues](https://en.wikipedia.org/wiki/InvisiClues); [r/myst, 2024](https://www.reddit.com/r/myst/comments/1da3toa/rivens_return_got_me_thinking_about_uhs_files/)).
2. **Jason Strautmann's *Universal Hint System* (1988–present):** UHS digitized Infocom's progressive tree into selectable `.uhs` question menus offering **graduated reveal clicks**—subtle conceptual nudge → specific room/object pointer → exact execution answer—keeping readers inside one puzzle slot without exposing surrounding spoilers ([Wikipedia, Universal Hint System](https://en.wikipedia.org/wiki/Universal_Hint_System); [uhs-hints.com](https://www.uhs-hints.com/)).

### Modern In-Game Hint Tier Architecture

```mermaid
stateDiagram-v2
    [*] --> Stuck: Player idle / repeating failed submissions
    Stuck --> Tier0: Tier 0 — Completion Flag ("Is There More Here?")
    Tier0 --> Solved: Player revisits flagged room/item
    Tier0 --> Tier1: Still stuck (Opt-in click)
    Tier1: Tier 1 — Attention Focus ("Check the dinner seating chart")
    Tier1 --> Solved
    Tier1 --> Tier2: Still stuck (Opt-in click + cooldown/hold)
    Tier2: Tier 2 — Relational Nudge ("Compare who drank the tonic vs. meat")
    Tier2 --> Solved
    Tier2 --> Tier3: Still stuck (Explicit reveal confirmation)
    Tier3: Tier 3 — Explicit Step / Solution (Prevents Alt-Tab Churn)
    Tier3 --> Solved
    Solved --> [*]
```

Notice the **four real-world modern lessons** driving 2022–2026 hint UX:

1. **Tier 0 ("Is There More Here?") Solves a Large Share of Fake Stucks:** Players hate being *told the answer* when they simply **failed to click one drawer**. Both *Outer Wilds*' `"More to explore here"` flag, *Ace Attorney Trilogy*'s red-checkmark examined icon (shown in Chapter 8), and *The Case of the Golden Idol Redux*'s October 2024 **interactable object markers** eliminate accidental discovery blindness *without spoiling a single deduction* ([Steam News, Redux, 2024](https://store.steampowered.com/news/app/1677770/view/7291982050852709350)).
2. **The *Duck Detective* "Hint Stigma" Insight:** Happy Broccoli Games candidly revealed they *hated* the original internal-monologue hint system in *The Secret Salami* and rebuilt it for *The Ghost of Glamping* (2025), noting a crucial psychological trap: *"if we explicitly label the system as hints some people will immediately ignore it"*—even when those same players would have *more fun* receiving a tiny nudge ([Febucci Interview, 2026](https://blog.febucci.com/2026/11/behind-the-scenes-chat-happy-broccoli-games-about-duck-detective/)). Reframing Tier 0–1 nudges diegetically ("Consult Partner," "Check Case Checklist," "Review Open Leads," or *Tangle Tower*'s loose room-directing nudges ([Nintendo World Report, 2019](http://www.nintendoworldreport.com/review/52031/tangle-tower-switch-review))) bypasses player pride!
3. **Separate Puzzle-Specific Nudges from Global Spoilers:** Never force players to unlock hints sequentially across an entire case when they solved 5 of 6 blanks cleanly. Key every hint tree directly to **the specific unconfirmed node or room** (UHS style), preventing players from spoiling a subplot they wanted to keep working on.
4. **Never Gate Achievements Against Hints—or Silently Gate Them:** Punishing hint users with shaming banners (*"Baby Mode Used!"*) drives stuck players straight back to incognito browser tabs where Google spoils your ending anyway.

### Red-String Corkboard Ergonomics & Hint Telemetry Operations

Freeform detective corkboards dazzle in Steam trailers yet routinely fail past **20 active evidence cards**. Without structural guardrails—auto-grouping by case/room, color-coded pin tags (`Suspect`, `Weapon`, `Location`, `Time`), collapsible closed threads, and zoom-to-fit shortcuts—players drown in overlapping yarn lines that obscure the very deductions the board was built to clarify. Even worse, *Shadows of Doubt* Steam Deck players struggled with analog-stick drag fatigue when repositioning cards on cramped displays (examined in Chapter 8), proving that every spatial evidence wall needs **automatic tidy/grid modes** alongside manual freedom.

Meanwhile, **ethical opt-in hint telemetry** represents one of the highest-ROI live-ops tools available to small mystery studios. You do not need invasive player surveillance—just anonymous aggregate counters on **which exact puzzle node triggers Tier 1, Tier 2, or Tier 3 hint clicks** (and at what elapsed time). When 45% of players open Tier 2 on one specific clue while clearing neighboring cases at 8%, the telemetry catches an *authorial clarity bug* immediately. That mirrors how Mobius Digital used player feedback after *Outer Wilds*' 2019 launch to tweak endgame geometry, clarify Nomai phrasing, and **add an entirely new clue** in its July 2019 patch ([Mobius Digital, 2019](https://www.mobiusdigitalgames.com/news/get-your-sleeping-bag-ready)).

---

## 7.4 Onboarding Deduction Without Killing Epiphany

Mystery onboarding suffers a notorious catch-22 documented by both Jonathan Blow and Lucas Pope:
- **Over-Tutorialize** (*"Press TAB to open your ledger, then match the dagger to the colonel!"*) and, as Blow put it, explicit explanation *"kills epiphany and related things like the joy of discovery"* ([Wikipedia, The Witness](https://en.wikipedia.org/wiki/The_Witness_(2016_video_game))).
- **Under-Tutorialize** (*Obra Dinn*'s Alpha build; *PAX Aus* popups nobody read) and players *literally cannot find the core tools* ([Pope Devlog #734, 2017](https://dukope.com/devlogs/obra-dinn/tig-30/)).

Three gold-standard onboarding patterns resolve this paradox:

1. **The Miniature Solved Micro-Case (Tutorial Case 0):** *The Case of the Golden Idol*'s first scenario (a cliffside push with only ~2 actors and a handful of words ([VICE, 2024](https://www.vice.com/en/article/the-rise-of-the-golden-idol-will-sweep-the-game-awards/))) teaches clicking, collecting, dragging, and Cloze verification in under **8 minutes** with real dramatic stakes—never a sterile tutorial void. Similarly, *Obra Dinn*'s *X. The End* (the captain's suicide right beside the boat ramp) delivers a tiny 3-person prologue chapter before opening the full 60-soul ship.
2. **Tool Consolidation + Diegetic Unification (*Obra Dinn* Fix):** Whenever alpha testers miss a secondary mechanic, *delete the extra object* rather than adding a fourth popup! Pope solved his missable-manifest disaster by putting **both** watch and Book inside one mandatory starting box—and eliminated lantern switches entirely ([Pope Devlog #734, 2017](https://dukope.com/devlogs/obra-dinn/tig-30/)).
3. **Zero-Text Binary Contrast Strips (*The Witness*, *Chants of Sennaar*):** Teach the first grammar rule where **only two outcomes exist** (one clearly valid, one clearly blocked). Once the player experiences one *self-authored* deduction in the opening 180 seconds, **they understand the epistemic contract for the next 20 hours**.

### Tutorial Case 0 Benchmark Comparison

| Title | Opening Onboarding Device | Time to First Self-Authored *Aha!* | Text Burden | Tool Count Introduced at `t < 15 min` |
| :--- | :--- | :---: | :---: | :--- |
| ***Return of the Obra Dinn*** | Mandatory Watchbox containing *both* Watch & Book + *X. The End* | ~5–10 min | Low (voiced prologue) | 2 unified tools (Watch + Book) |
| ***The Case of the Golden Idol*** | Case 1 cliffside tableau (~2 characters, minimal word pool) | ~4–8 min | Low | 2 modes (Explore / Thinking) |
| ***The Witness*** | Courtyard gate + sequential 1-rule wall panels | ~1–3 min | **Zero** | 1 verb (draw line) |
| ***Chants of Sennaar*** | First lever sign + 3-sketch journal validation trophy page | ~5–8 min | Near-zero | 2 tools (Interact + Glyph Journal) |
| ***Her Story*** | Pre-typed starter query (`MURDER`) already populating 4 video hits! | ~2–4 min | Low | 1 core verb (keyword query + watch) |

Look closely at *Her Story*'s quiet genius: launching with **`MURDER` pre-entered in the search bar** eliminates blank-prompt paralysis completely. Within thirty seconds, players watch real footage, hear a surprising proper noun or phrase, type it into `L.O.G.I.C.`, and instantly master the archival loop without reading a single paragraph of instructions.

---

## 7.5 Senior PM UI & Hint-System Specification Template

Require these deliverables in the Vertical Slice milestone review:

- **Exact Media Archive Rule:** If players encounter photographs, audio tapes, glyphs, or slide reels, can they **replay/re-read the verbatim artifact** from the journal/log without trekking back across the map? (Avoid the *Echoes of the Eye* reel-replay regret!)
- **Provisional Doubt Affordance:** Can players type notes, attach `?` flags, color-pin hypotheses, or swap tentative guesses freely without triggering penalties or premature auto-locks?
- **Tier 0 Completion Signifier:** Implement an opt-in or subtle diegetic badge confirming *"All discoverable evidence in this room collected"* vs. *"Uninspected clue remains"*—separating discovery failure from logical failure.
- **4-Tier UHS-Style Hint File:** Ship every single mandatory puzzle with 4 discrete, click-to-reveal tiers (`Tier 0` room/unseen marker → `Tier 1` object focus → `Tier 2` logical relation → `Tier 3` exact answer), plus **1 decoy/zero-spoiler check** preventing players from peeking past the node they asked about.
- **Save-Exit-Resume Test:** Playtest having a tester pause mid-mystery, close the build for **72 hours**, and resume. Record how many seconds it takes them to restate their active hypothesis using *only* the in-game UI. Target: **under 60 seconds**.
- **Pre-Populated Starter State:** Never drop a first-time player onto an empty search prompt, blank corkboard, or unframed 60-cell spreadsheet—seed one concrete, solvable anchor node so curiosity sparks inside the opening 180 seconds.

---

## References & Primary Sources

1. Outer Wilds / r/outerwilds (2025, February 6). *I'm genuinely so lost (Ship Log & Rumor Mode community practice)*. Reddit. https://www.reddit.com/r/outerwilds/comments/1ijcq5s/im_genuiely_so_lost/
2. Outer Wilds / r/outerwilds (2021, October 10). *My biggest problem with Echoes of the Eye (Rumor Mode vs. slide-reel replayability)*. Reddit. https://www.reddit.com/r/outerwilds/comments/q545up/my_biggest_problem_with_echoes_of_the_eye/
3. Outer Wilds / r/outerwilds (2026, June 10). *I don't really get the hype about the game (Rumor Mode & nonlinearity)*. Reddit. https://www.reddit.com/r/outerwilds/comments/1u1lcjb/i_dont_really_get_the_hype_about_the_game/
4. Mobius Digital (2019, July 3). *Get Your Sleeping Bag Ready (Endgame clue clarifications & new clue patch)*. mobiusdigitalgames.com. https://www.mobiusdigitalgames.com/news/get-your-sleeping-bag-ready
5. Xbox Wire (2021, November 16). *Six Tips to Help You Be a Better Detective in Sherlock Holmes Chapter One (Mind Palace overview)*. news.xbox.com. https://news.xbox.com/en-us/2021/11/16/six-tips-to-help-you-be-a-better-detective-in-sherlock-holmes-chapter-one/
6. WASDuk (2022, February 2). *Sherlock Holmes: Crimes & Punishments review – The game is afoot*. wasduk.com. https://wasduk.com/sherlock-holmes-crimes-punishments-review/
7. TheSixthAxis (2015, March 10). *WeView: Sherlock Holmes: Crimes & Punishments*. thesixthaxis.com. https://www.thesixthaxis.com/2015/03/10/weview-sherlock-holmes-crimes-punishments/
8. Yu, B. (2025). *TUNIC Game Narrative Review (Scanned coffee-stained manual)*. GDC Vault. https://media.gdcvault.com/gdc2025/GNR/Papers/BEN+YU+-+TUNIC+Game+Narrative+Review+SUBMISSION.pdf
9. Room Escape Artist (2024, November 8). *Lorelei and the Laser Eyes [Hivemind Review] (Photographic Memory critique)*. roomescapeartist.com. https://roomescapeartist.com/2024/11/08/lorelei-laser-eyes-review/
10. Adventure Game Hotspot (2026, August 24). *Lorelei and the Laser Eyes review*. adventuregamehotspot.com. https://adventuregamehotspot.com/review/7110/lorelei-and-the-laser-eyes
11. GameSpew (2024, May 16). *Lorelei and the Laser Eyes guide: Maps, puzzle solutions, keys and codes*. gamespew.com. https://www.gamespew.com/2024/05/lorelei-and-the-laser-eyes-guide/
12. Steam Community Guide (2022). *The Case of the Golden Idol [+DLC] Guide*. Steam Community. https://steamcommunity.com/sharedfiles/filedetails/?l=italian&id=2874703304
13. Pope, L. (2017, August 11). *TIGSource – August 2017 (Post #734: Watchbox Book & Corpse Hunt)*. dukope.com. https://dukope.com/devlogs/obra-dinn/tig-30/
14. PocketGamer.biz (2015, October 13). *Howdunnit: The making of Her Story*. pocketgamer.biz. https://www.pocketgamer.biz/making-of-her-story/
15. Wikipedia Contributors. *Her Story (video game)*. Wikipedia. https://en.wikipedia.org/wiki/Her_Story_(video_game)
16. HowLongToBeat (2025). *Hypnospace Outlaw — User Reviews*. howlongtobeat.com. https://howlongtobeat.com/game/65593/reviews/latest/1
17. Otherworlds Market (2026, November 21). *Chants of Sennaar: Before the Words Make Sense*. otherworldsmarket.com. https://otherworldsmarket.com/blogs/news/chants-of-sennaar-before-the-words-make-sense
18. Wikipedia Contributors. *InvisiClues*. Wikipedia. https://en.wikipedia.org/wiki/InvisiClues
19. Reddit r/myst (2024, June 7). *Riven's return got me thinking about UHS files & InvisiClues*. Reddit. https://www.reddit.com/r/myst/comments/1da3toa/rivens_return_got_me_thinking_about_uhs_files/
20. Wikipedia Contributors. *Universal Hint System*. Wikipedia. https://en.wikipedia.org/wiki/Universal_Hint_System
21. Universal Hint System. *About the UHS*. uhs-hints.com. https://www.uhs-hints.com/
22. Color Gray Games / Steam News (2024, October 10). *The Case of the Golden Idol – Redux update available now!*. Steam. https://store.steampowered.com/news/app/1677770/view/7291982050852709350
23. Febucci Blog (2026, November 17). *A Behind the Scenes chat with Happy Broccoli Games about Duck Detective*. blog.febucci.com. https://blog.febucci.com/2026/11/behind-the-scenes-chat-happy-broccoli-games-about-duck-detective/
24. Nintendo World Report (2019, October 24). *Tangle Tower (Switch) Review*. nintendoworldreport.com. http://www.nintendoworldreport.com/review/52031/tangle-tower-switch-review
25. Wikipedia Contributors. *The Witness (2016 video game)*. Wikipedia. https://en.wikipedia.org/wiki/The_Witness_(2016_video_game)
26. VICE (2024, October 13). *'The Rise of the Golden Idol' Will Sweep the Game Awards*. VICE. https://www.vice.com/en/article/the-rise-of-the-golden-idol-will-sweep-the-game-awards/
27. Rock Paper Shotgun (2022, November 3). *Don't worry, you'll be able to read Pentiment's dialogue without being a manuscript expert*. rockpapershotgun.com. https://www.rockpapershotgun.com/dont-worry-youll-be-able-to-read-pentiments-dialogue-without-being-a-manuscript-expert
28. PC Gamer (2022, November 15). *How Pentiment's hand-crafted fonts give pen and ink a voice*. pcgamer.com. https://www.pcgamer.com/how-pentiments-hand-crafted-fonts-give-pen-and-ink-a-voice/

---

[← Topic Index](../README.md) | [← Previous](./26_art_styles_visual_forensics_and_affordance_budgets.md) | [Next →](./28_platforms_input_ergonomics_and_couch_codetective_ux.md)
