[← Topic Index](../README.md) | [← Previous](./27_ui_notebooks_rumor_maps_hints_and_onboarding.md) | [Next →](./29_writing_red_herrings_linguistic_puzzles_and_localization.md)

# Chapter 8: Target Platforms, Input Ergonomics & "Couch Co-Detective" Play (PC, Steam Deck, Console, Mobile/Tablet)

## 8.1 Platform Ergonomics & Multi-Device Alignment Matrix

Deduction games and Metroidbrainias enjoy an unusually broad platform footprint: they rarely demand 120 FPS twitch latency, so players naturally migrate them to **handheld commutes, living-room couches, iPads, and bedside Steam Decks**. Yet paradoxically, **poorly ported input and typography punish mystery games *harder* than action games**, because every mis-read pixel or clunky cursor drag attacks the player's reasoning flow directly.

| Target Platform | Primary Input | Native Viewport / Distance | Superpower for Mysteries | Dominant Failure Mode | Benchmark Titles |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Desktop PC** | Mouse + Keyboard | `1920×1080`–`4K`, ~0.6 m | Pixel-precise clicking, fast typing, **alt-tab notes/screenshots** | Windowed-res traps; mouse-acceleration nausea | *The Roottrees are Dead*, *Her Story*, *Obra Dinn* |
| **Steam Deck / Handheld PC** | Dual sticks + Trackpads + Touch | `1280×800` (7–7.4"), ~0.4 m | Ideal cozy puzzle posture + suspend/resume | Small-text squinting, **half-rate shading** dithering blur, virtual keyboard pain | *Golden Idol Redux*, *Rise of the Golden Idol*, *Shadows of Doubt* |
| **Console / Living Room TV** | Gamepad + D-pad | `1080p`–`4K`, ~2.5–3 m | **Best "Couch Co-Detective" social canvas** | Analog-stick virtual cursor drag, tiny footnote fonts at 10 feet | *Ace Attorney Trilogy*, *Outer Wilds*, *Tunic*, *Blue Prince* |
| **Tablet (iPad / Android)** | Direct Touch | `10–13"`, ~0.45 m | Arguably the **peak tactile OS/board form factor** | Small drag hitboxes; accidental pan-vs-tap conflicts | *Her Story* (iOS-first), *Overboard!* |
| **Smartphone** | Single-thumb / Two-thumb Touch | `6–6.7"`, ~0.3 m | Commuter micro-sessions (Netflix Games reach!) | Severe screen-real-estate cramp for dense Cloze / 1998 desktop UIs | *Golden Idol* (Netflix), *Immortality* (Netflix), *Duck Detective* |
| **VR / XR** | 6DoF Head + Hand Controllers | Dual-eye HMD | Unmatched *Riven* environmental presence | Head-offset puzzle exploits (*The Witness* VR note) & nausea | *Riven* (2024 Quest / 2026 PSVR2) ([Wikipedia, Riven](https://en.wikipedia.org/wiki/Riven)) |

*(Note: For VR puzzle-cheating physics, *The Witness* programmer Andrew Smith specifically noted that separating head tracking from body position allowed players to peek around line-of-sight puzzles, preventing full VR support despite early engine hooks ([Wikipedia, The Witness](https://en.wikipedia.org/wiki/The_Witness_(2016_video_game))).)*

---

## 8.2 Mouse vs. Gamepad Cursor Friction & Hybrid Input Design

Nothing degrades a brilliant mystery faster than **porting a PC mouse-cursor UI onto a console analog stick** without rethinking navigation focus. Three real-world case points bracket the spectrum from pain to polish:

1. **Simulated-OS Friction (*Hypnospace Outlaw*, *Roottrees*):** Player reviews of *Hypnospace Outlaw* on Nintendo Switch explicitly caution newcomers to buy on PC instead: *"Moving around mouse cursors, clicking, and typing isn't very natural on a controller."* ([HowLongToBeat, Hypnospace](https://howlongtobeat.com/game/65593/reviews/latest/1)). *The Roottrees are Dead* hits an analogous Steam Deck wall: rated **"Playable"** rather than Verified on Steam, with ProtonDB contributors noting that *"Keyboard-entry requirements make it a pain on the Steam Deck / controller without a keyboard connected"* ([Steam Store, Roottrees](https://store.steampowered.com/app/2754380/The_Roottrees_are_Dead/); [ProtonDB, Roottrees](https://www.protondb.com/app/2754380)).
2. **Stick-Click Case-Board Conflict (*Shadows of Doubt*):** Although *Shadows of Doubt* achieved Steam Deck Verified status, hands-on Steam Deck reviewers flagged a textbook ergonomic collision inside its detective pinboard: **dragging documents uses the analog-stick click on the *same* stick used for navigation**—forcing cramped claw holds while pinning clues! ([Boiling Steam, 2024](https://boilingsteam.com/shadows-of-doubt/)). Even in 3D streets (Figure 8.1), tiny rooftop/street interactables feel effortless with a mouse yet finicky on thumbsticks when rushing away from guards ([r/SteamDeck, 2023](https://www.reddit.com/r/SteamDeck/comments/12y2mtb/is_anyone_playing_shadows_of_doubt_on_the_deck/)).
3. **Snap-Focus & Button-Bar Clarity (*Ace Attorney Trilogy*, *Lorelei*):** Contrast that with Capcom's HD remaster in Figure 8.2 (*Phoenix Wright: Ace Attorney Trilogy*): investigation scenes support clean **directional/mouse snap inspection**, clear bottom keycap legends (`BS Back | Esc Options | Q Slide | Tab Court Record`), and unmistakable **yellow magnifying-glass + red checkmark** badges telling controller and mouse players alike that the stepladder yields nothing further. Conversely, even acclaimed *Lorelei and the Laser Eyes* earned repeated reviewer dings for **unintuitive fixed-camera movement and missing dedicated back-out buttons** across puzzle menus ([WayTooManyGames, 2024](https://waytoomany.games/2024/05/30/review-lorelei-and-the-laser-eyes/); [Adventure Game Hotspot, 2026](https://adventuregamehotspot.com/review/7110/lorelei-and-the-laser-eyes)).

![Rainy rooftop view in Shadows of Doubt looking down past a large voxel neon DINER sign with Japanese coffee text toward a steel arch and tiny NPC carrying an umbrella](../screenshots/shadows_of_doubt_02.jpg)
*Figure 8.1: First-person voxel street view in Shadows of Doubt from a rainy rooftop ledge overlooking a pedestrian beneath a massive glowing `DINER / OPEN 24 HRS` neon sign. Note the minimal circular center reticle (`o`): while atmospheric on desktop monitors, inspecting tiny distant objects or rushing to grab small dropped keys under time pressure exposes the gap between mouse precision and analog-stick aiming. Source: Steam store capture (`shadows_of_doubt_02.jpg`).*

![HD crime-scene investigation screen in Phoenix Wright Ace Attorney Trilogy showing a blue steel security corridor, stepladder tagged with a yellow magnifying glass and red checkmark, and bottom keycap bar](../screenshots/ace_attorney_02.jpg)
*Figure 8.2: Modernized investigation UX in the HD remaster of Phoenix Wright: Ace Attorney Trilogy (Steam app 787480; note this depicts the 2019 HD collection rather than the 2001 GBA / 2005 DS originals). Persistent bottom button legends (`BS Back | Esc Options | Q Slide | Tab Court Record`) adapt cleanly across keyboard and gamepad, while the **checked magnifying glass** hovering over the stepladder eliminates repeat pixel-clicking. Source: Steam store capture (`ace_attorney_02.jpg`).*

```mermaid
flowchart TD
    IN{"Core Deduction UI Type?"} -->|"Free-text Search / OS Desktop"| PC["PC Mouse+KB Primary; Tablet Secondary (Virtual KB OK)"]
    IN -->|"Cloze / Word-Bank Drag & Drop"| HYBRID["Support BOTH Tap-to-Select-then-Tap-Slot AND Drag!"]
    IN -->|"3D First-Person / Isometric Explore"| GP["Gamepad Snap-Aim + Aim-Assist Interaction Cone"]
    HYBRID --> CHK{"Console / Handheld Build?"}
    CHK -->|"Yes"| FOCUS["D-Pad Focus Grid + Dedicated 'Back' Button (Never Virtual Mouse!)"]
    CHK -->|"No"| FREE["Direct Pointer + Keyboard Shortcuts (Tab/Esc/WASD)"]
```

---

## 8.3 Text Density, Shader Scaling & Steam Deck `1280×800` Readability

Valve's handheld **Steam Deck (`1280×800`)** has become a *primary* launch lane for cozy and thinky mysteries—and its smaller screen exposes three brutal failure modes invisible on a 27-inch studio monitor:

1. **The Godot-to-Unity Deck Rescue (*Golden Idol Redux*):** Color Gray Games originally shipped *The Case of the Golden Idol* in Godot, where dense 18th-century scrolls and word-bank scrolling felt cramped on Steam Deck. On **October 10, 2024**, the studio shipped the free **Redux** overhaul—migrating the entire codebase from **Godot to Unity** specifically to overhaul UI scaling, add 13 localizations, refresh hints, and earn **Steam Deck Verified** status ([Wikipedia, Case of the Golden Idol](https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol); [Steam News, Redux, 2024](https://store.steampowered.com/news/app/1677770/view/7291982050852709350); [PCGamesN, 2024](https://www.pcgamesn.com/the-case-of-the-golden-idol/redux-update-announced); [Steam Store, Case of the Golden Idol](https://store.steampowered.com/app/1677770/The_Case_of_the_Golden_Idol/)). *The Rise of the Golden Idol* launched Deck Verified directly, though YouTube handheld impressions still note that dense UI boxes can feel *"a little small at times"* ([ProtonDB, Rise of the Golden Idol](https://www.protondb.com/app/2716400); [YouTube Steam Deck Gameplay, 2024](https://www.youtube.com/watch?v=KlVdVVybIiI)).
2. **The *Obra Dinn* "Half-Rate Shading" Catastrophe:** Because *Return of the Obra Dinn* relies on pixel-crisp 1-bit dithering and serif ledger typography, enabling SteamOS's battery-saving **Half-Rate Shading** toggle in the performance menu literally **shreds all in-game text into unreadable mush**! Multiple Steam forum threads from 2022–2024 document new Deck owners panicking and assuming the game itself was broken until advised to disable half-rate shading ([Steam Community, Obra Dinn Deck Text, 2022–2024](https://steamcommunity.com/app/653530/discussions/0/5254037276324785654/)). *PM Lesson:* test Deck performance presets (Half-Rate Shading, FSR sharpness, 40 Hz caps) during QA—and put a 1-line warning on your Store/FAQ if a system-level shader destroys legibility!
3. **Thermal & Font Scaling Budgets (*Shadows of Doubt*):** Boiling Steam's October 2024 Deck review measured *Shadows of Doubt* drawing **~12 W TDP indoors** (30 FPS) yet spiking **above 20 W TDP outdoors on rainy nights**, draining battery rapidly—while forcing the reviewer to hold the Deck *close to their face* to read small case-board evidence cards ([Boiling Steam, 2024](https://boilingsteam.com/shadows-of-doubt/)). **Minimum readable baseline:** target `>= 18–20 px` effective text height at `1280×800` for body clues, with a 1-click **"Inspect / Zoom Reader"** panel for dense handwritten notes!

---

## 8.4 Mobile, Tablet & Netflix Games Subscription Ports

Mobile distribution for premium deduction games pivoted sharply from ad-supported free-to-play toward **subscription curation (especially Netflix Games) and "Try-Before-You-Buy" unlocks**:

- ***Her Story* (iOS-First Design, `$4.99`):** Sam Barlow actually **built *Her Story* for iOS first**, deliberately adopting Apple-like **single-click desktop conventions** rather than double-clicks to keep fingertip targets natural on glass ([PocketGamer.biz, 2015](https://www.pocketgamer.biz/making-of-her-story/)). That mobile-first UX discipline made its PC release feel ultra-clean rather than making its iPad port feel shrunk.
- ***Overboard!* (Inkle, 2021 — iOS, Switch, PC):** Inkle's reverse-murder time-loop thriller excels in short 30-minute replay sprints on iOS—earning *The Guardian*'s 5/5 review ([The Guardian, 2021](https://www.theguardian.com/games/2021/jun/09/overboard-review-inkle); [Wikipedia, Overboard!](https://en.wikipedia.org/wiki/Overboard!_(2021_video_game))). Notably, tablet players rave about readability while warning that **phone screens compress dialogue & boat-map detail tightly** ([Russell Troxel, 2021](https://www.russelltroxel.com/writing/2021/6/13/overboard-review)).
- **The Netflix Games Deduction Wave (*Golden Idol*, *Immortality*):** Between 2022 and 2024, **Netflix Games** emerged as a major risk-absorbing mobile publisher for prestige mysteries—carrying *Immortality*, *The Case of the Golden Idol*, and *The Rise of the Golden Idol* (plus DLCs) day-and-date with zero ads or predatory hint microtransactions ([IGN Netflix Games Playlist](https://www.ign.com/playlist/rufatzeyn/lists/netflix-games); [Wikipedia, Category: Netflix games](https://en.wikipedia.org/wiki/Category:Netflix_games); [Rise Launch Trailer, 2024](https://www.youtube.com/watch?v=acA9mv3QcoY)). Separately, *The Case of the Golden Idol* offered standalone mobile framing (e.g., free first two cases + ~`$7` full unlock noted by reviewers in 2026) ([Sensonym, 2026](https://sensonym.com/blog/cozy-mystery-games)).
- **Cozy Mobile Adaptation (*Duck Detective*):** Happy Broccoli partnered with specialist mobile publisher **Snapbreak** to bring *The Secret Salami* to iOS and Android in April 2025—separating core PC/console iteration from mobile store certification and touch QA ([GamesPress, 2025](https://www.gamespress.com/Snapbreak-partners-with-Happy-Broccoli-to-Bring-the-Acclaimed-Duck-Det)). *(Caveat: Netflix's internal gaming strategy underwent leadership shifts in 2024–2025 ([r/Games, 2025](https://www.reddit.com/r/Games/comments/1j957jg/netflixs_first_gaming_boss_exits_following_2024/)), so indie PMs should treat platform-subscription deals as **upside licensing**, never as guaranteed permanent distribution!)*

---

## 8.5 First-Person Motion Sickness & Vestibular Accessibility in Metroidbrainias

First-person exploration mysteries (*The Witness*, *Outer Wilds*, *Blue Prince*) accidentally trigger **simulation sickness** (vestibulo-ocular conflict) at far higher rates than 2D tabletop games—forcing refunds from intellectually enthusiastic buyers who literally *cannot stare at the screen past 15 minutes*!

### Case Evidence: *The Witness* & *Outer Wilds*

- ***The Witness* (January 2016 Launch):** Within 48 hours of launch, Reddit and Steam forums erupted with players reporting severe nausea and vomiting caused by narrow default FOV, view bob, and the absence of a central focal anchor ([r/TheWitness, 2016](https://www.reddit.com/r/TheWitness/comments/42ue9d/nausea_and_motion_sickness/); [Steam Community, The Witness, 2016](https://steamcommunity.com/app/210970/discussions/0/458606877334938259/)). Players literally taped **green Post-it note squares onto the center of their TVs** as improvised horizon anchors before official patches arrived! The developer responded with an **Experimental Anti-Motion-Sickness Update (PC, Jan 30, 2016)** widening FOV, disabling view bob, and speeding walk/run acceleration, followed by **PS4 v1.02** adding an **optional center reticle, FOV slider (`85`→`100`), and peripheral vignetting** ([r/TheWitness, PS4 v1.02, 2016](https://www.reddit.com/r/TheWitness/comments/4dnajp/the_witness_version_102_is_downloading_on_my_ps4/); [r/TheWitness, 2017](https://www.reddit.com/r/TheWitness/comments/5y5eql/making_me_super_motion_sick_any_solution/)).
- ***Outer Wilds* (July 2019 Patch):** Six-degree-of-freedom zero-G ship flight compounded nausea for desktop mouse players. Mobius Digital shipped an **adjustable FOV slider** in its July 2019 patch ([Mobius Digital, 2019](https://www.mobiusdigitalgames.com/news/get-your-sleeping-bag-ready)), though Steam players continued discovering hidden mouse-smoothing relief inside `secretsettings.txt` (`MouseSmoothTimeBuffer=0`) ([Steam Community, Outer Wilds, 2024](https://steamcommunity.com/app/753640/discussions/0/4628105688914122732/)).

**Mandatory First-Person Mystery Accessibility Checklist (Zero Extra Art Cost!):**
1. Horizontal **FOV slider (`70°–110°`)** visible *before* starting the game.
2. Optional **static center dot reticle** (on/off).
3. Toggle to **disable head-bob, camera sway, and screen shake** (default *off* for sway-heavy inspections).
4. **Raw mouse input** toggle (zero forced smoothing/acceleration!).
5. Optional **comfort vignette** during rapid rotation or elevator/ship transit.
6. **Windowed / snap-turn option** for severely vestibular-sensitive players—remember, losing 10–15% of puzzle buyers to curable FOV nausea is pure preventable churn!

---

## 8.6 "Couch Co-Detective" Asymmetric Play & Analog Companion Artifacts

One of the genre's most under-monetized superpowers is **accidental local co-op**: technically single-player mysteries frequently deliver *better* living-room social play than split-screen action games! One partner drives the controller on the TV while the other—or a whole sofa of friends—tracks clues, debates theories, and flips through physical notes.

Players explicitly cite ***Blue Prince*** (*"She was our dedicated note taker and filled out a whole notebook"*), ***Ace Attorney***, and ***The Witness*** as premier **pseudo-two-player couch games** ([r/NintendoSwitch, 2026](https://www.reddit.com/r/NintendoSwitch/comments/1u9be6a/couch_coop_to_play_with_the_wife/); [r/Games, The Witness Review Thread, 2016](https://www.reddit.com/r/Games/comments/42ls5x/the_witness_review_thread/)). *PC Gamer*'s *Blue Prince* guide even frames solo note-taking as *"a co-op game you play with your future self"*—encouraging players to **maintain a dedicated folder of room screenshots alongside paper journals** ([PC Gamer, 2026](https://www.pcgamer.com/games/puzzle/blue-prince-tips/)).

```mermaid
flowchart LR
    TV["Primary Screen (TV / Monitor): Game World & Shared Evidence"] --> P1["Driver (Gamepad / Mouse): Navigates, Inspects & Tests Hypotheses"]
    TV --> P2["Archivist (Paper Notebook / Tablet / Phone): Logs Dates, Codes & Maps"]
    P2 <-->|"Verbal Debate & Theory Clash (Zero Split-Screen Tax!)"| P1
    TV -.->|"Optional Companion Feature"| QR["In-Game Screenshot Pinboard / Printable Floorplan PDF"]
    QR --> P2
```

### Low-Cost Features That Supercharge Couch & Notebook Play

- **Pause-Safe Clean Reading Mode:** Never blur or darken the background when opening the pause menu—partners talking over a TV clue need *sharp, static text* visible for 5 full minutes without screen-dimmers kicking in!
- **One-Button Clue Zoom + Hide UI:** Ideal for snapping sharp phone photos or Steam screenshots (`Blue Prince` style).
- **Printable "Feelie" Companion PDFs:** *Fez*'s deluxe physical release famously included a **red notebook with gold-foil inlay** ([Wikipedia, Fez](https://en.wikipedia.org/wiki/Fez_(video_game))), and *Tunic*'s physical nostalgia inspires siblings to share annotated guides together ([GDC Vault Paper, 2025](https://media.gdcvault.com/gdc2025/GNR/Papers/BEN+YU+-+TUNIC+Game+Narrative+Review+SUBMISSION.pdf)). A `$0`-marginal-cost printable **blank suspect sheet, blank family tree, or manor grid PDF** bundled in the Steam Extras folder turns casual buyers into proud analog-journal evangelists on Reddit and TikTok!
- **Read-Aloud Dialogue Cadence & Manual Advance:** *Never* auto-advance clue dialogue on a hidden timer; couch players pause mid-sentence to whisper *"Wait—didn't she say Tuesday earlier?"*

### Cloud-Save Parity, Suspend-Resume & Multi-Device Continuity

Deduction games are *exceptionally* sensitive to **mid-case session switching**. A player routinely starts a *Golden Idol* case on desktop during lunch, picks it up on Steam Deck on the sofa, and finishes the final word bank on mobile during a commute. Every friction point along that handoff directly erodes momentum:

- **Auto-Save Every Slot & Margin Note:** Never lose 25 minutes of careful Cloze dragging or glyph annotations because a handheld battery hits 0% or SteamOS suspends mid-case. Persist tentative hypotheses (`GO?` notes, pinboard coordinates, half-filled word banks) on every state edit—not solely on case completion! *(Remember Color Gray Games' Redux update also explicitly fixed an infrequent Switch save-loss bug ([Steam News, Redux, 2024](https://store.steampowered.com/news/app/1677770/view/7291982050852709350)).)*
- **Suspend-Resume Audio & Clock Safety:** On Steam Deck and Switch, sleep/wake cycles can desync ambient loops or burn time-sensitive real-time clocks. Pause all investigation timers cleanly whenever the OS raises a sleep or overlay event.
- **Cross-Save Architecture Scope:** Full Steam↔iOS cross-progression requires cloud backend costs that often exceed micro-indie budgets—so reserve it for **AA/publisher-backed multi-SKU launches**. For indie teams, prioritize **rock-solid Steam Cloud sync** between Desktop PC and Steam Deck plus clean manual/cloud backup parity on Switch.

### Second-Screen Companion Apps vs. Zero-Infra Printable Feelies

Producers regularly pitch *"Let's build a companion phone app so couch friends can browse clues!"* Experience teaches harsh restraint: **dedicated companion web/mobile apps suffer high maintenance debt, iOS/Android store decay, and accidental out-of-sync spoiler risks** long after launch. By contrast, two `$0`-maintenance alternatives capture 90% of the couch magic:

1. **QR-Linked Static Reference Deck or Printable PDF:** A single offline PDF (floorplan sketch, suspect portrait sheet, blank family-tree template) costs *zero* server fees, survives forever, encourages real ink-and-paper camaraderie, and generates organic social media photos on launch weekend!
2. **In-Game Screenshot Gallery / Zoom Binder:** Let solo *and* couch players pin 1-button captures of world murals, cipher posters, and diaries inside an internal album—solving *Blue Prince*'s alt-tab screenshot sprawl directly inside the game client.

---

## 8.7 Senior PM Cross-Platform Release Checklist

Before locking your platform SKU plan and certification dates:

1. **Cursor-Free Gamepad Audit:** Can a QA tester finish Case 1 *without touching a mouse or analog-emulated pointer*? Replace drag-only Cloze slots with **Tap-Select → Tap-Slot** parity.
2. **Deck `1280×800` + Half-Rate Shading Pass:** Verify body clue text `>= 18–20 px` effective height, check OLED/LCD readability, and explicitly test SteamOS Half-Rate Shading & Virtual Keyboard auto-invoke on text fields.
3. **First-Person Comfort Baseline:** Ship FOV slider, center reticle dot, zero head-bob toggle, raw mouse input, and vignette *in v1.0* (never wait for launch-week vomit threads!).
4. **Touch Hitbox Inflation:** For tablet/mobile builds (and Netflix/Snapbreak-style licensing pitches), enforce `>= 44×44 pt` tap targets and test 6.1-inch phones *before* assuming a PC tableau scales down cleanly.
5. **Cloud & Suspend-Resume Stress Test:** Sleep the Deck/Switch mid-puzzle, yank headphones, and force-kill the process; verify *zero* lost tentative notes, word placements, or pinboard layouts on reboot.
6. **Couch-Readability Bonus Pack:** Verify manual text advance, un-dimmed pause overlays, high-contrast TV typography at 3 meters, and consider shipping a **1-page printable blank deduction worksheet PDF** to catalyze organic co-detective word-of-mouth!

---

## References & Primary Sources

1. Wikipedia Contributors. *Riven (2024 Quest / 2026 PSVR2 ports)*. Wikipedia. https://en.wikipedia.org/wiki/Riven
2. Wikipedia Contributors. *The Witness (2016 video game) — VR constraint note*. Wikipedia. https://en.wikipedia.org/wiki/The_Witness_(2016_video_game)
3. HowLongToBeat (2025). *Hypnospace Outlaw — Switch & PC Reviews*. howlongtobeat.com. https://howlongtobeat.com/game/65593/reviews/latest/1
4. Steam Store. *The Roottrees are Dead (Steam Deck Playable status)*. store.steampowered.com. https://store.steampowered.com/app/2754380/The_Roottrees_are_Dead/
5. ProtonDB. *Game Details for The Roottrees are Dead (keyboard entry note)*. protondb.com. https://www.protondb.com/app/2754380
6. Boiling Steam (2024, October 22). *Shadows of Doubt — Steam Deck Review (TDP, board drag, font size)*. boilingsteam.com. https://boilingsteam.com/shadows-of-doubt/
7. Reddit r/SteamDeck (2023, April 25). *Is anyone playing Shadows of Doubt on the Deck?*. Reddit. https://www.reddit.com/r/SteamDeck/comments/12y2mtb/is_anyone_playing_shadows_of_doubt_on_the_deck/
8. WayTooManyGames (2024, May 30). *Review – Lorelei and the Laser Eyes*. waytoomany.games. https://waytoomany.games/2024/05/30/review-lorelei-and-the-laser-eyes/
9. Adventure Game Hotspot (2026, August 24). *Lorelei and the Laser Eyes review*. adventuregamehotspot.com. https://adventuregamehotspot.com/review/7110/lorelei-and-the-laser-eyes
10. Wikipedia Contributors. *The Case of the Golden Idol (Redux Godot-to-Unity port)*. Wikipedia. https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol
11. Color Gray Games / Steam News (2024, October 10). *The Case of the Golden Idol – Redux update available now!*. Steam. https://store.steampowered.com/news/app/1677770/view/7291982050852709350
12. PCGamesN (2024, October 4). *Hit adventure game The Case of the Golden Idol to get big free update*. pcgamesn.com. https://www.pcgamesn.com/the-case-of-the-golden-idol/redux-update-announced
13. Steam Store. *The Case of the Golden Idol (Steam Deck Verified badge)*. store.steampowered.com. https://store.steampowered.com/app/1677770/The_Case_of_the_Golden_Idol/
14. ProtonDB. *Game Details for The Rise of the Golden Idol (Deck Verified)*. protondb.com. https://www.protondb.com/app/2716400
15. YouTube (2024, November 16). *The Rise of the Golden Idol — Steam Deck Gameplay*. YouTube. https://www.youtube.com/watch?v=KlVdVVybIiI
16. Steam Community (2022–2024). *Text readability problems in Steam Deck (Obra Dinn half-rate shading)*. Steam Community. https://steamcommunity.com/app/653530/discussions/0/5254037276324785654/
17. PocketGamer.biz (2015, October 13). *Howdunnit: The making of Her Story (iOS-first UX)*. pocketgamer.biz. https://www.pocketgamer.biz/making-of-her-story/
18. The Guardian (2021, June 9). *Overboard! review – ingenious cruise-ship thriller*. The Guardian. https://www.theguardian.com/games/2021/jun/09/overboard-review-inkle
19. Wikipedia Contributors. *Overboard! (2021 video game)*. Wikipedia. https://en.wikipedia.org/wiki/Overboard!_(2021_video_game)
20. Russell Troxel (2021, June 14). *Overboard! Review (iPad vs. phone readability)*. russelltroxel.com. https://www.russelltroxel.com/writing/2021/6/13/overboard-review
21. IGN Playlist. *Netflix Games catalog (Immortality, Rise of the Golden Idol)*. ign.com. https://www.ign.com/playlist/rufatzeyn/lists/netflix-games
22. Wikipedia Contributors. *Category:Netflix games*. Wikipedia. https://en.wikipedia.org/wiki/Category:Netflix_games
23. Playstack (2024, November 12). *The Rise of the Golden Idol — Official Launch Trailer*. YouTube. https://www.youtube.com/watch?v=acA9mv3QcoY
24. Reddit r/Games (2025, March 12). *Netflix's first gaming boss exits, following 2024 leadership shift*. Reddit. https://www.reddit.com/r/Games/comments/1j957jg/netflixs_first_gaming_boss_exits_following_2024/
25. Sensonym (2026, September 18). *Cozy Mystery Games (mobile Golden Idol pricing note)*. sensonym.com. https://sensonym.com/blog/cozy-mystery-games
26. GamesPress (2025, October 1). *Snapbreak partners with Happy Broccoli to bring Duck Detective to mobile*. gamespress.com. https://www.gamespress.com/Snapbreak-partners-with-Happy-Broccoli-to-Bring-the-Acclaimed-Duck-Det
27. Reddit r/TheWitness (2016, January 27). *Nausea and motion sickness*. Reddit. https://www.reddit.com/r/TheWitness/comments/42ue9d/nausea_and_motion_sickness/
28. Steam Community (2016, January 26). *The Witness — Motion Sickness while playing?*. Steam Community. https://steamcommunity.com/app/210970/discussions/0/458606877334938259/
29. Reddit r/TheWitness (2016, April 6). *The Witness Version 1.02 PS4 Anti-Motion-Sickness Patch & PC Notes*. Reddit. https://www.reddit.com/r/TheWitness/comments/4dnajp/the_witness_version_102_is_downloading_on_my_ps4/
30. Reddit r/TheWitness (2017, March 8). *Making me SUPER motion sick (Post-it reticle & FOV tips)*. Reddit. https://www.reddit.com/r/TheWitness/comments/5y5eql/making_me_super_motion_sick_any_solution/
31. Reddit r/Games (2016, January 25). *The Witness Review Thread (couch co-op note)*. Reddit. https://www.reddit.com/r/Games/comments/42ls5x/the_witness_review_thread/
32. Mobius Digital (2019, July 3). *Get Your Sleeping Bag Ready (Outer Wilds FOV slider)*. mobiusdigitalgames.com. https://www.mobiusdigitalgames.com/news/get-your-sleeping-bag-ready
33. Steam Community (2024, November 10). *Outer Wilds — Game making me nauseous (MouseSmoothTimeBuffer=0)*. Steam Community. https://steamcommunity.com/app/753640/discussions/0/4628105688914122732/
34. Reddit r/NintendoSwitch (2026, June 18). *Couch Co-Op to play with the wife (Blue Prince & Ace Attorney note-taking)*. Reddit. https://www.reddit.com/r/NintendoSwitch/comments/1u9be6a/couch_coop_to_play_with_the_wife/
35. PC Gamer (2026, March 3). *Blue Prince tips: 10 useful tricks (notes & screenshots)*. pcgamer.com. https://www.pcgamer.com/games/puzzle/blue-prince-tips/
36. Wikipedia Contributors. *Fez (video game) — physical red notebook edition*. Wikipedia. https://en.wikipedia.org/wiki/Fez_(video_game)
37. Yu, B. (2025). *TUNIC Game Narrative Review (shared cartridge & manual notes)*. GDC Vault. https://media.gdcvault.com/gdc2025/GNR/Papers/BEN+YU+-+TUNIC+Game+Narrative+Review+SUBMISSION.pdf

---

[← Topic Index](../README.md) | [← Previous](./27_ui_notebooks_rumor_maps_hints_and_onboarding.md) | [Next →](./29_writing_red_herrings_linguistic_puzzles_and_localization.md)
