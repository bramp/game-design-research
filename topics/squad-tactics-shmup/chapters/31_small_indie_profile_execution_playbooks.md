[← Topic Index](../README.md) | [← Previous](./30_indie_studio_roadmap_and_ai_production_landscape.md) | [Next →](./32_synthesis_rubric_and_master_bibliography.md)

# Chapter 15: Small-Indie Execution Playbooks by Product Profile — What Works, What Fails, Scope Cuts & Go-To-Market Roadmaps

> **Scope & Provenance Note:** This chapter translates the comparative architecture of [Chapter 12](./28_contrasting_candidate_product_profiles.md) and market benchmarks of [Chapter 13](./29_commercial_strategy_and_market_benchmarks.md) into concrete, executable strategies specifically for a **small indie team of 1–6 developers** operating inside a **Micro (\$50K–\$150K)** or **Lean Boutique (\$200K–\$550K)** budget. Every figure is labeled as **`Disclosed Actual`**, **`Third-Party Estimate`**, or **`Illustrative PM Model`**. Breakeven baselines assume Steam's standard self-published **\$0.365 cash yield per \$1.00 of US MSRP** (\$5.47–\$7.30 net/unit at \$14.99–\$19.99, pre-tax/pre-recoup; stress-tested ±25% for shallow launch discounts vs. heavy bundles), and **\$2.80–\$3.50 net/unit** for mobile-only SKUs (`Illustrative PM Model`, derived from [Chapter 13](./29_commercial_strategy_and_market_benchmarks.md) and [SteamPageAnalyzer, 2026](https://www.steampageanalyzer.com/blog/median-steam-game-2026)).

---

## 15.1 The Small-Indie Advantage & Constraint Envelope (1–6 Devs, \$50K–\$550K)

