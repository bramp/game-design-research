[← Topic Index](../README.md) | [← Previous](./20_art_styles_camera_and_battlefield_readability.md) | [Next →](./22_hud_command_grammars_los_and_onboarding.md)

# Chapter 5: Target Platforms & Input Ergonomics — Mouse Cursor, Twin-Stick Gamepad, Steam Deck & Touch

Controls are the hidden architecture of every top-down squad game. Change the input hardware beneath an overhead shooter or real-time tactics (RTT) title and the entire genre morphs: a brisk, lethal mouse-cursor ambush game becomes agonizing on a D-pad; a clunky point-and-click stealth puzzle turns visceral when a left analog stick drives footsteps directly; a tight keyboard-hotkey CQB simulator blossoms on a tablet when players literally trace breaching routes with a fingertip—until two squadmates' splines overlap beneath a thumb.

Nowhere is this hardware-determinism clearer than across the four ecosystems competing for modern squad-tactics players: **Desktop Mouse + Keyboard**, **TV / Console Gamepad**, **Steam Deck & Handheld PCs**, and **Mobile / Tablet Touch**. Treating non-PC ports as simple key-binding translations consistently fails. Drawing on historical port disasters (*Cannon Fodder* on 3DO and Jaguar, *Commandos 2*'s steep console learning curve), breakthrough dual-input architectures (*Helldivers*, Mimimi's *Shadow Tactics*–*Shadow Gambit* arc, *Door Kickers 2* on Steam Deck, *Bad North* on mobile), and published platform ergonomics standards from Valve, Apple, and Google, this chapter establishes concrete cross-platform UX principles for designing top-down action-tactics without losing mechanical soul.

---

## 1. Desktop Mouse + Keyboard: Precision, Splines & Chord Overload

The desktop workstation remains the native homeland of multi-unit tactical micro because **absolute 2D pointing** decouples camera panning, unit selection, movement destination, and weapon targeting into near-instantaneous ballistic flicks.

### 1.1 Two-Button Mastery: *Cannon Fodder* (Amiga, 1993)

