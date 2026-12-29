[← Topic Index](../README.md) | [← Previous](./33_contrasting_candidate_product_profiles.md) | [Next →](./35_commercial_strategy_streamer_virality_and_demo_design.md)

# Chapter 14: Small-Indie Execution Playbooks by Product Profile (1–6 Devs, \$50K–\$650K) — Scope Cuts, Traps & 90-Day Vertical Slices

> **Epistemic Hygiene Note:** Financial planning metrics distinguish **`Disclosed Actual`** figures reported directly by studios/publishers, **`Third-Party Estimate`** data from market trackers (VG Insights, Gamalytic, SteamDB), and **`Illustrative Model`** calculations (e.g., standardized Steam net cash yield of `$0.365` per `$1.00` US MSRP). Small-indie survivorship is unforgiving—every scope cut and kill gate below exists to preserve runway *before* a studio sinks 18 months into an unplayable clue graph.

## 1. Strategic Mandate: Winning Without AA QA or Eight-Year Sweat Equity

Popular postmortems create a dangerous illusion for small deduction-game studios. Players celebrate *Return of the Obra Dinn* (solo creator Lucas Pope), *Tunic* (led by Andrew Shouldice over **7 years**, [Wikipedia, 2026](https://en.wikipedia.org/wiki/Tunic_(video_game))), and *Blue Prince* (Tonda Ros iterating for **8+ years**, [GamesIndustry.biz, 2025](https://www.gamesindustry.biz/blue-prince-developer-on-defining-genres-steam-next-fests-impact-and-the-influence-of-vagrant-story)). What those origin stories quietly omit is **burn-rate subsidy**: Lucas Pope shipped *Obra Dinn* on savings from *Papers, Please* over **4.5 years** (`Disclosed Actual`, [Game Developer, 2019](https://www.gamedeveloper.com/design/watch-lucas-pope-discuss-the-making-of-i-return-of-the-obra-dinn-i-)), while funded 3–6 person studios cannot quietly burn salaries for seven years waiting for an epiphany loop to click.

Compare that against **disciplined small-indie executions**:
- **Color Gray Games** (2 brothers, Andrejs & Ernests Kļaviņš) built *The Case of the Golden Idol* using Construct prototypes → Godot + Aseprite, running systematic weekly *"Thought Path"* tests with 4–5 friends before Playstack joined for QA and publishing (`Disclosed Actual`, [Game Developer, 2023](https://www.gamedeveloper.com/business/-the-case-of-the-golden-idol-i-used-frequent-testing-to-improve-its-mystery-solving)).
- **Rundisc** (2 developers, Julien Moya & Thomas Panuel) shipped *Chants of Sennaar* in Unity with off-the-shelf Wwise audio and Rewired input middleware so 100% of custom effort went into glyph mechanics, sightlines, and tower art (`Disclosed Actual`, [Game Developer, 2023](https://www.gamedeveloper.com/design/immersing-players-in-the-culture-of-a-people-with-language-puzzler-chants-of-sennaar); [Pocket Tactics, 2023](https://www.pockettactics.com/chants-of-sennaar/interview)).
- **Happy Broccoli Games** saved its studio from bankruptcy by shipping *Duck Detective: The Secret Salami* in **6 months**—a brisk 2-hour, \$9.99 compact mystery that went on to move roughly **230,000 copies** (`Disclosed Actual`, [Wikipedia, 2026](https://en.wikipedia.org/wiki/Duck_Detective:_The_Secret_Salami); [Febucci Dev Interview, 2026](https://blog.febucci.com/2026/11/behind-the-scenes-chat-happy-broccoli-games-about-duck-detective/)).
- **Evil Trout Inc.** (Robin Ward & Jeremy Johnston, plus illustrator Henning Ludvigsen) validated *The Roottrees are Dead* as a free browser game on itch.io (earning \$2K–\$3K in tips) *before* investing in a commercial Godot rewrite, human art, and an embedded *Roottreemania* expansion—crossing **>\$1M revenue and >100K copies** (`Disclosed Actual`, [How To Market A Game, 2025](https://howtomarketagame.com/2025/04/28/how-an-itch-io-game-became-a-million-dollar-hit-the-roottrees-are-dead/)).
- **Bureau 81** (2 French developers) shipped *The Operator* (\$13.99) to **44,000 copies and \$506,200 gross in Month 1** (`Disclosed Actual`, [WNHub / GameDiscoverCo, 2024](https://wnhub.io/news/investment/item-45140)).

In **2025–2026 Steam discovery conditions**—with **20,282 launches in 2025** and **Q1 2026 pacing toward 25,799 full-year releases (+23.7%)** ([HTMAG, 2026](https://howtomarketagame.com/2026/05/14/2026-q1-games/)), where only **0.34% of Puzzle games (14/4,022)** and **0.18% of Point & Click games (3/1,658)** reached 1,000 reviews (`Third-Party Estimate`, [HTMAG, 2026](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/))—small-indie execution means **buying speed to blind playtests, never polishing unverified systems**.

---

## 2. Two Concrete Small-Indie Envelopes: Micro Pod vs. Lean Boutique

Use the two operating envelopes below as hard budget guardrails (cross-referenced with our [Indie Marketing & Publishing Playbook](../../indie-marketing-publishing/README.md) baseline of **`$0.365` cash yield per `$1.00` US MSRP**, `Illustrative Model`, pre-tax and pre-publisher recoup).

| Envelope Parameter | Micro Pod (1–3 Devs) | Lean Boutique (4–6 Devs) |
| :--- | :--- | :--- |
| **Total Cash Budget** | **\$50,000–\$150,000** (Mid: \$100K) | **\$200,000–\$650,000** (Mid: \$425K) |
| **Core Team Shape** | 1 coder/designer + 1 artist/writer (+ part-time audio/L10n) | 2 engineers + 1–2 puzzle/narrative designers + 1–2 artists + fractional QA/audio |
| **Monthly All-In Burn** | \$4,500–\$10,000/mo (bootstrap/below-market draws) | \$14,000–\$28,000/mo (sustainable modest indie salaries + tools) |
| **Schedule Target** | **9–15 months** (3–4 months reserve!) | **16–26 months** (4–6 months playtest/polish/port reserve!) |
| **Contracted Reserve Line Items** | Key capsule art (\$2K–\$5K), 3–5 language L10n (\$4K–\$10K), SFX/music (\$3K–\$6K) | Dedicated QA & blind-playtest honoraria (\$15K–\$30K), 8–10 language L10n (\$20K–\$45K), Steam Deck/console prep (\$25K–\$60K), PR/trailer (\$15K–\$30K) |
| **Mandatory Post-Launch Buffer** | 10% of cash (\$5K–\$15K) for Day-1–30 hint/bug hotfixes | 12%–15% of cash (\$25K–\$95K) for colorblind/soft-lock patches & DLC #1 |
| **Base Breakeven @ \$14.99 (\$5.47/unit)** | **9,139–27,416 units** (Mid: **18,278**) | **36,555–118,801 units** (Mid: **77,678**) |
| **Base Breakeven @ \$19.99 (\$7.30/unit)** | **6,853–20,559 units** (Mid: **13,706**) | **27,411–89,086 units** (Mid: **58,249**) |
| **Base Breakeven @ \$24.99 (\$9.12/unit)** | **5,482–16,445 units** (Mid: **10,964**) | **21,927–71,262 units** (Mid: **46,594**) |
| **Recommended Native Profiles** | **A, B** (or narrow **A+B** wedge) | **A, B, C, D** (or **A+C**, **B+D** wedges; **E** only with EA buffer) |

> **The Forgotten Third Rule — Reserve 20% of Schedule for Puzzle Rewrites:** Unlike asset-driven action games, deduction games delete and re-author working scenes late in production when blind testers break assumptions. Lucas Pope added *Obra Dinn*'s ship logbook UI late specifically to cure player overload ([Game Developer, 2019](https://www.gamedeveloper.com/business/road-to-the-igf-lucas-pope-s-i-return-of-the-obra-dinn-i-)). Never allocate 100% of weeks to first-draft content authoring.

---

## 3. The 100-Point Small-Indie Capability-Fit Scorecard

Before picking a playbook, audit the **actual team you have today**—not the team you wish you could hire. Score each of the 8 dimensions from **`1.0` (absent/first-time)** to **`5.0` (shipped/battle-tested)**; weights sum strictly to **100**.

| Dimension | Weight | Anchor 1.0 (Red Risk) | Anchor 3.0 (Adequate) | Anchor 5.0 (Proven Edge) |
| :--- | ---: | :--- | :--- | :--- |
| **1. Knowledge-Architecture & Puzzle Design** | **20** | Never built branching logic or puzzle dependency charts ([Grumpy Gamer, 2015](https://grumpygamer.com/puzzle_dependency_charts/)) | Shipped jam mystery or escape-room prototype tested blind | Prior shipped deduction/puzzle title with <5% hint dependency |
| **2. Systems, Graph Tooling & UI Engineering** | **15** | Hard-codes clues inside scene scripts | Clean data-driven JSON/ScriptableObject state + save/load | Automated solver checks, permutation fuzzers, custom editor tools |
| **3. Narrative Craft, Writing & Archival Consistency** | **15** | Exposition dumps; inconsistent timelines | Crisp dialogue/case prose audited on timeline spreadsheet | Distinctive voice, airtight red herrings, low word-count density |
| **4. 2D/3D Art Direction & Environmental Readability** | **10** | Asset-flip clutter; unreadable silhouettes | Cohesive stylized 2D/3D palette with clear figure-ground | Iconic capsule-worthy identity (*Sennaar*/*Lorelei* tier) |
| **5. Blind-Playtest Operations & QA Capacity** | **15** | Only friends/devs test; leading verbal hints given | Recorded monthly screen-share tests with strangers | Dedicated QA tracker, telemetry heatmaps, scripted regression pass |
| **6. Localization & Accessibility Readiness** | **10** | Baked text in PNGs; color/audio-only puzzle locks | External string tables + colorblind-safe icons planned Day 1 | Tested CJK font wrapping, screen-reader/subtitle parity, remapping |
| **7. Streamer / Press / Community Marketing Fit** | **10** | No plan beyond "post on Twitter near launch" | Storefront live 9+ mo early; demo cadence + creator outreach list | Proven creator/itch.io feeder, press pitch hook, spoiler etiquette plan |
| **8. Runway Buffer & Post-Launch Patch Capacity** | **5** | Zero cash reserve at ship date | 10% cash reserve covering 30 days of hotfixes | 15%+ reserve funding 90 days of UX/colorblind/hint updates & DLC #1 |
| **TOTAL** | **100** | — | — | — |

### Two Worked Capability-Fit Examples (`Illustrative Model`)

| Dimension (Weight) | Example 1: Micro Pod (2 Devs — Writer + 2D Artist) | Example 2: Lean Boutique (5 Devs — Systems + Art + QA) |
| :--- | :---: | :---: |
| 1. Knowledge-Architecture (20) | 4.0 (16.0) | 4.5 (18.0) |
| 2. Systems / Graph Tooling (15) | 2.5 (7.5) | 4.5 (13.5) |
| 3. Narrative & Archival Craft (15) | 4.5 (13.5) | 3.0 (9.0) |
| 4. Art Direction & Readability (10) | 3.5 (7.0) | 4.0 (8.0) |
| 5. Blind-Playtest & QA Ops (15) | 3.0 (9.0) | 4.0 (12.0) |
| 6. Localization & Accessibility (10) | 3.5 (7.0) | 3.5 (7.0) |
| 7. Streamer / Marketing Fit (10) | 3.0 (6.0) | 4.0 (8.0) |
| 8. Runway & Patch Buffer (5) | 3.0 (3.0) | 4.0 (4.0) |
| **Weighted Total (/100)** | **69.0 / 100** | **79.5 / 100** |
| **Diagnostic Profile Fit** | **Playbook A or B (Micro)** — Narrative high, systems modest. Avoid C/D/E! | **Playbook C, D, or Lean A** — Systems + QA unlock spatial/roguelite ambition. |

*(Routing Thresholds: **≥78** unlocks Profiles C/D at Lean Boutique; **65–77** belongs in Profiles A/B or Wedge A+B/A+C; **<65** means run a free game-jam / itch.io validation sprint before spending budget!)*

---

## 4. Playbook A — Compact Cloze-Slot / Tableau Forensic Mystery

**Target Envelope:** Micro Pod (\$75K–\$150K, 10–14 mo, 6–10 tight cases, \$9.99–\$14.99) **or** Lean Boutique (\$250K–\$500K, 18–24 mo, 12–20 cases, \$17.99–\$19.99).  
**Reference Anchors:** *The Case of the Golden Idol*, *The Rise of the Golden Idol*, *Duck Detective*, *Return of the Obra Dinn*.

### What Works for Small Teams
- **Frozen Scenes Cut Animation Costs by 80%:** Characters sit in expressive key poses with subtle idle loops, eliminating locomotion controllers, camera collisions, and physics bugs.
- **Modular Case Independence:** Case 4 can be illustrated, wired, blind-tested, and shipped in a demo while Cases 8–12 are still index cards on Miro.
- **Clean Hint & Accessibility Scaffolding:** Because every clue sits inside a bounded tableau with discrete clickable words/items, layering a progressive three-tier hint system (similar to *Golden Idol Redux* added October 2024, [Wikipedia, 2026](https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol)) and keyboard/gamepad snap-focus takes days rather than months.
- **Built-In DLC Flywheel:** Post-launch revenue does not require rebuilding systems—two \$5.99 DLC packs can reuse the exact shipped UI engine with 8–12 weeks of art/writing.

### What Kills Small Teams
1. **Brute-Forceable Slots:** Allowing instant green/red checking on a single blank lets players click 8 names until it chimes—destroying the epiphany. Always batch checks (rule-of-three minimum or full-scroll validation with a "≤2 slots wrong" vague indicator).
2. **Synonym & Grammar Localization Bombs:** Hard-coding English sentence word order (`[Suspect] poisoned [Victim] with [Weapon]`) crashes catastrophically in Japanese, Korean, German gendered articles, or Russian declensions. Design **template-tokenized slot phrasing** with independent per-language slot dictionaries on Day 1.
3. **Under-Scoped Runtime Backlash:** Shipping a \$14.99 game that ends in 90 minutes guarantees negative "wait, that's it?" reviews near Steam's 2-hour window (*Duck Detective* mitigated this at \$9.99, though players still debated 2-hour value, [Steam Discussions, 2025](https://steamcommunity.com/app/2714620/discussions/0/594023852480158277/)).
4. **Zero-Context Art Clutter:** Packing 90 clickable objects into one dense room causes pixel-hunting fatigue (*Why Adventure Games Suck*, [Grumpy Gamer, 1989](https://grumpygamer.com/why_adventure_games_suck/)).

### Concrete Ship vs. Cut Ledger

| SHIP (Core Value) | CUT (Scope Cancer) |
| :--- | :--- |
| 10–14 tightly cross-referenced tableaux (Lean) or 6–8 crisp cases (Micro) | Free-roaming WASD walking between rooms or manual inventory item-combining |
| Batched verification (`3-correct` or full-scroll check) + progressive non-spoiler hints | Full voice acting for every single document (keep VO strictly for title/short barks) |
| Persistent zoomable evidence drawer & automatic highlight of already-seen nouns | Custom lip-synced cutscenes or branching "good/bad" murder endings |
| Controller-snappable cursor + colorblind-safe portrait silhouettes/initials | Procedural side-crimes or leaderboards |
| Tokenized UTF-8 localization tables + CJK-safe font scaling from Sprint 1 | Custom homegrown engine (use Godot 4 or Unity—*Golden Idol* had to port Godot→Unity later for console/Netflix!) |

### 90-Day Vertical Slice & Quantitative Kill Gates
- **Days 1–30:** Paper-prototype **3 escalating cases** on Miro/Twine using the Three-Clue Rule ([The Alexandrian, 2008](https://thealexandrian.net/wordpress/1118/roleplaying-games/three-clue-rule)). Build throwaway clickable greybox UI with batched verification.
- **Days 31–60:** Finalize **art style target on Case 1 only** (this becomes your storefront capsule proof!). Implement clue ledger + non-spoiler hint drawer + automated graph test ensuring zero unreachable words.
- **Days 61–90:** Run **12 recorded blind playtests** (fresh strangers, zero dev commentary, zero external hints) across Cases 1–3.
- **Quantitative Kill / Pivot Gates (End of Day 90):**
  - **Median blind-playtest completion (Case 1–3):** **80%–90%** finish within 45–75 minutes (if <60%, rewrite clues; if <25 min, deepen deductions).
  - **Unprompted epiphany rate:** **≥70%** of testers verbally nail the *primary twist* or "aha" connection aloud *before* triggering confirmation (no guessing!).
  - **Zero-external-hint completion:** **≥75%** finish Case 1–2 with **0 external hints** (≤1 in-game hint tier-1 peek max).
  - **Brute-force incident rate:** **≤10%** of locks cracked by random permutation cycling.
  - **Kill Trigger:** If after **two rewrite cycles** (Days 91–120) fewer than 60% reach the epiphany without verbal hints, scrap the mystery premise and retain the UI shell for a new script.

---

## 5. Playbook B — OS Desktop / Archival Search & Genealogy Mystery

**Target Envelope:** Micro Pod (\$50K–\$130K, 9–14 mo, \$13.99–\$15.99) **or** Lean Boutique (\$200K–\$425K, 15–22 mo, \$17.99–\$19.99).  
**Reference Anchors:** *The Roottrees are Dead*, *The Operator*, *Her Story*, *Hypnospace Outlaw*.

### What Works for Small Teams
- **Unbeatable Asset Leverage:** Faux browsers, email clients, PDFs, photo albums, audio waveforms, and database terminals cost 1/10th the production budget of animated 3D towns. *The Roottrees are Dead* shipped commercially inside a clean Godot rebuild with hand-painted portraits replacing jam-era AI placeholders ([HTMAG, 2025](https://howtomarketagame.com/2025/04/28/how-an-itch-io-game-became-a-million-dollar-hit-the-roottrees-are-dead/)).
- **Organic Pacing & Non-Linear Agency:** Players self-pace investigations—jumping from a 1965 obituary to a 1998 press release keeps momentum high and eliminates single-bottleneck boredom.
- **High Wishlist Conversion from Free Proof-of-Concept:** A 30–60 minute browser/itch.io prototype lets journalists and creators validate the puzzle voice publicly (Robin Ward's Day9 coverage and A.V. Club recognition sparked Steam launch demand with **zero Steam demo or Next Fest**!).
- **Straightforward Automated Link QA:** Every clue ID, search tag, surname alias, and broken link can be unit-tested automatically on every commit in CI.

### What Kills Small Teams
1. **"Guess the Noun" Search Frustration:** Requiring exact string `"Mrs. Holloway"` while rejecting `"Margaret Holloway"` or `"Holloway"` turns detective work into parser wrestling. Build fuzzy matching, alias dictionaries, partial-token highlights, and auto-suggested autocomplete tags.
2. **Localization & Search-Engine Nightmares:** A 60,000-word fake internet costs **\$15K–\$45K** to translate properly into 6–8 languages—and CJK languages lack whitespace word boundaries, requiring custom substring tokenizers for the fake search bar!
3. **Storefront Visual Flatness:** Static gray spreadsheets die in Twitter/TikTok feeds. *Hypnospace Outlaw* popped with loud 1999 Geocities chaos; *The Operator* popped with sleek amber CRT spycraft; *Roottrees* popped with crisp analog microfiche + period illustrations.
4. **Steam Deck & Controller Text Friction:** Sub-11pt fonts and mandatory QWERTY typing alienate 25%+ of handheld/console buyers unless you ship clickable term-chips, zoom controls, and a clean on-screen keyboard flow.

### Concrete Ship vs. Cut Ledger

| SHIP (Core Value) | CUT (Scope Cancer) |
| :--- | :--- |
| Responsive fake OS with tabbed windows, bookmarks, copy-paste, and fuzzy search | Simulated multiplayer chat, real TCP networking, or fake mini-games unrelated to clues |
| Clickable underlined entities & pinned evidence board (cuts typing friction) | Live-action FMV shoots (unless funded at Lean Boutique+ by cinema partners) |
| Explicit milestone tracker (e.g., family tree / rule-of-3 locks, *Roottrees* style) | Free-text parser conversations with an LLM (*hallucinations kill fair deduction!*) |
| 120%–160% UI scale toggles, dark/high-contrast paper mode, dyslexic-friendly font option | Full 3D rotatable desk room around the monitor (keep it pure screen-space unless a huge art win) |
| Alias/stemming lookup tables + CI test for zero orphan records or cyclic clues | 500+ junk "flavor" web pages with zero deductive payoff (fluff drowns signal) |

### 90-Day Vertical Slice & Quantitative Kill Gates
- **Days 1–30:** Build the **core search index + 25–35 interconnected records** (emails, clippings, 10 portraits, 1 audio clip) in Godot/web. Author a complete spreadsheet mapping every record to target facts + 3 redundant paths.
- **Days 31–60:** Add the **OS shell visual identity** (retro CRT, 1998 library terminal, or tactile corkboard), pinned tabs, fuzzy search alias table, and **structured verification board** (e.g., lock 6–8 identities/dates).
- **Days 61–90:** Release secretly to **15 blind testers** (or privately on itch.io password-protected) and log *every failed search query* string and session dropout timestamp.
- **Quantitative Kill / Pivot Gates (End of Day 90):**
  - **Failed-query miss rate:** **≤12%** of semantically valid tester search terms return "0 results" (patch aliases immediately!).
  - **Median blind-playtest completion:** **≥80%** lock all 6–8 slice facts within 45–60 minutes with **0 external hints**.
  - **Unprompted epiphany rate:** **≥65%** explicitly trace a *multi-hop* cross-reference (Document A → Date/Name → Search B → Twist) without guessing.
  - **Word-count-to-clue efficiency:** **≥65%** of records contain at least one actionable clue or purposeful misdirection; trim dead fluff.
  - **Kill Trigger:** If testers describe reading the slice as "studying for an exam" or >35% quit inside 25 minutes due to wall-of-text fatigue, cut per-document length by 40% and upgrade visual anchors before expanding content.

---

## 6. Playbook C — Spatial / Linguistic / Rule-Discovery Metroidbrainia

**Target Envelope:** **Do NOT attempt full open-world C at Micro (\$50K–\$150K).** Viable Micro variant = single-room/tiny-tower micro-diorama (\$100K–\$150K). **Native Sweet Spot = Lean Boutique (\$300K–\$650K, 20–28 mo, \$19.99–\$24.99).**  
**Reference Anchors:** *Chants of Sennaar*, *Tunic*, *Lorelei and the Laser Eyes*, *Outer Wilds*.

### What Works for Small Teams
- **Low Text-Localization Cost (Symbolic/Conlang Option):** Creating a compact invented glyph system like *Chants of Sennaar* (100+ visual ideograms across cultures) dramatically lowers prose localization friction—keeping global launches (incl. China/Japan/EU) lean and cohesive.
- **Screenshot & Trailer Magnetism:** Strong architectural framing, bold limited palettes, and spatial wonder convert Steam capsule browsers at 2×–3× the rate of plain text UIs.
- **Anti-Guide Replay Protection:** Following *Lorelei and the Laser Eyes* and Cyan's *Riven* (2024 remake), adding **lightweight per-seed randomized code/key elements** preserves spoiler integrity across streams and online guides ([Simogo, 2024](https://simogo.com/work/loreleiandthelasereyes/); [DualShockers, 2024](https://www.dualshockers.com/lorelei-and-the-laser-eyes-simon-flesser-interview/); [Steam Store, 2026](https://store.steampowered.com/app/1712350/Riven/)).
- **Clear Zone-Based Vertical Slicing:** Building *one complete tower floor / culture / wing* (e.g., *Sennaar*'s Feb 2023 Next Fest demo covering the first 13 glyphs, [PC Gamer, 2023](https://www.pcgamer.com/the-most-interesting-game-ive-played-this-week-is-an-indie-puzzle-adventure-about-a-giant-tower-filled-with-people-i-cant-understand/)) proves the entire genre fantasy in ~90 minutes.

### What Kills Small Teams
1. **Unplanned Combat / Stealth Tax:** Adding mediocre stealth patrols or punishing Soulslike bosses (*Tunic*'s hardest critique) splits team bandwidth away from puzzle craft. (*Tunic* explicitly added invincibility/stamina toggles so stuck puzzle fans weren't locked out!)
2. **Spatial Sightline & Backtracking Friction:** Players who forget *where* they saw a locked door three hours ago abandon the game. Without *Outer Wilds*' Rumor Map or a fast-travel diagram, open worlds bleed retention.
3. **Color-Only / Audio-Only Accessibility Hard Locks:** *The Witness*'s Greenhouse (color) and Jungle (audio) permanently stranded colorblind and deaf players ([Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-sounds-alone/)). Never ship a single-sense lock without shape/pattern/waveform parity.
4. **Seven-Year Perfectionism Drift:** Polishing micro-lighting across Zone 1 before verifying Zone 3's final rule twist causes mid-production narrative rewrites that nuke budgets.

### Concrete Ship vs. Cut Ledger

| SHIP (Core Value) | CUT (Scope Cancer) |
| :--- | :--- |
| 1 central core epistemic verb (translate, rotate perspective, decode rules) across 4–5 tight zones | Melee combat, RPG stamina bars, crafting trees, or filler stealth rooms (unless core identity!) |
| Diegetic **auto-updating Rumor Map / Glyph Journal** that records *where* unseen locks live | Sprawling empty open world / vehicle physics (keep spaces compact & dense, *Sennaar*/*Lorelei* scale) |
| **Per-save randomized keypad/code values** on numeric locks to stop accidental stream spoilers | Photorealistic textures / custom engines (use cel-shaded/stylized Unity or Godot!) |
| Dual-channel sensory clues (color + shape, audio + visual pulse) built from Sprint 1 | Complex branching endings beyond 1 true/knowledge-gated finale + 1 standard finale |
| Built-in fast travel + instant respawn inside 3 seconds of failure | Full orchestral live recording (lean synths/ambient stems) or voiced cutscenes |

### 90-Day Vertical Slice & Quantitative Kill Gates
- **Days 1–30:** Greybox **Zone 1** (one self-contained loop, ~10–15 interlocking symbols or 3 escalating spatial rules + 1 "Aha!" shortcut back to spawn). Zero final textures!
- **Days 31–60:** Dress **2 hero camera angles** to target lighting/palette (Steam screenshot check), implement the auto-updating journal/notebook validation step, and enforce dual-channel color/audio fallbacks.
- **Days 61–90:** Run **12–15 blind recorded playtests** (include 2 players outside the puzzle-fan bubble and 1 colorblind tester if color cues exist). Track exact wall-clock stall spikes >5 minutes.
- **Quantitative Kill / Pivot Gates (End of Day 90):**
  - **Median blind-playtest completion (Zone 1):** **≥75%** unlock the final gate within 35–60 minutes with **0 external hints**.
  - **Unprompted epiphany rate:** **≥70%** independently articulate the hidden grammar/rule aloud *before* testing it on the final lock.
  - **Navigation stall ratio:** **≤15%** of total session time spent walking in circles looking for an already-seen door/switch.
  - **Accessibility check:** **100%** of locks pass grayscale + muted-audio visual review.
  - **Kill Trigger:** If testers solve Zone 1 via brute-force clicking OR >40% stall >10 minutes on the foundational rule tutorial, rebuild the teaching sequence completely before modeling Zone 2.

---

## 7. Playbook D — Roguelike-Hybrid Knowledge-Gated Mystery

**Target Envelope:** **Micro Pod ONLY for 2D card/narrative loops** (*Overboard!* scale, \$80K–\$150K, 12 mo, \$14.99). **Lean Boutique (\$350K–\$650K, 22–30 mo, \$24.99)** for architectural/drafting hybrids (*Blue Prince* light).  
**Reference Anchors:** *Blue Prince*, *Overboard!*.

### What Works for Small Teams
- **Massive Addressable Market Expansion:** Roguelike drafting, daily runs, or replayable alibi loops pull mainstream strategy/roguelite streamers into mystery territory—*Blue Prince* leveraged this exact dynamic via Northernlion and Steam Next Fest to reach **>2M players** (`Disclosed Actual`, [GamesIndustry.biz, 2025](https://www.gamesindustry.biz/blue-prince-developer-on-defining-genres-steam-next-fests-impact-and-the-influence-of-vagrant-story); [Trapster, 2025](https://www.trapster.gg/blog/how-to-market-a-puzzle-game)).
- **Eliminates Refund Cliff & Hours-per-Dollar Resistance:** Repeated runs naturally stretch session depth past 15–35 hours, supporting \$24.99–\$29.99 pricing comfortably.
- **Public Demo Doubles as Permutation QA:** Tonda Ros explicitly ran *Blue Prince*'s 4-day June 2024 Next Fest demo to harvest community feedback and catch rare edge-case drafting interactions ([GamesIndustry.biz, 2025](https://www.gamesindustry.biz/blue-prince-developer-on-defining-genres-steam-next-fests-impact-and-the-influence-of-vagrant-story)).
- **High Subscription Buyout Appeal:** Xbox Game Pass and PS Plus Extra prize high-retention indie hits with Day-1 discourse.

### What Kills Small Teams
1. **RNG Starvation ("I Know the Answer, Let Me Draw the Room!"):** The single worst UX crime in Profile D occurs when a player deduces a cross-room secret but spends 6 frustrating runs waiting for RNG to deal both tiles together. Add **pity timers, reroll tokens, permanent notebook pins, or targeted drafting modifiers**.
2. **Double-Design Burnout:** Balancing *both* tight resource/deck math *and* fair mystery clue distribution doubles iteration time. Scope the roguelite economy ruthlessly simple (2–3 currencies max: e.g., Steps + Keys + Coins).
3. **Late-Stage Colorblind / Accessibility Debt:** *Blue Prince* launched without color-assist support for key color-coded puzzle clues and had to ship **Patch 1.7 Color Assist** over a year later in April 2026 ([Steam News, 2026](https://store.steampowered.com/news/app/1569580/view/686378575516926242); [Kotaku, 2026](https://kotaku.com/blue-prince-color-blind-accessibility-2000691703)).
4. **Reset Fatigue:** Re-reading identical early-run flavor text or re-walking empty corridors kills "one more run" euphoria.

### Concrete Ship vs. Cut Ledger

| SHIP (Core Value) | CUT (Scope Cancer) |
| :--- | :--- |
| **18–28 modular rooms / cards** (Lean) or **6–8 timed loop scenes** (Micro) | 50+ bespoke 3D rooms with unique physics props (*Blue Prince* took 8 yrs!) |
| Hard **2–3 resource economy** + deterministic pity/reroll mechanic so clues never starve | Skill trees, combat encounters, permadeath item crafting, or multiplayer daily races |
| **Persistent cross-run Auto-Ledger** (saves found notes, room symbols, door passcodes) | Requiring players to replay identical 10-minute intros without instant skip/fast-draft |
| Color + geometric pattern encoding on *every* tile/card/puzzle from Day 1 | Full dynamic day/night weather lighting across all permutations |
| Automated Monte Carlo seed runner verifying ≥95% clue-pair co-occurrence within 5 runs | Unbounded post-credit "fifth meta-layer" before core Act 1 hits 80% completion |

### 90-Day Vertical Slice & Quantitative Kill Gates
- **Days 1–30:** Build a **tabletop or 2D top-down headless simulator** with 12 rooms/cards, 2 resources, and **2 interlocking cross-run secrets**. Run **10,000 automated Monte Carlo runs** to check dead-end probability and average runs-to-clue-pair.
- **Days 31–60:** Skin the slice into playable 3D/2D modular UI with persistent notebook logs, fast reset (<2 seconds), and pity/reroll mechanic.
- **Days 61–90:** Run **12 blind multi-session playtests** (each tester plays 3–5 consecutive runs totaling ~90–120 minutes, zero external hints).
- **Quantitative Kill / Pivot Gates (End of Day 90):**
  - **Monte Carlo dead-end rate:** **≤5%** of runs brick on Turn/Day 1–3 with zero player agency; **≥90%** of clue pairs co-appear inside **≤4 runs**.
  - **Median "One More Run" voluntary pull:** **≥75%** of testers voluntarily start Run 4 immediately after Run 3 ends (crucial hybrid metric!).
  - **Median blind-playtest discovery:** **≥70%** crack Secret #1 by Run 4 with **0 external hints**; **≥60%** articulate an unprompted hypothesis about Secret #2.
  - **RNG anger flag:** **≤15%** of post-test survey quotes blame "bad luck" rather than "my own drafting mistake."
  - **Kill Trigger:** If testers love the drafting but ignore the mystery—or love the mystery and rage-quit the RNG—**decouple the genres immediately** (turn it into a pure roguelite *or* drop RNG to Profile A/C!).

---

## 8. Playbook E — Systemic / Procedural Noir Detective Sandbox

**Target Envelope:** **HARD REJECT at Micro (\$50K–\$150K).** Viable **only** at upper Lean Boutique (**\$450K–\$650K, 26–36 mo, Early Access first**) if led by a senior systems programmer—preferably pushed to AA (**\$1.5M–\$3.0M**) for simultaneous console launches.  
**Reference Anchors:** *Shadows of Doubt* (ColePowered Games / Fireshine).

### What Works for Small Teams (When Executed at Upper Lean Boutique)
- **Evergreen Streamer & Clip Durability:** Because every seed spawns a distinct murderer, workplace, and apartment layout, spoilers barely hurt sales—creating a durable back-catalog tail (*Shadows of Doubt* still anchors Fireshine back-catalog earnings in Q2 2026, [EG7 Q2 2026 Transcript](https://stockanalysis.com/quote/sto/EG7/transcripts/541495-q2-2026/)).
- **High Hours-Per-Dollar Value Perception:** At **28.9h average playtime** (`Third-Party Estimate`, [Gamalytic, 2026](https://gamalytic.com/game/986130)), buyers rarely complain about \$24.99 MSRP—and Steam Early Access absorbs iterative balancing cleanly over 18+ months.

### What Kills Small Teams
1. **Unfixable Procedural Clue Corruption:** A murder weapon spawning inside a sealed geometry seam, a witness whose job schedule sends them outside the city map, or an arrest form falsely rejecting the right culprit triggers rage reviews (*Shadows of Doubt* dropped to **69 Metacritic** and rough console scores despite glowing player imagination, [DLCompare, 2026](https://www.dlcompare.com/games/100014538/buy-shadows-of-doubt-steam-key); [CGMagOnline, 2024](https://www.cgmagonline.com/review/game/shadows-of-doubt-console-review/)).
2. **Simultaneous Console Certification Traps:** CPU-heavy citizen simulation tanks Switch/Xbox/PS5 frame rates and multiplies QA certification loops. Stay **PC/Steam Early Access exclusive** until 1.0 PC crash-free uptime exceeds 99.5%.
3. **Weak Handcrafted Narrative Arc:** Procedural crimes repeat tropes after Murder #4 unless paired with authored case templates or a strong city-politics meta layer.

### Concrete Ship vs. Cut Ledger (Upper Lean Boutique Survival Variant)

| SHIP (Core Value) | CUT (Scope Cancer) |
| :--- | :--- |
| **1 tiny handcrafted district** (3–4 city blocks, 60–80 NPCs) with procedural routines | Entire multi-district sprawling metropolis with 500+ simulated citizens |
| **2 crime archetypes ONLY at EA launch** (e.g., murder + corporate theft) tested to 99.9% validity | 10 crime types, car chases, gunfights, romance systems, or housing customization |
| **Backward-chaining evidence generator** (author solution first, guarantee ≥3 physical clues exist in reachable navmesh!) | Pure emergent physics-driven crime simulation hoping clues survive naturally |
| Automated **headless CI night-runner** simulating 1,000 cases/night asserting zero orphan links | Simultaneous PS5/Xbox/Switch launch on Day 1 of 1.0 |
| Crisp stylized low-poly/voxel silhouette readability + robust save-before-arrest rollback | Realistic facial animation, voice-acted NPCs, or full modding SDK pre-1.0 |

### 90-Day Vertical Slice & Quantitative Kill Gates
- **Days 1–30:** Build **zero art**: 1 city block, 25 deterministic NPCs, 1 backward-chained murder generator, and a **headless Python/C# solver bot** running 5,000 generated cases checking reachability and unique-culprit solvability.
- **Days 31–60:** Add minimalist voxel/low-poly playspace, fingerprint scanner, receipt/computer logs, and manual pin-board.
- **Days 61–90:** Put **10 blind testers** through **3 sequential random seeds each** (30 total cases, zero dev hand-holding, zero external hints).
- **Quantitative Kill / Pivot Gates (End of Day 90):**
  - **Automated solver validity:** **≥99.5%** of 5,000 generated seeds produce a *uniquely solvable* culprit with ≥3 redundant reachable clues.
  - **Human blind completion:** **≥80%** of 30 cases solved accurately without encountering a broken trigger, stuck NPC, or UI lock.
  - **Unprompted epiphany rate:** **≥65%** arrest on **confirmed deductive evidence** rather than shotgunning suspect forms.
  - **Frame-time ceiling:** **≥60 FPS** at 1080p on mid-tier hardware (no CPU stall spikes during shift transitions).
  - **Kill Trigger:** If the automated solver drops below **97% valid seeds** OR any single bug class resists reproduction for >2 weeks, **immediately freeze procedural expansion and pivot to Wedge A+B (authored cases inside the built noir flat!).**

---

## 9. Cross-Profile Blind-Playtest & 90-Day Gate Cadence

Every playbook inherits Color Gray Games' core insight: **test early, observe silently, never explain** ([Game Developer, 2023](https://www.gamedeveloper.com/business/-the-case-of-the-golden-idol-i-used-frequent-testing-to-improve-its-mystery-solving)). The flowchart below enforces a uniform small-indie greenlight rhythm before committing months 4–24 of cash.

```mermaid
flowchart TD
    D0["Day 0: Complete 100-Pt Capability-Fit Audit"] --> S1["Days 1-30: Paper / Headless Logic Prototype + Graph Test"]
    S1 --> S2["Days 31-60: Vertical Slice + 1 Hero Art Target + Ledger UI"]
    S2 --> S3["Days 61-90: 10-15 Recorded Blind Playtests (0 External Hints)"]
    S3 --> G1{"Pass All 3 Gates? Completion >=75%, Epiphany >=65%, Brute-Force <=10%"}
    G1 -->|"YES"| Go["Greenlight Full Production + Steam Page Launch"]
    G1 -->|"PARTIAL (1 miss)"| Fix["One 30-Day Rewrite Sprint (No New Art!)"]
    Fix --> S3
    G1 -->|"FAIL AFTER 2 REWRITES"| Pivot["HARD STOP: Retain UI Shell, Scrap Script / Pivot Profile"]
```

---

## 10. Master Small-Indie Comparison Matrix

| Criterion | Playbook A (Cloze-Slot) | Playbook B (OS / Archival) | Playbook C (Spatial / Ling. MB) | Playbook D (Roguelike Hybrid) | Playbook E (Procedural Noir) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Micro Pod (\$50K–\$150K)?** | **Yes — Optimal** | **Yes — Optimal** | Single-room micro only | 2D narrative loop only | **NO — Hard Reject** |
| **Lean Boutique (\$200K–\$650K)?** | **Yes — Safest ROI** | **Yes — Strong** | **Yes — Flagship** | **Yes — High Ceiling** | Upper tier + EA only |
| **#1 Runway Killer** | Grammar/L10n bugs & too-short runtime | Search synonym dead ends & text bloat | Sightline stalls & combat tax | RNG starvation & dual-genre burn | Combinatorial clue corruption |
| **Day-90 Completion Gate** | 80–90% (Cases 1–3, 0 ext. hints) | ≥80% (6–8 facts, ≤12% query miss) | ≥75% (Zone 1, ≤15% nav stall) | ≥70% Secret #1 by Run 4 | ≥80% across 30 seeded cases |
| **Day-90 Epiphany Gate** | ≥70% unprompted twist | ≥65% multi-hop trace | ≥70% rule stated aloud | ≥60% Secret #2 + ≥75% Run 4 pull | ≥65% evidence-based arrest |
| **Key Automation Tool** | DAG/cloze constraint checker | Link + synonym/orphan CI test | Grayscale/muted-audio lock pass | 10K-run Monte Carlo co-occur bot | 5K-seed backward-chain solver |
| **Best Hybrid Fallback** | A+B ("Forensic Archivist") | A+B or B+D ("Shift Loop") | A+C ("Compact Diorama") | Drop RNG → A or C | Freeze gen → authored noir A+B |

With concrete budgets, cut ledgers, and Day-90 gates locked, Chapter 15 turns outward to the marketplace: **live 2025–2026 commercial benchmarks, spoiler-resistant streamer virality, the mystery demo paradox, and zero-replayability pricing/subscription strategy**.

---

## References & Primary Sources

- **Indie Marketing & Publishing Playbook (Repo Baseline)** — [indie-marketing-publishing/README.md](../../indie-marketing-publishing/README.md)
- **Game Developer (2019)** — *Watch Lucas Pope Discuss the Making of Return of the Obra Dinn*: [gamedeveloper.com](https://www.gamedeveloper.com/design/watch-lucas-pope-discuss-the-making-of-i-return-of-the-obra-dinn-i-)
- **Game Developer (2019)** — *Road to the IGF: Return of the Obra Dinn (Logbook UX)*: [gamedeveloper.com](https://www.gamedeveloper.com/business/road-to-the-igf-lucas-pope-s-i-return-of-the-obra-dinn-i-)
- **Game Developer (2023)** — *The Case of the Golden Idol: Frequent Testing & Thought Paths*: [gamedeveloper.com](https://www.gamedeveloper.com/business/-the-case-of-the-golden-idol-i-used-frequent-testing-to-improve-its-mystery-solving)
- **Game Developer (2023)** — *Immersing Players in Language Puzzler Chants of Sennaar*: [gamedeveloper.com](https://www.gamedeveloper.com/design/immersing-players-in-the-culture-of-a-people-with-language-puzzler-chants-of-sennaar)
- **Pocket Tactics (2023)** — *Chants of Sennaar Developer Interview (Unity/Wwise/Rewired)*: [pockettactics.com](https://www.pockettactics.com/chants-of-sennaar/interview)
- **PC Gamer (2023)** — *Chants of Sennaar Next Fest Demo Preview (13 Glyphs)*: [pcgamer.com](https://www.pcgamer.com/the-most-interesting-game-ive-played-this-week-is-an-indie-puzzle-adventure-about-a-giant-tower-filled-with-people-i-cant-understand/)
- **How To Market A Game (2025)** — *How an itch.io Game Became a Million Dollar Hit: The Roottrees are Dead*: [howtomarketagame.com](https://howtomarketagame.com/2025/04/28/how-an-itch-io-game-became-a-million-dollar-hit-the-roottrees-are-dead/)
- **How To Market A Game (2026)** — *What the Hell Happened in 2025?*: [howtomarketagame.com](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/)
- **How To Market A Game (2026)** — *2026 Q1 Steam Games Projection*: [howtomarketagame.com](https://howtomarketagame.com/2026/05/14/2026-q1-games/)
- **GamesIndustry.biz (2025)** — *Blue Prince Developer on Defining Genres & Steam Next Fest*: [gamesindustry.biz](https://www.gamesindustry.biz/blue-prince-developer-on-defining-genres-steam-next-fests-impact-and-the-influence-of-vagrant-story)
- **Trapster (2025)** — *How to Market a Puzzle Game (Blue Prince >2M Players)*: [trapster.gg](https://www.trapster.gg/blog/how-to-market-a-puzzle-game)
- **Febucci Dev Blog (2026)** — *Behind the Scenes Chat with Happy Broccoli Games About Duck Detective*: [blog.febucci.com](https://blog.febucci.com/2026/11/behind-the-scenes-chat-happy-broccoli-games-about-duck-detective/)
- **Steam Discussions (2025)** — *Duck Detective: Ghost of Glamping Length & Value Debate*: [steamcommunity.com](https://steamcommunity.com/app/2714620/discussions/0/594023852480158277/)
- **WNHub / GameDiscoverCo (2024)** — *The Operator Month-1 Sales Disclosure*: [wnhub.io](https://wnhub.io/news/investment/item-45140)
- **Steam News — Blue Prince (2026)** — *Patch 1.7 Color Assist Update*: [store.steampowered.com](https://store.steampowered.com/news/app/1569580/view/686378575516926242)
- **Kotaku (2026)** — *Blue Prince Colorblind Accessibility Coverage*: [kotaku.com](https://kotaku.com/blue-prince-color-blind-accessibility-2000691703)
- **Simogo (2024)** — *Lorelei and the Laser Eyes*: [simogo.com](https://simogo.com/work/loreleiandthelasereyes/)
- **DualShockers (2024)** — *Simon Flesser Interview on Randomized Puzzle Elements*: [dualshockers.com](https://www.dualshockers.com/lorelei-and-the-laser-eyes-simon-flesser-interview/)
- **Steam Store (2026)** — *Riven (2024 Remake)*: [store.steampowered.com](https://store.steampowered.com/app/1712350/Riven/)
- **Gamalytic (2026)** — *Shadows of Doubt Playtime & Estimates*: [gamalytic.com](https://gamalytic.com/game/986130)
- **EG7 Q2 2026 Transcript (2026)** — *Shadows of Doubt Back-Catalog Contribution*: [stockanalysis.com](https://stockanalysis.com/quote/sto/EG7/transcripts/541495-q2-2026/)
- **DLCompare (2026)** — *Shadows of Doubt Metacritic Score*: [dlcompare.com](https://www.dlcompare.com/games/100014538/buy-shadows-of-doubt-steam-key)
- **CGMagOnline (2024)** — *Shadows of Doubt Console Review*: [cgmagonline.com](https://www.cgmagonline.com/review/game/shadows-of-doubt-console-review/)
- **The Alexandrian (2008)** — *Three Clue Rule*: [thealexandrian.net](https://thealexandrian.net/wordpress/1118/roleplaying-games/three-clue-rule)
- **Grumpy Gamer / Ron Gilbert (2015)** — *Puzzle Dependency Charts*: [grumpygamer.com](https://grumpygamer.com/puzzle_dependency_charts/)
- **Grumpy Gamer / Ron Gilbert (1989)** — *Why Adventure Games Suck*: [grumpygamer.com](https://grumpygamer.com/why_adventure_games_suck/)
- **Game Accessibility Guidelines** — *No Essential Information by Sound Alone*: [gameaccessibilityguidelines.com](https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-sounds-alone/)
- **Wikipedia (2026)** — *The Case of the Golden Idol*: [en.wikipedia.org](https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol)
- **Wikipedia (2026)** — *Duck Detective: The Secret Salami*: [en.wikipedia.org](https://en.wikipedia.org/wiki/Duck_Detective:_The_Secret_Salami)
- **Wikipedia (2026)** — *Tunic (video game)*: [en.wikipedia.org](https://en.wikipedia.org/wiki/Tunic_(video_game))

[← Topic Index](../README.md) | [← Previous](./33_contrasting_candidate_product_profiles.md) | [Next →](./35_commercial_strategy_streamer_virality_and_demo_design.md)
