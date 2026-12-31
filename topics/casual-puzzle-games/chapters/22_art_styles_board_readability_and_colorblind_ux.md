[← Topic Index](../README.md) | [← Previous](./21_board_algorithms_rng_solvability_and_dda.md) | [Next →](./23_platforms_touch_gamepad_and_mouse_ergonomics.md)

# Chapter 6: Visual & Art Styles, Shape-Color Redundancy, Colorblind Accessibility & Asset Production Budgets

*A casual puzzle game's art style carries two simultaneous commercial burdens that rarely align by accident. On a storefront thumbnail or muted 3-second TikTok clip, it must **stop the scroll** with irresistible tactile warmth, crisp appetite appeal, or kinetic minimalism. Inside minute forty of active play, it must **get out of the player's way**—maintaining instant figure-ground separation and unambiguous piece identity even in dim transit lighting, on a 5.5-inch phone screen, or for the roughly 300 million people worldwide living with color vision deficiency (CVD).*

Across the 48 surveyed titles, art direction also functions as the single largest **budget multiplier** in production. An untextured low-poly diorama like *ISLANDERS* ships a universally acclaimed release with a tiny indie team, whereas Dream Games' Pixar-influenced 3D-rendered match-3 sprites require specialized rendering, animation, and live-ops asset factories running into seven-figure annual burn. This chapter establishes a six-archetype visual taxonomy, codifies **dual-channel shape-plus-hue accessibility** grounded in medical prevalence data and W3C WCAG 2.1 standards, evaluates figure-ground separation failures, and delivers an **Illustrative Model** asset-cost matrix spanning Micro Indie through AA Live-Ops pipelines.

---

## 1. Taxonomy of Six Casual Puzzle Art-Style Archetypes

| Art Archetype | Representative Titles | Rendering / Authoring Stack | Scroll-Stop & Readability Strength | Primary Failure Mode / Production Tax | Asset Scalability |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Arcade Pixel & Crisp 2D Retro** | [*Tetris*](./04_tetris.md) (1989), [*Puyo Puyo*](./05_puyo_puyo_tsu.md), [*Puzzle Bobble*](./06_puzzle_bobble.md), [*Peglin*](./19_peglin.md) | Hand-pixelled sprite sheets / tilemaps, limited indexed palettes | Razor-sharp 1-pixel edge silhouettes; effortless grid snapping; cheap nostalgia hook | Poor resolution scaling if non-integer; muddies on tiny mobile screens if sprites exceed 16–32 px detail density | **High** (especially compact boards like *Peglin*) |
| **2. Glossy Pre-Rendered PopCap 2.5D** | [*Bejeweled*](./07_bejeweled.md), [*Zuma*](./08_zuma.md), [*Peggle*](./10_peggle.md), *Chuzzle* | 3D-modeled & raytraced/painted assets baked to crisp 2D sprites + additive glow VFX | Unrivaled specular "pick me up" tangibility; universal demographic neutrality | Dated "mid-2000s Flash portal" signal if shading lacks modern polish; static lighting limits camera tricks | **Moderate–High** (fixed cameras keep sprite counts tiny) |
| **3. Tactile 3D-Rendered Candy / Royal** | [*Candy Crush Saga*](./12_candy_crush_saga.md), [*Royal Match*](./16_royal_match.md), *Toon Blast*, *Gardenscapes* | 3D character/tile sculpts, Pixar-grade squash/bounce tweens, saturated edible/toy shaders | Maximum F2P CPI conversion; instant cross-cultural warmth; strong mascot equity (King Robert) | High art/animation factory burn for weekly live-ops events; risk of generic "mobile slop" fatigue without craft polish | **Low–Moderate** (demands dedicated 3D/VFX/UI art pods) |
| **4. Cozy Hand-Illustrated & Tactile 2D** | *A Little to the Left*, [*Grindstone*](./15_grindstone.md), *Unpacking* *(adj.)* | Hand-drawn vector/raster art, grain/paper textures, foley-matched micro-animations | Standout Steam/Switch cozy appeal; high streamer warmth; human imperfections disarm cynicism | **Copycat vulnerability** (flat illustrated sorting games are trivially cloned); zero-procedural authoring for bespoke levels | **Moderate** (every object/puzzle hand-drawn) |
| **5. Minimalist Pastel Low-Poly Diorama** | *ISLANDERS*, [*Dorfromantik*](./17_dorfromantik.md), *Drop Duchy* | Untextured or vertex-colored 3D meshes, flat/cel shading, smooth gradient sky/water domes | **Highest visual-polish-per-dollar ratio** in indie gaming; ages gracefully; ultra-lightweight GPU load | Low-poly can read as "Unity asset-flip" without disciplined color harmonies & atmospheric lighting | **Very High** (modular prefabs assemble infinite vistas) |
| **6. Geometric Vector & Synesthetic Shaders** | *Mini Metro*, [*Threes!*](./13_threes_and_2048.md), [*Lumines*](./09_lumines.md), [*Tetris Effect*](./14_tetris_effect.md) | Clean SVG/vector primitives (*Mini Metro*) or procedural GPU particle/audio-reactive shaders | Iconic "design-museum" brand identity; near-zero texture memory; extreme figure-ground clarity | Abstract vectors can alienate casual players seeking warmth; *Tetris Effect* GPU shaders cost AA engineering | **Very High** (vector UI) to **Low** (bespoke AA shaders) |