Sensible Software designed *Cannon Fodder* around the standard two-button Amiga mouse, achieving one of the tightest command economies in genre history: **Left Mouse Button (LMB)** moves the highlighted squad to the cursor (or clicks roster icons to split units), **Right Mouse Button (RMB)** fires machine guns directly along the pointer vector, and **pressing LMB + RMB simultaneously** launches limited-ammo grenades or rockets ([The Codemasters Archive, 2026](https://thecodemastersarchive.co.uk/games/cannon-fodder/)). Earlier prototypes included more icons and role-specific soldier attributes, both cut to keep action "instant" rather than sluggish "war game" menu-clicking ([Wikipedia, 2026a](https://en.wikipedia.org/wiki/Cannon_Fodder_%28video_game%29)). By folding *move*, *aim/shoot*, and *heavy ordnance* into just two fingers, *Cannon Fodder* fused *Lemmings*-style indirect pathing with arcade immediacy—an elegance that haunted every button-starved console port that followed.

### 1.2 Box-Select RTT, Hotkey Chords & High-APM Hybrid Play

As squad complexity scaled in the late 1990s and 2000s, PC RTTs shifted from two-button minimalism to **keyboard-plus-mouse orchestras**:
- **Command Hotkeys & Contextual Cursors**: Pyro Studios' *Commandos: Behind Enemy Lines* and *Commandos 2: Men of Courage* relied on rapid hotkey switching across specialized operatives, inventory management, body dragging, and camera tools—a workflow GameSpot noted was natural on PC but brutally crowded when mapped across every button on a console pad ([GameSpot, 2002a](https://www.gamespot.com/reviews/commandos-2-men-of-courage-review/1900-2879150/)).
- **Direct WASD + Mouse Aim**: Modern action-tactics hybrids (*Running With Rifles*, *Alien Swarm*, *Zero Sievert*) split spatial control cleanly across both hands: left hand drives immediate strafing/dodging/reloading via `WASD` + modifiers, while right hand handles 360° aiming with zero-acceleration precision—prompting *Zero Sievert* 1.5 (December 2026) to add **raw mouse input** support specifically to satisfy PC precision purists alongside custom controller users ([Steam News, 2026](https://store.steampowered.com/news/app/1782120/view/706665159038337533)).
- **Continuous Spline Pathing & Go-Codes**: *Door Kickers* (2014) and *Door Kickers 2* (2025) perfected asynchronous precision: using a mouse pointer to drag curving waypoint paths, adjust facing-cone arrowheads along tight doorways, and trigger synchronized `A`/`B`/`C`/`D` Go-Codes while paused ([Wikipedia, 2026b](https://en.wikipedia.org/wiki/Door_Kickers_2:_Task_Force_North); [Boiling Steam, 2025](https://boilingsteam.com/door-kickers-2-review/)).

**Desktop Strength vs. Weakness**: Desktop wins decisively on **multi-unit selection bandwidth, small-target accuracy, and text/tooltip density** (hover states are free). Its weakness is **spatial detachment**: clicking to walk a stealth operative inch-by-inch feels less kinesthetically intimate than tilting an analog stick—and desktop habits routinely tempt studios into shipping 9-pixel tooltips and 14-hotkey inventories that collapse anywhere outside a desk.

---

## 2. TV, Console & Gamepad: Twin-Stick Heritage, Direct Control & Radial Wheels

Living-room consoles impose two hard constraints: **10-foot viewing distances** (punishing dense fine print and thin UI badges) and **relative dual-analog input** (excellent at smooth continuous velocity and directional facing, terrible at jumping rapidly between scattered screen coordinates).

### 2.1 From Arcade Twin-Stick & Rotary Joysticks to *Helldivers* (2015)

The gamepad's golden formula predates home analog sticks. Williams' arcade landmark *Robotron: 2084* (1982) pioneered dual eight-way joysticks—left stick moves, right stick fires independently—a paradigm extended into *Smash TV* (1990) and military cousins like SNK's *Ikari Warriors* (1986), which used mechanical rotary joysticks for 8-way decoupled aiming ([Game Developer, 2009](https://www.gamedeveloper.com/design/the-history-of-robotron-2084---running-away-while-defending-humanoids); [TechRadar, 2021](https://www.techradar.com/news/best-arcade-games)). As Game Developer's *Robotron* retrospective observes, early single-stick home ports were forced to collapse movement and firing onto one stick, fundamentally altering combat tactics until dual-analog console pads standardized the arcade twin-stick layout in the late PlayStation era ([Game Developer, 2009](https://www.gamedeveloper.com/design/the-history-of-robotron-2084---running-away-while-defending-humanoids)).

Arrowhead Game Studios' *Helldivers* (2015; PS4, PS3, PS Vita, PC) proved that twin-stick immediacy can absorb **tactical command depth** without pausing or summoning a virtual cursor. Instead of clicking icons, players hold the **left shoulder button** and punch a directional **D-pad sequence**—turning air-strikes, ammo pods, mechs, turrets, and squadmate *Reinforce* respawns into high-stakes **Stratagems** ([Kotaku, 2015](https://kotaku.com/helldivers-is-like-the-video-game-version-of-starship-t-1689222322); [GameCloud, 2015](https://gamecloud.net.au/review/helldivers)). As *GameCloud* noted, Stratagems function as "an implied quick time event you have to perform" in real time while enemies keep closing—forcing a tactile **thumb-trade-off** because your left thumb must abandon the movement stick to dial the radio code ([GameCloud, 2015](https://gamecloud.net.au/review/helldivers); [PlayStationTrophies, 2015](https://www.playstationtrophies.org/game/helldivers/guide/)).

![Helldivers 1 twin-stick console couch co-op combat and TV-scaled HUD](../screenshots/helldivers_1_02.jpg)

*Visual inspection (`helldivers_1_02.jpg`, PC Steam release mirroring the PS4 couch co-op HUD): Viewed from a tilted overhead 3D camera across a sunlit ochre desert canyon, heavy diagonal shadows pin two cloaked Helldivers against rocky borders while `C-Zhang` sweeps a bright yellow-white laser beam toward a red-carapaced bug boss (`Neptunea the Monstrous`, topped by a high-contrast orange-red bar) beneath a towering alien emerging from the right margin. An octagonal hazard-yellow resupply pod sits anchored foreground center beside scattered brass casings, while `A-Aaronson` shows a bold white diegetic `Reloading!` alert overhead. Crucially, the bottom four-player horizontal console bar—designed for living-room viewing distance—displays oversized level/name badges (`27 A-Aaronson`, `27 BDevaux` dead/skull, `27 C-Zhang`, `27 D-Silva` dead/skull), large silhouetted weapon loadouts, and grenade counters (`x4`, `x3`) with zero cursor, zero hover menus, and zero tiny text boxes.*

### 2.2 Early PC-to-Console Port Case Studies: *Cannon Fodder* & *Commandos 2*

When pointer-native games hit 1990s and early-2000s consoles, success hinged entirely on mouse peripherals or ground-up re-engineering:

| Port Case | Year / Dev | Input Hardware Supported | Outcome & Ergonomic Verdict |
| :--- | :--- | :--- | :--- |
| *Cannon Fodder* (Amiga) | 1993, Sensible Software | 2-button Amiga mouse | Definitive benchmark; LMB/RMB/both chord feels effortless ([Codemasters Archive, 2026](https://thecodemastersarchive.co.uk/games/cannon-fodder/)) |
| *Cannon Fodder* (Super NES) | 1995, PanelComp | Gamepad **or Nintendo Mouse** | *Total!* ranked it #31 SNES game, noting "It also works best with the Nintendo mouse" ([Wikipedia, 2026a](https://en.wikipedia.org/wiki/Cannon_Fodder_%28video_game%29)) |
| *Cannon Fodder* (Mega Drive / Genesis) | 1995, PanelComp | Gamepad **or Mega Drive Mouse** | Retro reviews highlight PanelComp's mouse support as vital—and slightly steadier than SNES—to preserve combat intensity ([The King of Grabs, 2023b](https://thekingofgrabs.com/2023/11/16/cannon-fodder-megadrive-genesis/)) |
| *Cannon Fodder* (3DO) | 1994, Krisalis Software | **Gamepad only** (no mouse support) | Wider viewport and FMV extras, yet fails fast pointer-twitch rocket-launcher stages without mouse ([The King of Grabs, 2023a](https://thekingofgrabs.com/2023/11/14/cannon-fodder-3do/)) |
| *Cannon Fodder* (Atari Jaguar) | 1995 | **Gamepad only** (no mouse support) | *GamePro* criticized "imprecise and slow" controls lacking mouse option, compounding small sprites ([Wikipedia, 2026a](https://en.wikipedia.org/wiki/Cannon_Fodder_%28video_game%29); [Jeff's Jaguar Jungle, 2026](https://jungle.jvgs.net/rev_can.htm)) |
| *Commandos 2* (PS2 / Xbox) | 2002, Pyro Studios | DualShock 2 / Xbox pad | Left-stick direct movement praised, **but** overloaded face/shoulder buttons & cumbersome inventory transfer made learning steep; Xbox ran smoother than PS2 ([GameSpot, 2002a](https://www.gamespot.com/reviews/commandos-2-men-of-courage-review/1900-2879150/); [2002b](https://www.gamespot.com/reviews/commandos-2-men-of-courage-review/1900-2880839/)) |

The *Commandos 2* console ports (2002) foreshadowed the future even while stumbling over button sprawl: rather than forcing the left stick to drag a virtual mouse cursor, Pyro mapped **direct character movement to the left analog stick** and camera control to the right stick—a brilliant instinct drowned beneath awkward inventory-swapping and body-searching chords ([GameSpot, 2002a](https://www.gamespot.com/reviews/commandos-2-men-of-courage-review/1900-2879150/)).

### 2.3 The Modern Console Breakthrough: Mimimi Games & *Aliens: Dark Descent*

Fourteen years later, Mimimi Games cracked the console stealth-RTT problem completely with *Shadow Tactics: Blades of the Shogun* (PC 2016; PS4/Xbox One 2017; PS5 2025; Switch 2 2026), achieving **identical 85/100 Metacritic scores across PC, PS4, and Xbox One**—virtually unheard of for a *Commandos*-descendant ([Wikipedia, 2026c](https://en.wikipedia.org/wiki/Shadow_Tactics:_Blades_of_the_Shogun)). By *Shadow Gambit: The Cursed Crew* (2023), Head of Design Moritz "Mo" Wagner explained the philosophy behind designing for controllers from day one rather than porting after PC launch ([Xbox Wire, 2023](https://news.xbox.com/en-us/2023/08/22/shadow-gambit-the-cursed-crew-on-xbox-series-xs/)):
- **Direct Control + Default Follow-Cam**: Instead of forcing console players to pan a detached RTS viewport manually—which Wagner called "counter-intuitive for Xbox players who are often used to a camera conveniently following their characters"—*Shadow Gambit* attaches the camera automatically while allowing lock/reposition toggles and button-free rotation/zoom ([Xbox Wire, 2023](https://news.xbox.com/en-us/2023/08/22/shadow-gambit-the-cursed-crew-on-xbox-series-xs/)).
- **Magnetic Ability Smart-Aim**: Afia's long-range *Blink* strike auto-targets nearby enemies without pixel-hunting, remaining manually adjustable when precision matters ([Xbox Wire, 2023](https://news.xbox.com/en-us/2023/08/22/shadow-gambit-the-cursed-crew-on-xbox-series-xs/)).
- **Pause-and-Sync Planning Mode**: Queuing simultaneous multi-character actions removes the frantic mouse-clicking tax on living-room controllers ([Xbox Wire, 2023](https://news.xbox.com/en-us/2023/08/22/shadow-gambit-the-cursed-crew-on-xbox-series-xs/)).

Similarly, Tindalos Interactive shipped *Aliens: Dark Descent* simultaneously across PC, PS4, PS5, Xbox One, and Xbox Series X/S in June 2023 (achieving its highest Metacritic aggregate on Xbox Series X at 80/100 vs. 75/100 PC), pairing a real-time **unified-squad command grammar** with a **slow-motion command mode** to issue tactical skills without requiring keyboard speed ([Wikipedia, 2026d](https://en.wikipedia.org/wiki/Aliens:_Dark_Descent)). Even so, *Game Informer* flagged remaining friction when sneaking past sleeping Xenomorphs: "stealth sections... make squad movement feel cumbersome. And at times, crouching and clicking other buttons aren't snappy, leading to deadly encounters" ([Wikipedia, 2026d](https://en.wikipedia.org/wiki/Aliens:_Dark_Descent)). Likewise, CABO Studio's *Zero Sievert 1.5* (December 2026) demonstrates how vital post-launch iteration is for twin-stick ports: after early Steam feedback, the studio fully rebuilt gamepad support around a **new aiming system, full menu navigation, and radial wheels** ([Steam News, 2026](https://store.steampowered.com/news/app/1782120/view/706665159038337533)).

---

## 3. Steam Deck & Handheld PCs: The 1280×800 Hybrid Battlefield

Handheld PCs—anchored by Valve's Steam Deck—fracture classic PC assumptions by placing a **7-inch 1280×800 display** at roughly 30 cm (12 inches) from the player's eyes while offering a **hybrid input deck**: dual analog sticks, D-pad, four rear grip buttons, gyro, touchscreen, *and* **dual haptic trackpads**.

### 3.1 Valve's Official Deck Verified Thresholds

Valve's official Steamworks compatibility documentation codifies four review pillars (*Input*, *Display*, *Seamlessness*, *System Support*) resulting in *Verified*, *Playable*, *Unsupported*, or *Unknown* ratings ([Steamworks, 2026](https://partner.steamgames.com/doc/steamdeck/compat)):
- **Native Resolution & Default Framerate**: Preferred native **1280×800** (or 1280×720), shipping with a default graphics preset delivering **at least 30 fps at 800p** without manual tweaking ([Steamworks, 2026](https://partner.steamgames.com/doc/steamdeck/compat)).
- **Text Legibility Hard Floor**: UI text must be legible at 12 in / 30 cm—meaning **"the smallest on-screen font character should never fall below 9 pixels in height at 1280x800,"** while Valve explicitly **"recommend[s] aiming for 12px whenever possible"** alongside configurable font scaling ([Steamworks, 2026](https://partner.steamgames.com/doc/steamdeck/compat)). Developers targeting comfortable action readability commonly exceed that floor (e.g., 14 px HUD, 16 px body, 18 px critical ammo/health) ([Stray Spark, 2026](https://www.strayspark.studio/blog/shipping-60fps-ue5-steam-deck)).
- **Dynamic Glyphs & Input Completeness**: When using Deck controls, games must never show keyboard/mouse glyphs (strongly favoring Steam Input API auto-switching) and must auto-invoke the Steamworks on-screen keyboard for text entry rather than kicking titles down to *Playable* ([Steamworks, 2026](https://partner.steamgames.com/doc/steamdeck/compat); [Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/steam-deck-store-page-optimization)).

### 3.2 Trackpad-as-Mouse vs. Twin-Stick Ergonomics: *Door Kickers 2*

Steam Deck's **haptic trackpads** quietly solve the very problem that defeated *Cannon Fodder* on 3DO and Jaguar. *Door Kickers 2*—officially **Steam Deck Verified** at 1.0—is lauded by *Boiling Steam* as "a wonderful demonstration of how useful the trackpads are for this kind of games," noting that **"a regular controller would not work very well. You need precision when drawing the path of your soldiers on screen, and the trackpad is an ideal companion for that"** ([Boiling Steam, 2025](https://boilingsteam.com/door-kickers-2-review/)). Better yet, its lean 3D engine runs steady 60 fps at just **4–5 W GPU TDP**, yielding **3+ hours of battery life**—crucial for commuter-friendly tactical sessions ([Boiling Steam, 2025](https://boilingsteam.com/door-kickers-2-review/)).

Community players further amplify Steam Input customization: combining the **right trackpad** (fine cursor spline drawing) or **touchscreen** with **LB/RB modifiers** and binding a **virtual radial menu on the left trackpad** for synchronized `A`/`B`/`C`/`D` Go-Codes ([Steam Community, 2023](https://steamcommunity.com/app/1239080/discussions/0/3785876382869988663/)). The **pause-and-plan loop** pairs naturally with handheld ergonomics: holding a heavier device strains wrists during frantic uninterrupted twin-stick action, whereas pausing to sketch routes lets hands relax while preserving full tactical tension. Conversely, desktop ports shipping tiny icon clusters, unverified launcher prompts, or missing Steam Cloud saves create sharp friction between couch/commute handheld play and desktop rigs.

---

## 4. Mobile & Tablet Touch: Fat-Finger Physics, Hover-Less UI & Micro-Sessions

Capacitive touchscreens represent the sharpest ergonomic departure from desktop pointing: **your finger is an opaque, blunt stylus** that hides the exact pixel beneath it (*occlusion*), eliminates **hover tooltips**, introduces **accidental OS edge-gesture collisions**, and demands dramatically shorter session cadences.

### 4.1 Ergonomic Target Sizing Standards

Across modern mobile ecosystems, physical fingerpad geometry—not screen pixel resolution—governs reliable touch hits:
- **Google Material Design 3 / Android Accessibility**: Requires interactive touch targets of **at least 48 × 48 dp** (approximately **9 mm**, inside the recommended 7–10 mm physical range), separated by **≥ 8 dp of spacing**, even if the visible glyph itself is only 24 × 24 dp ([Material Design 3, 2026](https://m3.material.io/foundations/designing/structure); [Google Accessibility Help, 2026](https://support.google.com/accessibility/android/answer/7101858?hl=en-GB)).
- **Apple iOS Human Interface Guidelines (referenced via Material/UX syntheses)**: Recommends a minimum **44 × 44 pt** tap target ([Material Design 3, 2026](https://m3.material.io/foundations/designing/structure); [AppInstitute, 2026](https://appinstitute.com/app-design-guide/)).
- **Web / Cross-Platform Baseline (WCAG 2.2 AA)**: Specifies 24 × 24 CSS pixels minimum and 4.5:1 text contrast—too small for stressed real-time combat thumbs, making 44–48 pt/dp the practical action-tactics floor ([AppInstitute, 2026](https://appinstitute.com/app-design-guide/)).

### 4.2 Touch-Native Simplicity: *Bad North* (Switch, PC & Mobile)

Plausible Concept released *Bad North* first on Nintendo Switch (August 20, 2018), then PS4/Xbox One (August 28), Windows (October 16, 2018), and finally Android/iOS (October 16, 2019) ([Wikipedia, 2026e](https://en.wikipedia.org/wiki/Bad_North)). Because the game limits players to **four micro-squads** moving across discrete grid tiles on a compact rotatable island—zero granular waypoint spline editing, zero multi-tab inventories—its entire verb set translates seamlessly to **tap-to-select, tap-to-move, drag-to-rotate**. *Marooners' Rock*'s Android review praised its "responsive and accurate touch-screen controls" and called the mobile port "contained and uncompromised" compared to Switch ([Marooners' Rock, 2019](https://maroonersrock.com/bad-north-jotunn-edition-android-review/)).

![Bad North cross-platform squad banners and tile-snapped island defense](../screenshots/bad_north_02.jpg)

*Visual inspection (`bad_north_02.jpg`, PC Steam release `Bad North: Jotunn Edition`—note the black mouse cursor arrow visible in the lower-right water, confirming desktop PC capture rather than mobile UI): Three defenders hold distinct cliff tiers around a dark stone tunnel: a squad of shield-bearers atop the ridge displays crisp, white-bordered cobalt shield glyphs beneath a yellow emblem banner and periwinkle banner, while a green-banner squad guards the mid-left terrace and a red-banner pike squad seals the narrow beach arch facing incoming Viking longboats. Every squad snaps cleanly to whole-tile clusters—no overlapping microscopic path handles—explaining why the exact same visual affordances work equally well under a mouse cursor, a Switch Joy-Con bumper, or a 9 mm human fingertip on a phone.*

### 4.3 Tablet Triumph vs. Phone Friction: *Door Kickers* (2015)

KillHouse Games adapted PC *Door Kickers* (October 2014) to **iOS iPads (June 24, 2015)** and **Android tablets (September 4, 2015)** by turning the game's core drag-path mechanic into direct finger-painting ([Wikipedia, 2026f](https://en.wikipedia.org/wiki/Door_Kickers); [Pocket Gamer, 2015](https://www.pocketgamer.com/door-kickers/door-kickers-busts-its-way-onto-mobile-in-may-starting-with-ipad/)). On 9–13 inch tablets, drawing breach paths with an index finger feels viscerally tactile—like sketching on a war-room acetate overlay.

![Door Kickers 1 top-down drag-path CQB planning interface](../screenshots/door_kickers_1_01.jpg)

*Visual inspection (`door_kickers_1_01.jpg`, PC Steam release): This pure 90° architectural floor plan shows two troopers stacked outside a left porch door marked with a pulsing acoustic ring and an orange `B` Go-Code badge; a curved yellow **directional look-arc** is actively being dragged off the circular breach icon by the **white PC mouse arrow** pointing at its small orange arrowhead. Inside the blue-tinted unseen interior, a green dashed spline dotted with tiny white waypoint/shield nodes snakes through dark rooms toward an exterior door marked `A` and a red `BLOW UP` charge badge. Along the bottom edge sit the large central pause circle (`||`), mission timer (`00:57`), and crisp `GO!` buttons (`A`, `B`, `C`). Notice the ergonomic split exposed right in these pixels: the sweeping **drag-path** and bottom `A`/`B`/`C`/`||` controls scale joyfully to a tablet finger, whereas the **tiny radial arrowheads, `B`/`A` door badges, and tightly overlapping interior spline nodes** shrink dangerously below 44–48 pt/dp on compact phone displays.*

That exact pixel-level tension surfaces directly in player reviews: App Store reviewers celebrate *Door Kickers* as a "gold standard" tactician on iPad, yet warn that on phones **"it can be fiddly! I want an iPad now"** ([AppsHunter, 2026](https://appshunter.io/ios/app/door-kickers/id975683986)), report accidentally **pulling down the iOS system shade** when tapping prep UI near the top edge, and complain that **"when trying to plan movements for several troopers in tight spaces it's inevitable that paths will overlap... causing constant miss clicks"**—proposing a path-lock toggle restricting drag edits strictly to the actively selected trooper ([App Store, 2026](https://apps.apple.com/us/app/975683986?l=zh-Hans-CN&see-all=reviews&platform=ipad)).

### 4.4 Inverse Friction: Touch-First Logic on Desktop (*Strain Tactics*) & Session Length

The cross-platform knife cuts backward too. Touch Dimensions Interactive's *Strain Tactics* (Steam, May 4, 2017) blends real-time top-down squad combat with direct drag-path and helicopter-supported micromanagement ([Steam Store, 2017](https://store.steampowered.com/app/621810))—exemplifying the indie tension of bringing touch-friendly direct-drag idioms onto desktop mice, where players accustomed to instant right-click orders, crisp group selection, and rich hover tooltips expect higher selection precision than mobile-adjacent gesture workflows naturally supply. *(Note: public storefront listings do not quantify *Strain Tactics*'s unit sales or formal mobile port metrics; the comparison focuses on observable interaction grammar.)*

Finally, **session length dictates platform viability** just as heavily as hitbox pixels:
- **Mobile / Commuter**: 2–5 minute discrete encounters (*Bad North*'s single-island skirmishes, short *Door Kickers* SWAT rooms) with zero-penalty mid-mission suspend.
- **Steam Deck / Handheld**: 10–30 minute sessions leveraging hardware suspend/resume and low-TDP battery life (*Door Kickers 2*'s 3+ hours at 4–5 W) ([Boiling Steam, 2025](https://boilingsteam.com/door-kickers-2-review/)).
- **Desktop / TV Console**: 20–60 minute deep deployments (*Aliens: Dark Descent*, explicitly scoped by Tindalos at "anywhere between 20 minutes and an hour") ([Wikipedia, 2026d](https://en.wikipedia.org/wiki/Aliens:_Dark_Descent)), where immersion rewards uninterrupted focus.

---

## 5. Cross-Platform Input-Mapping Matrix & Architecture

```mermaid
flowchart TD
    core_verbs["Core Squad-Tactics Verbs"] --> abs_layer["Unified Abstract Command Layer"]
    abs_layer --> p_pc["Desktop Mouse + KB"]
    abs_layer --> p_pad["Console / TV Gamepad"]
    abs_layer --> p_deck["Steam Deck (1280x800 Hybrid)"]
    abs_layer --> p_touch["Mobile / Tablet Touch"]

    p_pc --> pc_spec["LMB/RMB + splines + hover tooltips + raw mouse"]
    p_pad --> pad_spec["Direct L-stick move + follow-cam + radial/D-pad chords + slow-mo"]
    p_deck --> deck_spec["Haptic trackpad mouse + left-pad radial + >=9px/12px font + Steam Input"]
    p_touch --> touch_spec["44-48pt/dp hitboxes + active-unit spline lock + no hover + safe margins"]
```

### 5.1 Six-Verb Cross-Platform Input-Mapping Matrix

| Core Tactical Verb | Desktop Mouse + KB | TV / Console Gamepad | Steam Deck (Hybrid) | Mobile / Tablet Touch | Primary Porting Failure Mode |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Select Squad / Unit** | Click, box-drag, or `1`–`6` keys | Bumpers (`LB`/`RB`) cycle or radial roster | Bumpers *or* left-trackpad radial menu | Tap portrait bar (`≥48 dp`) or whole-squad banner | Tiny overlapping hitboxes under fat fingerpad |
| **Move / Route Squad** | LMB/RMB click or drag spline (*Door Kickers*) | Left stick direct control + follow-cam (*Shadow Gambit*) | Right trackpad spline *or* left stick direct | Tap destination tile (*Bad North*) or drag locked path | Emulating mouse cursor on analog stick (slow, frustrating) |
| **Aim / Shoot / Focus Fire** | Instant cursor vector (zero-accel raw mouse) | Right stick twin-stick aim (*Helldivers*) + smart-aim | Twin-stick + optional gyro fine-tuning | Auto-engage nearest threat or tap priority target | Tiny precision headshots requiring pixel-hunting on stick/thumb |
| **Special Ability / Stratagem** | Hotkeys (`Q`/`E`/`F`) or clickable HUD bar | Hold trigger/bumper + D-pad code (*Helldivers*) or radial wheel | Back grips (`L4`/`R4`) + radial wheel / quick-cast | Large corner icon buttons (`≥44–48 pt/dp`) inside safe area | OS pull-down shade intercepting top-edge buttons on phones |
| **Camera Pan / Rotate / Zoom** | Edge-pan / `WASD` / `Q`/`E` / scroll wheel | Right stick (when paused/free) + trigger zoom; auto-follow | Right stick or two-finger pinch/drag on screen | Pinch-zoom & single/two-finger drag orbit | Manual camera-pan burden exhausting console thumbs |
| **Time Control & Sync** | `Space` pause; `A`/`B`/`C` Go-Code keys | Dedicated pause/slow-mo button + single-tap *Execute* | Left-trackpad `A`/`B`/`C`/`D` radial + hardware button | Prominent bottom `||` circle + large `GO!` badges | Real-time multi-unit micro collapsing with zero slow-mo/pause |

### 5.2 What Worked vs. What Failed by Platform

| Platform | Proven Success Pattern | Documented Failure Pattern |
| :--- | :--- | :--- |
| **Desktop Mouse + KB** | 2-button elegance (*Cannon Fodder*), spline Go-Codes (*Door Kickers 2*), raw mouse precision (*Zero Sievert* 1.5) | Over-engineering 14-key chord sprawl that blocks porting; mobile-style drag clutter frustrating right-click veterans |
| **Console / Gamepad** | Twin-stick + D-pad Stratagems (*Helldivers*), direct stick + follow-cam + smart-aim (*Shadow Gambit*), unified squad slow-mo (*Aliens: Dark Descent*) | Shipping mouse-designed shooters without mouse support (*Cannon Fodder* 3DO/Jaguar); overloading every DualShock button with inventory chords (*Commandos 2* PS2) |
| **Steam Deck** | Haptic trackpad-as-mouse for splines + 4–5 W TDP (*Door Kickers 2* Verified); virtual trackpad radials | Sub-9px text at 1280×800; hardcoded KB/M prompts; heavy non-pausable reflex load causing wrist fatigue |
| **Mobile / Tablet Touch** | Tile-snapped micro-squads (*Bad North*); direct drag-path planning on 10"+ tablets (*Door Kickers* iPad) | Shrinking multi-path desktop UI directly to phones (overlapping splines, top-edge OS gesture collisions, hover-dependent tooltips) |

Designing a **dual-input native architecture** from vertical slice—rather than bolting on gamepad or touch layers six months before ship—yields measurable dividends across every market segment. Studios targeting Steam plus consoles should prototype **direct stick movement, magnetic smart-aim, and pause/slow-mo** early (as Mimimi did on *Shadow Gambit*); studios eyeing Deck Verified must budget **12 px+ scalable UI typography, Steam Input dynamic glyphs, and haptic trackpad templates**; and any team aspiring to mobile tablets must strip overlapping nodes, lock edits to the selected unit, respect **44–48 pt/dp** hit targets with safe-area insets, and align encounter clocks to pocketable breaks.

---

## References

1. [App Store (2026), *Door Kickers iPad User Reviews (US storefront mirror)*](https://apps.apple.com/us/app/975683986?l=zh-Hans-CN&see-all=reviews&platform=ipad)
2. [AppInstitute (2026), *App design guide: UX, UI and usability rules*](https://appinstitute.com/app-design-guide/)
3. [AppsHunter (2026), *Door Kickers game for iPhone — User Reviews*](https://appshunter.io/ios/app/door-kickers/id975683986)
4. [Boiling Steam (2025), *Door Kickers 2 Review*](https://boilingsteam.com/door-kickers-2-review/)
5. [Game Developer (2009), *The History of Robotron: 2084 — Running Away While Defending Humanoids*](https://www.gamedeveloper.com/design/the-history-of-robotron-2084---running-away-while-defending-humanoids)
6. [GameCloud (2015), *Helldivers Review*](https://gamecloud.net.au/review/helldivers)
7. [GameSpot (2002a), *Commandos 2: Men of Courage Review (PS2)*](https://www.gamespot.com/reviews/commandos-2-men-of-courage-review/1900-2879150/)
8. [GameSpot (2002b), *Commandos 2: Men of Courage Review (Xbox)*](https://www.gamespot.com/reviews/commandos-2-men-of-courage-review/1900-2880839/)
9. [Google Accessibility Help (2026), *Touch target size — Android accessibility Help*](https://support.google.com/accessibility/android/answer/7101858?hl=en-GB)
10. [Jeff's Jaguar Jungle (2026), *Cannon Fodder Review (Atari Jaguar)*](https://jungle.jvgs.net/rev_can.htm)
11. [Kotaku (2015), *Helldivers Is Like A Video Game Version Of Starship Troopers*](https://kotaku.com/helldivers-is-like-the-video-game-version-of-starship-t-1689222322)
12. [Marooners' Rock (2019), *Bad North: Jotunn Edition (Android) Review*](https://maroonersrock.com/bad-north-jotunn-edition-android-review/)
13. [Material Design 3 (2026), *Touch targets — Accessibility designing*](https://m3.material.io/foundations/designing/structure)
14. [PlayStationTrophies (2015), *Helldivers (PS4, PS3 & Vita) Trophy Guide & Road Map*](https://www.playstationtrophies.org/game/helldivers/guide/)
15. [Pocket Gamer (2015), *Door Kickers busts its way onto mobile in May, starting with iPad*](https://www.pocketgamer.com/door-kickers/door-kickers-busts-its-way-onto-mobile-in-may-starting-with-ipad/)
16. [Steam Community (2023), *Steam deck experience? — Door Kickers 2 General Discussions*](https://steamcommunity.com/app/1239080/discussions/0/3785876382869988663/)
17. [Steam News — ZERO Sievert (2026), *ZERO Sievert 1.5: Nuclear Winter. Introducing Official 4-Player Online Co-op*](https://store.steampowered.com/news/app/1782120/view/706665159038337533)
18. [Steam Page Analyzer (2026), *Steam Deck Optimization for Store Pages*](https://www.steampageanalyzer.com/blog/steam-deck-store-page-optimization)
19. [Steam Store (2017), *Strain Tactics — Touch Dimensions Interactive*](https://store.steampowered.com/app/621810)
20. [Steamworks Documentation (2026), *Steam Deck and Steam Machine Compatibility Review*](https://partner.steamgames.com/doc/steamdeck/compat)
21. [Stray Spark Studio (2026), *Shipping a 60fps UE5 Game on Steam Deck and Handheld PCs*](https://www.strayspark.studio/blog/shipping-60fps-ue5-steam-deck)
22. [TechRadar (2021), *The 50 best arcade games of all time, ever*](https://www.techradar.com/news/best-arcade-games)
23. [The Codemasters Archive (2026), *Cannon Fodder*](https://thecodemastersarchive.co.uk/games/cannon-fodder/)
24. [The King of Grabs (2023a), *Cannon Fodder, 3DO*](https://thekingofgrabs.com/2023/11/14/cannon-fodder-3do/)
25. [The King of Grabs (2023b), *Cannon Fodder, Megadrive/Genesis*](https://thekingofgrabs.com/2023/11/16/cannon-fodder-megadrive-genesis/)
26. [Wikipedia (2026a), *Cannon Fodder (video game)*](https://en.wikipedia.org/wiki/Cannon_Fodder_%28video_game%29)
27. [Wikipedia (2026b), *Door Kickers 2: Task Force North*](https://en.wikipedia.org/wiki/Door_Kickers_2:_Task_Force_North)
28. [Wikipedia (2026c), *Shadow Tactics: Blades of the Shogun*](https://en.wikipedia.org/wiki/Shadow_Tactics:_Blades_of_the_Shogun)
29. [Wikipedia (2026d), *Aliens: Dark Descent*](https://en.wikipedia.org/wiki/Aliens:_Dark_Descent)
30. [Wikipedia (2026e), *Bad North*](https://en.wikipedia.org/wiki/Bad_North)
31. [Wikipedia (2026f), *Door Kickers*](https://en.wikipedia.org/wiki/Door_Kickers)
32. [Xbox Wire (2023), *How Shadow Gambit: The Cursed Crew is an Immersive Controller Experience on Xbox Series X|S*](https://news.xbox.com/en-us/2023/08/22/shadow-gambit-the-cursed-crew-on-xbox-series-xs/)

[← Topic Index](../README.md) | [← Previous](./20_art_styles_camera_and_battlefield_readability.md) | [Next →](./22_hud_command_grammars_los_and_onboarding.md)
