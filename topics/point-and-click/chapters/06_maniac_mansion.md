[← Topic Index](../README.md) | [← Previous](./05_shadowgate.md) | [Next →](./07_zak_mckracken.md)

# Case Study 3: Maniac Mansion (1987)

*SCUMM 1.0, Combinatorial Multi-Protagonist Design, Timer-Driven Cut-Scenes, and the Birth of Point-and-Click Grammars*

---

## 1. Metadata & Critical Dossier

| Field | Verified Specification |
|---|---|
| **Title** | *Maniac Mansion* ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Maniac_Mansion)) |
| **Developer** | Lucasfilm Games (home computers); LucasArts / Realtime Associates (NES port) ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Maniac_Mansion)) |
| **Publisher** | Lucasfilm Games (self-published, Activision-affiliated distribution); Jaleco (Famicom / NES) ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Maniac_Mansion); [The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/)) |
| **Original Release** | October 5, 1987 (Commodore 64, Apple II) ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Maniac_Mansion); [Steam, 2026](https://store.steampowered.com/app/529890/Maniac_Mansion/)) |
| **Ports & Re-Releases** | MS-DOS (Mar 12, 1988; Enhanced Dec 31, 1989); Famicom (JP: Jun 23, 1988); Amiga & Atari ST (Jul 26, 1989); NES (NA: Sep 18, 1990; EU: Oct 22, 1992); *Day of the Tentacle* in-game Easter egg (1993); Disney/ScummVM digital release (Dec 2017) ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Maniac_Mansion)) |
| **Designers & Leads** | Co-designers / co-writers: Ron Gilbert & Gary Winnick; Programmers: Ron Gilbert, David Fox (lead SCUMM scripter & dialogue), Carl Mey; Base engine design input: Chip Morningstar; Artist: Gary Winnick; Composers (orig.): Chris Grigg, David Lawrence; NES port director: Douglas Crockford; NES music: George "The Fat Man" Sanger, David Hayes, David Warhol; NES playtester: Tim Schafer ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Maniac_Mansion); [The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/)) |
| **Engine & Interface** | SCUMM 1.0 (*Script Creation Utility for Maniac Mansion*), 15-verb point-and-click matrix in shipped C64/PC builds (pared down in Famicom/NES) ([StrategyWiki Controls, 2024](https://strategywiki.org/wiki/Maniac_Mansion/Controls); [The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/)) |
| **Development Cycle** | 18–24 months (conceived 1985; 6–9 months on SCUMM compiler/interpreter; 6 months David Fox scripting) ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Maniac_Mansion); [The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/)) |
| **Core Premise** | Teenager Dave Miller and two chosen friends (from six) infiltrate the mansion of the meteor-brainwashed Edison family to rescue cheerleader Sandy Pantz ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Maniac_Mansion)) |
| **Playable Cast** | 7 total (Dave mandatory + 2 of 6: Bernard, Jeff, Michael, Razor, Syd, Wendy); 15 unique party combinations ([Adventure Gamers, 2004](https://adventuregamers.com/article/14_maniac_mansion); [StrategyWiki Characters, 2014](https://strategywiki.org/wiki/Maniac_Mansion/Characters)) |
| **Endings** | 5 canonical victory endings (including Wendy+Bernard composite; plus Dave-alive/dead apology variants and NES-exclusive Plant Food ending) ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Maniac_Mansion); [Maniac Mansion Wiki, 2026](https://maniacmansion.fandom.com/wiki/Meteor); [Video Games 101, 2025](https://www.youtube.com/watch?v=CnAgED5c5iQ)) |
| **Critical Scores** | *Zzap!64*: 93%; *Eurogamer*: 9/10; *Mean Machines* (NES): 89%; *The One*: 83%; *ACE*: 820/1000; *Commodore User*: 8/10; *The Games Machine*: 76%; *Amiga Format*: 73%; Adventure Gamers #14 All-Time (2004); Steam: Very Positive (86% of 211 reviews) ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Maniac_Mansion); [Adventure Gamers, 2004](https://adventuregamers.com/article/14_maniac_mansion); [Steam, 2026](https://store.steampowered.com/app/529890/Maniac_Mansion/)) |
| **Commercial Notes** | First Lucasfilm Games self-published release; modest initial US sales but perennial back-catalog star; #1 selling game in West Germany for three consecutive months; 250,000 initial NES cartridges; 1990–1993 TV sitcom (66 episodes) ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Maniac_Mansion); [The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/)) |
| **Modern Price / Access** | \$5.99 standard (\$2.99 on 50% Steam promotion), ScummVM-bundled Original + Enhanced DOS versions ([Steam, 2026](https://store.steampowered.com/app/529890/Maniac_Mansion/)) |

---

## 2. Walkthrough Video & Re-Read Primary Source Corpus

This chapter relies strictly on primary historical reporting, developer retrospectives, room-by-room reference guides, and verified video playthroughs re-read directly during research.

### Primary Reference Corpus (Re-Read via Live Web Retrieval)

- **Design History & Engine Architecture**: Jimmy Maher's archival study in *The Digital Antiquarian* (*A New Force in Games, Part 3: SCUMM*, 2015) reconstructs the Skywalker Ranch move, George Lucas's post-divorce mandate ("Stay small, be the best, don't lose any money"), Chip Morningstar's Unix-to-C64 compiler design, and the transition from *Labyrinth*'s slot-machine selector to SCUMM ([The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/)). Maher's companion essay (*The 14 Deadly Sins of Graphic-Adventure Design*, 2015) supplies the industry baseline—Sierra's *Space Quest* and ICOM's *Uninvited*—against which *Maniac Mansion* was engineered ([The Digital Antiquarian, 2015b](https://www.filfre.net/2015/07/the-14-deadly-sins-of-graphic-adventure-design/)).
- **Author Primary Texts**: Ron Gilbert's *The Making of Maniac Mansion* (2011) frames the game's intentional flaws and naiveté ([Grumpy Gamer, 2011](https://grumpygamer.com/making_of_maniac_mansion/)), while *Why Adventure Games Suck* (1989; republished 2004) provides Gilbert's retrospective rubric against which he concedes *Maniac Mansion* "violated all but one of these rules" ([Grumpy Gamer, 1989/2004](https://grumpygamer.com/why_adventure_games_suck/)).
- **Room, Character, & Control Specifications**: StrategyWiki's [Mansion layout](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout), [Characters](https://strategywiki.org/wiki/Maniac_Mansion/Characters), and [Controls](https://strategywiki.org/wiki/Maniac_Mansion/Controls) subpages provide exhaustive room-level states, randomized code ranges, item locations, and keyboard mappings. Jeff Allred's (`ashlar79`) 2001 PC walkthrough on GameFAQs cross-verifies item sequences, dual-character choreography, and "Did you try..." edge cases ([GameFAQs PC Guide, 2001](https://gamefaqs.gamespot.com/pc/468722-maniac-mansion/faqs/14211)).
- **Lore, Censorship, & Reception**: [Wikipedia's *Maniac Mansion* article](https://en.wikipedia.org/wiki/Maniac_Mansion), [Maniac Mansion Wiki (*Meteor*)](https://maniacmansion.fandom.com/wiki/Meteor) and [*Ed Edison*](https://maniacmansion.fandom.com/wiki/Ed_Edison), [Adventure Gamers (#14 Top 20, 2004)](https://adventuregamers.com/article/14_maniac_mansion), and the [Steam store dossier](https://store.steampowered.com/app/529890/Maniac_Mansion/) establish review scores, NES censorship revisions, and modern player reception.

### Verified Walkthrough & Longplay Video Corpus

| Video & Channel | Platform & Route | Verified Runtime / Key Timestamps | Direct URL |
|---|---|---|---|
| **Video Games 101** (`@VideoGames101`) — *Maniac Mansion NES Walkthrough: 100% Guide* | NES (all characters, endings, deaths) | `0:00` Intro; `2:42` Characters; `6:08` Walkthrough; `19:32` Package; `21:32` Calling Edna; `26:44` Michael Guide; `29:40` Wendy Guide; `31:14` Lab Combo; `34:42` Syd/Razor Guide; `40:08` Ways to Die; `45:55` Bernard Guide; `52:11` Meteor Police Ending; `55:44` Blast Off Ending; `56:22` Plant Food Ending; `56:52` Talk Show Ending; `57:42` Talk Show Meteor Police Ending | [YouTube (`CnAgED5c5iQ`)](https://www.youtube.com/watch?v=CnAgED5c5iQ) |
| **adalsgaard** (`@adalsgaard`) — *Amiga Longplay: Maniac Mansion* | Amiga 50 fps (Wendy + Bernard composite + 3 alt endings; ~4 min dark-room wait cut) | `1:34:44` total runtime (shows composite arrest, pure talk show, Edsel blast-off, and Dave-dead Meteor Police apology) | [YouTube (`OvzAzxX3Y5M`)](https://www.youtube.com/watch?v=OvzAzxX3Y5M) |
| **World-of-Longplays** (`@world-of-longplays`, MrPopsicle43) — *NES Longplay [252]* | NES (two playthroughs: Bernard minimalist + Razor/Syd full) | Second playthrough begins `0:28:19` (Razor/Syd route) | [YouTube (`9EU0Ml28keg`)](https://www.youtube.com/watch?v=9EU0Ml28keg) |
| **Ludophiles** (`@ludophilia`, Dahlia) — *Maniac Mansion Razor & Michael* | Home computer (Razor + Michael, rocket car ending) | No-commentary benchmark paired with Ludophiles' Wendy & Bernard run (`52:04` companion length shown on video card) | [YouTube (`qyPpd2ytlaY`)](https://www.youtube.com/watch?v=qyPpd2ytlaY) |

---

## 3. Macro-Structure, Act Topology & Mermaid Puzzle Dependency Graph

Unlike later LucasArts adventures structured as linear three-act films, *Maniac Mansion* operates as a **reactive, sandboxed heist inside a single clockwork house** ([The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/); [The Digital Antiquarian, 2018](https://www.filfre.net/2018/11/ten-great-adventure-game-puzzles/)). Ron Gilbert and Gary Winnick originally mapped the mansion as a paper-and-pencil board game with room cards and cellulose-acetate dependency overlays—an artifact so intricate Winnick hung it as a wall poster inside the game ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Maniac_Mansion)).

Macro-structurally, the campaign divides into four overlapping functional phases rather than sealed narrative acts:

1. **Infiltration & Groundwork (Outside → Ground Floor → Cellar/Kitchen/Pool)**: Enter via the doormat key, unlock the backyard via the cellar's silver key, obtain early traversal tools (bowl of wax fruit, paint remover, flashlight, Pepsi, glass jar), and stage a sentry outside to intercept the timer-driven commando package delivery ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout); [GameFAQs PC Guide, 2001](https://gamefaqs.gamespot.com/pc/468722-maniac-mansion/faqs/14211)).
2. **Upper-Floor Reconnaissance & Resource Extraction (Floors 1–3)**: Pass Green Tentacle, raid Weird Ed's room (hamster, dimes, purple key card) and Green's room (record, yellow key), build strength on Dead Cousin Ted's Hunk-O-Matic to open the garage/grate, mutate the man-eating plant for Observatory access, and extract Nurse Edna's safe envelope using either dual-kid capture distraction or phone-line repair ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)).
3. **Dual-Lock Lab Breach & Ally/Resolution Setup (Convergence)**: Simultaneously acquire the **glowing key** (draining the nuclear reactor's cooling pool from the underground house) and the **four-digit Meteor Mess high score** (fixing the Wire Room while cellar power is off, steaming open Edna's envelope for the quarter, waiting for Dr. Fred to play the arcade cabinet) ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout); [GameFAQs PC Guide, 2001](https://gamefaqs.gamespot.com/pc/468722-maniac-mansion/faqs/14211)). Simultaneously, execute at least one **Purple Tentacle bypass** (Michael, Syd/Razor, Wendy, or Bernard) ([StrategyWiki Characters, 2014](https://strategywiki.org/wiki/Maniac_Mansion/Characters)).
4. **No-Return Endgame (Dungeon → Control Room → Zom-B-Matic → Meteor Room)**: Once inside Dr. Fred's secret lab, **character switching and saving are disabled** ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)). Neutralizing Purple Tentacle triggers Dr. Fred's two-minute self-destruct countdown, culminating in shutting off the mind-control switch and resolving the Meteor via one of five endings ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout); [Maniac Mansion Wiki, 2026](https://maniacmansion.fandom.com/wiki/Meteor)).

```mermaid
flowchart TD
    START["Front Porch: Doormat Key & Mailbox"] --> FOYER["Foyer: Gargoyle Secret Door (2 Kids)"]
    START -->|"Timer Cutscene: Doorbell"| PKG["Ed's Commando Package & Stamps"]
    FOYER --> CELLAR["Cellar: Silver Key & Fuse Box"]
    CELLAR --> BACK["Storage -> Pool (Radioactive Water)"]
    BACK --> GARAGE["Garage (Hunk-O-Matic): Tools & Faucet Handle"]
    FOYER --> MUSIC["Music Room & Living Room: Tape + Mating Calls"]
    MUSIC -->|"Optional Shortcut"| RUSTY["Rusty Key (Unlocks Dungeon)"]
    FOYER --> SEC["Floor 1 Steel Door (Copy-Protection Code)"]
    SEC --> GREEN["Floor 2: Green Tentacle (Wax Fruit / Food + Drink)"]
    GREEN --> GREENRM["Green's Room: Yellow Key & Mating Calls Record"]
    GREEN --> EDR["Ed's Room (Doorbell / Capture): Key Card & Dimes"]
    GREEN --> TED["Ted's Room: Hunk-O-Matic & Bath (Sponge + Edna's #)"]
    GREEN --> PLANT["Plant Room: Radioactive Water + Pepsi -> Observatory"]
    GARAGE --> WIRE["Wire Room (Paint Remover + Cellar Power Off): Fix Arcade"]
    GREEN --> EDNA["Edna's Attic (Distract / Phone): Safe + Unripped Envelope"]
    PLANT --> OBS["Observatory Telescope (2 Dimes): Reads Safe Code"]
    OBS --> EDNA
    EDNA -->|"Steam Envelope in Microwave"| QUARTER["Quarter -> Arcade: Meteor Mess High Score"]
    WIRE --> QUARTER
    BACK -->|"Underground Valve (2 Kids, Timed)"| GLOW["Glowing Key & Radio Batteries"]
    GLOW --> LABDOOR["Dungeon Lab Door (2 Padlocks + Arcade Code)"]
    QUARTER --> LABDOOR
    PKG -->|"Michael Path: Film + Broken Developer + Sponge"| PT_MIC["Purple Bypass: Weird Ed"]
    PKG -->|"Syd/Razor: Piano Tape -> Demo Tape -> Stamps"| PT_MUS["Purple Bypass: Green Tentacle"]
    PKG -->|"Wendy: Edit Manuscript + TV Addr + Stamps"| PT_WEN["Purple Bypass: Publishing Contract"]
    GREEN -->|"Bernard: Living Room Tube -> Fred's Radio -> Police"| PT_BER["Purple Bypass: Meteor Police Badge"]
    PT_MIC --> LAB["No-Return Lab (2-Min Self-Destruct & Key Card)"]
    PT_MUS --> LAB
    PT_WEN --> LAB
    PT_BER --> LAB
    LAB --> END_CAR["Ending 1/2: Edsel Rocket Car (Dave Alive / Dead)"]
    LAB --> END_POL["Ending 3: Meteor Police Arrest (Bernard)"]
    LAB --> END_PUB["Ending 4: Wink Smiley Talk Show (Wendy)"]
    LAB --> END_COMP["Ending 5: Talk Show Arrest (Wendy + Bernard)"]
    LAB -.->|"NES Only"| END_NES["NES Bonus: Feed Meteor to Plant"]
```

Notice the extraordinary structural property of this graph: **two independent locks** (the Glowing Key + Arcade Code) gate the lab physically, **one inventory gate** (Weird Ed's purple key card + radiation suit) gates the inner Meteor chamber, and **four orthogonal character-bound pipelines** clear Purple Tentacle—yet two characters (Dave and Jeff) have no exclusive endgame pipeline at all, relying on the generic Edsel trunk exit or a partner's setup ([StrategyWiki Characters, 2014](https://strategywiki.org/wiki/Maniac_Mansion/Characters); [GameFAQs PC Guide, 2001](https://gamefaqs.gamespot.com/pc/468722-maniac-mansion/faqs/14211)).

---

## 4. Comprehensive Room & Spatial Atlas

Because the Commodore 64 lacked hardware bitmap scrolling, *Maniac Mansion* uses tile-based horizontally scrolling interiors modeled loosely on the Main House at Skywalker Ranch—including its exact spiral-staircase library, where George Lucas's restricted balcony office inspired the permanent `"OUT OF ORDER"` red herring ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Maniac_Mansion); [The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/)). Below is the complete 26-room topology verified against StrategyWiki's mansion layout ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)).

| Zone / Floor | Room Name | Lighting / Access Gate | Key Hotspots & Items | Hazard / NPC Traffic |
|---|---|---|---|---|
| **Exterior** | Front Yard / Porch | Open; Door key under doormat | Warning sign, mailbox (flag + key), doorbell, bushes hiding grate | Postman cutscene; Ed answers doorbell |
| **Exterior** | Underground House | Hidden grate (Hunk-O-Matic or tools) | Water valve (drains/refills pool); puddle of spilled developer fluid | Draining pool triggers timed reactor meltdown + Purple patrol |
| **Ground** | Foyer / Hall | Front door key | Grandfather clock, staircase, right gargoyle (opens cellar temporarily) | High-traffic hub for Ed & Edna patrols |
| **Ground** | Kitchen | Left foyer door | Flashlight, fridge (Pepsi, cheese, lettuce, ketchup), sink, microwave, chainsaw (red herring) | Edna starts here briefly; Ed checks fridge; radioactive water microwave death |
| **Ground** | Dining Room | East of Kitchen | Old rotting turkey, week-old roast | Transit room |
| **Ground** | Storage / Pantry | East of Dining Room; silver key to Pool | Fruit drinks, tentacle chow, canned goods, glass jar, developer bottle (breaks) | None |
| **Exterior** | Pool / Backyard | Silver key from Cellar | Nuclear cooling pool, ladder, submerged **glowing key**, portable radio (batteries), red button | Refilling pool traps kid (drowning); red button explodes mansion |
| **Exterior** | Garage | Gate from Pool; Hunk-O-Matic lifts door | Weird Ed's Edsel (trunk holds tools; yellow key opens/starts car), faucet handle | Starting car before looting tools = soft-lock; launching w/o Meteor traps ending |
| **Ground** | Living Room | Right foyer door | Old radio (**radio tube**), cabinet + cassette player, chandelier (**rusty key**) | Safe |
| **Ground** | Library | East of Living Room (**Dark**) | Lamp switch, "Chuck the Plant", out-of-order spiral stair, loose panel (**blank cassette**), broken phone | Pixel-hunt lamp switch in darkness ([The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/)) |
| **Floor 1** | Landing / Steel Door | Main stair; copy-protection code (some versions) | Edison portraits, security keypad (warning sign triggers Bernard explosion!) | Wrong code × 3 = house blows up; Bernard reading sign = Game Over |
| **Floor 1** | Music Room | Left landing door | Piano, Victrola, tape recorder, TV (Mark Eteer address ad), crystal vase | Recording overrides blank tape permanently |
| **Floor 1** | Painting Room | Left-side door | Bowl of wax fruit, paint remover, Meteor portrait | None |
| **Floor 1** | Medical Lab | Behind security door (**Dark**) | Lamp switch, desk (**Meteor's manuscript**), locked cabinet (red herring), diplomas | Safe |
| **Floor 1** | Arcade | Behind security door (unpowered initially) | *Meteor Mess* coin-op (shows randomized 4-digit high score after Fred plays), *Kill Thrill* / *Tuna Diver* | Power off until Wire Room fixed |
| **Floor 2** | Hallway / Green's Spot | Stair from blue hall | Green Tentacle blocks stair; exit to Dark Room | Bernard refuses to approach Green Tentacle |
| **Floor 2** | Dark Room | Off Floor 2 hall (**Dark**) | Red light switch, developer tray (Michael develops film here) | Opening film in lit room ruins it |
| **Floor 3** | Dr. Fred's Room | 1st left door on Floor 3 | **Dime** on floor, radio (tube socket), Meteor Police wanted poster (randomized phone #), ladder to Green's room | Empty; safe staging room |
| **Floor 3** | Green Tentacle's Room | Ladder from Fred's Room | "Tentacle Mating Calls" record, **yellow key**, Green's demo tape (after befriending) | Playing mating-calls tape = fatal cutscene (censored in NES) |
| **Floor 3** | Edna's Room | Floor 3 hall | Nightstand (**small key** for arcade coin box), ladder to Safe Room | Edna guards aggressively; captures kids to Dungeon |
| **Floor 3** | Safe Room (Attic) | Ladder in Edna's Room (**Dark**) | Light switch, hinged painting hiding safe (randomized 4-digit code), **sealed envelope** (quarter) | Must leave light on + painting open for Observatory visibility |
| **Floor 3** | Weird Ed's Room | Floor 3 hall | **Hamster**, **purple key card** behind hamster, piggy bank (**3 dimes**) | Ed guards; giving microwaved hamster = instant kid death |
| **Floor 3** | Dead Cousin Ted's Room | Floor 3 hall | Hunk-O-Matic strength machine, sarcophagus TV, door to Bathroom | Safe staging room |
| **Floor 3** | Ted's Bathroom | East of Ted's Room | Shower curtain, Dead Cousin Ted, **sponge**, faucet (takes handle; reveals Edna's phone #) | Safe |
| **Floor 3** | Plant Room (Den) | Rightmost door on Floor 3 | Man-eating plant, typewriter, Edison portrait, hatch to Observatory, paint blotch (Wire Room door) | Plant mutates via radioactive water; calmed by Pepsi |
| **Attic** | Observatory | Climb mutated plant | Coin-operated telescope (4 angles, requires dimes; reveals Safe Room code + Mars alien gag) | None |
| **Attic** | Wire Room | Paint remover on blotch (**Dark**) | Light switch, exposed arcade wires (fix with tools + battery flashlight + power off) | Attempting repair with power on fails / risks electrocution |
| **Basement** | Cellar | Foyer gargoyle (2 kids, **Dark**) | Light switch, nuclear reactor, **silver key**, fuse box (turns off power for Wire Room), door to Dungeon | Turning off power summons Purple Tentacle |
| **Basement** | Dungeon | Capture, or Cellar door w/ rusty key | Loose brick under left window (2-kid escape), skeleton, locked lab door (2 padlocks + keypad) | Only place to exit freely using rusty key |
| **Lab** | Control Room | Glowing key × 2 + Arcade code | Purple Tentacle guard (4 bypasses); **point of no return** (no save / no switch!) | Captures unprotected kid |
| **Lab** | Zom-B-Matic | East of Control Room | Dr. Fred, Sandy, Pepsi machine (red herring), locker (**radiation suit**), key-card slot | 2-minute mansion self-destruct countdown starts |
| **Lab** | Meteor Room | Purple key card | Mind-control switch, sentient **Meteor**, radiation beam, tunnel to Garage | Fatal radiation without suit (unless speed-grabbed) |

*(Sources: [StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout); [GameFAQs PC Guide, 2001](https://gamefaqs.gamespot.com/pc/468722-maniac-mansion/faqs/14211); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Maniac_Mansion); [The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/).)*

---

## 5. Complete NPC Cast & Dialogue Mechanics Ledger

### Playable Character Skill & Fragility Matrix

Players always lead with **Dave Miller** and select **2 of 6** companions (C(6, 2) = 15 distinct party compositions) ([Adventure Gamers, 2004](https://adventuregamers.com/article/14_maniac_mansion); [StrategyWiki Characters, 2014](https://strategywiki.org/wiki/Maniac_Mansion/Characters)).

| Kid (Portrait Order L→R) | Archetype / Inspiration | Exclusive Skills & Endings | Unique Weaknesses / Traps | Skill-Invalidation Dead End |
|---|---|---|---|---|
| **Dave Miller** | Everyman / Class President (based on Ron Gilbert) ([The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/)) | Mandatory lead; generic puzzles & Edsel ending only | None; if killed, Dr. Fred offers a resurrection machine in apology ending | Dying loses Dave-alive variant dialogue only |
| **Syd** | New-wave musician ([The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/)) | Plays piano → befriends Green Tentacle (Purple bypass); can microwave hamster | Mechanically identical to Razor (redundant pairing) | Failing to intercept stamps or wasting Edna's envelope/Mark Eteer mailing |
| **Michael F. Stoppe** | Yearbook photographer ([The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/)) | Develops film in Dark Room → befriends Weird Ed (Purple bypass) | Cannot open film in lit rooms | Missing Ed's package, exposing film to light, or wasting developer fluid |
| **Wendy** | Aspiring novelist (based on Lucasfilm accountant) ([The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/)) | Edits Meteor's manuscript → **Talk Show Ending** & Purple bypass; **composite ending** w/ Bernard | None unique | Losing stamps, ripping envelope, or sending wrong item to Mark Eteer |
| **Bernard Bernoulli** | Physics nerd / electronics buff ([StrategyWiki Characters, 2014](https://strategywiki.org/wiki/Maniac_Mansion/Characters)) | Fixes **phone** (distracts Edna) & **radio** → calls Meteor Police (**Arrest Ending** + Purple bypass) | **Cowardice**: refuses to approach Green Tentacle; reading security warning sign blows up mansion! | Failing to open lab door within 3 police call attempts; radio-tube re-insertion bug |
| **Razor** | Punk singer (based on Gary Winnick's girlfriend) ([The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/)) | Identical to Syd: piano → Green Tentacle bypass; can microwave hamster | Redundant if paired with Syd | Same as Syd (stamps / unripped envelope) |
| **Jeff Woodie** | Surfer dude ([The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/)) | Fixes **phone** (optional Edna distraction) — strictly dominated by Bernard | No Purple bypass, no exclusive ending; widely deemed weakest pick ([StrategyWiki Characters, 2014](https://strategywiki.org/wiki/Maniac_Mansion/Characters)) | N/A (generic Edsel ending still winnable) |

*(Note on portrait order verified visually in [Section 9](#9-visual--ui-evidence) and via [The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/): left-to-right **Dave, Syd, Michael, Wendy, Bernard, Razor, Jeff**.)*

### Non-Player Character (NPC) Ledger & Dialogue Mechanics

Unlike later LucasArts games—which invented branching **dialogue trees** starting with *Indiana Jones and the Last Crusade* and *Monkey Island*—*Maniac Mansion* offers **zero interactive conversation menus** ([TV Tropes, 2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/ManiacMansion); [The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/)). Dialogue consists entirely of brief overhead one-liners triggered by cut-scenes, captures, item gifts, or environmental inspections. Even `Talk to` does **not** exist in the 15-verb grid ([StrategyWiki Controls, 2024](https://strategywiki.org/wiki/Maniac_Mansion/Controls)).

| NPC | Role & Archetype | Autonomous AI / Schedule | Key Interactions & Version Censorship |
|---|---|---|---|
| **Dr. Fred Edison** | Mad scientist (brainwashed by Meteor) | Triggers Zom-B-Matic cut-scenes, cuts house power briefly, visits Ed, plays *Meteor Mess* arcade game (setting randomized door code) | Freed by flipping Meteor-room switch; apologizes post-victory ("tuna head" replaced "smart ass" after early C64) ([The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/); [Maniac Mansion Wiki, 2026](https://maniacmansion.fandom.com/wiki/Ed_Edison)) |
| **Nurse Edna** | Neglected matriarch / Dirty Old Woman trope | Opens game in Kitchen, later patrols / guards Floor 3 bedroom & safe ladder | Captures kids to Dungeon (sexually suggestive PC lines scrubbed in NES); distracted by phone call to Ted's bathroom number ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Maniac_Mansion); [StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)) |
| **Weird Ed** | Survivalist son obsessed with his hamster | Goes to Kitchen for cheese; answers doorbell for commando package; patrols Floor 3 | Befriended by returning hamster or package; kills kid if fed microwaved hamster; chases off Purple Tentacle if Michael develops film ([Maniac Mansion Wiki, 2026](https://maniacmansion.fandom.com/wiki/Ed_Edison)) |
| **Green Tentacle** | Depressed aspiring rock star | Blocks Floor 2 stairs until fed (wax fruit or real food + non-radioactive drink), then stays in Floor 3 room | Befriended by Syd/Razor demo tape + contract (chases off Purple); kills kid shown a *wrong* contract or mating-calls tape (latter censored in NES) ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)) |
| **Purple Tentacle** | Hostile henchman / lab guard | Checks Cellar during power outage or pool drain; guards Control Room | Bypassed via 4 methods: Green, Ed, publishing contract, or Meteor Police badge (panics and blames Dr. Fred) ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)) |
| **The Meteor** | Sentient *Creepshow*-inspired criminal rock | Immobile in lab; controls Dr. Fred's brain; attacks unprotected kids with radiation | Four fates: blasted into space, arrested, published author on Wink Smiley's show, or arrested live on TV (plus NES plant food) ([Maniac Mansion Wiki, 2026](https://maniacmansion.fandom.com/wiki/Meteor)) |
| **Sandy Pantz** | Kidnapped cheerleader | Bound in Zom-B-Matic cut-scenes until climax | Pure plot MacGuffin; zero agency during rescue ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Maniac_Mansion)) |
| **Dead Cousin Ted** | Mummy in bathtub | Static inside shower | Moves when faucet runs, exposing Edna's phone number on tile wall ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)) |
| **Mark Eteer** | Off-screen publisher ("Three Guys Who Publish Anything") | Appears via TV commercial and mail-reaction cut-scenes | Reacts uniquely to *every* mailed item (blank tape, mating calls cracking his window, broken record, raw manuscript, valid demo/novel) ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout); [TV Tropes, 2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/ManiacMansion)) |
| **Meteor Police** | Intergalactic law enforcement | Arrive in timed cut-scene if summoned by Bernard | Arrest Meteor (only if both lab doors are already open!) and drop badge in Dungeon ([GameFAQs PC Guide, 2001](https://gamefaqs.gamespot.com/pc/468722-maniac-mansion/faqs/14211)) |
| **Wink Smiley** | TV talk-show host | Appears in Wendy / Wendy+Bernard endings | Interviews celebrity Meteor author ([Video Games 101, 2025](https://www.youtube.com/watch?v=CnAgED5c5iQ)) |

*(Important historiographical note on the word **"cutscene"**: Ron Gilbert coined the term—asking Lucasfilm Games GM Steve Arnold for a filmmaking equivalent—and baked `cut-scene` scripts directly into SCUMM so the engine could auto-save state, play a parallel offscreen scene, and restore player control ([The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/); [Grumpy Gamer, 2011](https://grumpygamer.com/making_of_maniac_mansion/)).)*

---

## 6. Puzzle Taxonomy & Quantitative Breakdown

To quantify *Maniac Mansion*'s architecture cleanly without inventing unverified micro-counts, the table below categorizes all **24 core solvable puzzle beats** documented in StrategyWiki's mansion walkthrough and Allred's PC route (excluding pure red herrings such as the chainsaw and spiral stair) ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout); [GameFAQs PC Guide, 2001](https://gamefaqs.gamespot.com/pc/468722-maniac-mansion/faqs/14211)).

| Puzzle Category | Count | Share | Representative Examples | Fairness / Signposting Assessment |
|---|---:|---:|---|---|
| **Multi-Character Coordination (Split-Party)** | 6 | 25% | Foyer gargoyle → Cellar; Dungeon loose-brick escape; Pool drain + valve; Wire Room + Cellar fuse box; Edna phone/capture + safe; Observatory + Safe Room | Strong spatial novelty; occasional real-time panic when NPCs interrupt |
| **Classic Inventory / Tool Chain** | 6 | 25% | Doormat → key; Silver key → Pool; Mating-calls record → Victrola → tape → chandelier → rusty key; Paint remover → Wire Room; Hunk-O-Matic → Garage/grate; Radiation suit + key card | Mostly grounded in B-movie logic; **envelope steaming** is notorious moon-logic friction |
| **Character-Exclusive Endgame Pipelines** | 4 | 17% | Michael (film + puddle sponge + darkroom); Syd/Razor (piano tape + demo + contract); Wendy (manuscript edit + TV addr + contract); Bernard (radio tube + Meteor Police) | High replayability, but fragile stamp/envelope dependencies |
| **Stealth, Timing & Distraction** | 4 | 17% | Intercepting Ed's commando package; raiding Ed's room via doorbell; escaping Edna in Kitchen/bedroom; 2-min self-destruct climax | Exciting heist feel, undermined by timer-driven cut-scenes instead of event triggers |
| **Codes, Dark-Room Hunts & Randomized Clues** | 3 | 12% | Library / Medical Lab / Safe Room / Wire Room / Cellar `What is` light hunts; *Meteor Mess* randomized high score; Observatory safe code | Randomized replays prevent memorization, **but** pixel-hunting darkness is frustrating |
| **Resource / Red-Herring Traps** | 1 | 4% | Green Tentacle feeding (wax fruit shortcut vs. 7 real food items + non-radioactive drink); red herrings (chainsaw, locked lab cabinet, spiral stair, Pepsi machine) | Humorous flavor; chainsaw gag spawned multi-game LucasArts folklore |
| **Total Core Beats** | **24** | **100%** | — | High systemic richness paired with fragile edge-case QA |

---

## 7. Exhaustive Location-by-Location Puzzle Breakdown

### Phase I: Exterior & Ground-Floor Infiltration

1. **The Locked Front Door (Outside)**
   - *Obstacle*: Mansion front door is locked.
   - *Clues/Items*: Doormat sits conspicuously on the porch; `Pull` reveals the front door key ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)).
   - *Solution*: `Pick up`/`Pull` doormat → `Pick up` key → `Unlock` door → `Open` door.
   - *Assessment*: Ideal tutorial beat teaching verb chaining with zero parser friction, nodding affectionately at the oldest cliché in adventures.

2. **Secret Cellar & Backyard Unlock (Foyer → Cellar → Storage → Pool)**
   - *Obstacle*: Knobless door right of the foyer stairs; locked Storage-to-Pool door.
   - *Clues/Items*: Twin gargoyles flank the stairs; silver key hangs in the dark Cellar beside the nuclear reactor ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)).
   - *Solution*: Station Kid A at the knobless door and Kid B at the right gargoyle; B `Push`es gargoyle, switch to A and enter Cellar → `What is` locates light switch → `Turn on` → `Pick up` silver key → unlock Storage door to reach Pool.
   - *Assessment*: Brilliant immediate introduction to multi-character switching—requiring two protagonists within 60 seconds of entering the house.

3. **Weird Ed's Commando Package (Timer-Driven Heist)**
   - *Obstacle*: Postman delivers a package that Weird Ed claims if left unattended, permanently cutting off stamps (for Wendy/Syd/Razor) and the film clue (for Michael) ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout); [Maniac Mansion Wiki, 2026](https://maniacmansion.fandom.com/wiki/Ed_Edison)).
   - *Clues/Items*: Doorbell rings in a timed cut-scene showing Ed descending.
   - *Solution*: Keep one kid parked at the mailbox (note: the postman cutscene won't play *while* looking at him in some versions, so stay inside nearby or watch the doorbell alert), grab the package, `Open` (actually take stamps without illegally opening the box contents!), and later `Give` the package back to Ed to befriend him and reveal the undeveloped film near the bushes ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout); [GameFAQs PC Guide, 2001](https://gamefaqs.gamespot.com/pc/468722-maniac-mansion/faqs/14211)).
   - *Assessment*: Exemplifies Gilbert's self-critique—"Real time is bad drama"—because players exploring innocently can miss the single timer window and silently invalidate 3 of 4 character endings ([Grumpy Gamer, 1989/2004](https://grumpygamer.com/why_adventure_games_suck/)).

4. **The Rusty Dungeon Key (Optional Safety Valve — Living Room → Library → Music Room)**
   - *Obstacle*: Chandelier key hangs out of reach (`"I can't reach it!"`); players captured in the Dungeon otherwise need a second captive to push the loose brick escape ([GameFAQs PC Guide, 2001](https://gamefaqs.gamespot.com/pc/468722-maniac-mansion/faqs/14211)).
   - *Clues/Items*: Loose wall panel in dark Library yields blank cassette; Green's Room yields "Tentacle Mating Calls" record; Music Room has Victrola + tape recorder + crystal vase that shatters on high frequencies.
   - *Solution*: Record the mating-calls record onto the blank tape in the Music Room (shattering the vase as proof!), then play the tape in the Living Room cabinet's cassette deck to shatter the chandelier and drop the **rusty key** ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)).
   - *Alternate Path*: Completely skippable if players accept two-kid Dungeon escapes or never get caught. Note crucial ordering trap: recording piano music over the blank tape first locks out this solution ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)).
   - *Assessment*: Exemplary **demonstration-before-application** puzzle design: shattering the vase visually teaches acoustic destruction before the player ever brings the tape downstairs to the chandelier.

### Phase II: Upper Floors & Multi-Room Systems

5. **Green Tentacle's Blockade (Floor 2)**
   - *Obstacle*: Green Tentacle blocks the Floor 3 stairwell demanding food and drink; Bernard refuses to approach him ([StrategyWiki Characters, 2014](https://strategywiki.org/wiki/Maniac_Mansion/Characters)).
   - *Clues/Items*: Seven real food items across Kitchen/Dining/Storage (lettuce, cheese, ketchup, rotting turkey, week-old roast, tentacle chow, canned goods) OR the **bowl of wax fruit** in the Painting Room; drink is fruit drinks or tap water (*not* radioactive pool water!) ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)).
   - *Solution*: `Give` Green the wax fruit (one-item shortcut, essential if Ed took the cheese) + fruit drinks.
   - *Assessment*: Smart dual-route generosity—the puzzle simulates a hungry roommate holistically rather than gating on a single arbitrary cheese flag ([The Digital Antiquarian, 2018](https://www.filfre.net/2018/11/ten-great-adventure-game-puzzles/)).

6. **Raiding Weird Ed's Room (Doorbell Diversion)**
   - *Obstacle*: Ed guards his room, holding the **hamster**, **purple key card** (hidden behind the hamster), and **piggy bank** (3 dimes). Even befriended, he refuses to let kids take items in front of him ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)).
   - *Solution*: Park Kid A in Ted's Room, Kid B at the front door. B rings doorbell (only works *before* returning Ed's package!), wait ~5 seconds as Ed heads downstairs, switch to A, raid all three items, flee back to Ted's Room before Ed returns ([GameFAQs PC Guide, 2001](https://gamefaqs.gamespot.com/pc/468722-maniac-mansion/faqs/14211)). *Alternate*: Sacrifice Kid B to capture in Ed's room, or use the hamster as a getaway bribe ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)).
   - *Assessment*: Peak emergent slapstick—one of Jimmy Maher's "Ten Great Adventure-Game Puzzles" precisely because ringing-and-running treats the mansion as a simulated household ([The Digital Antiquarian, 2018](https://www.filfre.net/2018/11/ten-great-adventure-game-puzzles/)).

7. **Nurse Edna's Safe & the Sealed Envelope (Floor 3 → Observatory → Kitchen)**
   - *Obstacle*: Edna guards the ladder to the Safe Room; the tiny safe combination beneath the painting is unreadable in person; the envelope inside rips if opened normally, destroying Wendy/Syd/Razor's mailing path ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)).
   - *Solution*: (a) *Distraction*: Either let a kid holding the rusty key get captured by Edna while Kid B sneaks up, **or** have Bernard/Jeff fix the Library phone with Garage tools and dial Edna's number (revealed by using the Garage faucet handle in Ted's bathroom) ([GameFAQs PC Guide, 2001](https://gamefaqs.gamespot.com/pc/468722-maniac-mansion/faqs/14211)). (b) *Combination*: Turn on Safe Room light + open painting. Mutate the Plant Room's man-eating plant with radioactive pool water, calm it with Pepsi, climb to Observatory, spend **2 dimes** (`Push` right twice) to view the Safe Room through the telescope and read the randomized 4-digit code (`0120`, `1029`, `1230`, `3621`, or `4186`) ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)). (c) *Opening*: Take envelope to Kitchen, fill jar with **tap water**, microwave jar + envelope together to steam it open unripped and recover the **quarter** ([GameFAQs PC Guide, 2001](https://gamefaqs.gamespot.com/pc/468722-maniac-mansion/faqs/14211)).
   - *Assessment*: Visually ingenious telescope sightline paired with a deeply **unforgiving** envelope-steaming trap: *nothing* tells the player opening an envelope ruins the game until hours later (though Edna's "Edna Dearest" university-board clipping jokes about steaming mail open, players starting straight in the game miss that out-of-game clue!) ([Maniac Mansion Wiki, 2026](https://maniacmansion.fandom.com/wiki/Edna_Edison); [TV Tropes, 2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/ManiacMansion)).

### Phase III: Lab Breach & Four Character-Specific Endgame Pipelines

8. **Draining the Nuclear Cooling Pool (Underground House ↔ Pool)**
   - *Obstacle*: **Glowing key** and **portable radio** (fresh flashlight batteries) lie at the bottom of the irradiated pool.
   - *Solution*: Buff a kid with Ted's Hunk-O-Matic → pull bushes left of porch → pull grating (or use tools) → walk right to water valve. Park Kid B at the pool ladder. Open valve → switch to B → climb down, grab key + radio, climb completely clear of ladder → switch back to A and close valve before reactor explodes (or before Purple Tentacle patrols the Cellar!) ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout); [GameFAQs PC Guide, 2001](https://gamefaqs.gamespot.com/pc/468722-maniac-mansion/faqs/14211)).
   - *Assessment*: High-tension multi-room coordination that makes the entire mansion feel alive—though refilling while Kid B is on the ladder causes instant drowning.

9. **Powering the Arcade & Reading Dr. Fred's Lab Code (Wire Room ↔ Cellar ↔ Arcade)**
   - *Obstacle*: Second lock on Dungeon lab door demands a randomized 4-digit code (`3301`, `5858`, `7572`, or `8640`) hidden as Dr. Fred's *Meteor Mess* high score ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)).
   - *Solution*: Reveal Wire Room via paint remover on Plant Room's blotch (also hinted in Edna's column). Put fresh pool-radio batteries into Kitchen flashlight. Station Kid B in Cellar to turn off fuse box (or wait for Dr. Fred's blackout cut-scene), switch to A in Wire Room, light flashlight, fix wires with Garage tools, restore power. Wait for Dr. Fred's arcade cut-scene (with no kid inside the Arcade), then insert quarter from Edna's envelope to read high score (use Edna's nightstand small key to recover the quarter if needed) ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout); [GameFAQs PC Guide, 2001](https://gamefaqs.gamespot.com/pc/468722-maniac-mansion/faqs/14211)).
   - *Assessment*: Clever diegetic password discovery, slightly undermined by the speedrun bypass (`0000` in some builds or brute-forcing the small pool of preset codes) ([TV Tropes, 2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/ManiacMansion); [YouTube (`ydij0byAzfc`)](https://www.youtube.com/watch?v=ydij0byAzfc)).

10. **The Four Purple-Tentacle Bypass Pipelines**:
    - **Michael (Photographer)**: Return Ed's package → collect undeveloped film near bushes → grab developer bottle in Pantry (breaks into drain) → soak Ted's bathroom sponge in puddle under the house → develop film under Dark Room red light → give prints to Ed → Ed raids lab to expel Purple Tentacle ([GameFAQs PC Guide, 2001](https://gamefaqs.gamespot.com/pc/468722-maniac-mansion/faqs/14211)).
    - **Syd or Razor (Musicians)**: Record piano onto blank tape in Music Room → play for Green Tentacle → take Green's demo tape → watch Mark Eteer's TV ad (memorizing address) → type address onto **unripped** envelope → insert demo tape + stamps → mail → collect Green's recording contract → give to Green → Green chases off Purple ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)).
    - **Wendy (Novelist)**: Grab Meteor's manuscript from Medical Lab desk → edit on Plant Room typewriter → watch TV ad → address unripped envelope → insert edited manuscript + stamps → mail → receive publishing contract → show contract to Purple (lets her pass!) and **give contract to Meteor** for Wink Smiley Talk Show Ending ([GameFAQs PC Guide, 2001](https://gamefaqs.gamespot.com/pc/468722-maniac-mansion/faqs/14211)).
    - **Bernard (Electronics Nerd)**: Extract **radio tube** from Living Room's old radio → install in Dr. Fred's room radio → read Meteor Police wanted poster (`0525`, `1138`, `1977`, `3412`, or `9111`) → **ensure both lab doors are already unlocked & open** → call Meteor Police → collect dropped police badge in Dungeon → flash badge at Purple Tentacle (he panics and flees!) ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout); [GameFAQs PC Guide, 2001](https://gamefaqs.gamespot.com/pc/468722-maniac-mansion/faqs/14211)).

### Phase IV: Climax & All Five Canonical Endings

Once inside Zom-B-Matic, Dr. Fred starts a **2-minute self-destruct timer** ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)). Grab the **radiation suit** from the locker, swipe Ed's **purple key card**, enter the Meteor Room, and flip the mind-control switch off. Outcomes resolve into five endings (plus Dave-dead sub-variant and NES bonus):

1. **Blast Off / Weird Edsel Ending (Dave Alive)** — Default for Michael, Syd, Razor, Dave, or Jeff: pick up Meteor, exit right into Garage, unlock Edsel trunk with yellow key, stuff Meteor inside, launch Edsel into space; Dr. Fred apologizes and calls Dave a "tuna head" for asking for cash ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout); [Maniac Mansion Wiki, 2026](https://maniacmansion.fandom.com/wiki/Ed_Edison)).
2. **Fred Apology Ending (Dave Dead)** — Complete via Edsel or Meteor Police with Dave dead: Dr. Fred apologizes to Sandy and proposes building a resurrection machine for Dave ([StrategyWiki Characters, 2014](https://strategywiki.org/wiki/Maniac_Mansion/Characters); [YouTube (`OvzAzxX3Y5M`)](https://www.youtube.com/watch?v=OvzAzxX3Y5M)).
3. **Meteor Police Arrest Ending (Bernard)** — Police already beamed the Meteor away; simply flip Dr. Fred's switch ([GameFAQs PC Guide, 2001](https://gamefaqs.gamespot.com/pc/468722-maniac-mansion/faqs/14211); [Video Games 101, 2025](https://www.youtube.com/watch?v=CnAgED5c5iQ)).
4. **Published Author / Talk Show Ending (Wendy)** — `Give` contract to Meteor while wearing radiation suit; Meteor frees the captives to pursue fame on Wink Smiley's talk show ([Maniac Mansion Wiki, 2026](https://maniacmansion.fandom.com/wiki/Meteor); [Video Games 101, 2025](https://www.youtube.com/watch?v=CnAgED5c5iQ)).
5. **Composite Talk Show Arrest Ending (Wendy + Bernard)** — Call Meteor Police *and* hand Wendy's contract to the Meteor before police arrive: police beam onto live television to haul off the reformed celebrity rock ([Maniac Mansion Wiki, 2026](https://maniacmansion.fandom.com/wiki/Meteor); [YouTube (`OvzAzxX3Y5M`)](https://www.youtube.com/watch?v=OvzAzxX3Y5M)).
- *NES-Exclusive Bonus*: **Plant Food Ending** — drive the Edsel empty-trunked (or walk out with the Meteor) and `Give` the Meteor to the man-eating plant upstairs ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout); [Video Games 101, 2025](https://www.youtube.com/watch?v=CnAgED5c5iQ), `56:22`).

---

## 8. Design Post-Mortem — Peak Brilliance vs. Worst Friction Point

### Peak Brilliance: The Living Dollhouse & Combinatorial Agency

*Maniac Mansion*'s enduring miracle is not merely that it eliminated the text parser—though doing so vaulted Lucasfilm Games ahead of Sierra's keyboard-bound AGI era in a single stroke ([Adventure Gamers, 2004](https://adventuregamers.com/article/14_maniac_mansion); [The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/)). Its true design triumph is **systemic household simulation**: SCUMM 1.0 ran concurrent real-time scripts on a 64 KB Commodore 64, giving NPCs autonomous patrols, doorbell responses, and reactive curiosity—letting players orchestrate genuine *heists* using `New kid` across floors ([The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/); [The Digital Antiquarian, 2018](https://www.filfre.net/2018/11/ten-great-adventure-game-puzzles/)). Even "wrong" choices were richly rewarded with comedic cut-scenes—from Mark Eteer's window shattering when sent tentacle mating calls to microwaving Weird Ed's hamster (an unplanned David Fox/Gary Winnick gag enabled by SCUMM's scripting speed) ([The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/); [StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)). Because no later LucasArts title ever attempted 15 playable party permutations again, *Maniac Mansion* remains uniquely alive in the canon ([The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/)).

### Worst Friction Point: Silent Soft-Locks, `What is` Blindness, & Timer Fragility

Three compounding defects betray the team's single-playtester QA constraint (plus Gilbert's uncle receiving weekly floppy disks) ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Maniac_Mansion)):

1. **Invisible Dead-End State Corruption**: Tear Edna's envelope without steaming it, miss Weird Ed's package timer, waste stamps on a gag mailing, expose undeveloped film to light, or trigger the radio-tube re-insertion bug, and the game cheerfully lets you keep playing for hours toward an **unwinnable endgame** ([StrategyWiki Characters, 2014](https://strategywiki.org/wiki/Maniac_Mansion/Characters); [GameFAQs PC Guide, 2001](https://gamefaqs.gamespot.com/pc/468722-maniac-mansion/faqs/14211)). Even the mansion's one-line UI lacks a save button once inside the lab ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)).
2. **Mandatory `What is` Hotspot Blindness**: Passing the cursor over interactive scenery returns *no* object label unless the player explicitly clicks `What is` first—turning dark rooms like the Library into tedious grid-scans. *Adventure Gamers* rightly called this "truly one of the more moronic design ideas" in an otherwise revolutionary UI ([Adventure Gamers, 2004](https://adventuregamers.com/article/14_maniac_mansion)).
3. **Timer-Triggered Plot Events & Accidental Character Traps**: Hard timers (postman, Dr. Fred's arcade run, Meteor Police countdown) produce arbitrary failures unrelated to player intent, directly prompting Ron Gilbert's famous 1989 manifesto calling for "Hollywood time" and zero unwinnable dead ends ([Grumpy Gamer, 1989/2004](https://grumpygamer.com/why_adventure_games_suck/)).

---

## 9. Visual & UI Evidence

Both screenshots below are verified captures from the Enhanced PC EGA edition distributed on Steam (`app/529890`, ScummVM runtime) ([Steam, 2026](https://store.steampowered.com/app/529890/Maniac_Mansion/)).

![Maniac Mansion Enhanced PC EGA title and kid-selection screen showing the stylized yellow logo with streaking meteors on blue and seven selectable character portraits from Dave to Jeff](../screenshots/maniac_mansion_01.jpg)

**Figure 3.03.1 — Party Selection & Cast Readability (*Maniac Mansion*, Enhanced PC EGA, [Steam `app/529890`](https://store.steampowered.com/app/529890/Maniac_Mansion/)).** Letterboxed in black bars, a cobalt-blue splash panel presents the jagged yellow *Maniac Mansion* wordmark pierced by two red-orange streaking meteors, flanked by a crisp white `START` trigger at right and a four-arrow white crosshair cursor on the far right. Along the bottom sit the seven "bobblehead" portrait busts—intentionally oversized three-sprite heads designed by Gary Winnick for C64 legibility ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Maniac_Mansion); [The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/))—ordered left to right: **Dave** (framed by the mandatory white selection box), **Syd** (blonde hair, dark shades with cyan lenses), **Michael**, **Wendy**, **Bernard** (glasses, cropped dark hair), **Razor** (spiky red hair, dangling earring), and **Jeff** (shaggy blonde hair). Critically, notice **zero skill badges or role tags appear on-screen**: players relied on the boxed manual's bios, explaining why uninformed first-time pickers frequently drafted Jeff (mechanically redundant) or failed to realize Syd and Razor share identical skills ([StrategyWiki Characters, 2014](https://strategywiki.org/wiki/Maniac_Mansion/Characters)).

![Maniac Mansion Enhanced PC EGA dungeon room showing Dave next to a chained skeleton and the double-padlocked blue lab door above the 15-verb SCUMM 1.0 interface](../screenshots/maniac_mansion_02.jpg)

**Figure 3.03.2 — The Dungeon & SCUMM 1.0 15-Verb Grammar (*Maniac Mansion*, Enhanced PC EGA, [Steam `app/529890`](https://store.steampowered.com/app/529890/Maniac_Mansion/)).** Dave (blue jacket, striped shirt, white sneakers) stands inside the warm terracotta-brick Dungeon beneath a barred blue window and wrought-iron hanging chandelier, directly beside the shackled white skeleton hung by blue chains from a wall bracket. To the left stands the heavy reinforced blue steel door sealed by two horizontal bars and **two grey padlocks**—visually telegraphing a multi-lock physical barrier leading into Dr. Fred's secret lab ([StrategyWiki Layout, 2017](https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout)). Below the viewport sits the historic SCUMM **15-verb grid** in green monospace across five columns of three rows: `Push / Pull / Give`, `Open / Close / Read`, `Walk to / Pick up / What is`, `Unlock / New kid / Use`, and `Turn on / Turn off / Fix`. The white crosshair hovers over `Pick up` (highlighted yellow), while the magenta sentence bar reads `Walk to` and the bottom-left inventory column lists a single item: `key`. Observe two classic SCUMM 1.0 compromises captured in one frame: (1) verb economy is still heavily inflated (`Unlock` and `Open`, `Turn on` and `Turn off`, plus `Fix` and `What is` sit separately, explaining why the NES/Famicom ports pruned redundant verbs), and (2) hovering inside the room viewport does not auto-identify the door, padlocks, or skeleton without switching into `What is` mode ([Adventure Gamers, 2004](https://adventuregamers.com/article/14_maniac_mansion)).

---

## 10. Senior PM Product Takeaways (Adopt vs. Retire/Modernize)

| Keep & Adopt Today | Retire & Modernize |
|---|---|
| **Zero-Syntax Action Discovery**: Expose the full interactive verb/action space visually rather than gating players behind text parsers ([The Digital Antiquarian, 2015](https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/)). | **Modal `What is` Inspection**: Replace explicit hover-query verbs with automatic passive cursor labeling and contextual smart-verbs (one-click inspect/interact) ([Adventure Gamers, 2004](https://adventuregamers.com/article/14_maniac_mansion)). |
| **Orthogonal Solution Pipelines & Responsive "Else" Gags**: Reward curiosity with bespoke comedic reactions (Mark Eteer's mail table) and let multiple solutions bypass a chokepoint ([The Digital Antiquarian, 2018](https://www.filfre.net/2018/11/ten-great-adventure-game-puzzles/)). | **Silent Soft-Locks & Irreversible Consumables**: Add automated reachability/state-graph verification tests in CI so missing a mailbox delivery or ripping an envelope can never silently brick a 6-hour run ([Grumpy Gamer, 1989/2004](https://grumpygamer.com/why_adventure_games_suck/)). |
| **Diegetic Spatial Switching (`New kid`)**: Coordinating two characters across rooms (gargoyle door, pool valve, phone distraction) multiplies puzzle depth without inflating room count. | **Opaque Roster Selection**: Surface each character's unique abilities and weaknesses visually on the select screen—never ship redundant reskins (Syd/Razor) or dominated traps (Jeff) without clear signaling ([StrategyWiki Characters, 2014](https://strategywiki.org/wiki/Maniac_Mansion/Characters)). |
| **Cut-Scenes for Spatial Foreshadowing**: Short parallel-action cut-aways teach offscreen cause-and-effect (e.g., Dr. Fred flipping the arcade cabinet). | **Hard Wall-Clock Timers**: Trigger story events via milestone flags ("Hollywood time") rather than wall-clock minutes so exploration never punishes curious players ([Grumpy Gamer, 1989/2004](https://grumpygamer.com/why_adventure_games_suck/)). |
| **Demonstrate Rules Before Final Exams**: Shattering the Music Room vase visibly teaches sound-breaking before applying it to the Living Room chandelier. | **Under-Tested Combinatorial Scope**: If choosing between 15 character combinations with 1 QA tester vs. a tight 3-character cast with polished branches, budget QA proportionally to combinatorial surface area ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Maniac_Mansion)). |

---

## 11. References & Primary Sources

1. Wikipedia — *Maniac Mansion*: https://en.wikipedia.org/wiki/Maniac_Mansion
2. Maher, Jimmy (*The Digital Antiquarian*, July 24, 2015) — *A New Force in Games, Part 3: SCUMM*: https://www.filfre.net/2015/07/a-new-force-in-games-part-3-scumm/
3. Maher, Jimmy (*The Digital Antiquarian*, July 31, 2015) — *The 14 Deadly Sins of Graphic-Adventure Design*: https://www.filfre.net/2015/07/the-14-deadly-sins-of-graphic-adventure-design/
4. Maher, Jimmy (*The Digital Antiquarian*, November 2, 2018) — *Ten Great Adventure-Game Puzzles*: https://www.filfre.net/2018/11/ten-great-adventure-game-puzzles/
5. Gilbert, Ron (*Grumpy Gamer*, January 9, 2011) — *The Making of Maniac Mansion*: https://grumpygamer.com/making_of_maniac_mansion/
6. Gilbert, Ron (*Grumpy Gamer*, 1989 / May 12, 2004) — *Why Adventure Games Suck*: https://grumpygamer.com/why_adventure_games_suck/
7. StrategyWiki — *Maniac Mansion/Characters*: https://strategywiki.org/wiki/Maniac_Mansion/Characters
8. StrategyWiki — *Maniac Mansion/Mansion layout*: https://strategywiki.org/wiki/Maniac_Mansion/Mansion_layout
9. StrategyWiki — *Maniac Mansion/Controls*: https://strategywiki.org/wiki/Maniac_Mansion/Controls
10. Allred, Jeff (`ashlar79`, *GameFAQs*, October 2, 2001) — *Maniac Mansion Guide and Walkthrough (PC)*: https://gamefaqs.gamespot.com/pc/468722-maniac-mansion/faqs/14211
11. Stinger (*Adventure Gamers*, April 2, 2004) — *#14: Maniac Mansion*: https://adventuregamers.com/article/14_maniac_mansion
12. Steam Store — *Maniac Mansion* (`app/529890`, Disney / Lucasfilm Games): https://store.steampowered.com/app/529890/Maniac_Mansion/
13. Maniac Mansion Wiki (Fandom) — *Meteor*: https://maniacmansion.fandom.com/wiki/Meteor
14. Maniac Mansion Wiki (Fandom) — *Ed Edison*: https://maniacmansion.fandom.com/wiki/Ed_Edison
15. TV Tropes — *Maniac Mansion (Video Game)*: https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/ManiacMansion
16. Video Games 101 (`@VideoGames101`, YouTube, June 20, 2025) — *Maniac Mansion NES Walkthrough (100% Guide)*: https://www.youtube.com/watch?v=CnAgED5c5iQ
17. adalsgaard (`@adalsgaard`, YouTube, January 11, 2014) — *Amiga Longplay: Maniac Mansion*: https://www.youtube.com/watch?v=OvzAzxX3Y5M
18. World-of-Longplays (`@world-of-longplays`, YouTube, September 1, 2012) — *NES Longplay [252] Maniac Mansion*: https://www.youtube.com/watch?v=9EU0Ml28keg
19. Ludophiles (`@ludophilia`, YouTube, March 31, 2018) — *Maniac Mansion Razor & Michael Longplay*: https://www.youtube.com/watch?v=qyPpd2ytlaY

---

[← Topic Index](../README.md) | [← Previous](./05_shadowgate.md) | [Next →](./07_zak_mckracken.md)
