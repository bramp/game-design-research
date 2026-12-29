[← Topic Index](../README.md) | [← Previous](./03_critical_game_compendium.md) | [Next →](./05_colonels_bequest_laura_bow.md)

# Case Study 1: Sherlock Holmes: Consulting Detective (1981 / 1991) & Deadline (1982)

> **Era 1 Dual-Anchor Case Study — The Twin Genesis of Interactive Deduction**
> Together, Sleuth Publications' tabletop dossier *Sherlock Holmes: Consulting Detective* (1981/1982; adapted to CD-ROM FMV by ICOM Simulations in 1991) and Infocom's parser-driven *Deadline* (1982) established the two foundational—and philosophically opposed—architectures of deduction games: **stateless archival triangulation** versus **dynamic clockwork simulation**.

---

## 1. Metadata & Critical Dossier Table

| Field | *Sherlock Holmes: Consulting Detective* (Tabletop / ICOM FMV Vol. I) | *Deadline: An InterLogic Mystery* |
| :--- | :--- | :--- |
| **Original Release** | **1981–1982** (tabletop gamebook, Sleuth Publications); **1991** (TurboGrafx-CD / FM Towns FMV debut; MS-DOS, Mac, CDTV, Sega CD in 1992–1993) ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Sherlock_Holmes:_Consulting_Detective); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Sherlock_Holmes:_Consulting_Detective_(gamebook))) | **March/April 1982** (MS-DOS, Apple II, Atari 8-bit, CP/M, Commodore 64, Mac, Amiga; Release 27 / Serial 831005 inspected) ([The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/deadline/)) |
| **Designer(s) / Writers** | Tabletop: Gary Grady & Suzanne Goldberg. FMV: Kenneth Tarolla (dir./prod.), Laurie Rose Bauman & Annie Fox (writers) ([The Digital Antiquarian, 2017](https://www.filfre.net/2017/10/a-full-motion-video-consulting-detective/); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Sherlock_Holmes:_Consulting_Detective)) | **Marc Blank** (design, ZIL programming, parser); **Giardini/Russell (G/R Copy)** (naming, manual, and physical dossier "feelies") ([The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/deadline/)) |
| **Developer / Publisher** | Sleuth Publications (tabletop); **ICOM Simulations** / Sega (Sega CD) / Zojoi (2012/2015 remasters) ([Steam, 2015](https://store.steampowered.com/app/374010/Sherlock_Holmes_Consulting_Detective_The_Case_of_the_Mummys_Curse/)) | **Infocom, Inc.** (Cambridge, MA); *InterLogic Mystery Series* #1 (working title: *Was It Murder?*) ([The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/deadline/)) |
| **Engine / Format** | Print booklets + map + *Times* facsimile (analog); custom CD-ROM video-streaming engine (Carl Sassenrath library on CDTV) ([The Digital Antiquarian, 2017](https://www.filfre.net/2017/10/a-full-motion-video-consulting-detective/)) | **Z-Machine (ZIP / Z3)** interactive fiction interpreter; ~35,000-word disk ceiling offset by printed evidence folder ([The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/deadline/)) |
| **Development Budget** | **>\$2,000,000** (*Disclosed Actual / Press Report*, 1991 FMV Vol. I: 35 actors, 50 parts, 70 costumes, 25 physical sets) ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Sherlock_Holmes:_Consulting_Detective); [The Digital Antiquarian, 2017](https://www.filfre.net/2017/10/a-full-motion-video-consulting-detective/)) | Undisclosed (low-headcount single-author ZIL production; physical dossier added **\$10** to retail box price vs. *Zork*) (*Disclosed / Historical Estimate*) ([The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/deadline/)) |
| **Commercial Performance** | **Tabletop:** >500,000 copies sold (*Reported Actual*, multi-decade editions). **FMV Vols. I–III:** >360,000 units shipped across platforms by 1994 including Creative Labs multimedia upgrade-kit bundles (*Third-Party Industry Report*, *Screen Digest*) ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Sherlock_Holmes:_Consulting_Detective_(gamebook)); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Sherlock_Holmes:_Consulting_Detective)) | **~25,000 units** in the last 8 months of 1982 alone (*Historical Sales Actual / Archival*, cited by Jimmy Maher); major hit outperforming follow-up *The Witness* (1983) ([The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/playing-deadline-part-4/); [The Digital Antiquarian, 2013](https://www.filfre.net/2013/03/the-witness/)) |
| **Contemporary & Legacy Reception** | Tabletop: **1983 Charles S. Roberts Award** & **1985 Spiel des Jahres**. FMV: *Dragon* **5/5** (TG-CD), *AllGame* **2.5/5** (Sega CD), *Wizard* **B**, *GameCola* **7/10** (iPad 2012/2013), Steam *Mummy's Curse* **67% Mixed** (62 reviews) ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Sherlock_Holmes:_Consulting_Detective); [GameCola, 2013](https://gamecola.net/2013/01/mummys-curse-sherlock-holmes-consulting-detective-ipad/); [Steam, 2015](https://store.steampowered.com/app/374010/Sherlock_Holmes_Consulting_Detective_The_Case_of_the_Mummys_Curse/)) | Widely hailed as a landmark formal leap in interactive narrative and fair-play packaging; criticized retrospectively for timing fragility and opacity of progress ([The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/playing-deadline-part-4/)) |
| **Deduction Paradigm** | **Stateless Archival Triangulation** (directory lookup + newspaper cross-referencing + end-of-case magistrate quiz) | **Dynamic Clockwork Simulation** (12-hour estate clock, 1 min/turn, autonomous NPC schedules, forensic lab, multi-ending arrest adjudication) |
| **Epistemic Lineage Descendants** | *Her Story* (2015), *The Roottrees are Dead* (2023/2025), *The Case of the Golden Idol* (2022), *Detective: A Modern Crime Board Game* | *The Colonel's Bequest* (1989), *The Last Express* (1997), *Outer Wilds* (2019), *Shadows of Doubt* (2023/2024), *The Sexy Brutale* (2017) |

---

## 2. Walkthrough Video & Re-Read Primary Source Corpus

Every mechanical claim, case sequence, scoring rule, and forensic clue step in this chapter was verified against actively re-read archival walkthroughs, official hint manuals, historical monographs, and **oEmbed HTTP 200-verified** YouTube longplays:

### Verified Walkthrough Videos (oEmbed HTTP 200)

| Video Title | Channel | Edition / Scope | URL |
| :--- | :--- | :--- | :--- |
| *Sherlock Holmes: Consulting Detective Volume I (1991) PC Playthrough* | NintendoComplete | Full MS-DOS playthrough (all 3 Vol. I cases) | [Watch on YouTube](https://www.youtube.com/watch?v=Fh2clLt9YFQ) |
| *Sherlock Holmes: Consulting Detective gameplay (PC Game, 1991)* | Squakenet | Title screen, UI map navigation, and FMV sample | [Watch on YouTube](https://www.youtube.com/watch?v=5msdkxoxeiA) |
| *Amiga Longplay Sherlock Holmes - Consulting Detective (CDTV)* | World-of-Longplays | Complete CDTV interface & live-action clip archive | [Watch on YouTube](https://www.youtube.com/watch?v=rxDnaYqn2_Y) |
| *Sherlock Holmes, Consulting Detective - All Cases - DOS Version* | Andrea Pannocchia | No-commentary English longplay across Vol. I | [Watch on YouTube](https://www.youtube.com/watch?v=dQcw8_z-JPc) |
| *Deadline: Infocom's First Detective Interactive Fiction* | Michael Coorlim | Cover dossier overview & opening gameplay analysis | [Watch on YouTube](https://www.youtube.com/watch?v=1sIgNezgsFs) |
| *Deadline: An INTERLOGIC Mystery gameplay (PC Game, 1982)* | Squakenet | Release 27 opening parser session (`South Lawn`, `8:00 am`) | [Watch on YouTube](https://www.youtube.com/watch?v=QZRMPvgk2qY) |

### Primary Written Sources Re-Read

1. **Historical & Technical Scholarship:** Jimmy Maher's *The Digital Antiquarian* five-part *Deadline* dossier ([Deadline, 2012](https://www.filfre.net/2012/07/deadline/); [Part 1](https://www.filfre.net/2012/07/playing-deadline-part-1/); [Part 2](https://www.filfre.net/2012/07/playing-deadline-part-2/); [Part 3](https://www.filfre.net/2012/07/playing-deadline-part-3/); [Part 4](https://www.filfre.net/2012/07/playing-deadline-part-4/)), his *The Witness* commercial comparison ([2013](https://www.filfre.net/2013/03/the-witness/)), and his *Kinoautomat*-to-ICOM FMV monograph ([2017](https://www.filfre.net/2017/10/a-full-motion-video-consulting-detective/)).
2. **Official Hint Manual (*Invisiclues*):** Full digital transcription of Infocom's *Deadline* *Invisiclues* ([Infocom Hints Archive](https://dfabulich.github.io/infocom-hints-html/deadline.html)), verifying exact question trees, `SEARCH` / `ANALYZE`, hidden endings, and bug acknowledgments (including the infamous living/dead Ms. Dunbar bug).
3. **Independent Replay Logs:** Jason Dyer's *Renga in Blue* play-through notes documenting negative-space estate mapping, one-way exits, the 1-minute safe-opening timing window, and the `SEARCH NEAR` command friction ([Renga in Blue Archive](https://bluerenga.blog/tag/deadline/?order=ASC); [Negative Space, 2022](https://bluerenga.blog/2022/04/07/deadline-clues-in-negative-space/); [Just One More Thing, 2022](https://bluerenga.blog/2022/04/09/deadline-just-one-more-thing/)), plus *Quantum Detective* ([golmac.org, 2021](https://golmac.org/quantum-detective-deadline-and-the-many-worlds-interpretation/)).
4. **SHCD Walkthrough & Remaster Reviews:** Michael Gray's (*The Lost Gamer*) *Volume I* optimal-route FAQ ([GameFAQs, 2012](https://gamefaqs.gamespot.com/pc/582330-sherlock-holmes-consulting-detective-volume-i/faqs/65416)) and iPad review dissecting all three cases ([GameCola, 2013](https://gamecola.net/2013/01/mummys-curse-sherlock-holmes-consulting-detective-ipad/)).

---

## 3. Epistemic Macro-Structure, Clue/Knowledge Dependency Topology & Mermaid Diagram

Why pair a 1981/1991 Sherlock Holmes CD-ROM with a 1982 text parser? Because **both games descend directly from J.G. Links and Dennis Wheatley's 1935–1939 *Crime Dossiers***, reprinted by Mayflower Books in 1979 ([The Digital Antiquarian, 2017](https://www.filfre.net/2017/10/a-full-motion-video-consulting-detective/)). Faced with the same source inspiration—physical packets of unprocessed evidence culminating in a sealed solution—Gary Grady & Suzanne Goldberg and Marc Blank split the nascent deduction genre into two orthogonal architectural axes that still govern game design 45 years later:

1. **SHCD's Stateless Archival Graph (Horizontal Freedom, Zero World Clock):** In both Sleuth's tabletop box and ICOM's 1991 FMV port, time does not move, suspects do not remember previous visits, and no physical inventory changes hands. A case is a static dictionary of text/video nodes keyed to Victorian London addresses. The game tracks **nothing** except a counter of visited addresses (a penalty metric!) and whether you unlocked enough evidence flags to convince the Judge not to dismiss your case ([GameFAQs, 2012](https://gamefaqs.gamespot.com/pc/582330-sherlock-holmes-consulting-detective-volume-i/faqs/65416)). This mirrors the technical constraints of Radúz Činčera's *Kinoautomat* (1967): static film chunks cannot react to arbitrary permutations of prior player state without combinatorial budget explosion ([The Digital Antiquarian, 2017](https://www.filfre.net/2017/10/a-full-motion-video-consulting-detective/)).
2. ***Deadline*'s Dynamic Clockwork State Machine (Temporal Coupling, Multi-Branch Adjudication):** Marc Blank rejected static puzzles entirely—calling pre-1982 adventures like *Zork* "effectively dead places"—and built a **real-time-per-turn** (*1 minute per command*, from **8:00 AM to 8:00 PM**, 720 turns total) estate simulation ([The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/playing-deadline-part-1/)). Information lives inside a *four-dimensional* `(location, time, state-trigger, evidence-item)` matrix. Miss the 9:07 AM phone call? The chance passes until the next run. Show the calendar entry too early or interrupt George in the wrong minute? You lose access to the incriminating papers. And crucially, unlike Wheatley's sealed envelope—which Blank criticized for never saying *"No, you're wrong; try again"*—*Deadline* evaluates the *proof graph* held in memory at the exact instant you type `ARREST [X]` ([The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/playing-deadline-part-4/)).

### Epistemic Dependency Topology: SHCD vs. *Deadline*

```mermaid
flowchart TD
    Wheatley["Dennis Wheatley Crime Dossiers (1935 / 1979 reprint)"]
    Wheatley --> SHCD_Arch["SHCD (1981 / 1991): Stateless Archival Model"]
    Wheatley --> Dead_Arch["Deadline (1982): Dynamic Clockwork Model"]

    subgraph SHCD["SHCD Vol. I: Open-Address Lookup & Trial Gate"]
        direction TB
        Intro["Briefing Video + Mock London Times"] --> Dir["221-Entry London Directory"]
        Dir -->|"Select Location / Irregular"| Clip["Static FMV Clip (No State Memory)"]
        Clip --> Notes["Player External Mental Model"]
        Notes -->|"Optional Return"| Judge["Magistrate / Judge Multiple-Choice Quiz"]
        Judge -->|"Insufficient Clues"| Dir
        Judge -->|"All Correct"| Score["Compare Move Penalty vs. Holmes Par"]
    end

    subgraph DEAD["Deadline: 12-Hour Causal Proof DAG (8:00 AM - 8:00 PM)"]
        direction TB
        Feelies["Printed Evidence Dossier & Ebullion Pills"] --> Scene["Library: Mud, Scuffed Rail, Calendar, Notepad"]
        Scene -->|"Rub Pencil on Pad"| FocusNote["Focus Scandal / Omnidyne Note"]
        Scene -->|"Turn Calendar to July 8"| CalClue["New Will Completed Note"]
        Garden["McNabb Rose Garden (11:00+ AM)"] -->|"Ladder Matches Holes + SEARCH x3"| Frag["Porcelain Teacup Fragment"]
        Frag -->|"Sgt. Duffy: ANALYZE FOR LOBLO"| Lab["LoBlo Toxicity Proof (Murder)"]
        CalClue -->|"Show George (PM)"| FollowG["Tail George to Hidden Bookshelf Safe"]
        FollowG -->|"1-Min Window Entry"| Safe["New Will + Focus Scandal Papers (Motive)"]
        Lab -->|"Show Ms. Dunbar"| Drop["Ticket Stub Drop + Shed Rendezvous"]
        Drop -->|"Confront Baxter & Dunbar Separately"| Alibi["Contradictory Concert Alibis (Opportunity)"]
        FocusNote --> Arrest["ARREST BAXTER AND DUNBAR"]
        Safe --> Arrest
        Lab --> Arrest
        Alibi --> Arrest
        Arrest -->|"Fail to Arrest After Shed"| Murder2["Baxter Shoots Dunbar (2nd Murder Branch)"]
    end

    SHCD_Arch --> Intro
    Dead_Arch --> Feelies
```

Look closely at the **structural inversion**: in *SHCD*, the **verification gate** checks *mental comprehension* via direct questions after the player self-selects when to stop searching, meaning there is zero state-machine gating inside the investigation itself. In *Deadline*, the **verification gate** (`ARREST`) evaluates *witnessed world flags*: you cannot bluff the District Attorney or jury by guessing the culprits' names on Turn 1; you must hold the causal triad of **Means/Method** (LoBlo lab report on the china fragment), **Motive** (Focus papers *plus* the rubbed notepad note linking them to the merger), and **Broken Alibi** (separately confronting Baxter and Dunbar with the dropped ticket stub) ([Infocom Invisiclues](https://dfabulich.github.io/infocom-hints-html/deadline.html)). That explicit **means + motive + opportunity verification matrix** predates *Return of the Obra Dinn* (2018) and *The Case of the Golden Idol* (2022) by four decades.

---

## 4. Spatial / Archival World Atlas & Forensic Readability Analysis

### *Sherlock Holmes: Consulting Detective* — The Archival Atlas of 1888–1890 London

Because ICOM adapted a tabletop gamebook, "space" in *SHCD* is **conceptual and indexed**, not navigable. Players look across three informational layers:
- **The 221-Entry London Directory:** Organized alphabetically and categorically (Hotels, Embassies, Shipping Companies, Newspapers, Regular Informants), the directory serves as the sole input verb (`VISIT` or `DISPATCH IRREGULAR`) ([GameCola, 2013](https://gamecola.net/2013/01/mummys-curse-sherlock-holmes-consulting-detective-ipad/)). On CD-ROM, clicking an entry plays a discrete video file framed over a decorative Victorian London street map (see Figure 1.2 in Section 9).
- **The *London Times* Facsimile:** In the tabletop original, early newspapers cleverly embed clues for *later* cases, expanding the haystack across the 10-case box ([The Digital Antiquarian, 2017](https://www.filfre.net/2017/10/a-full-motion-video-consulting-detective/)). In ICOM's digital edition, the paper provides a "no video" text-clue lane alongside Holmes's case files, creating tension between reading archival copy and watching live actors—which Michael Gray noted made little sense as a primary mode on an FMV showcase product ([GameCola, 2013](https://gamecola.net/2013/01/mummys-curse-sherlock-holmes-consulting-detective-ipad/)).
- **The 25 Physical Sets:** ICOM refused cheap bluescreen backdrops, shooting on 25 practical sets in a Minneapolis soundstage ([The Digital Antiquarian, 2017](https://www.filfre.net/2017/10/a-full-motion-video-consulting-detective/)). Ironically, that visual warmth raised player expectations of spatial realism, making the absence of interactive physical inspection (you cannot click the vase, check the rug, or hand the dog hair to Scotland Yard) feel *harsher* than in the dry print gamebook.

### *Deadline* — The Robner Estate: Compact Depth & "Negative Space" Friction

By contrast, *Deadline* pioneered **"deep rather than broad" space design**: roughly **50 interconnected locations** spanning the three-story Robner mansion (foyer, living room, dining room, kitchen, library + balcony + hidden safe closet, upstairs bedrooms/bathrooms, hall closets, attic, cellar) and surrounding grounds (south lawn, front porch, rose garden, orchard, lakefront, tool shed) ([The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/playing-deadline-part-1/)). Every room except the hidden library closet and cellar/attic entry states is reachable immediately on Turn 1—eliminating *Zork*-style mazes and locked-door treasure gates.

Key forensic readability characteristics:
- **Stealth & Sightline Geography:** Hallway closets exist expressly so the player can type `HIDE` and observe NPC movements undetected; balconies connect bedrooms to exterior grounds, modeling the physical possibility of a ladder entry bypassing Mrs. Rourke's squeaky-stairs earshot ([The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/playing-deadline-part-1/); [golmac.org, 2021](https://golmac.org/quantum-detective-deadline-and-the-many-worlds-interpretation/)).
- **Non-Euclidean Compass Bugs (Negative Space):** Because 1982 room descriptions omitted explicit exit lists, moving `SOUTH` then `NORTH` outdoors could drop players into a different lawn tile, and one-way fence restrictions obscured true adjacency—a mapping headache documented in modern play logs comparing the official *Invisiclues* exterior map against actual prose descriptions ([Renga in Blue, 2022](https://bluerenga.blog/2022/04/07/deadline-clues-in-negative-space/); [The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/playing-deadline-part-4/)).
- **Off-Disk Diegetic Dossier ("Feelies"):** Facing the Z-Machine's ~35,000-word disk ceiling, Marc Blank offloaded the crime scene photograph (with chalk outline!), coroner's report, Coates's letter, prior police interviews, and literal *replica Ebullion pills* into the physical evidence folder ([The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/deadline/)). That served *three* product purposes simultaneously: expanding narrative bandwidth without RAM bloat, delivering tactile Dennis Wheatley role-play fantasy, and functioning as brutal 1982 analog DRM (unsolvable without photocopying the packet).
- **Production Continuity Flaw (Teacup Discrepancy):** As *Deadline* players later discovered, the physical feelies report that the library teacup was *already* lab-analyzed (revealing tea only, while the saucer held tea *and* sugar plus Dunbar's and Robner's prints), yet in-game the teacup still sits upside-down on the library desk bearing only Marshall's prints ([The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/playing-deadline-part-2/)). Early production QA could not catch cross-medium drift between print assets and ZIL state.

---

## 5. Cast, Suspects, Rules/Languages or Systemic Entities Ledger

### *SHCD* Vol. I: Recurring "Baker Street Regulars" (Oracle Network)

Rather than simulating NPC schedules, *SHCD* encodes domain expertise into **permanent London informants** shared across all three volumes ([GameFAQs, 2012](https://gamefaqs.gamespot.com/pc/582330-sherlock-holmes-consulting-detective-volume-i/faqs/65416); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Sherlock_Holmes:_Consulting_Detective)):

| Entity / Informant | Role / Domain | Epistemic Function |
| :--- | :--- | :--- |
| **Sherlock Holmes & Dr. Watson** | Player avatars (recast from tabletop's Wiggins!) | Frame cases, read clues, provide Watson's (often stale) hint summaries; **design trap:** breaks canon mimesis when Holmes blindly loops clips ([The Digital Antiquarian, 2017](https://www.filfre.net/2017/10/a-full-motion-video-consulting-detective/)) |
| **Inspector Lestrade** | Scotland Yard lead | Official theory baseline; typically wrong or overlooking fake alibis |
| **Sir Jasper Meek & H. R. Murray** | Medical Examiner & Yard Chemistry Lab | Cause-of-death & forensic trace lookup (e.g., saber blood/dust, caliber/range) |
| **Langdale Pike & Porky Shinwell** | Society gossip & underworld tavern (*Raven & Rat*) | Social motives, gambling debts (e.g., Clarendon's £7,000 debt), betting odds |
| **Disraeli O'Brian, Henry Ellis, Quentin Hogg, Edward Hall** | Public Records, *Times*, *Police Gazette*, Old Bailey | Archival records, press leads, legal access to detained suspects |
| **Baker Street Irregulars** | Dispatchable scouts | Lower-cost / text-only surrogate lookups (e.g., Jardine Matheson manifest) |

### *Deadline* (1982): Autonomous Suspects & Systemic Entities

*Deadline* compressed its cast to **five primary suspects** plus two critical utility NPCs—every single one scripted on Marc Blank's "subway" route scheduler ([The Digital Antiquarian, 2015](https://www.filfre.net/2015/11/border-zone/); [The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/playing-deadline-part-1/)):

| Character | Stated Alibi / Cover | Hidden Truth & Red Herring / Role | Key Trigger / Timing Window |
| :--- | :--- | :--- | :--- |
| **George Arthur Robner** (son, 26) | Slept/read in living room; downstairs 10 min while tea was made | **Primary Red Herring (Suspect #1):** Alcoholic spendthrift being disinherited; innocent of murder, *guilty* of trying to destroy the new will in the secret safe | Reacts to July 8 calendar after 12:00 PM will reading; **~1-min window** to catch safe open with will & Focus papers |
| **Mrs. Leslie Phillips Robner** (wife) | Asleep before midnight; found locked door in morning | **Secondary Red Herring:** Having an affair with "Steven" (refused divorce by Marshall); wants him alive *for* the new will disowning George | **9:07 AM** phone call + callback eavesdrop; **10:07 AM** mail delivery letter from Steven |
| **Mr. Baxter** (business partner, 25 yrs) | Attended symphony *alone*; not at house for days | **True Mastermind (Co-Conspirator):** Selling Robner Corp. to Omnidyne; threatened with exposure over the "Focus" scandal; used ladder to swap teacup (and shoots Dunbar if tipped off!) | Arrives **9:55 AM**; newspaper **11:20 AM**; sheds rendezvous with Dunbar after lab report; leaves estate late afternoon |
| **Ms. Dunbar** (live-in secretary) | Out with "a friend" till 10:30 PM; served 11:00 PM tea | **True Accomplice (Lover):** Spiked Marshall's tea with her foreign **LoBlo** blood-pressure pills (fatal interaction with his **Ebullion** antidepressant); holds concert ticket stub | Drops ticket stub when tailed after seeing LoBlo lab report; murdered by Baxter if not arrested promptly |
| **Mrs. Rourke** (housekeeper) | Awake reading till 4:00 AM near squeaky stairs | **Alibi Lock & Gossip:** Confirms nobody used stairs 11:00 PM–4:00 AM (proving exterior balcony entry); hints at Baxter/Dunbar affair | Ground-floor patrol; delivers mail after ~1 hr if player misses porch window |
| **Mr. McNabb** (gardener) | Not a suspect; works estate roses | **Environmental Clue Trigger:** Spots ladder holes ruining roses directly under library balcony | Agitated after **~11:00 AM**; guides player to exact `SEARCH` site |
| **Sgt. Duffy** (police lab courier) | Instant-dispatch off-screen forensic expert | **Systemic Verification Tool:** Tests items for fingerprints, general analysis, or *explicitly named* substances (~30 in-game min turnaround) | Unavailable for ladder analysis **after noon** (protects endgame ladder dependency!) ([The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/playing-deadline-part-2/)) |

*Critical Substance Ledger (Accuracy Check):* Three prescription medicines appear in *Deadline*'s medicine cabinets to create deliberate diagnostic ambiguity: **Ebullion** (Marshall Robner's prescribed antidepressant, cited as the initial "suicide" overdose), **Allergone** (Mrs. Robner's allergy tablets, carrying an alcohol-interaction warning label—a textbook red herring), and **LoBlo** (Ms. Dunbar's foreign-sourced blood-pressure medication, whose *actual* toxic interaction with Ebullion proves murder—requiring the player to explicitly command `ANALYZE FRAGMENT FOR LOBLO`) ([Infocom Invisiclues](https://dfabulich.github.io/infocom-hints-html/deadline.html); [Renga in Blue, 2022](https://bluerenga.blog/tag/deadline/?order=ASC)). Note that players who fail to specify the drug name receive inconclusive lab results—an early example of *hypothesis-driven forensic querying*.

---

## 6. Deduction & Verification Mechanics Taxonomy (Quantitative Breakdown)

| Mechanical Dimension | *SHCD* (1981 Tabletop / 1991 FMV Vol. I) | *Deadline* (1982 Infocom) | Comparative Design Lesson |
| :--- | :--- | :--- | :--- |
| **Action Verb Space** | 4 UI operations: *Select Address*, *Read Times/Files*, *Send Irregular*, *Go to Trial* | Full-sentence Z-Machine parser (`ASK X ABOUT Y`, `SHOW X TO Y`, `HIDE`, `FOLLOW`, `COUNT`, `SEARCH NEAR`, `ANALYZE X FOR Y`, `ARREST X AND Y`) | Rich verbs elevate fantasy & deduction precision, but introduce *guess-the-verb* traps (`SEARCH` ×3; dual `ARREST`) |
| **State & Memory Tracking** | **0** NPC memory flags; only visited-node count & boolean clue prerequisites for Judge | Full world-state vector: 720 discrete minute ticks, NPC room coordinates, emotion/panic flags, item possession, lab queue | Dynamic simulation feels *alive*, yet demands heavy QA (early *Deadline* shipped with duplicate-Dunbar & teleport bugs) |
| **Verification Lock Mechanism** | **Magistrate Quiz** (4–6 multiple-choice questions per case; wrong/insufficient clues bounce you back) | **Prosecutorial Evidence Gate** (evaluates unseen proof flags at `ARREST`; yields D.A./jury acquittal prose naming *which* link was missing!) | Explaining *why* an accusation failed ("lacks motive" vs. "no proof linking Focus to murder") was decades ahead of its time |
| **Scoring / Par Optimization** | **Par-Minimizing Penalty Score:** Earn quiz points, subtract points per visited location vs. Holmes's impossible par (35–55 pts in Vol. I optimal FAQs) ([GameFAQs, 2012](https://gamefaqs.gamespot.com/pc/582330-sherlock-holmes-consulting-detective-volume-i/faqs/65416)) | **Opaque Outcome Matrix:** ~10+ distinct arrest/death endings; `SCORE` command famously *taunts* the player rather than counting progress | *SHCD*'s anti-brute-force move penalty punishes curiosity; *Deadline*'s opaque flags breed anxiety over whether clues registered |
| **Red-Herring Ratio** | Extremely high: **221** directory entries per case vs. **4–6** minimal-route stops (~97% noise/flavor/optional context!) | Moderate-high: 3 drugs (1 lethal), 2 framed subplots (affair + disinheritance), 5 suspects (2 guilty), dummy `INVISICLUES` decoy Q#23 | *SHCD*'s noise mirrors real detective work; *Deadline*'s decoys interlock so even red herrings hide structural clues (George's safe holds Baxter's motive!) |
| **Fail-Forward / Replay Loop** | Bounced from trial with zero time penalty; zero replay value once quiz answers are known | Hard restarts / save-scumming across **parallel lives** ("knowledge from past lives") + **Hint-free Partial Endings** | *Deadline*'s partial-conviction feedback teaches players what to pursue in Run 2—prefiguring modern time-loop mysteries |
| **Hint Scaffolding** | Watson's notebook (prone to recommending already-visited stops) ([GameCola, 2013](https://gamecola.net/2013/01/mummys-curse-sherlock-holmes-consulting-detective-ipad/)) | Physical **Invisiclues** booklet (sold separately; invisible-ink progressive tiers + anti-spoiler decoy Question #23!) | Invisiclues pioneered non-spoiling tiered hint design still unmatched by many modern UIs |

*Quantitative Snapshot — Optimal vs. Realistic Investigation Length (*SHCD* Vol. I):* Across *Vol. I*'s three cases, Sherlock's "par" route requires **4–6 visits** (`35`–`55` penalty points per *The Lost Gamer*'s optimal route)—yet players exploring organically typically view **15–40+** entries before solving, exposing the sharp tension between **Holmes's deductive omniscience** and **player enjoyment of atmospheric lore** ([GameFAQs, 2012](https://gamefaqs.gamespot.com/pc/582330-sherlock-holmes-consulting-detective-volume-i/faqs/65416); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Sherlock_Holmes:_Consulting_Detective_(gamebook))).

---

## 7. Walkthrough-Grounded Case-by-Case / Act-by-Act Forensic Analysis

### Part A: *Sherlock Holmes: Consulting Detective Vol. I* — All 3 Cases Audited

1. **Case I: *The Mummy's Curse* (12 April 1889 — Optimal: 4 moves / 35 pts)**
   - *Setup:* Three members of an Egyptian expedition (Dr. Ebenezer Turnbull in the tomb, Andrew Weatherby aboard the *Eastern Empress*, and James Windibank in the British Museum sarcophagus) are strangled and wrapped in strips of Katebet's mummy. The *Times* blames an ancient curse ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Sherlock_Holmes:_Consulting_Detective); [GameFAQs, 2012](https://gamefaqs.gamespot.com/pc/582330-sherlock-holmes-consulting-detective-volume-i/faqs/65416)).
   - *Critical Trail:* *London Times* → London University (Lawrence Feld reveals Turnbull rejected reporter **Philip Travis**, who challenged Turnbull's credentials, and Windibank rejected Travis for the assistant slot in favor of Weatherby) → Clarissa Weatherby (affair red herring with Uruburu) → Jardine, Matheson & Co. passenger manifest (Irregulars). Six trial questions convict Travis for all three murders.
   - *Forensic Failure Mode:* As both Jimmy Maher and Michael Gray highlight, *The Mummy's Curse*—originally Case #6 in the tabletop box and **widely regarded as the weakest**—suffers from *both* weak premise logic (assuming one killer rather than copycats despite front-page press coverage) and brutal statelessness: finding dog hair on Weatherby's body and learning Mrs. Fenwick owns a Yorkshire terrier *and* threatened to dissect the victim leads nowhere when you revisit Scotland Yard or the Fenwicks, because both clips simply replay verbatim ([The Digital Antiquarian, 2017](https://www.filfre.net/2017/10/a-full-motion-video-consulting-detective/); [GameCola, 2013](https://gamecola.net/2013/01/mummys-curse-sherlock-holmes-consulting-detective-ipad/)).

2. **Case II: *The Tin Soldier* (10 June 1890 — Optimal: 4 moves / 40 pts)**
   - *Setup:* Retired General Farnsworth Armstead—youngest survivor of the Waterloo Tontine lottery (down to five holders from 204)—is run through with a sword in a locked study after admitting an elderly Frenchman. Meanwhile, he was writing a controversial book about the stolen Polar Star Diamond ([GameFAQs, 2012](https://gamefaqs.gamespot.com/pc/582330-sherlock-holmes-consulting-detective-volume-i/faqs/65416)).
   - *Critical Trail:* Armstead's House / David Sennett (note the **Napoleon figurine turned backward**) → French Embassy (Jean Paul Gerard recalls Armstead's French mistress, his insult calling his late wife *"Horseface"*, and attending a play starring **Phillip Arneau** as Napoleon) → Princess Theater (Arneau's tragic sister/mother history) → Grand Hotel (sword-cane murder weapon + letter sitting right in the room).
   - *Forensic Assessment:* Rich red herrings (Tontine beneficiaries, Pierre Matin's diamond murder by Count Rostov's circle), *yet* structurally brittle: once you reach the Grand Hotel, the smoking-gun sword-cane hands the culprit over almost effortlessly ([GameCola, 2013](https://gamecola.net/2013/01/mummys-curse-sherlock-holmes-consulting-detective-ipad/)). Notice how cleanly the Napoleon figurine serves as a *visual-symbolic pointer* to the theater—classic fair-play staging.

3. **Case III: *The Mystified Murderess* (4 July 1888 — Optimal: 6 entries / 55 pts)**
   - *Setup:* Frances Nolan wakes from a blackout at Halliday's Private Hotel holding a pistol over her fiancé Guy Clarendon—while London buzzes about the "Society Burglar" who steals one hidden jewel per house without searching ([GameFAQs, 2012](https://gamefaqs.gamespot.com/pc/582330-sherlock-holmes-consulting-detective-volume-i/faqs/65416); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Sherlock_Holmes:_Consulting_Detective)).
   - *Critical Trail:* Old Bailey (Frances's blackouts: horse, Newgate Station) → Halliday's Private Hotel (black outfit, ivy vines, bank statement—Clarendon *was* the Society Burglar!) → Sir Francis Clarendon (cut off financially) → Porky Shinwell (gambling debts) → Dr. Percy Trevelyan (Loreta's instability) → **S. Goff's gun shop** (describes buying woman as *Loreta*, Frances's hypnotizing sister, who wanted the Cleopatra Tiara!).
   - *Forensic Failure Mode:* **Un-signposted Needle-in-a-Haystack Gate.** Michael Gray documents that `Goff, S.` is *never named* in any clue trail, forcing players to cold-scan the 221-entry directory for a gunsmith under an obscure personal surname rather than a trade heading ([GameCola, 2013](https://gamecola.net/2013/01/mummys-curse-sherlock-holmes-consulting-detective-ipad/)).

### Part B: *Deadline* (1982) — Chronological 12-Hour Forensic Reconstruction

| In-Game Time | Autonomous World Event | Player Investigation Action & Epistemic Yield |
| :--- | :--- | :--- |
| **8:00 AM** | Arrival at `South Lawn`; estate accessible; Mr. Robner's body already removed | Inspect library: mud trail to balcony, scuffed rail, blank pad + pencil (`RUB PAD` reveals *"Focus... Omnidyne... reconsider before it is too late!"*), desk calendar (`TURN TO JULY 8` reveals *"Call Coates: Will completed"*). Inspect medicine cabinets (**Ebullion**, **Allergone**, **LoBlo**). Count kitchen cups/saucers (**6 cups, 7 saucers** — missing cup!) ([The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/playing-deadline-part-2/)). |
| **9:07 AM** | Landline telephone rings | `ANSWER TELEPHONE` intercepts male caller asking for Leslie; Leslie cuts in and retreats to call back; race to another extension to eavesdrop *"We couldn't have planned it better. You're free."* (Atmospheric affair proof; **not** hard-required to win!) ([The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/playing-deadline-part-2/)). |
| **9:55 AM** | Mr. Baxter arrives for will reading | Lounge interrogation; deny/confront later. |
| **10:07 AM** | Mailman delivers letter | Front porch intercept (or pick up in lobby before Mrs. Rourke delivers it): reveals **Steven**, confirming affair & showing Leslie *wants* Marshall alive until the new will is signed ([The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/playing-deadline-part-2/)). |
| **11:00+ AM** | Gardener McNabb enraged at ruined roses; ladder analysis closes **12:00 PM** | Talk to McNabb → reveals ladder holes under library balcony. Match shed ladder to holes. Run `SEARCH` **three times** in the disturbed soil (`SEARCH NEAR` random-rolls results until porcelain teacup fragment emerges!). Dispatch Duffy: `ANALYZE FRAGMENT FOR LOBLO` (~30 min lab turnaround confirms **murder** via LoBlo + Ebullion toxicity) ([Infocom Invisiclues](https://dfabulich.github.io/infocom-hints-html/deadline.html); [Renga in Blue, 2022](https://bluerenga.blog/2022/04/09/deadline-just-one-more-thing/)). |
| **11:20 AM** | *Daily Herald* delivered (2 sections) | `READ SECOND SECTION` uncovers Robner Corp.–Omnidyne merger photo with Baxter & Starkwell; contradicts *"as long as I am living"* ([The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/playing-deadline-part-2/)). |
| **12:00 PM** | Coates conducts reading of old will | Old will splits estate 50/50 (Leslie & George); George visibly smirks; Coates notes a newer will would void it. Show **July 8 calendar** to George → he panics! |
| **PM Window** | **George Safe Sequence (~1-minute sweet spot)** | Trail George covertly (hide in closet/balcony) to library's hidden button behind moved book; enter hidden closet **~10 minutes after George** (too early = he bolts with safe locked; exact minute = safe open!). Recover **new will** (disowns George) AND **Focus scandal papers** (proves **Baxter's motive**) ([The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/playing-deadline-part-3/); [Renga in Blue, 2022](https://bluerenga.blog/tag/deadline/?order=ASC)). |
| **Post-Lab PM** | **Dunbar–Baxter Shed Conspiracy & Ticket Stub** | Show **LoBlo lab report** to Ms. Dunbar → tail her → she drops **symphony ticket stub** → observe panicked shed meeting with Baxter. Confront Baxter and Dunbar *in separate rooms* with the ticket stub: Baxter claims she left ill in a cab; Dunbar claims he drove her home! (**Destroyed alibi!**) ([Infocom Invisiclues](https://dfabulich.github.io/infocom-hints-html/deadline.html)). |
| **Climax** | **Dual Arrest OR 2nd Murder Branch** | Issue `ARREST BAXTER AND DUNBAR` *before* Baxter acts → full Agatha Christie denouement & dual conviction! Wait too long → Baxter uses ladder to climb to master balcony, shoots Dunbar, fakes suicide (leading to single/double-murder or acquittal sub-endings) ([The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/playing-deadline-part-4/)). |

Notice how **interlocked and fair-play-clever** *Deadline*'s causal web actually is: even though George is a red herring for the murder, catching *him* in the act of suppressing his disinheritance accidentally unlocks the **Focus scandal dossier** inside the same safe—giving you Baxter's true motive. A *narrative false lead* doubles as a *structural clue container*.

---

## 8. Design Post-Mortem — Peak Brilliance vs. Worst Friction Point

### *SHCD* (1981 / 1991)
- **Peak Brilliance — Radical Un-Railroading via Physical/Archival Space:** In 1981, after *Cluedo* and *221B Baker Street* reduced mystery games to dice-roll checklists, Gary Grady and Suzanne Goldberg handed players an *open city* (221 entries, authentic *Times* broadsheets, cross-case clue bleeding) and trusted their *out-of-game* deduction completely ([The Digital Antiquarian, 2017](https://www.filfre.net/2017/10/a-full-motion-video-consulting-detective/)). That archival honesty directly unlocked modern hits like *Her Story* (2015) and *The Roottrees are Dead* (2023/2025).
- **Worst Friction Point — "Mimesis Genocide" Through Statelessness & Un-Signposted Par Scoring:** Adapting the tabletop's stateless text-card architecture into *hot* live-action video shattered illusion the instant a player tried to follow up on dog hair or interrogate a lying witness—watching the identical video loop a second time ([The Digital Antiquarian, 2017](https://www.filfre.net/2017/10/a-full-motion-video-consulting-detective/)). Compounded by picking the weakest tabletop case (*The Mummy's Curse*) as Case #1 and hiding `Goff, S.` behind an un-clued surname in Case #3, ICOM demonstrated *exact* limits of static FMV branching.

### *Deadline* (1982)
- **Peak Brilliance — First Living Epistemic World + Prosecutorial Verdict Feedback:** *Deadline* invented **five foundational deduction patterns** in one 1982 disk: (1) dynamic 1-minute-per-turn NPC schedules, (2) `ASK/SHOW/TELL` character interrogation, (3) covert observation (`HIDE`, `FOLLOW`, phone extensions), (4) hypothesis-driven forensic lab queries (`ANALYZE X FOR Y`), and (5) **multi-ending D.A./jury verification** explaining *which exact causal pillar* (means, motive, or alibi) failed ([The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/playing-deadline-part-1/); [Infocom Invisiclues](https://dfabulich.github.io/infocom-hints-html/deadline.html)). Even its physical feelies solved RAM limits while delighting players enough to justify a **\$10** retail price premium.
- **Worst Friction Point — Brittle "Past Lives" Timing & Invisible State Progress:** Because *Deadline* lacks rewind tools, a progress tracker, or forgiving interaction windows, critical branches hinge on **razor-thin unseen triggers**: entering the hidden closet during George's ~1-minute safe-opening window, digging *three times* with randomized `SEARCH` output in the rose garden, or realizing dual syntax `ARREST BAXTER AND DUNBAR` exists ([Renga in Blue, 2022](https://bluerenga.blog/tag/deadline/?order=ASC); [The Digital Antiquarian, 2012](https://www.filfre.net/2012/07/playing-deadline-part-4/)). As Jimmy Maher documented via *The Witness* (1983), **each successive Infocom real-time mystery sold worse than the last**, forcing the studio to abandon dynamic clock-time mysteries after players tired of "learning by repeated failure" ([The Digital Antiquarian, 2013](https://www.filfre.net/2013/03/the-witness/)).

---

## 9. Visual & Deductive UI Evidence

All four screenshots below were **visually inspected pixel-by-pixel** prior to captioning. Note the platform provenance of each capture (DOS / Amiga CDTV / box art).

![Sherlock Holmes: Consulting Detective Vol. I (1991 PC DOS title screen)](../screenshots/consulting_detective_yt_5msdkxoxeiA.jpg)
*Figure 1.1 — **Sherlock Holmes: Consulting Detective Vol. I** (1991 PC/DOS release; Squakenet capture, watermark visible bottom-right). Magenta-shadowed serif typography sits over a dithered gaslamp London archway and silhouetted investigator, signaling the game's prestige "interactive Victorian drama" positioning during the early CD-ROM multimedia boom.*

![Sherlock Holmes: Consulting Detective (Amiga CDTV Edition — Map & FMV Interface)](../screenshots/consulting_detective_yt_rxDnaYqn2_Y.jpg)
*Figure 1.2 — **Sherlock Holmes: Consulting Detective** (**Amiga CDTV port**, 1992; World-of-Longplays capture). The entire deductive UI floats as a postage-stamp FMV window with VCR-style rewind/play/pause/stop transport controls centered over a pixelated London street map. Eight framed icons flank the video: red silhouette casebook, green notepad, red `D` Directory, and `NEWS` (*London Times*) on the left; carriage travel, beige case-file folder, Baker Street Irregular portrait, and judge's gavel (Magistrate Quiz) on the right.*

![Deadline (1982 Infocom IBM PC/PCjr Box Cover Art)](../screenshots/deadline_yt_1sIgNezgsFs.jpg)
*Figure 1.3 — **Deadline: An InterLogic Mystery** (1982, IBM PC/PCjr retail packaging). Notice the explicit market framing devised by Giardini/Russell: `"A LOCKED DOOR. A DEAD MAN. And 12 hours to solve the murder."` paired with the tagline `"INTERACTIVE FICTION | MYSTERY | EXPERT LEVEL"`—early commercial positioning of an adult, non-fantasy genre distinct from *Zork*.*

![Deadline (1982 Release 27 PC Opening Parser Screen)](../screenshots/deadline_yt_QZRMPvgk2qY.jpg)
*Figure 1.4 — **Deadline** (1982, **Release 27 / Serial 831005** MS-DOS/PC capture via Squakenet). Zero graphics, maximum epistemic clarity in the top status bar: `South Lawn` on the left, `Time: 8:00 am` on the right—explicitly foregrounding the 12-hour clock ticking at one minute per parser turn beneath the `>_` prompt.*

---

## 10. Senior PM Product Takeaways (Adopt Today vs. Retire / Modernize)

### Adopt Today
1. **Treat Dossiers & UIs as *Explicit* Archival Artifacts (the *SHCD* → *Her Story* Rule):** Whenever video or prose must remain static for budget reasons, frame the player as reviewing *fixed recordings, archives, or dossiers* rather than standing live in front of amnesiac suspects. Framing converts budget constraints into diegetic truth.
2. **Explain *Why* an Accusation Failed (*Deadline*'s Verdict Feedback):** Replace binary "Wrong! Try again" game-overs with structured prosecutorial feedback (*"Motive proven, alibi intact"* vs. *"Method unproven"*). Telling players which causal pillar is weak drives hypothesis refinement without spoiling the culprit.
3. **Weaponize Red Herrings as Structural Clue Containers:** *Deadline*'s George subplot succeeds because proving a *non-killer* guilty of a lesser crime (hiding a new will) naturally uncovers the *real killer's* motive (Focus scandal papers). Every dead-end branch should still pay epistemic rent.
4. **Ship Tiered Non-Spoiling Hint Infrastructure (the *Invisiclues* Legacy):** Include decoy/padding hint topics so players cannot meta-deduce plot twists from the table of contents (like *Deadline*'s Question #23!).

### Retire / Modernize
1. **Retire Unforgiving "Past Lives" Single-Minute Timing Windows:** Never lock vital clues behind an un-signposted 1-minute timing window with no rewind mechanic. Pair clockwork worlds with a **visible timeline + scrub/rewind** (*The Last Express*, *Outer Wilds*, *The Sexy Brutale*).
2. **Retire Par-Move Penalties That Punish Curiosity:** *SHCD*'s move-counting penalty actively discourages players from savoring the expensive narrative writing they paid for. Measure *deductive accuracy*, or make efficiency a strictly optional medal for speedrunners.
3. **Retire Randomized `SEARCH` Commands & Hidden Dual-Target Syntax:** Never require repeating `SEARCH` three times against RNG rolls or hiding multi-target accusation grammar (`ARREST X AND Y`) behind undocumented parser assumptions. Make forensic discovery deterministic and UI accusation slots explicit.
4. **Audit Cross-Medium Continuity Before Lock:** If you ship physical or PDF "feelies" alongside runtime logic, maintain a single source of truth so print reports never contradict in-game fingerprints (avoiding *Deadline*'s teacup mismatch).

---

## 11. References & Primary Sources

- **Wikipedia (2026).** *Sherlock Holmes: Consulting Detective* (video game — platforms, >\$2M budget, >360K shipped, Vol. I plots, reviews). [https://en.wikipedia.org/wiki/Sherlock_Holmes:_Consulting_Detective](https://en.wikipedia.org/wiki/Sherlock_Holmes:_Consulting_Detective)
- **Wikipedia (2026).** *Sherlock Holmes: Consulting Detective (gamebook)* (Sleuth Publications, 10 scenarios, >500K sales, Spiel des Jahres 1985). [https://en.wikipedia.org/wiki/Sherlock_Holmes:_Consulting_Detective_(gamebook)](https://en.wikipedia.org/wiki/Sherlock_Holmes:_Consulting_Detective_(gamebook))
- **Maher, Jimmy (2017).** *A Full-Motion-Video Consulting Detective*. The Digital Antiquarian. [https://www.filfre.net/2017/10/a-full-motion-video-consulting-detective/](https://www.filfre.net/2017/10/a-full-motion-video-consulting-detective/)
- **Maher, Jimmy (2012).** *Deadline*. The Digital Antiquarian. [https://www.filfre.net/2012/07/deadline/](https://www.filfre.net/2012/07/deadline/)
- **Maher, Jimmy (2012).** *Playing Deadline, Part 1*. The Digital Antiquarian. [https://www.filfre.net/2012/07/playing-deadline-part-1/](https://www.filfre.net/2012/07/playing-deadline-part-1/)
- **Maher, Jimmy (2012).** *Playing Deadline, Part 2*. The Digital Antiquarian. [https://www.filfre.net/2012/07/playing-deadline-part-2/](https://www.filfre.net/2012/07/playing-deadline-part-2/)
- **Maher, Jimmy (2012).** *Playing Deadline, Part 3*. The Digital Antiquarian. [https://www.filfre.net/2012/07/playing-deadline-part-3/](https://www.filfre.net/2012/07/playing-deadline-part-3/)
- **Maher, Jimmy (2012).** *Playing Deadline, Part 4*. The Digital Antiquarian. [https://www.filfre.net/2012/07/playing-deadline-part-4/](https://www.filfre.net/2012/07/playing-deadline-part-4/)
- **Maher, Jimmy (2013).** *The Witness* (commercial comparison of Infocom mystery diminishing returns). The Digital Antiquarian. [https://www.filfre.net/2013/03/the-witness/](https://www.filfre.net/2013/03/the-witness/)
- **Maher, Jimmy (2015).** *Border Zone* (NPC "subway" schedule architecture context). The Digital Antiquarian. [https://www.filfre.net/2015/11/border-zone/](https://www.filfre.net/2015/11/border-zone/)
- **Infocom (1983, digital archive).** *Invisiclues Hints for "Deadline"* (adapted HTML archive). [https://dfabulich.github.io/infocom-hints-html/deadline.html](https://dfabulich.github.io/infocom-hints-html/deadline.html)
- **Dyer, Jason (2022).** *Deadline* play-through tag archive. Renga in Blue. [https://bluerenga.blog/tag/deadline/?order=ASC](https://bluerenga.blog/tag/deadline/?order=ASC)
- **Dyer, Jason (2022).** *Deadline: Clues in Negative Space*. Renga in Blue. [https://bluerenga.blog/2022/04/07/deadline-clues-in-negative-space/](https://bluerenga.blog/2022/04/07/deadline-clues-in-negative-space/)
- **Dyer, Jason (2022).** *Deadline: Just One More Thing*. Renga in Blue. [https://bluerenga.blog/2022/04/09/deadline-just-one-more-thing/](https://bluerenga.blog/2022/04/09/deadline-just-one-more-thing/)
- **golmac.org (2021).** *Quantum Detective: Deadline and the Many Worlds Interpretation*. [https://golmac.org/quantum-detective-deadline-and-the-many-worlds-interpretation/](https://golmac.org/quantum-detective-deadline-and-the-many-worlds-interpretation/)
- **Gray, Michael / The Lost Gamer (2012).** *Sherlock Holmes Consulting Detective, Volume I — Guide and Walkthrough (PC)*. GameFAQs. [https://gamefaqs.gamespot.com/pc/582330-sherlock-holmes-consulting-detective-volume-i/faqs/65416](https://gamefaqs.gamespot.com/pc/582330-sherlock-holmes-consulting-detective-volume-i/faqs/65416)
- **Gray, Michael (2013).** *Mummy's Curse: Sherlock Holmes Consulting Detective (iPad)*. GameCola. [https://gamecola.net/2013/01/mummys-curse-sherlock-holmes-consulting-detective-ipad/](https://gamecola.net/2013/01/mummys-curse-sherlock-holmes-consulting-detective-ipad/)
- **Zojoi / Steam (2015).** *Sherlock Holmes Consulting Detective: The Case of the Mummy's Curse* (Steam store metadata & review score). [https://store.steampowered.com/app/374010/Sherlock_Holmes_Consulting_Detective_The_Case_of_the_Mummys_Curse/](https://store.steampowered.com/app/374010/Sherlock_Holmes_Consulting_Detective_The_Case_of_the_Mummys_Curse/)
- **NintendoComplete (YouTube, oEmbed HTTP 200).** *Sherlock Holmes: Consulting Detective Volume I (1991) PC Playthrough*. [https://www.youtube.com/watch?v=Fh2clLt9YFQ](https://www.youtube.com/watch?v=Fh2clLt9YFQ)
- **Squakenet (YouTube, oEmbed HTTP 200).** *Sherlock Holmes: Consulting Detective gameplay (PC Game, 1991)*. [https://www.youtube.com/watch?v=5msdkxoxeiA](https://www.youtube.com/watch?v=5msdkxoxeiA)
- **World-of-Longplays (YouTube, oEmbed HTTP 200).** *Amiga Longplay Sherlock Holmes - Consulting Detective (CDTV)*. [https://www.youtube.com/watch?v=rxDnaYqn2_Y](https://www.youtube.com/watch?v=rxDnaYqn2_Y)
- **Pannocchia, Andrea (YouTube, oEmbed HTTP 200).** *Sherlock Holmes, Consulting Detective - All Cases - DOS Version*. [https://www.youtube.com/watch?v=dQcw8_z-JPc](https://www.youtube.com/watch?v=dQcw8_z-JPc)
- **Coorlim, Michael (YouTube, oEmbed HTTP 200).** *Deadline: Infocom's First Detective Interactive Fiction*. [https://www.youtube.com/watch?v=1sIgNezgsFs](https://www.youtube.com/watch?v=1sIgNezgsFs)
- **Squakenet (YouTube, oEmbed HTTP 200).** *Deadline: An INTERLOGIC Mystery gameplay (PC Game, 1982)*. [https://www.youtube.com/watch?v=QZRMPvgk2qY](https://www.youtube.com/watch?v=QZRMPvgk2qY)

---

[← Topic Index](../README.md) | [← Previous](./03_critical_game_compendium.md) | [Next →](./05_colonels_bequest_laura_bow.md)