### 1.1 Glossy Silhouette Craft (*Bejeweled Deluxe*) vs. Minimalist Low-Poly (*ISLANDERS*)

PopCap's [*Bejeweled Deluxe*](./07_bejeweled.md) (2001) established the gold standard for **dual-purpose commercial minimalism**: seven iconic gemstone cuts floating atop a muted matte-brown checkerboard frame. Every gem pairs specular glass highlights with a radically distinct outer geometry so players scan matches peripherally rather than reading individual facets.

![Bejeweled Deluxe 8x8 grid demonstrating distinct shape-and-color gem silhouettes](../screenshots/bejeweled_deluxe_01.jpg)
*Figure 6.1: Steam PC release of **Bejeweled Deluxe** (originally 2001; [Steam App 3350](https://store.steampowered.com/app/3350/)). Examine the `8×8` board strictly by silhouette: seven completely distinct geometries—inverted blue diamond, faceted white octagon, rotated yellow square, upright purple triangle, rounded green emerald, orange hexagon, and red cushion—sit on a dark desaturated brown checkerboard. Even when stripped of all color, nearly every adjacent swap reads cleanly, though note the subtle modern critique: at fast *Lightning* speeds, the rounded octagon and cushion shapes converge slightly in peripheral vision ([GameDev StackExchange](https://gamedev.stackexchange.com/questions/1192/what-is-the-best-way-to-avoid-colorblind-issues)).*

At the opposite end of the cost spectrum sits ***ISLANDERS*** (GrizzlyGames, 2019), a minimalist city-placement puzzler that exemplifies **budget-smart environmental elegance**: untextured crisp-faceted geometry illuminated by clean directional sunlight, soft cast shadows, and smooth gradient turquoise water.

![ISLANDERS minimalist pastel low-poly island diorama](../screenshots/islanders_01.jpg)
*Figure 6.2: Steam PC capture of **ISLANDERS** ([Steam App 1046030](https://store.steampowered.com/app/1046030/)). Zero complex photographic textures are required: white plaster houses with purple pyramid roofs, green crop rows, and cliff terraces pop cleanly off a bright sandy beach and gradient teal sea. The ultra-spare HUD (`score: 262/320` ring at bottom left, 3 building icons in a translucent pill tray at bottom center, next-island preview button at bottom right) preserves nearly 90% viewport clarity—delivering premium storefront screenshots on a micro-indie art budget.*

### 1.2 Tactile Hand-Illustration (*A Little to the Left*) & Vector Minimalism (*Mini Metro*)

When **Max Inferno** (co-founders Annie Macmillan and Lukas Steinman, a two-person art-school-trained studio in Halifax) expanded *A Little to the Left* from an itch.io jam project into a full PC/Switch/mobile release, they rooted every visual choice in **mundane everyday warmth**—matte paper/plastic grain textures, soft drop shadows, and gentle imperfect silhouettes ([Game Developer, 2022](https://www.gamedeveloper.com/design/the-methodical-catharsis-of-tidying-in-a-little-to-the-left); [GamesIndustry.biz, 2022](https://www.gamesindustry.biz/a-little-to-the-left-dev-i-want-people-to-reimagine-the-mundane-as-something-with-hidden-potential); [MCV/DEVELOP, 2023](https://mcvuk.com/business-news/when-we-made-a-little-to-the-left/)). Note the commercial cautionary tale Steinman later shared when bringing the title to mobile: tactile, clean 2D sorting art is wonderfully approachable—which also makes it a prime target for **aggressive mobile copycats**, creating "deflating" clone waves that demand strong brand community and platform featuring ([PocketGamer.biz, 2024](https://www.pocketgamer.biz/incredible-indies-max-inferno-a-little-to-the-left/)).

![A Little to the Left hand-illustrated tactile hardware organizer box](../screenshots/a_little_to_the_left_01.jpg)
*Figure 6.3: Steam PC capture of **A Little to the Left** ([Steam App 1629520](https://store.steampowered.com/app/1629520/)). Notice the subtle speckled grain texture inside the pink molded plastic tray contrasting cleanly against a dark matte slate workbench. Each everyday object—threaded grey bolts, wood screws, white wingnuts, yellow drywall anchors, a green brick, an acorn, and a tiny gold tooth—reads with immediate physical affordance under the oversized white gloved cursor, requiring zero text instructions.*

Meanwhile, Dinosaur Polo Club's ***Mini Metro*** (2015) channels **Harry Beck's iconic transit-diagram geometry**: warm cream parchment ground, muted pale-blue waterways, bold flat vector lines, and high-contrast geometric station nodes ([Game Developer, 2021](https://www.gamedeveloper.com/audio/-i-mini-motorways-i-and-the-delicate-art-of-marrying-complexity-and-minimalism)). The studio shipped both a **Night Mode** and dedicated **Colorblind Mode** across PC and mobile ([Google Play — Mini Metro](https://play.google.com/store/apps/details?id=nz.co.codepoint.minimetro); [Interface In Game](https://interfaceingame.com/games/mini-metro/)).

![Mini Metro vector transit map showing shape-coded stations and color-coded lines](../screenshots/mini_metro_01.jpg)
*Figure 6.4: Steam PC capture of **Mini Metro** ([Steam App 287980](https://store.steampowered.com/app/287980/)) depicting the New York City map (`129` passengers delivered, `MON` clock dial at top right). Notice the insightful accessibility split: **stations and waiting passengers use rigorous dual-channel shape coding** (circles, squares, triangles, plus-sign hub), while the four active transit routes (red, green, magenta, blue) rely primarily on hue plus spatial continuity and dashed tunnel segments—demonstrating why dedicated colorblind palette modes remain indispensable even inside masterclass minimalist design.*

---

## 2. Colorblind Accessibility (CVD), Luminance & Dual-Channel Encoding

Color-matching is the native grammar of casual puzzles—which makes **Color Vision Deficiency (CVD)** the single most common, yet most easily prevented, player-exclusion defect in the genre.

### 2.1 Medical Prevalence & Why Dichromacy Myths Mislead Designers

Precision matters when pitching accessibility investments to executives:
- **Global & Regional Prevalence:** According to **MedlinePlus Genetics (NIH)**, CVD affects roughly **2.5% of individuals worldwide** (~300 million people globally; [Psychology Today, 2017](https://www.psychologytoday.com/us/blog/sensorium/201706/sense-color); [MedlinePlus Genetics, 2026](https://medlineplus.gov/genetics/condition/color-vision-deficiency/)). Among populations of **Northern European ancestry**—a core Steam/Switch/US-EU F2P demographic—X-linked red-green deficiency occurs in approximately **1 in 12 men (8%)** and **1 in 200 women (0.5%)** (also common in East Asian populations). Blue-yellow deficiency (tritanopia/tritanomaly) affects men and women equally at **fewer than 1 in 10,000** worldwide, while complete achromatopsia is roughly 1 in 30,000 ([Eyes On Eyecare, 2024](https://eyesoneyecare.com/resources/color-vision-testing-what-it-means/)).
- **Anomalous Trichromacy Dominates:** Roughly **three-quarters of affected men are anomalous trichromats**, not complete dichromats—Colour Blind Awareness splits the 8% figure into approximately **5% deuteranomaly** (shifted green cone), **1% protanomaly** (shifted red cone), **1% deuteranopia** (missing green cone), and **1% protanopia** (missing red cone) ([WebYes / Colour Blind Awareness, 2026](https://www.webyes.com/blogs/color-blindness-accessibility/)). Consequently, a "red-green filter" calibrated for complete dichromacy often degrades aesthetics without cleanly solving a deuteranomalous player's muddy orange-vs-green or blue-vs-purple clashes.

```mermaid
flowchart TD
    A["Puzzle Game Visual Element (Tile / Peg / Line / Status)"] --> B{"Does Meaning Depend on Color?"}
    B -->|"No"| C["Verify 3:1 Non-Text Contrast (WCAG 1.4.11)"]
    B -->|"Yes"| D["Apply Dual-Channel Encoding (WCAG 1.4.1)"]
    D --> E["Channel 1: CVD-Safe Hue + Distinct Luminance Step"]
    D --> F["Channel 2: Unique Outer Silhouette / Embossed Pattern / Icon"]
    E --> G["Automated Test: Grayscale + Deutan/Protan/Tritan Sim"]
    F --> G
    G --> H{"Still Separable in 200ms Peripheral Scan?"}
    H -->|"No"| I["Redesign Shape Contrast or Luminance Separation"]
    H -->|"Yes"| J["Real-Player CVD Playtest Validation"]
```

### 2.2 W3C WCAG 2.1 Standards & Game Accessibility Guidelines

Two W3C standards translate directly to puzzle board UX:
1. **WCAG 2.1 Success Criterion 1.4.1 — *Use of Color* (Level A):** *"Color is not used as the only visual means of conveying information, indicating an action, prompting a response, or distinguishing a visual element"* ([W3C WAI — SC 1.4.1](https://www.w3.org/WAI/WCAG21/Understanding/use-of-color.html)).
2. **WCAG 2.1 Success Criterion 1.4.11 — *Non-text Contrast* (Level AA):** Interactive UI components, active states, and essential graphical objects must maintain at least a **3:1 contrast ratio** against adjacent colors ([W3C WAI — SC 1.4.11](https://www.w3.org/WAI/WCAG21/Understanding/non-text-contrast.html)).

Critically, the **Game Accessibility Guidelines** explicitly warn studios **against relying on post-process full-screen colorblind filters** ([Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-a-fixed-colour-alone/)). Full-screen shaders (famously criticized by players in *Doom* 2016) are a blunt instrument that washes out environmental art, breaks un-problematic colors, and fails individual variations in anomalous trichromacy ([Mashable, 2022](https://mashable.com/article/colorblindness-video-games-accessibility)).

Instead, ship **redundant dual-channel encoding baked directly into the base sprites**—or toggleable symbol overlays:
- ***Peggle* (2007):** Includes a celebrated colorblind mode that stamps distinct icons onto orange and green pegs, after countless red-green CVD players reported green special pegs and orange target pegs visually fusing ([Mashable, 2022](https://mashable.com/article/colorblindness-video-games-accessibility)).
- ***Royal Match* (2021) & *Two Dots* (2014):** *Royal Match* ships **inherently dual-channel tiles** on its default 4-piece board (yellow **crown**, blue **shield**, red **cushion/book**, magenta **diamond**—no toggle required!). *Two Dots* adds embossed geometric icons inside every dot when colorblind mode is enabled, surviving even tiny phone sizes ([WebYes, 2026](https://www.webyes.com/blogs/color-blindness-accessibility/)).
- ***Threes!* (2014):** Early design emails between Greg Wohlwend and Asher Vollmer show they explicitly planned numeric/symbolic differentiation alongside additive color pairs *"so it naturally doesn't screw with colorblind folks"* ([Threes Emails](https://asherv.com/threes/threemails/)).
- **Avoid *Shape Near-Collisions*:** As veteran developers note, pairing a circle with an octagon—or a diamond with a rotated square—fails the 200 ms peripheral scan test ([GameDev StackExchange](https://gamedev.stackexchange.com/questions/1192/what-is-the-best-way-to-avoid-colorblind-issues)). Pair maximally distinct silhouettes (**circle**, **triangle**, **square**, **plus/cross**, **star/crown**, **crescent/shield**) *plus* distinct **luminance values** (light vs. dark) so the board remains playable even in pure grayscale!

> **The Grayscale Screenshot Test (Free Zero-Cost QA Gate):** Before approving *any* tile set, take a live gameplay screenshot, desaturate it to 0% saturation, and shrink it to 3 inches wide (simulating a mobile commute). If **any** two matchable tiles, live pieces vs. background props, or target vs. blocker icons fuse together, reject the sprite sheet immediately—regardless of how gorgeous it looks on a calibrated 4K artist monitor.

---

## 3. Figure-Ground Separation: When Busy Art Eats the Board

As puzzle games scale into live-ops themes (holiday events, lush animated castle gardens, underwater bubbles), background creep routinely erodes **figure-ground separation**—the visual hierarchy separating interactive *pieces* from passive *scenery*:

- **Desaturate & Lower Contrast on Scenery:** Keep live game pieces in the upper 70–100% saturation and high value-contrast band; keep surrounding boards, felt trays, or animated backdrops lower in saturation and spatial frequency (compare [*Royal Match*](./16_royal_match.md)'s soft dim burgundy palace wallpaper behind bright glossy gems, or [*Dorfromantik*](./17_dorfromantik.md)'s solid pastel pink void framing crisp outlined hexes).
- **Separate Active Layer from FX Layer:** Thick golden glow trails behind falling blocks look rich on stills, but muddy board edges during rapid drops. Use crisp **1–2 px dark or white keyline rims** around active pieces (classic arcade and *Grindstone*/*Ballionaire* comic-outline trick) so pieces never dissolve into explosions.
- **Avoid Ambient Background Movement Inside Peripheral Vision:** Drifting snowflakes, blinking torches, or wandering background mascots attract the saccadic eye reflex designed to detect *board changes*—silently increasing cognitive fatigue over 20-minute mobile sessions. Reserve background animation strictly for low-contrast slow parallax or pause-state moments.

---

## 4. Asset Production Budgets & Cost Tiers (*Illustrative Model*)

Because art and VFX dictate whether a puzzle studio breaks even at 25,000 units sold or requires \$50M+ in venture capital, Senior PMs should tie art style directly to funding tier before hiring a single artist. *(All figures below are **Illustrative Models** for planning purposes—not audited studio financials—expressed in USD for North American / Western European fully loaded contractor-or-salary blends; offshore outsourcing can reduce unit asset costs 30–50% with higher art-direction overhead.)*

| Budget Tier & Total Project Envelope | Viable Art-Style Archetype(s) | Typical Art / VFX Staffing | Piece / Tile / Environment Cost Drivers | Estimated Art + VFX Share | Live-Ops / Post-Launch Asset Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Micro Indie** (\$50K–\$150K total) | Geometric Vector (*Mini Metro*), Pastel Low-Poly (*ISLANDERS*), Tight Pixel (*Peglin*-style) | 0.5–1 generalist artist/dev (or solo dev + contract packs) | Vector primitives, modular untextured meshes, shader gradients; **\$15K–\$45K** art/UI total | **25%–35%** | **Low** — tiny asset counts keep updates cheap; weak defense vs. fast visual clones |
| **Lean Indie** (\$200K–\$750K total) | Cozy Hand-Illustrated (*A Little to the Left*), Stylized 2D Arcade (*Grindstone*-lite), Glossy 2.5D | 1–2 full-time artists + freelance VFX/animator/audio | Bespoke illustrated stages, hand-animated mascots, polished UI skins; **\$70K–\$260K** art/UI/VFX | **30%–40%** | **Moderate** — bespoke DLC/levels take steady hand-authoring; strong brand moat |
| **AA / F2P Live-Ops** (\$1.5M–\$5.0M+ launch; higher incl. UA) | 3D-Rendered Candy/Royal (*Royal Match*, *Candy Crush*), AA Synesthetic (*Tetris Effect*) | 5–12+ specialists (3D sculpt, rig, tech-art, VFX, UI, marketing art) | High-craft 3D sprites, Pixar-tier animations, seasonal themes, **constant UA ad creatives**; **\$500K–\$1.8M+** launch art | **30%–45%** (+ ongoing live-ops pod) | **High** — requires permanent content factory for biweekly events, rooms, blockers, & playable ads |

*Key insight for Lean/Micro teams:* Remember **UA creative art costs**. In mobile F2P, marketing art teams often rival or exceed core game art headcount—because paid-UA platforms burn through dozens of bespoke "save the king" / animated fail-ad variations every month. On Steam/Switch premium, investing that same dollar into **cohesive silhouette craft and screenshot readability** (like *ISLANDERS* or *Dorfromantik*) compounds across every store impression for years with zero monthly burn.

---

## 5. What Worked vs. What Failed & Why

| Visual Craft Lever | What Worked | What Failed | Why It Matters Commercially |
| :--- | :--- | :--- | :--- |
| **Dual-Channel Pieces** | *Royal Match* default shapes (crown, shield, diamond, cushion); *Peggle* peg-icon toggle | Color-only circles/dots differing solely in red vs. green or blue vs. purple hue | Unlocks ~8% of Northern-European male players (up to ~300M globally) *and* speeds everyone's scan time |
| **CVD Architecture** | Baking unique silhouettes + luminance steps directly into core sprites | Slapping a washed-out post-process screen filter on top of final art | Native encoding looks great for 100% of players; filters hurt art quality and miss anomalous trichromacy |
| **Figure-Ground Contrast** | *Dorfromantik* pastel void; *Bejeweled* matte dark checkerboard | High-frequency animated backgrounds competing with glossy, glowing pieces | Instant glanceability lowers cognitive fatigue and maximizes session duration |
| **Style-to-Budget Fit** | *ISLANDERS* untextured low-poly; *Mini Metro* vector schematics | Solo/micro team attempting Pixar-grade 3D animations & biweekly skins | Right-sized art preserves cash runway for core iteration, QA, and polish |
| **Tactile Uniqueness** | *A Little to the Left* grainy handcrafted coziness + foley | Generic flat stock-vector gems indistinguishable from 1,000 store clones | Distinct silhouette & material feel drives wishlist conversion and protects against copycats |
| **Accessibility Preview Tools** | Unreal Engine 5 / Coblis / grayscale built-in preview pipelines ([Epic Docs, 2025](https://dev.epicgames.com/community/learning/knowledge-base/2XEv/unreal-engine-epic-for-indies-beyond-average-how-tech-artists-can-make-games-more-accessible)) | Shipping without ever testing under deuteranomaly/protanomaly simulation | Catching clashes in alpha costs hours; retrofitting sprite sheets post-launch costs weeks |

---

## 6. Senior PM Decision Guidelines

1. **Mandate Day-1 Dual-Channel Encoding:** Do not put "Colorblind Mode" in the post-launch backlog. Require artists to assign every interactive piece **both** a CVD-safe hue **and** a maximally distinct outer silhouette (zero circle-vs-octagon pairs), verified via a **0%-saturation grayscale test** and **Machado/Coblis deuteranopia/protanopia/tritanopia simulators** before asset sign-off.
2. **Enforce a Strict 3:1 Contrast Floor on Critical States:** Audit locked tiles, target progress bars, active aim trajectories, and booster outlines against WCAG 2.1 SC 1.4.11 (`>= 3:1` against adjacent fills). Low-contrast pastel "cozy" aesthetics still demand crisp shadows or keyline rims around interactive elements.
3. **Cap Board Color Count to Protect Scannability:** Every added hue exponentially degrades both colorblind safety and cascade clarity. Match-3 live-ops games converge on **4–5 primary colors** for a reason; reserve 6–7+ only if silhouette differentiation is razor-sharp (*Bejeweled* Classic) and pace permits slower scanning.
4. **Match Your Art Pipeline to Total Funding + Post-Launch Cadence:** Do not greenlight a glossy 3D asset pipeline unless you have budget for permanent live-ops event skins *and* marketing creative production. For Micro/Lean teams, **low-poly dioramas**, **vector schematics**, or **cozy tactile 2D** consistently outperform underfunded 3D realism.
5. **Run Real CVD Playtests Alongside Simulators:** Simulators catch glaring clashes, but anomalous trichromacy varies person-to-person—recruit at least 2–3 players with lived CVD experience during external playtesting before shipping a major color-matching puzzle.

---

## References

- Epic Games Developer Community. (2025). *Beyond Average: How Tech Artists Can Make Games More Accessible*. [dev.epicgames.com/community/learning/knowledge-base/2XEv](https://dev.epicgames.com/community/learning/knowledge-base/2XEv/unreal-engine-epic-for-indies-beyond-average-how-tech-artists-can-make-games-more-accessible)
- Eyes On Eyecare. (2024). *What Color Do You See? Color Vision Testing and What it Means*. [eyesoneyecare.com/resources/color-vision-testing-what-it-means/](https://eyesoneyecare.com/resources/color-vision-testing-what-it-means/)
- Game Accessibility Guidelines. *Ensure no essential information is conveyed by a fixed colour alone*. [gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-a-fixed-colour-alone/](https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-a-fixed-colour-alone/)
- Game Developer. (2021). *Mini Motorways and the delicate art of marrying complexity and minimalism*. [gamedeveloper.com/audio/-i-mini-motorways-i-and-the-delicate-art-of-marrying-complexity-and-minimalism](https://www.gamedeveloper.com/audio/-i-mini-motorways-i-and-the-delicate-art-of-marrying-complexity-and-minimalism)
- Game Developer. (2022). *The methodical catharsis of tidying in A Little to the Left*. [gamedeveloper.com/design/the-methodical-catharsis-of-tidying-in-a-little-to-the-left](https://www.gamedeveloper.com/design/the-methodical-catharsis-of-tidying-in-a-little-to-the-left)
- GameDev StackExchange. *What is the best way to avoid colorblind issues?* [gamedev.stackexchange.com/questions/1192/what-is-the-best-way-to-avoid-colorblind-issues](https://gamedev.stackexchange.com/questions/1192/what-is-the-best-way-to-avoid-colorblind-issues)
- GamesIndustry.biz. (2022). *A Little to the Left dev: "I want people to reimagine the mundane..."* [gamesindustry.biz/a-little-to-the-left-dev-i-want-people-to-reimagine-the-mundane-as-something-with-hidden-potential](https://www.gamesindustry.biz/a-little-to-the-left-dev-i-want-people-to-reimagine-the-mundane-as-something-with-hidden-potential)
- Google Play. *Mini Metro — Dinosaur Polo Club*. [play.google.com/store/apps/details?id=nz.co.codepoint.minimetro](https://play.google.com/store/apps/details?id=nz.co.codepoint.minimetro)
- Interface In Game. *Mini Metro UI Gallery*. [interfaceingame.com/games/mini-metro/](https://interfaceingame.com/games/mini-metro/)
- Mashable. (2022). *Video games have a color accessibility problem but that's changing*. [mashable.com/article/colorblindness-video-games-accessibility](https://mashable.com/article/colorblindness-video-games-accessibility)
- MCV/DEVELOP. (2023). *When We Made… A Little to the Left*. [mcvuk.com/business-news/when-we-made-a-little-to-the-left/](https://mcvuk.com/business-news/when-we-made-a-little-to-the-left/)
- MedlinePlus Genetics (NIH). (2026). *Color vision deficiency*. [medlineplus.gov/genetics/condition/color-vision-deficiency/](https://medlineplus.gov/genetics/condition/color-vision-deficiency/)
- PocketGamer.biz. (2024). *Incredible Indies: Max Inferno on bringing A Little to the Left to mobile and copycats*. [pocketgamer.biz/incredible-indies-max-inferno-a-little-to-the-left/](https://www.pocketgamer.biz/incredible-indies-max-inferno-a-little-to-the-left/)
- Psychology Today. (2017). *A Sense of Color*. [psychologytoday.com/us/blog/sensorium/201706/sense-color](https://www.psychologytoday.com/us/blog/sensorium/201706/sense-color)
- Steam Store. *Bejeweled Deluxe* ([App 3350](https://store.steampowered.com/app/3350/)), *ISLANDERS* ([App 1046030](https://store.steampowered.com/app/1046030/)), *A Little to the Left* ([App 1629520](https://store.steampowered.com/app/1629520/)), *Mini Metro* ([App 287980](https://store.steampowered.com/app/287980/)).
- Vollmer, A. *The Threes Emails*. [asherv.com/threes/threemails/](https://asherv.com/threes/threemails/)
- W3C WAI. (2026). *WCAG 2.1 Understanding SC 1.4.1 Use of Color* ([w3.org/WAI/WCAG21/Understanding/use-of-color.html](https://www.w3.org/WAI/WCAG21/Understanding/use-of-color.html)) & *SC 1.4.11 Non-text Contrast* ([w3.org/WAI/WCAG21/Understanding/non-text-contrast.html](https://www.w3.org/WAI/WCAG21/Understanding/non-text-contrast.html)).
- WebYes. (2026). *Color Blindness Accessibility — The Complete Guide (citing Colour Blind Awareness)*. [webyes.com/blogs/color-blindness-accessibility/](https://www.webyes.com/blogs/color-blindness-accessibility/)

[← Topic Index](../README.md) | [← Previous](./21_board_algorithms_rng_solvability_and_dda.md) | [Next →](./23_platforms_touch_gamepad_and_mouse_ergonomics.md)