Large AA studios have structural overhead that collides brutally with niche tactics economics. When **Mimimi Games** (~38 staff by late 2021) announced its closure on August 29, 2023—just two weeks after shipping the acclaimed *Shadow Gambit: The Cursed Crew*—co-founders Dominik Abé and Johannes Roth pointed directly to the cost-versus-ceiling trap: *"our future production costs are growing faster than potential revenues of our genre"* ([Mimimi Games, 2023](https://www.mimimi.games/our-final-game/)). Devolver-owned **Artificer** similarly halved headcount in February 2024 despite *Showgunners*' 93% positive Steam rating ([Game World Observer, 2024](https://gameworldobserver.com/2024/02/01/artificer-layoffs-half-staff-devolver-showgunners)).

Small teams invert that equation. Throughout four decades of top-down action-tactics history, **almost every paradigm-shifting milestone was built by 1–6 people working in tight creative proximity**:

- **6 developers:** Sensible Software built *Cannon Fodder* (1993)—24 missions, 72 phases, and up to 360 named recruits—with six people in one office, passing **>100,000 Amiga units** by late 1994 (`Disclosed Actual`, [Wikipedia: Cannon Fodder](https://en.wikipedia.org/wiki/Cannon_Fodder_%28video_game%29); [Critical Moves, 2024](https://criticalmovespodcast.com/cannon-fodder/)).
- **2 developers:** Modulaatio/Osumia Games built *Running With Rifles* (2015) on a custom Ogre3D/AngelScript stack, maintaining **89% Very Positive across 5,103 English reviews** over a decade later ([Wikipedia: Running with Rifles](https://en.wikipedia.org/wiki/Running_with_Rifles); [Steam: Running With Rifles](https://store.steampowered.com/app/270150/RUNNING_WITH_RIFLES/)).
- **3 developers:** Plausible Concept created *Bad North* (2018), compressing squad RTS controls into minimalist diorama gestures and launching first on Nintendo Switch before PC and mobile ([Reddit AMA, 2018](https://www.reddit.com/r/nintendo/comments/98vpli/hello_were_plausible_concept_the_developers/)).
- **1 developer (core):** Luca Carbonera's *ZERO Sievert* passed **600,000+ copies sold** (`Disclosed Actual`, [Steam: ZERO Sievert](https://store.steampowered.com/app/1782120/ZERO_Sievert/)) after entering Early Access solo-built with publisher Modern Wolf ([Modern Wolf, 2026](https://modernwolf.net/blog/modern-wolf-proudly-announces-zero-sievert-2)). Solo French developer **GFX47** followed *Gladiabots* with *No Plan B: Tactical Planning* (EA Dec 1, 2021 → 1.0 Apr 3, 2024, **86% positive across 770+ reviews**), staying self-published specifically to preserve creative control ([Point'n Think, 2024](https://www.pointnthink.fr/en/gfx37-no-plan-b/); [Steam: No Plan B](https://store.steampowered.com/app/1269020/No_Plan_B_Tactical_Planning/)).
- **Small veteran founding team:** KillHouse Games started *Door Kickers 1* (2014) in Bucharest as a compact veteran studio, disclosing **>1 million copies worldwide** (`Disclosed Actual`, [KillHouse Games, 2020](https://inthekillhouse.com/door-kickers-2-task-force-north-now-available-in-steam-early-access/)) and scaling into *Door Kickers 2* (96% Overwhelmingly Positive across 8,254 reviews; [Steam: Door Kickers 2](https://store.steampowered.com/app/1239080/Door_Kickers_2_Task_Force_North/)).

### Two Distinct Small-Indie Envelopes

Treat "small indie team" as two sharply different operational realities—do not mix a Micro Pod's budget with a Lean Boutique's scope:

| Envelope | Headcount & Runway | Total Cash Budget (`Illustrative PM Model`) | Self-Pub Breakeven @ \$17.99 (`~6.57/u` net) | What You *Can* Own | What Kills You Immediately |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Micro Pod** | **1–3 devs**, 12–18 months *(founders often partly deferred)* | **\$50K–\$150K** *(contractors for OST/SFX/capsule)* | **7,600–22,800 units** *(~10K–30K at −25% bundle drag)* | One crisp mechanic, 2D/low-poly stylized visuals, modular tiles or 2D blueprints, single primary input | Custom multiplayer netcode, 20+ bespoke 3D maps, full voice acting, mobile-only launch |
| **Lean Boutique** | **4–6 devs**, 16–24 months *(stable stipends + QA/loc line)* | **\$200K–\$550K** *(incl. \$15K–\$35K marketing/fest/capsule)* | **30,400–83,700 units** *(~40K–111K at −25% bundle drag)* | Handcrafted chunk library, Workshop editor, optional 2P Steam P2P co-op (with veteran MP dev), barks + rich VFX | Dedicated server ops, day-and-date 5-platform parity, Mimimi-scale 60-min 3D stealth dioramas |

### Weighted 100-Point Small-Team Capability Fit Scorecard (`Illustrative PM Model`)

Before picking a profile below, score your actual team **1 (Absent) → 5 (Proven/Shipped)** on each row, multiply by the weight, and sum to **500 max (normalized to 100%)**. Target **≥75%** for a safe greenlight; **<60%** indicates a skill-to-profile mismatch requiring either a contractor or a pivot.

| Team Criterion | Weight | Profile A (Campaign) | Profile B (Co-op) | Profile C (2D CQB) | Profile D (Extraction) | Profile E (PC→Mob) |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| **Headcount & Cash Runway** | **15%** | 4–6 devs, 18+ mo | 4–6 devs, 20+ mo | 1–6 devs, 12–24 mo | 1–5 devs, 12–20 mo | 2–5 devs, 10–18 mo |
| **Systems vs. Level-Authoring DNA** | **15%** | Strong handcrafted pacing | Strong encounter escalation | Strong floorplan/puzzle sense | **Strong procgen + synergy math** | Strong crisp micro-levels |
| **Shipped Netcode Experience** | **15%** | Not required (1 OK) | **Mandatory 5/5** | Optional (3+ if 2P) | Not required (solo-first) | Not required (1 OK) |
| **2D / Stylized Art Throughput** | **14%** | High tile/prop output | High VFX readability | Clean blueprint/2.5D icons | Modular biome kits + loot | **Cohesive minimal diorama** |
| **Input / Combat-Feel Polish** | **12%** | Aim/explosion/split feel | Twin-stick + FF juice | Snappy spline/drag/pause | **Active reload/ballistics** | **44–48pt touch/Deck feel** |
| **Tools / Workshop / Modding Skill** | **10%** | Bonus (post-launch) | High (cures map drought) | **Core multiplier (Day 1)** | Moderate (item/map JSON) | Low |
| **Humor / Tone / Audio Voice** | **10%** | **Mandatory 5/5** (satire!) | High (propaganda barks) | Low–Med (tactical radio) | Low–Med (mood/foley) | Low (visual charm) |
| **Early Access / Community Stamina** | **9%** | Moderate (feedback patches) | High (live lobby tuning) | **High (map/patch loops)** | **High (balance/loot loop)** | Moderate (port comms) |
| **Total Weight** | **100%** | — | — | — | — | — |

---

## 15.2 Profile A Playbook: Single-Player Satirical Permadeath Campaign

*Lineage: Cannon Fodder (1993), Syndicate (1993), Aliens: Dark Descent (2023). Small-team verdict: **High-Risk at Micro (1–3 devs); Viable Sweet Spot at Lean Boutique (4–6 devs, \$250K–\$550K)**.*

### What Works for Small Teams

1. **Wordless Attrition Theater Over Expensive Narrative:** Sensible Software created unforgettable emotional investment without a single voiced cutscene—pairing a named queue of recruits, a hillside gravestone memorial (*Boot Hill*), and escalating rank pips (*Heroes in Victory*) ([Wikipedia: Cannon Fodder](https://en.wikipedia.org/wiki/Cannon_Fodder_%28video_game%29); [Critical Moves, 2024](https://criticalmovespodcast.com/cannon-fodder/)). A four-person studio can ship a procedural cemetery, trauma scars, and medal-pinning ceremonies for under 2% of the cost of animated dialogue.
2. **Multi-Phase Biome Reuse:** *Cannon Fodder*'s 24×3 structure (72 short phases) extracted huge runtime from just three core tilesets plus base interiors ([Wikipedia: Cannon Fodder](https://en.wikipedia.org/wiki/Cannon_Fodder_%28video_game%29)). Build **3–4 richly interactive biomes** (e.g., Jungle, Snow, Desert, Industrial Bunker) and swap objective rules (spawner huts → hostage extraction → vehicle convoy → bunker demolition) instead of commissioning 18 unique art themes.
3. **Destructible Spawners + Bailout Safety Valves:** Gun-immune enemy huts requiring finite grenades/rockets create signature push-pull tension—provided you place **guaranteed resupply crates** or secondary explosive barrels so players never soft-lock. Pairing mission permadeath with *Aliens: Dark Descent*-style **mid-mission extraction** lets bruised squads flee, keep surviving veterans, and pay a macro cost instead of reloading a save ([Steam: Aliens: Dark Descent](https://store.steampowered.com/app/1150440/Aliens_Dark_Descent/)).
4. **Crisp Non-Verbal Barks + Foley Comedy:** Use short recorded radio stings, whistles, death yelps, and propaganda brass hits rather than full script dubbing—keeping localization cheap and avoiding *Cannon Fodder 3*'s translated-humor disaster.

### What Doesn't Work (Small-Team Traps)

- **Chasing Nostalgic Humor Without Cultural Grounding:** Burut CT / GFI's *Cannon Fodder 3* (2011–2012) swapped sharp British anti-war irony for clumsy jokes, perceived ethnic stereotypes, health bars, and awkward controls—crashing to **53% *PC Gamer UK*, 5/10 *PC PowerPlay*, and 3/10 *Metro UK*** ([Wikipedia: Cannon Fodder 3](https://en.wikipedia.org/wiki/Cannon_Fodder_3)). Dark satire only works when the *mechanics themselves* carry the joke (e.g., cheerful recruitment slogans juxtaposed against instant ragdoll deaths and growing graves).
- **24 Unique Bespoke 3D Maps:** Handcrafting 24 sprawling AA arenas drains a 4–6 person team into crunch and leaves you vulnerable to "short campaign, zero replay" Steam refunds.
- **Unrecoverable Late-Campaign Veteran Wipes:** Pure *Cannon Fodder* attrition risks the **Veterancy Snowball Paradox**: losing four max-rank soldiers on Mission 18 forces players to restart with rookies who cannot survive late-game fire density. Always add **auto-scaled rookie drafts, evac helicopters, or optional mission retries**.
- **Naive 1-HP Escort Quests:** Uncommandable civilians wandering into machine guns generate instant refund rage; make rescued NPCs auto-follow-to-cover, toggleable (*Hold/Move*), or carry-to-chopper objectives.
- **Licensing Borrowed IP You Cannot Own:** Never pitch around *Cannon Fodder* or *Syndicate* nostalgia branding; invent original flexible IP ([Chapter 14](./30_indie_studio_roadmap_and_ai_production_landscape.md)).

### Concrete Ship vs. Cut Ledger

| Ship in 1.0 (Core DNA) | Cut Permanently (AA Scope Poison) |
| :--- | :--- |
| 15–18 tight handcrafted missions (35–45 short phases) across 3–4 destructible biomes | Full 3D rotatable cinematic camera & mocapped cutscenes |
| Persistent Memorial Hill / Tombstone tracker + named recruits + catch-up XP curve | Full multi-language voiced story dialogue (stick to short barks + text) |
| 2–3 iconic vehicles (e.g., Jeep, Tank, optional Gunship) balanced by finite fuel/AT counters | 10+ vehicle types with custom physics rigs |
| Unified-squad or 2-sub-squad quick-split + **1-button grenade/ordnance chord** | Complex RPG skill trees, loot rarity colors, or crafting tables |
| **Post-campaign "Remixed Tour" endless/Ironman mode** reusing biome phases | Online co-op or PvP modes (zero netcode budget) |

### 90-Day Vertical Slice & Go-To-Market Playbook

- **Day 30:** One greybox jungle/village compound, 4-trooper snake/unified formation, destructible hut + guaranteed explosive barrel fallback, LMB move / RMB shoot / Space-or-Chord frag, and immediate death ragdolls.
- **Day 90 Kill Gate:** 15-minute playable build covering **3 escalating phases + persistent Memorial Hill**. Require external blind testers to hit **≥25–30 minutes median playtime** (roughly double the 14-min Steam demo median cited in [Chapter 12](./28_contrasting_candidate_product_profiles.md)) *and* spontaneously laugh or wince when a named recruit dies.
- **Pricing & GTM:** **\$14.99–\$17.99 MSRP** (10% launch discount). Target **Steam Real-Time Strategy Fest (May 10–17, 2027)** ([Steamworks Upcoming Events, 2026](https://partner.steamgames.com/doc/marketing/upcoming_events)), pitch retro-British/tactics YouTubers with **30-second silent Boot Hill + explosion GIFs**, and add an **Ironman/No-Reload challenge toggle** for serialized streamer runs. *Illustrative breakeven at \$17.99 (\$6.57/u net): ~38,000–83,700 units for a \$250K–\$550K Lean Boutique build.*

---

## 15.3 Profile B Playbook: 2–4P Co-op Tactical Overhead Shooter-RTT

*Lineage: Helldivers (2015), Alien Swarm (2010), Magicka (2011), Running With Rifles (2015). Small-team verdict: **NO-GO for 1–3 devs; CONDITIONAL ONLY for 4–6 devs (\$300K–\$550K) WITH a shipped multiplayer engineer on day one**.*

### What Works for Small Teams

1. **Valve's Free Steam Datagram Relay (SDR) P2P Listen-Host Stack:** Never pay AWS/PlayFab dedicated server bills for a 4-player indie PvE game. Using `ISteamNetworkingSockets::CreateListenSocketP2P` and `ConnectP2P` routes player-hosted sessions over Valve's backbone with **built-in DDoS protection, encryption, authentication, NAT traversal, and \$0 ongoing server OPEX** on Steam ([Steamworks SDR Docs](https://partner.steamgames.com/doc/features/multiplayer/steamdatagramrelay)).
2. **Solo-Viable Battlefield Fallback (*Running With Rifles* Rule):** Pure 4P co-op games die the week public lobbies thin out. *Running With Rifles* survived a decade with two developers because **solo play uses the exact same bot-populated frontlines as multiplayer** ([Wikipedia: Running with Rifles](https://en.wikipedia.org/wiki/Running_with_Rifles)). Ensure every mission is thrilling solo *before* adding buddies.
3. **Friendly-Fire Slapstick + Rapid Drop-Pod Reinforcements:** High-lethality friendly fire produces priceless Discord laughter and viral clips—but **only** when dying triggers a fast 5–10 second drop-pod or beacon respawn rather than sidelining a friend for 12 minutes of spectating. Separate private friend chaos from public griefing via **Invite-Only / Friends-Only / Public toggles + vote-kick**.
4. **Soft Class Interlocks Over Hard Soft-Locks:** *Alien Swarm*'s lone-Tech requirement caused brutal pub-lobby mission restarts whenever that one player died ([Wikipedia: Alien Swarm](https://en.wikipedia.org/wiki/Alien_Swarm)). Keep class bonuses meaningful (*Medics heal faster, Techs hack 2× faster*) while allowing *any* survivor to finish objectives slowly.

### What Doesn't Work (Small-Team Traps)

- **Building Public Matchmaking & Live-Ops Progression First:** Arrowhead scaled *Helldivers 2* from ~20 devs to ~150 yet still fought launch server queues ([GamesRadar+, 2025](https://www.gamesradar.com/games/third-person-shooter/helldivers-2-only-had-20-devs-working-on-it-when-development-began-but-high-command-is-now-over-6-times-larger-and-has-continued-to-expand-since-launch/)). A 5-person team cannot run matchmaking ELO, seasonal battle passes, or weekly GM campaigns. Build **friends-list Steam invites + drop-in/out server browser** only.
- **Short Static Campaigns Without Workshop:** Valve's free *Alien Swarm* peaked at 60,467 CCU in July 2010 and collapsed to ~20 average CCU because 7 fixed maps offered no built-in UGC loop; volunteer fork *Reactive Drop* (2017) sustains 3×–5× higher live concurrency purely through **Steam Workshop campaigns and Challenge mutations** ([Steam: Alien Swarm: Reactive Drop](https://store.steampowered.com/app/563560/Alien_Swarm_Reactive_Drop/)).
- **Brittle AI Companion Bots:** *Reactive Drop* community guides document bots charging hordes for ammo and stalling on catwalks ([Steam Community Guide, 2017](https://steamcommunity.com/sharedfiles/filedetails/?id=932189549)). Keep solo fallback allies dead-simple (tethered follow, auto-cover, invulnerable to self-frag) rather than mimicking human hacking/welding logic.
- **Year-2 Co-op Retrofits:** Never write "we'll add online co-op after Early Access." That architectural wall stalled *ZERO Sievert* in June 2024 and forced a 2.5-year delay plus a full-rewrite sequel ([Steam News, Jun 2024](https://store.steampowered.com/news/app/1782120/view/4184486168277811737); [Modern Wolf, 2026](https://modernwolf.net/blog/modern-wolf-proudly-announces-zero-sievert-2)).

### Concrete Ship vs. Cut Ledger

| Ship in 1.0 (Core DNA) | Cut Permanently (Small-Team Poison) |
| :--- | :--- |
| **Steam P2P listen-host via SDR** (friends/lobby browser + host-crash checkpoint) | Dedicated servers, cross-platform PC/console Day-1 cross-play, or ranked PvP |
| 100% solo-playable missions (with lightweight AI squad or scaling wave counts) | Unwinnable hard-gated class locks ("need Tech alive to open door") |
| Shared-screen OR semi-free camera + **drop-pod rapid respawn** + friendly-fire toggle | Custom 24/7 MMO galactic simulation or paid live-ops battle passes |
| **12–15 modular objective layouts** + 6–8 escalating hazard/difficulty tiers | Hand-scripted cinematic story campaign with lip-synced NPCs |
| Native **2-command ping wheel** + D-pad/chord airstrike callouts (*Helldivers* DNA) | Built-in VoIP codec engineering (players live in Discord; use Steam Voice if needed) |

### 90-Day Vertical Slice & Go-To-Market Playbook

- **Day 30–60 Netcode Gate:** Two remote testers on different ISP NATs complete a 10-minute loop over **Steam P2P SDR** with **zero fatal desyncs**, crisp weapon feel (client-predicted shooting), friendly-fire explosions, and a 90-second extract holdout. *If remote P2P fails at Day 90, cut multiplayer immediately and pivot to Profile A or D.*
- **Pricing & GTM:** **\$14.99–\$19.99 MSRP** (consider a **4-pack bundle** or **Friend's Pass demo** letting 1 owner host 3 guests to explode lobby seeding). Target **Steam Couch Co-Op Fest** (Feb 8–15, 2027, *only if* local shared-screen co-op ships!) ([Steamworks Upcoming Events, 2026](https://partner.steamgames.com/doc/marketing/upcoming_events)) and seed **variety 4-stack YouTubers/Twitch crews** with free keys—prioritizing *friendly-fire betrayal clip density* in trailer cuts. *Illustrative breakeven at \$19.99 (\$7.30/u net): ~41,000–75,300 units for \$300K–\$550K (note: co-op buyers often purchase in pairs, lifting conversion during Discord nights).*

---

## 15.4 Profile C Playbook: Real-Time-with-Pause / Plan-and-Execute CQB & Commando Sandbox

*Lineage: Door Kickers 1 & 2 (2014 / 2025), No Plan B (2024), Shadow Tactics (2016). Small-team verdict: **VIABLE across BOTH Micro (1–3 devs, 2D blueprint) and Lean Boutique (4–6 devs, 2D/2.5D + Workshop + optional 2P co-op)**.*

### What Works for Small Teams

1. **Top-Down 2D / Clean 2.5D Orthographic Blueprints:** Eliminating perspective roofs, 3D occlusion, and photorealistic PBR assets multiplies map output 5×–10×. *Door Kickers 1* broke **>1M copies** on crisp tactical floorplans ([KillHouse Games, 2020](https://inthekillhouse.com/door-kickers-2-task-force-north-now-available-in-steam-early-access/)), and solo developer **GFX47** shipped *No Plan B* at \$14.99 with clean low-poly overhead rooms ([Steam: No Plan B](https://store.steampowered.com/app/1269020/No_Plan_B_Tactical_Planning/)).
2. **Bite-Sized 2–8 Minute Compounds + 3-Star Mastery:** Short missions eliminate mid-map quicksave scumming, maximize instant retry velocity (*"one more breach to shave 4 seconds"*), and turn every clean clear into a **shareable 20-second video clip**.
3. **Day-1 Plain-Text JSON/XML Level Editor → Steam Workshop:** *Door Kickers 2* amassed thousands of community missions (7,000+ cited in studio/storefront coverage; 2,000+ active curated overhauls/maps in Workshop indexes) because maps are plain-text data edited directly inside the game ([Steam: Door Kickers 2](https://store.steampowered.com/app/1239080/Door_Kickers_2_Task_Force_North/)). Shipping a drag-and-drop tile editor during Early Access gives a 3-person studio virtually infinite endgame content.
4. **Editor Layers & One-Button Replay Theater:** Randomizing enemy spawns, locked doors, and lighting *inside handcrafted floorplans* beats raw procedural noise every time. GFX47 also emphasized how dynamic replay camera controls sparked organic Japanese and Chinese creator tutorials on X and YouTube ([Point'n Think, 2024](https://www.pointnthink.fr/en/gfx37-no-plan-b/)).
5. **Single Active Vision Cone + Color-Coded Go-Codes:** Following Mimimi's hard-won lesson, cap displayed enemy sightlines cleanly (one hovered/pinned cone at a time + crisp raycast player fog-of-war) so overlapping cones never melt into visual soup.

### What Doesn't Work (Small-Team Traps)

- **Underestimating Rewindable Timeline Sync Complexity:** GFX47 candidly disclosed that *No Plan B*'s fully rewindable spatial timeline took **3–6 months of grueling solo engineering** (*"I wondered why nobody had done it before... Ah, okay, that's why"*, [Point'n Think, 2024](https://www.pointnthink.fr/en/gfx37-no-plan-b/)). For a first title, stick to *Door Kickers*' simpler **pause + Go-Code (`Alpha/Bravo`) + instant mission restart** rather than scrubbing physics backwards.
- **Mimimi-Scale 60-Minute 3D Stealth-RTT Maps:** Full-3D historical dioramas with bespoke vertical climbing, multi-language voice casts, and 15-guard interlocking patrol scripts bankrupted AA sustainability even with a 38-person veteran team ([Mimimi Games, 2023](https://www.mimimi.games/our-final-game/)).
- **Spreadsheet/Panel Clutter (*Strain Tactics* Trap):** Overloading the viewport with nested inventory windows, tiny unspaced hitbox dots, and wall-of-text tutorials kills Steam conversion despite high praise from hardcore converts ([Metacritic: Strain Tactics](https://www.metacritic.com/game/strain-tactics/)).
- **Global Freeze Tug-of-War in Co-op:** If you add 2P co-op, never let one player's radial menu freeze the other player's screen; restrict pauses to explicit `Space` presses or per-operator local holds ([Chapter 11](./27_engines_tooling_netcode_and_qa_pipelines.md)).

### Concrete Ship vs. Cut Ledger

| Ship in 1.0 (Core DNA) | Cut Permanently (Small-Team Poison) |
| :--- | :--- |
| Clean 2D/2.5D orthographic wall/door/window sightlines + breachable doors/walls | Full-3D multi-story interiors with free rotating cameras |
| Pause, waypoint spline drawing, 2–4 Go-Codes, **instant restart (<0.5 s)** | Arbitrary timeline rewind/time-scrubbing (unless that *is* your sole hook) |
| **35–50 compact handcrafted missions** + 3 challenge badges (*Clean Run, Single Plan, Speed*) | 90-minute narrative stealth epic with full voice acting |
| **Built-in JSON/XML tile editor + Steam Workshop + Localizor** community translation | Proprietary binary map formats or 3ds Max–only mod pipelines |
| 30 KB deterministic input replay export (doubles as **bug repro + shareable highlight**) | Unfocused RPG base-building meta-layer between breaches |

### 90-Day Vertical Slice & Go-To-Market Playbook

- **Day 30–90 Kill Gate:** Build **5 crisp breachable compounds** (door kick, flashbang, wall charge, hostage room, silent entry) + **1 built-in editor screen**. Verify zero doorway AI snags using headless stuck-agent checks. Pass gate if blind players spontaneously **replay Map 1 ≥3 times** chasing a cleaner 3-star Single Plan.
- **Pricing & GTM:** Follow *Door Kickers 2* / *No Plan B*'s proven **Early Access ladder**: launch EA at **\$14.99** with 20 maps + live Workshop editor, iterate visibly via Discord + **FeedBear-style public voting boards** ([Point'n Think, 2024](https://www.pointnthink.fr/en/gfx37-no-plan-b/)), ship a Tour-of-Duty Ironman update, and raise to **\$19.99 at 1.0** (using Valve's 30-day cooldown rule). Target **Steam Real-Time Strategy Fest (May 10–17, 2027)** ([Steamworks Upcoming Events, 2026](https://partner.steamgames.com/doc/marketing/upcoming_events)) and **CQB/veteran military creator channels**—plus **real-world-inspired 20-second synchronized breach videos** for Reddit/YouTube Shorts. *Illustrative breakeven at \$17.99 (\$6.57/u net): ~15,200 units (Micro \$100K) or ~53,300 units (Boutique \$350K).*

---

## 15.5 Profile D Playbook: Tactical Squad Roguelite / Extraction Run-and-Gun

*Lineage: ZERO Sievert (2022–2024), Synthetik: Legion Rising (2018), Bad North (2018), Strain Tactics (2017). Small-team verdict: **#1 HIGHEST RISK-ADJUSTED ROI for small indie teams (1–6 devs, \$75K–\$500K)**.*

### What Works for Small Teams

1. **Handcrafted Chunk-Stitching Over Raw Noise:** Pure procedural maps produce flat corridors with broken firing lines ("procedural oatmeal"). Instead, author **20–30 handcrafted combat chunks** (checkpoints, fuel depots, sniper barns, wrecked convoys, bunker courtyards) and stitch them around a macro extraction spline with randomized barricades, weather, and loot spawns. You get *curated sightlines* at *10× lower asset burn* than a linear campaign.
2. **Tactile Gunplay Micro-Skills:** *Synthetik* earned **95% Overwhelmingly Positive** and an estimated ~601K units (`Third-Party Estimate`, [Chapter 12](./28_contrasting_candidate_product_profiles.md)) largely because *reloading itself feels thrilling*—manual magazine eject, active-reload sweet spot, heat/jamming, and brass casing physics ([Steam: SYNTHETIK: Legion Rising](https://store.steampowered.com/app/528230/SYNTHETIK_Legion_Rising/)). Deep tactile weapon feel turns recycled rooms into endless mastery playgrounds.
3. **Greedy Extraction Push-Your-Luck Stakes:** *ZERO Sievert* proved **600,000+ buyers** (`Disclosed Actual`, [Steam: ZERO Sievert](https://store.steampowered.com/app/1782120/ZERO_Sievert/)) crave the single psychological knot of extraction: *my pack is half-full, ammo is low, a flare burns 400m north—do I hit one more bunker or bail now?* Adding a small **2–4 soldier squad + extraction timer** makes that knot feel uniquely distinct from solo loot shooters.
4. **Horizontal Build Synergies & Modular Difficulty Stacks:** Replace flat `+5% damage` unlocks with rule-bending modifiers (*incendiary breach shells, noisy minigun with fear aura, corpse-hauling revive bonus*) plus toggleable **heat/difficulty mutators** (*Synthetik*'s 11-modifier model) that scale retention past 50+ hours with zero new art.
5. **Bunker / Helibase Hub Loop:** A single static diegetic base screen (stash, squad roster, contract board, gunsmith, air-support loadout) anchors emotional progression between tense 12–20 minute raids for minimal UI engineering.

### What Doesn't Work (Small-Team Traps)

- **Generic "Tarkov-But-2D" Without a Hook:** Extraction and roguelite tags draw voracious Steam buyers—yet crowded tag pools bury lookalike pixel clones. Anchor your capsule and trailer in **one unmissable visual differentiator**: squad formations, destructible bunkers, gunship extraction, or dark anti-war irony (see **Hybrid 1: `A+D`** below).
- **Mid-Cycle Multiplayer Scope Creep:** Learn directly from CABO Studio pausing *ZERO Sievert* multiplayer in June 2024 because single-player architecture demanded a rewrite ([Steam News, Jun 2024](https://store.steampowered.com/news/app/1782120/view/4184486168277811737)). Ship **100% solo, tight, and profitable first**—and save co-op for a funded *Sequel 2* unless built into Month 1 by a multiplayer veteran.
- **Unfair One-Shot Off-Screen Ambiguity:** Losing a 20-minute loot haul to an unseen sniper outside the camera viewport triggers instant negative reviews. Enforce **aim-lead cameras, off-screen sound/muzzle pings, and generous red laser sightline telegraphs** (*Synthetik* style).
- **Bloated Item Spreadsheets:** Resist building 150 guns with microscopic ammo-caliber variants on a 2-person team (*Strain Tactics*' complexity wall). Start with **18–25 sharply distinct weapons** and **30–40 impactful perks/traits**.

### Concrete Ship vs. Cut Ledger

| Ship in 1.0 (Core DNA) | Cut Permanently (Small-Team Poison) |
| :--- | :--- |
| **2–3 biome tilesets × 20 handcrafted stitched chunks** + dynamic weather/time | Vast hand-drawn open world or 50-hour branching RPG quests |
| 12–20 min raids with **dual extraction options** (safe near / greedy high-value far) | Persistent 24/7 multiplayer servers or Tarkov-style player flea markets |
| **20–25 distinct weapons** + active-reload/overheat + armor-vs-AT contrast | 150+ near-identical guns or 12 ammo calibers clogging inventory |
| 1 clean hub screen (stash, squad traits, radio/air-support loadout, contracts) | Full walkable 3D base colony with NPC relationship trees |
| **6–10 toggleable difficulty mutators** + Steam Deck verified controller parity | Online co-op retrofit post-Early Access (defer to Sequel 2) |

### 90-Day Vertical Slice & Go-To-Market Playbook

- **Day 30–90 "One-More-Run" Kill Gate:** Ship 1 biome, **10 stitched chunks**, 6 weapons with active reload, 1 extraction zone with 60-second defense wave, and a working stash hub. **Kill Gate:** Do ≥40% of external playtesters immediately launch **Run #2 within 60 seconds** of extracting or wiping? If they quit after Run #1, fix combat feel and greed tension *before* drawing Biome #2.
- **Pricing & GTM:** **\$14.99–\$19.99 MSRP** (matching *ZERO Sievert*'s \$19.99 and *Synthetik*'s \$19.99 benchmark). Stack **`Extraction Shooter` + `Action Roguelike` + `Tactics`** tags—historically stronger 1,000-review conversion lanes than pure `RTS` ([How To Market A Game, 2026](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/)). Run an evergreen **free Steam Demo** feeding roguelite/extraction mid-tier YouTubers (note *ZERO Sievert*'s creator long tail of **~35 wishlists/day** in quiet months; [Chapter 14](./30_indie_studio_roadmap_and_ai_production_landscape.md)), publish transparent EA update notes, and keep **Steam Workshop JSON weapon/map mods** queued for post-1.0 longevity. *Illustrative breakeven at \$19.99 (\$7.30/u net): ~10,300–20,500 units (Micro \$75K–\$150K) or ~34,200–68,500 units (Boutique \$250K–\$500K).*

---

## 15.6 Profile E Playbook: Touch-First / Cross-Platform Micro-Tactics

*Lineage: Bad North (2018), Door Kickers iPad (2015), Door Kickers 2 iOS (Dec 2026). Small-team verdict: **NO-GO as Mobile-Only Unknown IP; VIABLE ONLY as PC/Steam Deck + Switch FIRST → Year-2 Mobile Port (\$75K–\$350K)**.*

### What Works for Small Teams

1. **PC/Switch First → Mobile Second (The *Balatro* / *Bad North* / *Door Kickers 2* Playbook):** AppMagic data reported by *GamesIndustry.biz* confirms premium mobile releases jumped **77% in 2025**, with **PC/console-to-mobile port revenue rising from ~\$7M (2022) to ~\$15M (2025) and ~\$10.2M in the first five months of 2026**—yet F2P still commands **96% of downloads**, and Playdigious CEO Abrial Da Costa emphasizes sales track *existing PC community notoriety* (`Third-Party Estimate`, [GamesIndustry.biz, 2026](https://www.gamesindustry.biz/premium-mobile-games-are-back-with-releases-up-77-in-2025)). Follow *Door Kickers 2*: prove the game at \$14.99–\$24.99 on PC first, then ship mobile at **\$4.99–\$9.99** once players actively ask for it ([App Store: Door Kickers 2](https://apps.apple.com/us/app/door-kickers-2/id6817019580)).
2. **Unified Hover-Less Gesture Grammar (`44–48pt` Targets):** Design *every* interaction to feel effortless on **glass, Steam Deck trackpad/stick, Joy-Con, and mouse** from Day 1: tap squad → drag glowing path arc → tap target/ability icon. Eliminate right-click dependencies, hover tooltips, and sub-32px icon clusters that burned *Door Kickers*' early iPad build ([KillHouse Games, 2015](https://inthekillhouse.com/door-kickers-ipad-is-now-complete/)).
3. **Gorgeous Minimalist Diorama Art:** Three developers at Plausible Concept turned flat-shaded islands, sharp color-coded Vikings, and bold silhouettes into timeless marketing stills that scale crisply from 6-inch phones to 4K monitors ([Reddit AMA, 2018](https://www.reddit.com/r/nintendo/comments/98vpli/hello_were_plausible_concept_the_developers/)).
4. **3–7 Minute Skirmish Rhythm + Instant Suspend/Save:** Every single wave saves deterministically so commuters, handheld travelers, and Steam Deck parents can finish one raid between stops with zero lost progress.

### What Doesn't Work (Small-Team Traps)

- **Launching an Unknown Paid App Organically on iOS/Android:** At \$2.80–\$3.50 net per mobile sale, even a modest \$150K game needs **43,000–54,000 paid downloads** against zero organic App Store search discovery and ruthless F2P competition.
- **Counting on Uncontracted Apple Arcade / Netflix Buyouts:** Post-2020 Arcade bonus-pool declines and project cancellations make subscriptions a *bonus B2B pitch*, never your sole funding assumption ([MobileGamer.biz, 2024](https://mobilegamer.biz/inside-apple-arcade-axed-games-declining-payouts-disillusioned-studios-and-an-uncertain-future/)).
- **"Mobile Port UI" Aesthetics on Steam:** Oversized glossy translucent buttons, portrait phone framing, or cramped 2-column HUDs scream "cash-grab mobile port" to PC tactics enthusiasts, tanking launch reviews. Hide touch-scaled HUD bars behind **input-device auto-detection**.
- **Deep Inventory & Micro-Management Grids:** *Strain Tactics* proved that touch-derived concepts overloaded with 150 items and tiny squad dots confuse both mouse and thumb players simultaneously ([Metacritic: Strain Tactics](https://www.metacritic.com/game/strain-tactics/)).

### Concrete Ship vs. Cut Ledger

| Ship in 1.0 (PC/Switch/Deck Lead) | Cut / Defer to Year 2 |
| :--- | :--- |
| Clean stylized diorama islands/compounds with bold enemy-archetype silhouettes | High-poly PBR assets, dark noisy foliage, or tiny readable fonts |
| **Auto-switching UI chrome** (compact desktop corners vs. `44–48pt` touch targets) | Always-visible oversized mobile button decks on desktop |
| 3–4 distinct squad archetypes + 1–2 tactical callouts (gunship, smoke, mines) | Drag-and-drop loot inventories, ammo micromanagement, or chat lobbies |
| Deterministic **instant suspend/resume** per skirmish + Steam Cloud / iCloud ready | Online multiplayer, F2P ad SDKs, energy timers, or gacha monetization |
| Procedural 5–8 node expedition arc + **daily seeded challenge leaderboard** | Cutscene story mode or voiced dialogue |

### 90-Day Vertical Slice & Go-To-Market Playbook

- **Day 30–90 Kill Gate:** Playable build tested on **three form factors simultaneously**: Desktop Mouse, Steam Deck (`1280×800`), and iPad/touch emulator. Pass gate when a first-time player clears Wave 1 **with zero text tutorial** using only drag-and-ability gestures and rates touch/Deck feel equal to mouse.
- **Pricing & GTM:** Lead on **Steam + Steam Deck + Switch at \$12.99–\$14.99** (leveraging Switch Direct / indie showcase pitches—Plausible Concept explicitly credited Switch's safer discoverability over mobile/PC in 2018; [Reddit AMA, 2018](https://www.reddit.com/r/nintendo/comments/98vpli/hello_were_plausible_concept_the_developers/)). Once Steam hits **500–1,000+ positive reviews**, pitch **Playdigious-style rev-share mobile porting** or release a **\$4.99–\$6.99** paid/try-before-you-buy mobile edition (remembering **App Store Small Business Program 15%** commission under \$1M and Google Play's unbundled **15% first-\$1M tier effective mid-2026**; [Apple Small Business Program](https://developer.apple.com/app-store/small-business-program/); [Google Play Fees 2026](https://support.google.com/googleplay/android-developer/answer/16954621?hl=en)). *Illustrative breakeven at \$13.99 PC/Switch (\$5.11/u net): ~19,600–29,400 units for Micro \$100K–\$150K.*

---

## 15.7 Execution Roadmaps for the Three De-Risked Small-Indie Hybrids

For most **1–6 developer teams**, blending two complementary profiles neutralizes the single fatal flaw of every pure blueprint above. Below are concrete 12–18 month role allocations, milestone plans, and budget waterfalls (`Illustrative PM Model`).

```mermaid
flowchart LR
    G0["Gate 0: Team Fit Score (>=75%) & Profile Lock"] --> G1["Gate 1: Day-30 Greybox Combat Gym (1 Room, 30s Feel Clip)"]
    G1 -->|"Weak feel / cluttered camera"| G1
    G1 -->|"Crisp feel"| G2["Gate 2: Day-90 External Demo & Kill Gate"]
    G2 -->|"P2P fails / <20m median / no replay"| PIV["Pivot Scope: Cut MP or Switch to Hybrid D+E / A+D"]
    PIV --> G1
    G2 -->|"Pass: >=30m median / >=40% Run-2"| G3["Gate 3: Evergreen Demo, RTS Fest & EA + Workshop"]
    G3 --> G4["Gate 4: 1.0 Launch, Price Step-Up & Yr-2 Ports/DLC"]
```

### Hybrid 1 (`Profile A + D`): Satirical Permadeath Roguelite Squad Campaign — *Best True Cannon Fodder Successor*

- **Ideal Small Team:** **4–6 devs** (\$300K–\$500K, 16–20 mo): 1 Lead Gameplay/AI Engineer, 1 Systems/UI/Tools Engineer, 1 Stylized 2D/3D Artist + Animator, 1 Environment/FX Artist, 0.5 Producer/Level Designer (chunk author), contracted Sound/Composer (\$18K–\$30K).
- **Engine:** **Unity 6** (if aiming at day-one Switch/console later) or **Godot 4.8+** (zero-royalty lean 2D/stylized 3D ahead of 2027 donated console tooling; [Chapter 11](./27_engines_tooling_netcode_and_qa_pipelines.md)).
- **18-Month Milestone Spine:**
  - *M1–M3 (Core & Kill Gate):* Unified 4–6 trooper movement, mouse/pad aiming, destructible bunker chunk kit (10 chunks), persistent Boot Hill memorial, 1 chopper-extraction loop.
  - *M4–M8 (Vertical Depth & Demo):* 3 biomes × 10 chunks each (30 total), 18 distinct weapons, propaganda barks, 2 vehicles (jeep + slow tank w/ fuel), evergreen free Steam Demo + public creator seeding.
  - *M9–M14 (Early Access):* Procedural **Tours of Duty** with 3 boss compounds, rookie catch-up XP curve, Steam Deck Verified pass, **8–10 difficulty mutators**.
  - *M15–M18 (1.0 & Tail):* Final biome/end-war arc, localization (top 8–10 Steam languages via pro + community proofread), \$17.99 → \$19.99 1.0 polish.
- **Why It Wins:** Cuts Profile A's map burn in half while curing Profile D's soullessness with unforgettable dead recruits and gallows humor.

### Hybrid 2 (`Profile C + B`): Solo-First 2D/2.5D CQB RTWP + Optional 2P Co-op & Workshop

- **Ideal Small Team:** **4–6 devs** (\$350K–\$550K, 18–24 mo): 1 Simulation/Lockstep Netcode Vet (**mandatory!**), 1 Gameplay/UI/Editor Engineer, 1 Clean 2D/2.5D Artist, 1 Level/CQB Designer, 0.5 Community/QA Lead + Audio Contractor.
- **Engine:** **Unity 6** or **Custom C++/C# deterministic sim** (core simulation separated strictly from rendering for 30 KB replays and lockstep sync!).
- **20-Month Milestone Spine:**
  - *M1–M4 (Determinism + P2P Proof):* Fixed-tick deterministic simulation, raycast fog-of-war, 2-unit spline drawing + 2 Go-Codes, **2P Steam P2P SDR remote co-op verified before Day 120**. (If P2P slips, cut B permanently and ship pure C.)
  - *M5–M10 (Editor & EA Prep):* Built-in plain-text JSON map editor, Steam Workshop upload/subscribe hook, 15 compact CQB compounds, replay clip camera, public **FeedBear-style** roadmap board.
  - *M11–M17 (EA + Community Flywheel):* Curated weekly Workshop spotlights, Tour-of-Duty Ironman campaign, **local per-unit holds** replacing global co-op freeze, pre-release modder beta branch.
  - *M18–M20 (1.0 Polish):* 40+ curated official missions, Steam Deck trackpad/pad preset, \$19.99 1.0 launch + RTS Fest tie-in.
- **Why It Wins:** Zero empty-lobby risk (100% soloable), viral 2P synchronized-breach clips, and *Door Kickers 2*-grade Workshop longevity.

### Hybrid 3 (`Profile D + E`): Streamlined Extraction Micro-Tactics (PC/Switch → Mobile)

- **Ideal Small Team:** **2–3 devs** (\$100K–\$150K, 10–14 mo): 1 Programmer/Designer, 1 Stylized Artist/UI Designer, 0.5–1 Systems/Port Engineer + Audio Contractor.
- **Engine:** **Unity 6** (fastest simultaneous PC, Deck, Switch, and Year-2 iOS/Android pipeline!).
- **12-Month Milestone Spine:**
  - *M1–M3 (Multi-Input Kill Gate):* 1 stylized diorama biome, 3 squad archetypes, 1 gunship strike, drag-gesture UX verified simultaneously on mouse, Deck, and touch tablet.
  - *M4–M7 (Run Depth & Evergreen Demo):* 15 modular island/compound layouts, 5-node extraction run, meta-unlock badges, daily seeded challenge, free Steam Demo + Switch indie showcase pitch.
  - *M8–M12 (1.0 PC/Deck/Switch Launch):* 3 biomes, 25–30 tactical traits, crisp **auto-hiding touch chrome**, \$12.99–\$14.99 launch across Steam + Switch.
  - *Year 2 (Mobile Expansion):* Paid **\$4.99–\$6.99** iOS/Android edition (or Playdigious-style rev-share port) once Steam builds brand trust.
- **Why It Wins:** Smallest capital outlay, fastest time-to-revenue, zero netcode tax, and natural multi-platform upside without App Store suicide.

---

## 15.8 Master Small-Indie Strategy Comparison Matrix (`Illustrative PM Model`)

| Profile / Hybrid | Min Team | Sweet-Spot Budget | Recommended Engine | MVP Content Target | Netcode Rule | MSRP (`PC`) | Self-Pub Breakeven Units | Best Steam Event / Hook | #1 Scope Cut to Enforce |
| :--- | :---: | :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| **A: Satirical Campaign** | 4–6 | \$250K–\$550K | Unity 6 / Godot 4.8 | 15–18 missions, 3–4 biomes, Boot Hill | **None** | \$14.99–\$17.99 | ~38K–84K | RTS Fest / Boot Hill GIFs | Cut full VO & 3D cinematics |
| **B: 2–4P Co-op Shooter** | 4–6 *(+MP vet)* | \$300K–\$550K | Unity 6 / Godot 4.8 | 12–15 layouts + solo bot fallback | **Day-1 Steam SDR P2P** | \$14.99–\$19.99 | ~41K–75K | Couch Co-Op / FF betrayal clips | Cut public matchmaking & servers |
| **C: 2D RTWP CQB** | **1–6** | \$100K–\$500K | Unity 6 / Godot 4.8 | 35–50 compact maps + **JSON Workshop** | None (or Day-1 2P) | \$14.99–\$19.99 | ~15K–76K | RTS Fest / 20s breach replays | Cut rewind timelines & 3D roofs |
| **D: Roguelite Extraction** | **1–5** | \$75K–\$450K | Unity 6 / GM / Godot | 20–30 stitched chunks, 20–25 guns, hub | **None** (save for Seq. 2) | \$14.99–\$19.99 | ~10K–62K | Extraction/RL creators + Demo | Cut co-op retrofit & 150-gun sprawl |
| **E: Micro-Tactics (PC→Mob)** | **2–4** | \$75K–\$300K | Unity 6 | 3 diorama themes, 4–7 min raids | **None** (cloud sync) | \$12.99–\$14.99 | ~15K–59K | Switch pitch + Deck Verified | Cut mobile-first launch & inventories |
| **H1 (`A+D`): Permadeath Tour** | 4–6 | \$300K–\$500K | Unity 6 / Godot 4.8 | 30 stitched chunks, Boot Hill, Tour mode | **None** | \$17.99–\$19.99 | ~41K–76K | RTS Fest / Ironman series | Cut linear 24-mission bespoke maps |
| **H2 (`C+B`): CQB + 2P + Mods** | 4–6 *(+MP vet)* | \$350K–\$550K | Unity 6 / Custom C++ | 40 maps, Day-1 editor, 2P P2P lockstep | **Month-1 deterministic** | \$19.99 | ~48K–75K | RTS Fest / Workshop creators | Cut 4P crossplay & global freeze |
| **H3 (`D+E`): Micro Extract** | **2–3** | \$100K–\$150K | Unity 6 | 15 modular islands, 3 squads, 1 gunship | **None** | \$12.99–\$14.99 | ~20K–32K | Deck/Switch + Yr-2 Mobile | Cut multi-panel HUD & deep loot |

> **Final Small-Indie Recommendation:**
> - **1–3 devs (\$50K–\$150K):** Choose **Profile D** (solo/duo extraction roguelite), **2D Profile C** (*No Plan B* / *Door Kickers 1* blueprint CQB), or **Hybrid 3 (`D+E`)** (PC/Deck + Switch first, mobile Year 2). Refuse real-time multiplayer.
> - **4–6 devs (\$250K–\$550K), no MP vet:** Choose **Hybrid 1 (`A+D`)** for the truest modern *Cannon Fodder* spirit without lethal map burn.
> - **4–6 devs (\$350K–\$550K), shipped MP engineer:** Choose **Hybrid 2 (`C+B`)** for solo-safe Workshop longevity plus viral 2P breach chaos.

---

## 15.9 References

1. [Apple Developer — App Store Small Business Program](https://developer.apple.com/app-store/small-business-program/)
2. [Apple App Store — *Door Kickers 2* (iOS, Dec 2026)](https://apps.apple.com/us/app/door-kickers-2/id6817019580)
3. [Critical Moves Podcast (Oct 2024) — *Cannon Fodder* Retrospective](https://criticalmovespodcast.com/cannon-fodder/)
4. [Game World Observer (Feb 2024) — *Artificer Layoffs Half Its Staff*](https://gameworldobserver.com/2024/02/01/artificer-layoffs-half-staff-devolver-showgunners)
5. [GamesIndustry.biz (2026) — *Premium Mobile Games Are Back, Releases Up 77% in 2025*](https://www.gamesindustry.biz/premium-mobile-games-are-back-with-releases-up-77-in-2025)
6. [GamesRadar+ (2025) — *Helldivers 2* Team Growth from 20 Devs](https://www.gamesradar.com/games/third-person-shooter/helldivers-2-only-had-20-devs-working-on-it-when-development-began-but-high-command-is-now-over-6-times-larger-and-has-continued-to-expand-since-launch/)
7. [Google Play Console Help (2026) — *Service Fees & Games Level Up*](https://support.google.com/googleplay/android-developer/answer/16954621?hl=en)
8. [How To Market A Game (Jan 2026) — *What the Hell Happened in 2025?*](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/)
9. [KillHouse Games (2015) — *Door Kickers iPad Is Now Complete!*](https://inthekillhouse.com/door-kickers-ipad-is-now-complete/)
10. [KillHouse Games (Nov 2020) — *Door Kickers 2 Early Access Launch & 1M+ DK1 Copies*](https://inthekillhouse.com/door-kickers-2-task-force-north-now-available-in-steam-early-access/)
11. [Metacritic — *Strain Tactics* Reviews](https://www.metacritic.com/game/strain-tactics/)
12. [Mimimi Games (Aug 2023) — *Our Final Game*](https://www.mimimi.games/our-final-game/)
13. [MobileGamer.biz (Feb 2024) — *Inside Apple Arcade*](https://mobilegamer.biz/inside-apple-arcade-axed-games-declining-payouts-disillusioned-studios-and-an-uncertain-future/)
14. [Modern Wolf (May 2026) — *ZERO Sievert 2 Announcement*](https://modernwolf.net/blog/modern-wolf-proudly-announces-zero-sievert-2)
15. [Point'n Think (Jul 2024) — *GFX47, Creator of No Plan B*](https://www.pointnthink.fr/en/gfx37-no-plan-b/)
16. [Reddit AMA / Plausible Concept (2018) — *Bad North* Switch Launch](https://www.reddit.com/r/nintendo/comments/98vpli/hello_were_plausible_concept_the_developers/)
17. [Steam Community Guide (2017) — *Brutal with Bots (Reactive Drop)*](https://steamcommunity.com/sharedfiles/filedetails/?id=932189549)
18. [Steam News (Jun 2024) — *ZERO Sievert Dev Update 2024 Vol. 4*](https://store.steampowered.com/news/app/1782120/view/4184486168277811737)
19. [Steam Store — *Alien Swarm: Reactive Drop*](https://store.steampowered.com/app/563560/Alien_Swarm_Reactive_Drop/)
20. [Steam Store — *Aliens: Dark Descent*](https://store.steampowered.com/app/1150440/Aliens_Dark_Descent/)
21. [Steam Store — *Door Kickers 2: Task Force North*](https://store.steampowered.com/app/1239080/Door_Kickers_2_Task_Force_North/)
22. [Steam Store — *No Plan B: Tactical Planning*](https://store.steampowered.com/app/1269020/No_Plan_B_Tactical_Planning/)
23. [Steam Store — *RUNNING WITH RIFLES*](https://store.steampowered.com/app/270150/RUNNING_WITH_RIFLES/)
24. [Steam Store — *SYNTHETIK: Legion Rising*](https://store.steampowered.com/app/528230/SYNTHETIK_Legion_Rising/)
25. [Steam Store — *ZERO Sievert*](https://store.steampowered.com/app/1782120/ZERO_Sievert/)
26. [SteamPageAnalyzer (2026) — *The Median Steam Game in 2026*](https://www.steampageanalyzer.com/blog/median-steam-game-2026)
27. [Steamworks Documentation — *Steam Datagram Relay (SDR)*](https://partner.steamgames.com/doc/features/multiplayer/steamdatagramrelay)
28. [Steamworks Documentation — *Upcoming Steam Events (2026–2027)*](https://partner.steamgames.com/doc/marketing/upcoming_events)
29. [Wikipedia — *Alien Swarm*](https://en.wikipedia.org/wiki/Alien_Swarm)
30. [Wikipedia — *Cannon Fodder (video game)*](https://en.wikipedia.org/wiki/Cannon_Fodder_%28video_game%29)
31. [Wikipedia — *Cannon Fodder 3*](https://en.wikipedia.org/wiki/Cannon_Fodder_3)
32. [Wikipedia — *Running with Rifles*](https://en.wikipedia.org/wiki/Running_with_Rifles)

---

[← Topic Index](../README.md) | [← Previous](./30_indie_studio_roadmap_and_ai_production_landscape.md) | [Next →](./32_synthesis_rubric_and_master_bibliography.md)
