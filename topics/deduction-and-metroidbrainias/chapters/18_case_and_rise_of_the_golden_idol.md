[← Topic Index](../README.md) | [← Previous](./17_tunic.md) | [Next →](./19_chants_of_sennaar.md)

# Case Study 15: The Case of the Golden Idol (2022) & The Rise of the Golden Idol (2024)

> **Thesis Statement:** If *Return of the Obra Dinn* solved the modern deduction problem by locking identities inside a three-at-a-time maritime ledger, Latvia's Color Gray Games perfected the **portable, repeatable deduction engine**: extracting discrete **word tokens** from frozen tableaux and slotting them into **Mad-Libs Cloze scrolls** guarded by **two-or-fewer-errors near-miss feedback**. Across two eras—an 18th-century pixel-art tragedy (*Case*, 2022) and a 1970s hand-painted corporate conspiracy (*Rise*, 2024)—the studio demonstrated both the extraordinary scalability and the subtle UI/anti-brute-force pitfalls of Cloze-based mystery design.

---

## 1. Metadata & Critical Dossier Table

| Field | *The Case of the Golden Idol* (2022) | *The Rise of the Golden Idol* (2024) |
| :--- | :--- | :--- |
| **Developer** | Color Gray Games (Latvia; founded 2021 by brothers Andrejs Kļaviņš — code/design, and Ernests Kļaviņš — art/design) ([Wikipedia — Case, 2026](https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol)) | Color Gray Games (expanded team led by Andrejs & Ernests Kļaviņš) ([Wikipedia — Rise, 2026](https://en.wikipedia.org/wiki/The_Rise_of_the_Golden_Idol); [Official Site, 2024](https://www.thegoldenidol.com/the-rise-of-the-golden-idol/)) |
| **Publisher** | Playstack (also publisher of *Balatro* and *Mortal Shell*; stake later valued at £112.4M / ~\$150.87M for 84.5% via TruFin/VantageCo) ([Game World Observer, 2024](https://gameworldobserver.com/2024/02/28/balatro-profitable-1-hour-gross-revenue-over-1-million); [Playstack, 2025](https://www.playstack.com/news/mortalshell2-announcement/)) | Playstack ([Saving Content, 2024](https://www.savingcontent.com/2024/11/12/sequel-to-the-case-of-the-golden-idol-with-the-rise-of-the-golden-idol-is-out-now/)) |
| **Composer / Audio** | Kyle Misko (18th-century orchestral/ambient blend; regional percussion for DLCs) ([Wikipedia — Case, 2026](https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol)) | Kyle Misko & Paul Alexander (1970s funk/synth/conspiracy textures) ([Official Site, 2024](https://www.thegoldenidol.com/the-rise-of-the-golden-idol/)) |
| **Release Dates** | **Demo:** Aug 25, 2022 · **PC/macOS:** Oct 13, 2022 · **Switch:** May 25, 2023 · **iOS/Android (Netflix Games):** Jun 11, 2024 · **Xbox One/XSX:** Jul 8, 2024 · **PS4/PS5:** Jul 29, 2024 · ***Redux* free update:** Oct 10, 2024 ([Wikipedia — Case, 2026](https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol); [Eurogamer — Redux, 2024](https://www.eurogamer.net/the-case-of-the-golden-idol-redux-announced-free-update-for-existing-owners)) | **Announced:** TGA Dec 2023 · **Demo:** Jun 9, 2024 (expanded Oct 10, 2024) · **PC/macOS/PS4/PS5/Xbox One/XSX:** Nov 12, 2024 · **Switch:** Nov 13/14, 2024 · **Android (Netflix):** Nov 15, 2024 · **iOS (Netflix):** Nov 19, 2024 ([Wikipedia — Case, 2026](https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol); [Nintendo Life, 2024](https://www.nintendolife.com/companies/playstack); [Saving Content, 2024](https://www.savingcontent.com/2024/11/12/sequel-to-the-case-of-the-golden-idol-with-the-rise-of-the-golden-idol-is-out-now/)) |
| **Engine / Art Style** | Launch: **Godot** + Aseprite grotesque 18th-century pixel art · ***Redux* (Oct 2024):** Ported from **Godot to Unity** for UI, Steam Deck, localization & mobile parity ([Wikipedia — Case, 2026](https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol)) | **Hand-painted 1970s satirical illustration** (full break from pixel art); windowed OS-style Cloze overlays over live tableaux ([RPGFan, 2024](https://www.rpgfan.com/review/the-rise-of-the-golden-idol/); [But Why Tho?, 2024](https://butwhytho.net/2024/11/the-rise-of-the-golden-idol-pc-review/)) |
| **Pricing** | Base \$17.99 MSRP historically (regularly bundled with *Rise* and DLCs) ([Steam — Case, 2026](https://store.steampowered.com/app/1677770/The_Case_of_the_Golden_Idol/)) | Base **\$19.99 USD** · Individual DLCs **\$5.99 USD** · *Detective's Pass* **\$17.99 USD** ([Saving Content, 2024](https://www.savingcontent.com/2024/11/12/sequel-to-the-case-of-the-golden-idol-with-the-rise-of-the-golden-idol-is-out-now/)) |
| **Scenario Scope** | **11 core cases + 1 Epilogue = 12 base** + **6 DLC cases** (*The Spider of Lanka*, May 4, 2023; *The Lemurian Vampire*, Aug 31, 2023) = **18 total** ([Fandom — Case, 2026](https://the-case-of-the-golden-idol.fandom.com/wiki/The_Case_of_the_Golden_Idol)) | **20 base scenarios** (Prologue + Chapters 1–5 + Finale) + **17 DLC scenarios** across 4 *Golden Idol Investigations* packs (2025) = **37 total** ([Fandom — Rise, 2026](https://the-case-of-the-golden-idol.fandom.com/wiki/The_Rise_of_the_Golden_Idol); [Bonus Action, 2024](https://bonus-action.com/guides/the-rise-of-the-golden-idol-walkthrough/)) |
| **Critical Aggregate** | **Metacritic:** PC 84/100, Switch 93/100 · *The Guardian* 5/5, *PC Gamer* 89% (Best Story 2022), *Eurogamer* Recommended · Won **IGF 2023 Excellence in Design** ([Wikipedia — Case, 2026](https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol); [Eurogamer — Switch, 2023](https://www.eurogamer.net/acclaimed-puzzler-the-case-of-the-golden-idol-coming-to-nintendo-switch)) | **Metacritic:** ~85/100 · *GameSpot* 90/100, *PC Gamer* 87/100, *Eurogamer* 80/100, *RPGFan* & *But Why Tho?* praised heavily ([RPGFan, 2024](https://www.rpgfan.com/review/the-rise-of-the-golden-idol/); [But Why Tho?, 2024](https://butwhytho.net/2024/11/the-rise-of-the-golden-idol-pc-review/); [Thinky Games, 2024](https://thinkygames.com/games/the-rise-of-the-golden-idol/)) |
| **Steam Performance** | **Overwhelmingly Positive:** ~98% across ~11.3K reviews ([Steam — Case, 2026](https://store.steampowered.com/app/1677770/The_Case_of_the_Golden_Idol/); [SteamDB — Case, 2026](https://steamdb.info/app/1677770/charts/)) | **Very / Overwhelmingly Positive:** ~94–95% across ~2,588+ English / 3,522+ total reviews ([Steam — Rise, 2026](https://store.steampowered.com/app/2716400/The_Rise_of_the_Golden_Idol/); [SteamDB — Rise, 2026](https://steamdb.info/app/2716400/)) |
| **Commercial Notes** | *No official unit total disclosed by Playstack.* **Third-Party Estimate:** Gamalytic estimates ~378.6K Steam copies / ~\$4.5M gross (PlayTracker ~468.2K owners) ([Gamalytic — Case, 2026](https://gamalytic.com/game/1677770)). Playstack explicitly cites *Golden Idol* alongside *Balatro* and *Abiotic Factor* as foundational premium-indie successes ([Playstack, 2025](https://www.playstack.com/news/mortalshell2-announcement/)). | *No official unit total disclosed.* **Third-Party Estimate:** Early Gamalytic snapshot reported ~137K+ copies / ~\$2.2M gross on Steam prior to 2025 DLC wave, excluding PlayStation, Xbox, Switch, and Netflix Games licensing. (*Case* also returned to paid App Store / Google Play listings in early 2026 after initial Netflix exclusivity window.) ([Steam News — Mobile, 2026](https://store.steampowered.com/news/app/2716400/view/515234183000358939)) |

---

## 2. Walkthrough Video & Re-Read Primary Source Corpus

### Verified Walkthrough Video Corpus

| Role | Creator | Title | Verified URL |
| :--- | :--- | :--- | :--- |
| Speedrun / Complete *Case* | Maka91Productions | *The Case of the Golden Idol - 100% Full Game Walkthrough - 1000 Gamerscore in 30 Minutes (Game Pass)* | [youtube.com/watch?v=oX3EExoh9nI](https://www.youtube.com/watch?v=oX3EExoh9nI) |
| Full *Case* No Commentary | Chocoholie | *The Case Of The Golden Idol 100% Full Gameplay Walkthrough + All Achievements (No Commentary)* | [youtube.com/watch?v=3BoawzumZYQ](https://www.youtube.com/watch?v=3BoawzumZYQ) |
| Alternate *Case* Longplay | Allbyone'slonesome | *The Case of the Golden Idol : Full Walkthrough (No Commentary)* | [youtube.com/watch?v=rQi9TyuVyvQ](https://www.youtube.com/watch?v=rQi9TyuVyvQ) |
| *Case* Achievement Guide | CarbonCarl | *The Case Of The Golden Idol - 100% Achievement Guide & Walkthrough! Full Completion!* | [youtube.com/watch?v=WbsneU8DVPw](https://www.youtube.com/watch?v=WbsneU8DVPw) |
| *Case* + Both DLCs | PsyOn Gamer | *The Case of the Golden Idol + Spider of Lanka + Lemurian Vampire | 100% Walkkthrough | No Commentary* | [youtube.com/watch?v=c8ZBb-5lMuw](https://www.youtube.com/watch?v=c8ZBb-5lMuw) |
| Full *Rise* Solutions | Adventure Vault | *The Rise of the Golden Idol | Gameplay Walkthrough - Full Game - All Solutions | No Commentary* | [youtube.com/watch?v=DxlvPny1D8U](https://www.youtube.com/watch?v=DxlvPny1D8U) |
| *Rise* DLC 1 Guide | UntilTammaro | *The Rise of The Golden Idol Sins of New Wells DLC Walkthrough Solutions | ALL Achievements Guide* | [youtube.com/watch?v=0B9Zs5coIl8](https://www.youtube.com/watch?v=0B9Zs5coIl8) |

### Primary Textual & Data References

- **Encyclopedic, Official & Store Records:** Wikipedia ([Wikipedia — Case, 2026](https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol)), Official Site ([Official Site, 2024](https://www.thegoldenidol.com/the-rise-of-the-golden-idol/)), Steam pages & news hubs ([Steam — Case, 2026](https://store.steampowered.com/app/1677770/The_Case_of_the_Golden_Idol/); [Steam — Rise, 2026](https://store.steampowered.com/app/2716400/The_Rise_of_the_Golden_Idol/); [Steam News — Mobile, 2026](https://store.steampowered.com/news/app/2716400/view/515234183000358939); [SteamDB — Case, 2026](https://steamdb.info/app/1677770/charts/); [SteamDB — Rise, 2026](https://steamdb.info/app/2716400/); [Gamalytic — Case, 2026](https://gamalytic.com/game/1677770)).
- **Scenario & Walkthrough Archives:** Fandom wikis enumerating every base and DLC title (*note:* prose on the *Case* wiki erroneously states "nineteen," whereas its enumerated table—matching store copy—sums to 12 base + 6 DLC = **18** scenarios) ([Fandom — Case, 2026](https://the-case-of-the-golden-idol.fandom.com/wiki/The_Case_of_the_Golden_Idol); [Fandom — Rise, 2026](https://the-case-of-the-golden-idol.fandom.com/wiki/The_Rise_of_the_Golden_Idol)); StrategyWiki Case 3 walkthrough ([StrategyWiki, 2023](https://strategywiki.org/wiki/The_Case_of_the_Golden_Idol/The_Dramatic_Departure_of_an_Outsider)); Steam full-explanation guide ([Steam Guide, 2023](https://steamcommunity.com/sharedfiles/filedetails/?id=3100279123)); Bonus Action *Rise* walkthrough ([Bonus Action, 2024](https://bonus-action.com/guides/the-rise-of-the-golden-idol-walkthrough/)).
- **Critical Reviews, UX Analysis & Industry Context:** *Eurogamer* Switch announcement and *Redux* coverage ([Eurogamer — Switch, 2023](https://www.eurogamer.net/acclaimed-puzzler-the-case-of-the-golden-idol-coming-to-nintendo-switch); [Eurogamer — Redux, 2024](https://www.eurogamer.net/the-case-of-the-golden-idol-redux-announced-free-update-for-existing-owners)), *RPGFan*, *But Why Tho?*, *Bullet Haven*, and *Thinky Games* reviews of *Rise* ([RPGFan, 2024](https://www.rpgfan.com/review/the-rise-of-the-golden-idol/); [But Why Tho?, 2024](https://butwhytho.net/2024/11/the-rise-of-the-golden-idol-pc-review/); [Bullet Haven, 2024](https://bullethaven.com/review/the-rise-of-the-golden-idol); [Thinky Games, 2024](https://thinkygames.com/games/the-rise-of-the-golden-idol/)), Adrian Hon's *Spider of Lanka* design critique ([Adrian Hon, 2023](https://adrianhon.substack.com/p/golden-idol-mysteries-the-spider)), Playstack corporate disclosures ([Playstack, 2025](https://www.playstack.com/news/mortalshell2-announcement/); [Game World Observer, 2024](https://gameworldobserver.com/2024/02/28/balatro-profitable-1-hour-gross-revenue-over-1-million)), and TV Tropes Cloze-feedback mechanics reference ([TV Tropes, 2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/TheCaseOfTheGoldenIdol)).

---

## 3. Macro-Structure / Campaign Topology & Mermaid Diagram

Both games elevate standalone "locked-room whodunits" into **multi-decade conspiracies** by having the *same* recurring characters, bloodlines, and supernatural artifact—the **Golden Idol**—pass violently from hand to hand across chapters. Rather than resetting state each scenario, solving Case 11 or Chapter 5 demands recalling motifs, aliases, and laws established ten cases earlier (for instance, recognizing that *Case*'s de-aged cult leader **Lazarus Herst** is actually **Edmund Cloudsley**, introduced decades earlier as a meek younger brother; or realizing *Rise*'s corporate acronym **I.D.O.L.** stands for **"Information-Dispatching Optical Lens"**) ([Fandom — Case, 2026](https://the-case-of-the-golden-idol.fandom.com/wiki/The_Case_of_the_Golden_Idol); [TV Tropes, 2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/TheCaseOfTheGoldenIdol)).

```mermaid
flowchart LR
    subgraph Case18 ["Case (1742-1790s: 12 Base + 6 DLC)"]
        C_DLC["Prequel DLCs: Spider of Lanka (3) + Lemurian Vampire (3)"] --> C1["Ch.1: Cloudsley Estate (Cases 1-3)"]
        C1 --> C2["Ch.2: Cursed Inheritance (Cases 4-6)"]
        C2 --> C3["Ch.3: The Ascent / Brotherhood (Cases 7-9)"]
        C3 --> C4["Ch.4: The New Order (Cases 10-11)"]
        C4 --> CE["Epilogue (Case 12): Edmund Cloudsley = Lazarus Herst"]
    end
    subgraph Rise70s ["Rise (1970s: 20 Base + 17 DLC)"]
        RP["Prologue: Constriction (1)"] --> R1["Ch.1 The Curse (3) -> Full Story"]
        R1 --> R2["Ch.2 The Pursuit (4) -> Full Story"]
        R2 --> R3["Ch.3 The Machine (3) -> Full Story"]
        R3 --> R4["Ch.4 The Trials (4) -> Full Story"]
        R4 --> R5["Ch.5 The Pinnacle (4) -> Full Story"]
        R5 --> RF["Finale: Final Clash (1)"]
        RF --> RD["4 DLC Packs (2025): 17 Scenarios"]
    end
    CE -. "200-Year Continuity Leap (Idol -> OPIG Tech)" .-> RP
```

### Complete Scenario Inventory — *The Case of the Golden Idol* (18 Total)

| Chapter / Pack | Scenarios (Exact Verified Titles) | Narrative Anchor |
| :--- | :--- | :--- |
| **Ch.1: Complications in the Family** | 1. *An Abrupt Termination of Contract* (1742) · 2. *The Untimely Passing of a Rural Gentleman* · 3. *The Dramatic Departure of an Outsider* | Albert Cloudsley steals the Idol from Oberon Geller; Sebastian Cloudsley inherits estate; outsider burns in courtyard ([StrategyWiki, 2023](https://strategywiki.org/wiki/The_Case_of_the_Golden_Idol/The_Dramatic_Departure_of_an_Outsider)) |
| **Ch.2: The Cursed Inheritance** | 4. *The Murder at the Little Mermaid* (Sep 10, 1786) · 5. *The Intoxicating Dinner Party* (Apr 8, 1788) · 6. *The Explosive Events in the Forest Cabin* | Tavern theft, Cloudsley manor poisonings (`"E C"` handkerchief clue), forest cabin detonation |
| **Ch.3: The Ascent** | 7. *The Strange Practices of a Secretive Society* · 8. *The Crowning Celebration by the Lighthouse* · 9. *The Interrupted Weekend at the Doctor's Salon* | Brotherhood of the Masks ritual, lighthouse assassination, Idol matter-transfer experiments |
| **Ch.4: The New Order** | 10. *The Triumph of Order* · 11. *The Slight Delay in the Peaceful March to the King's Castle* | Lazarus Herst's fascist Order rises via Idol taxation/aging power |
| **Epilogue** | 12. *The Grand Vision of a Better World* | Unlocks **previous-case callback drawer**; reveals Lazarus Herst's true identity ([TV Tropes, 2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/TheCaseOfTheGoldenIdol)) |
| **DLC 1: *The Spider of Lanka*** (May 2023) | 13. *The Overly Enthusiastic Card Game Tournament in the Yellow Lily* · 14. *The Unfortunate Accident at the Raja's Court* · 15. *In the Web of the Spider* | Prequel tracing Idol politics in the Kingdom of Lanka ([Adrian Hon, 2023](https://adrianhon.substack.com/p/golden-idol-mysteries-the-spider)) |
| **DLC 2: *The Lemurian Vampire*** (Aug 2023) | 16. *The Enigmatic Expiration in a Harmonious Island Commune* · 17. *The Lemurian Vampire Strikes!* · 18. *The Less than Amicable Departure of Two Explorers* | Origin myth on Lemurian island & Albert Cloudsley's expedition |

### Complete Scenario Inventory — *The Rise of the Golden Idol* (37 Total)

| Chapter / Pack | Scenarios (Count & Verified Titles) | Structural Innovation |
| :--- | :--- | :--- |
| **Prologue** | *Constriction* (1) | Asylum/hotel ambush onboarding windowed Cloze UI |
| **Ch.1: The Curse** | *Academic Impact*, *Under Construction*, *Newsflash* (3) | First **Chapter Capstone (`The Full Story`)** synthesis board |
| **Ch.2: The Pursuit** | *Garden Retreat*, *Behind Bars*, *Blockbuster Release*, *Going Once!* (4) | Multi-location timeline linking Echo Secunda & prison break |
| **Ch.3: The Machine** | *Ignition*, *Protest Movement*, *The Procedure* (3) | Anti-OPIG commune protests; mind/memory extraction tech |
| **Ch.4: The Trials** | *Feathered Frenzy*, *Backstage Drama*, *Speildance*, *Complex* (4 — note: Fandom merges the latter two as *Speildance Complex*; Bonus Action splits them as 4) ([Bonus Action, 2024](https://bonus-action.com/guides/the-rise-of-the-golden-idol-walkthrough/); [Fandom — Rise, 2026](https://the-case-of-the-golden-idol.fandom.com/wiki/The_Rise_of_the_Golden_Idol)) | Television broadcast & industrial testing conspiracy |
| **Ch.5: The Pinnacle** | *Beach Trip*, *Boardroom Brawl*, *Ancient Artifacts*, *Steelside Warehouse* (4) | Corporate boardroom coup, memory-swap showdown |
| **Finale** | *Final Clash* (1) | Grand meta-resolution tying all 20 base scenes together |
| **DLC 1: *The Sins of New Wells*** (Mar 4, 2025) | *Following Orders*, *Trouble Unleashed*, *The Raid*, *Unravelling* (4) | Detective Roy Samson noir arc ([UntilTammaro, 2025](https://www.youtube.com/watch?v=0B9Zs5coIl8)) |
| **DLC 2: *The Lemurian Phoenix*** (May 13, 2025) | *Royal Blood*, *Eternity's End*, *Ascension*, *Revelation*, *Blaze of Glory* (5) | Historical deep-time Lemuria sequel arc |
| **DLC 3: *The Age of Restraint*** (Jul 15, 2025) | *Fruits of Disobedience*, *Court of the Sentinels*, *The Sentience Gambit*, *Consequences* (4) | Late-timeline society & sentinel law arc |
| **DLC 4: *The Curse of the Last Reaper*** (Sep 23, 2025) | *Last Orders*, *Broadside Betrayal*, *Sickness and Health*, *Whishbloom* (4) | Final 2025 *Golden Idol Investigations* pack |

---

## 4. Spatial / Environment Atlas & Readability Analysis

Unlike 3D detective sandboxes, both *Golden Idol* games employ **dioramic, single-frame-per-room frozen tableaux** animated with micro-loops (flickering flames, trembling victims, drifting smoke, bobbing lamps). That constraint is a massive **affordance superpower**: there is zero empty corridor walking, zero camera nausea, and **100% clue density per square inch**.

- **18th-Century Pixel Grotesque (*Case*, 2022):** Inspired directly by Sierra/LucasArts 1990s adventures (*The Secret of Monkey Island*), Ernests Kļaviņš's Aseprite art exaggerates chins, crooked noses, bloodshot eyes, and gaudy powdered wigs. That grotesque caricature performs a crucial forensic role: **facial recognition across decades**. You never confuse a bulbous-nosed steward with a gaunt aristocrat, even in tiny multi-room group scenes ([Wikipedia — Case, 2026](https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol)).
- **1970s Hand-Painted Satire (*Rise*, 2024):** Moving to painterly vector/brushwork illustrations alienated a slice of pixel-art purists on reveal, yet drastically increased **high-resolution text, signage, newspaper, and document readability** across 4K monitors, Steam Deck, and Netflix phone screens—vital for *Rise*'s larger multi-zone protests, television studios, and warehouses ([RPGFan, 2024](https://www.rpgfan.com/review/the-rise-of-the-golden-idol/); [But Why Tho?, 2024](https://butwhytho.net/2024/11/the-rise-of-the-golden-idol-pc-review/)).
- **Anti-Pixel-Hunting Contract:** Both titles intentionally eliminate classic adventure-game pixel hunting. In *Case*, golden floating stars mark every clickable node and turn **red** once fully inspected ([TV Tropes, 2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/TheCaseOfTheGoldenIdol)); in *Rise*, the bottom bar explicitly counts **exact discovery progress** (`words 18 / 42` and `spots 15 / 36`) and lets players sweep rooms briskly before opening deduction windows ([But Why Tho?, 2024](https://butwhytho.net/2024/11/the-rise-of-the-golden-idol-pc-review/)).

---

## 5. Cast / Entity Roster & Behavior / System Ledger

Neither title uses branching dialogue trees or live witnesses. Every "character" is a **simultaneous suspect, alibi, and inventory container**—clicking a figure zooms into a portrait, their one frozen exclamation, and their **pocket belongings** (keys, monogrammed handkerchiefs, torn checks, business cards, IDs).

| Structural Archetype | *Case* Exemplar (18th c.) | *Rise* Exemplar (1970s) | Forensic Function |
| :--- | :--- | :--- | :--- |
| **Idol Obsessive / Mastermind** | Edmund Cloudsley / Lazarus Herst | Echo Secunda / Tesa Nevari | Drives multi-chapter continuity; assumes aliases/disguises forcing cross-case recall |
| **Institutional Foil** | The Brotherhood of the Masks & The Order | OPIG Corporation & Harmonist Protestors | Provides overlapping rules, color codes, seating charts, and hierarchy boards |
| **Unreliable / Panicked Witness** | `"It's poison! Nobody touch anything!"` speaker (*Case 5*) | Commune protestors debating `"Penny"` & `"Andi"` (*Protest Movement*) | Supplies partial truths + misdirection (`"recruiting the suits?"`) whose literal meaning only resolves via physical evidence |
| **The Artifact Itself** | The **Golden Idol** (transfers age/matter/energy) | **I.D.O.L.** optical lens & commercialized relics | Establishes supernatural **"fair-play fantasy physics"** whose exact rules become puzzle constraints in late scenarios |
| **Diegetic Verification UI** | Full-screen **Thinking** parchment scroll | Floating, draggable **OS-style windows** (`Words`, `Names`, `Hierarchy`, `Events`, `Story I`) | Separates observation from synthesis—*Case* maximizes focus; *Rise* minimizes context-switching back and forth ([RPGFan, 2024](https://www.rpgfan.com/review/the-rise-of-the-golden-idol/)) |

---

## 6. Mechanical / Puzzle / Encounter Taxonomy & Quantitative Breakdown

Color Gray Games solved the classic adventure-game parser trap (**"I know who did it, I just can't guess the verb"**) through **Constrained Lexical Cloze Synthesis**.

| Mechanic Component | *Case* Implementation (2022 + *Redux* 2024) | *Rise* Evolution (2024) | Design Trade-Off |
| :--- | :--- | :--- | :--- |
| **Token Extraction** | Click highlighted words in dialogue/letters to manually harvest into bottom tray | **Automatic keyword collection** on clicking/inspecting items & quotes | Eliminates tedious word-clicking churn in *Rise*, though removes subtle "which word matters?" micro-agency |
| **Color-Coded Syntax** | Color-coded slots/tokens: proper nouns/names vs. olive-brown nouns vs. teal verbs ([TV Tropes, 2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/TheCaseOfTheGoldenIdol)) | Red (names/proper nouns), olive (nouns/items), teal (verbs), slate/grey (places/descriptors) | Prevents frustrating grammatical mismatches (`verb` in a `noun` slot) without spoiling semantics |
| **Panel Architecture** | 1 primary *Scroll* + 1–3 secondary *Identity / Seating / Order* sub-panels | Modular multi-tabbed windows (*Words*, *Names*, *Hierarchy*, *Events*, *Story I*) + **Chapter Capstone** board | Sub-panels scaffold cognitive load cleanly from factual who's-who up to causal reconstruction |
| **Near-Miss Verification** | Submit full panel → lock if 100%, or warn **"two or fewer slots are incorrect"** (yellow state) ([TV Tropes, 2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/TheCaseOfTheGoldenIdol)) | Retains `"two or fewer mistakes"` message **without identifying which specific slots** failed ([RPGFan, 2024](https://www.rpgfan.com/review/the-rise-of-the-golden-idol/)) | Reduces catastrophic blank-slate resets—but creates a **trial-and-error loophole** whenever `<=2` slots feel ambiguous |
| **Hint Scaffolding** | Original launch: minimal hints. ***Redux* (Oct 2024):** New multi-tier hint system + Steam Deck UI + blinking mobile cues ([Eurogamer — Redux, 2024](https://www.eurogamer.net/the-case-of-the-golden-idol-redux-announced-free-update-for-existing-owners)) | Built-in **3-tier non-spoiling hint system** preceded by a gentle pacing pause/breathing prompt | Keeps solo players off Google/Reddit walkthroughs while nudging reflection before giving answers |

### Mathematical Friction Check — Brute-Force Vulnerability vs. *Obra Dinn*

In *Return of the Obra Dinn*, **60 crew fates** unlock in **batches of three** only when *all three* (`Identity + Fate + Killer`) are simultaneously exact—eliminating single-slot binary search. By contrast, a *Golden Idol* panel with 10 slots triggers its `"two or fewer incorrect"` beacon the instant 8–9 slots match. As players candidly admit in community threads, **late-game panels sometimes succumb to "twiddling until yellow"**—swapping one synonym noun or seating pair until the near-miss chime fires ([Steam Guide, 2023](https://steamcommunity.com/sharedfiles/filedetails/?id=3100279123)). Notably, Color Gray Games tightened *Rise*'s wording specificity and added multi-scenario **Full Story** synthesis boards specifically to make pure guessing rarer—though players noted occasional phrasing friction (`"manicured"` vs. synonym verbs) in 2025 DLC reviews.

---

## 7. Walkthrough-Grounded Act-by-Act / Signature-Systems Analysis

### *Case* Signature Example: From Tavern Poison to Courtyard Fire (*Cases 3 & 5*)

Walkthrough analysis of *Case 3: The Dramatic Departure of an Outsider* ([StrategyWiki, 2023](https://strategywiki.org/wiki/The_Case_of_the_Golden_Idol/The_Dramatic_Departure_of_an_Outsider); [Maka91Productions, 2023](https://www.youtube.com/watch?v=oX3EExoh9nI)) showcases the studio's mastery of **spatial contradiction**. A burning man shrieks at the wooden courtyard gate while a sword and club lie discarded on cobblestones and a green-coated stranger grips a brass cylinder beside an open satchel. Newcomers instinctively suspect the sword or club—until inspecting the nobleman's correspondence, the scorched ledger, and the stranger's cylinder reveals **spontaneous chemical/Idol combustion** engineered via an unseen mechanism, not melee assault.

In *Case 5: The Intoxicating Dinner Party* ([Chocoholie, 2022](https://www.youtube.com/watch?v=3BoawzumZYQ); [PsyOn Gamer, 2023](https://www.youtube.com/watch?v=c8ZBb-5lMuw)), Color Gray elevates **social-network deduction**: guests wear color-coded attire, swap wine glasses across seating movements, and carry pocket keys/handkerchiefs (notably the crisp `"E C"` lace handkerchief!). By cross-referencing *who sat where*, *which tea/wine bore bitter residue*, *who had keys to which locked cabinet*, and *who panicked loudest*, players map every guest's name and secret plot before writing a single causal word of the main scroll. That rhythm—**Identity Matrix first → Causal Cloze second**—became the franchise's unmistakable heartbeat.

### *Case* Expansion Depth: *The Spider of Lanka* (2023)

Design critic Adrian Hon praised *The Spider of Lanka* (and *Lemurian Vampire*) for proving the Cloze engine travels effortlessly outside 18th-century England ([Adrian Hon, 2023](https://adrianhon.substack.com/p/golden-idol-mysteries-the-spider)). In *Card Game Tournament in the Yellow Lily*, rulebooks for a fictional betting game, seating rotations, and forged tokens fuse into a razor-tight logic puzzle—highlighting how **fictional mini-rules** multiply deduction depth without enlarging room count.

### *Rise* Evolution: Parallel Windowing & Chapter Capstones

In *Rise*'s Prologue (*Constriction*) and mid-game (*Protest Movement*, Ch.3 Scenario 2) ([Adventure Vault, 2024](https://www.youtube.com/watch?v=DxlvPny1D8U); [Bonus Action, 2024](https://bonus-action.com/guides/the-rise-of-the-golden-idol-walkthrough/)), the studio fixes *Case*'s single biggest ergonomic chore: **context-switch amnesia**. Instead of flipping blindly between a full-screen *Explore* canvas and a full-screen *Thinking* parchment, players open compact draggable **Cloze windows directly over live crime scenes**—dragging tokens straight off a protestor's sign (`"OPIG HATES HARMONY!"`) into the `Events` or `Story I` tab without losing visual contact with the yellow `"9"` tank top or the pink pamphlet passing over the fence. At the close of Chapters 1–5, **Full Story** meta-panels force players to align 3–4 separate crimes along a **single corporate-supernatural timeline**, delivering a synthesis payoff that rivals *Obra Dinn*'s final bargain chapter.

---

## 8. Design Post-Mortem — Peak Brilliance vs. Worst Friction Point

### Peak Brilliance: Atomic Clarity Meets Wicked Dry Humor

Color Gray Games proved you can build a **universally acclaimed detective masterpiece** with **zero voice acting, zero 3D navigation, zero combat, and a two-brother founding core** ([Wikipedia — Case, 2026](https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol)). Every scenario compresses an entire Agatha Christie chapter into **one unforgettable screen** stuffed with petty greed, bureaucratic absurdity, and grotesque black comedy—ensuring players laugh out loud even while staring at a poisoned bishop or a burning courier. **Two-or-fewer-errors yellow feedback** hits a rare emotional sweet spot: sparing players soul-crushing `"WRONG!"` paralysis while forcing them to double-check their tightest causal links.

### Worst Friction Point: Phrasing Ambiguity, Brute-Force Temptation & UI Port Churn

1. **The `"Two or Fewer"` Guessing Tax:** Whenever a Cloze sentence relies on subtle English synonym choices (`attacked` vs. `struck`, or multi-word names where first/last tokens swap cleanly), near-miss feedback accidentally *invites* brute-force permutation rather than pure deduction ([TV Tropes, 2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/TheCaseOfTheGoldenIdol); [RPGFan, 2024](https://www.rpgfan.com/review/the-rise-of-the-golden-idol/)).
2. **Engine Migration & *Redux* Growing Pains:** Porting *Case* from **Godot to Unity** for the October 2024 *Redux* update enabled unified console/Steam Deck/Netflix Games support and richer localizations, yet briefly triggered fan backlash over blinking mobile-styled `?`/`!` prompts, visual font adjustments, and save migration quirks ([Eurogamer — Redux, 2024](https://www.eurogamer.net/the-case-of-the-golden-idol-redux-announced-free-update-for-existing-owners); [Wikipedia — Case, 2026](https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol)).
3. **Localization Overhead:** Because Cloze grammar depends on **exact word-token gender, agreement, and sentence cadence**, translating *Case* and *Rise* into non-English languages required engineering custom slot syntax per locale—far costlier than standard subtitle localization (explaining why Spanish and other languages arrived via Netflix/Redux waves rather than Day 1).

---

## 9. Visual & UI Evidence

![The Case of the Golden Idol pixel-art courtyard scene showing a man engulfed in flames near wooden gates](../screenshots/case_golden_idol_01.jpg)
*Figure 1 (`case_golden_idol_01.jpg`, Steam store capture — original 2022 pixel-art release):* *Case 3: The Dramatic Departure of an Outsider* rendered in Color Gray Games' signature 18th-century Aseprite pixel grotesque. A figure burns brightly in orange-yellow flames before wooden courtyard gates while a servant flees left, a powdered-wig gentleman recoils in a gold coat and red waistcoat, and a green-coated stranger grips a cylindrical device above an open satchel. Discarded weapons (club and sword) sit prominently on cobblestones as deliberate **red herrings** contesting the true causal mechanism.

![The Case of the Golden Idol close-up parchment Cloze scroll with drag-and-drop word tokens](../screenshots/case_golden_idol_02.jpg)
*Figure 2 (`case_golden_idol_02.jpg`, Steam store capture — original 2022 pixel-art release):* The iconic **Mad-Libs Cloze Scroll** in *Case*'s full-screen Thinking mode: `"The cause of death was a [head] [wound] which occurred when he fell from a [horse] while he was [researching]."` The pixel cursor drags olive-brown noun token `wound` onto a crosshatched blank slot while `researching` occupies a teal verb slot. Color-coded grammatical typing slashes trial-and-error tedium without handing away narrative logic.

![The Case of the Golden Idol dinner party parlor with dark overlay portrait and monogrammed E C handkerchief](../screenshots/case_golden_idol_03.jpg)
*Figure 3 (`case_golden_idol_03.jpg`, Steam store capture — original 2022 pixel-art release):* *Case 5: The Intoxicating Dinner Party* parlor showing the slumped poisoned victim on a dark sofa against green floral wallpaper. The dark overlay card pairs a witness portrait and panicked statement (`"It's poison! Nobody touch anything and stay here! I'll get someone to run after a doctor."`) with a compact `"Belongings:"` inventory exhibiting a white lace handkerchief monogrammed `"E C"`, a brass key, and a blue key—illustrating how *Case* compresses identity proofs, access privileges, and red herrings into a single glanceable pop-up.

![The Rise of the Golden Idol 1970s hand-painted Prologue scene with draggable Cloze panel over live crime scene](../screenshots/rise_golden_idol_01.jpg)
*Figure 4 (`rise_golden_idol_01.jpg`, Steam store capture — 2024 hand-painted sequel):* *Prologue: Constriction*, visually showcasing the radical leap from 18th-century pixel art to **1970s hand-painted illustration**. A wild-haired man in a checkered smock braces his foot against a prone white-suited victim (wearing a grey belt pouch and sneakers), strangling him with a white straitjacket strap beside a black baton and torn blue shirt. Top-left sits *Rise*'s **floating OS-style Cloze window** (`"Not filled in"`), layering sentence slots directly over the scene—note that the screenshot depicts an **in-progress / deliberately incorrect player state** (`veteran`, `Sweet Morg`, `baton`, cursor dragging red proper-noun token `Oriel`) illustrating token colors (crimson = proper nouns, olive = objects, dark grey = locations).

![The Rise of the Golden Idol 1970s lawn protest scene with callout box, auto-extracted vertical word tray, and bottom HUD](../screenshots/rise_golden_idol_02.jpg)
*Figure 5 (`rise_golden_idol_02.jpg`, Steam store capture — 2024 hand-painted sequel):* *Chapter 3, Scenario 2: Protest Movement* demonstrating *Rise*'s high-density multi-clue readability on a sunlit 1970s lawn. Barefoot protestors circle beside placards while a blue-shirted figure passes a pink pamphlet to a grey-shirted man by an iron fence. An enlarged callout inset expands crisp readable dialogue (`"OPIG HATES HARMONY!"`, `"YOU CAN'T STEAL ENLIGHTENMENT!"`, `"Now Penny's trying to recruit the suits?"`), beside a vertical auto-extracted token tray (`recruit`, `steal`, `OPIG`, `Harmony`, `Andi`, `Penny`, `protestors`, `protest`). The bottom HUD introduces **explicit progress counters** (`words 18 / 42`, `spots 15 / 36`), a `?` hint icon, and modular synthesis tabs (`Words`, `Names`, `Hierarchy`, `Events`, `Story I`).

---

## 10. Senior PM Product Takeaways (Adopt Today vs. Retire / Modernize)

### Adopt Today

1. **Productize the Deduction Engine as a Content Platform:** Once Color Gray perfected the Cloze engine, it supported **55 shipped scenarios** across two full titles and six DLC packs (18 in *Case*, 37 in *Rise*) with a compact Baltic indie headcount—creating extraordinarily high gross margin per authoring hour ([Playstack, 2025](https://www.playstack.com/news/mortalshell2-announcement/); [Fandom — Rise, 2026](https://the-case-of-the-golden-idol.fandom.com/wiki/The_Rise_of_the_Golden_Idol)).
2. **Layer Non-Spoiling Hint Tiers + Anti-Impulse Pacing:** *Rise*'s built-in 3-tier hint system (preceded by a breathing/reflection prompt) keeps players inside the client rather than alt-tabbing to Steam guides and getting accidentally spoiled—preserving completion rates and review positivity.
3. **Exploit Netflix Games / Subscription Windows + Paid Mobile Long Tail:** Launching *Case* and *Rise* on **Netflix Games** expanded mobile/tablet "couch co-detective" reach at zero consumer price friction, while transitioning back to **standalone App Store / Google Play purchases** in 2026 recaptured evergreen paid-mobile demand ([Steam News — Mobile, 2026](https://store.steampowered.com/news/app/2716400/view/515234183000358939)).
4. **Ship Parallel Observation + Synthesis Windows:** Floating draggable deduction cards over live evidence (*Rise*) outperform full-screen context switches (*Case*) on 16:9 desktops and tablets, sharply cutting working-memory fatigue.

### Retire / Modernize

1. **Retire Ambiguous Synonym Cloze Slots:** Audit every panel in localization and QA with naive playtesters; if two collected verbs (`hit`/`struck`, `steal`/`take`) are semantically interchangeable in prose, **either merge them, disambiguate via slot wording, or lock multi-slot batches** to defeat `"twiddling until yellow."`
2. **Plan Cross-Platform Engine & Localization Architecture Day 1:** Re-porting a live hit from Godot to Unity (*Redux*) burns engineering cycles better spent on sequel content and risks alienating purists with UI regressions. If targeting iOS/Android/Switch/Deck + 10 locales, architect responsive typography, touch drag-and-drop, and token-gender grammar templates *before* Vertical Slice.
3. **Offer Classic UI Toggles During Remaster Updates:** When updating a beloved cult title (*Redux*), allow PC purists to toggle off blinking mobile hint indicators and preserve legacy pixel-font fidelity to protect Steam's "Overwhelmingly Positive" moat.

---

## 11. References & Primary Sources

1. **Wikipedia (2026).** *The Case of the Golden Idol.* [https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol](https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol)
2. **Color Gray Games / Official Site (2024).** *The Rise of the Golden Idol.* [https://www.thegoldenidol.com/the-rise-of-the-golden-idol/](https://www.thegoldenidol.com/the-rise-of-the-golden-idol/)
3. **Steam Store (2026).** *The Case of the Golden Idol (App ID 1677770).* [https://store.steampowered.com/app/1677770/The_Case_of_the_Golden_Idol/](https://store.steampowered.com/app/1677770/The_Case_of_the_Golden_Idol/)
4. **Steam Store (2026).** *The Rise of the Golden Idol (App ID 2716400).* [https://store.steampowered.com/app/2716400/The_Rise_of_the_Golden_Idol/](https://store.steampowered.com/app/2716400/The_Rise_of_the_Golden_Idol/)
5. **Steam News (2026).** *The Case of the Golden Idol returns to mobile!* [https://store.steampowered.com/news/app/2716400/view/515234183000358939](https://store.steampowered.com/news/app/2716400/view/515234183000358939)
6. **SteamDB (2026).** *The Case of the Golden Idol Charts.* [https://steamdb.info/app/1677770/charts/](https://steamdb.info/app/1677770/charts/)
7. **SteamDB (2026).** *The Rise of the Golden Idol.* [https://steamdb.info/app/2716400/](https://steamdb.info/app/2716400/)
8. **Gamalytic (2026).** *The Case of the Golden Idol Revenue Estimates.* [https://gamalytic.com/game/1677770](https://gamalytic.com/game/1677770)
9. **Playstack (2025).** *Mortal Shell II Announcement & Portfolio Notes.* [https://www.playstack.com/news/mortalshell2-announcement/](https://www.playstack.com/news/mortalshell2-announcement/)
10. **Game World Observer (2024).** *Balatro Reached Profitability in 1 Hour (Playstack Context).* [https://gameworldobserver.com/2024/02/28/balatro-profitable-1-hour-gross-revenue-over-1-million](https://gameworldobserver.com/2024/02/28/balatro-profitable-1-hour-gross-revenue-over-1-million)
11. **Nintendo Life (2024).** *PlayStack Games & Release Dates.* [https://www.nintendolife.com/companies/playstack](https://www.nintendolife.com/companies/playstack)
12. **Eurogamer (2023).** *Acclaimed puzzler The Case of the Golden Idol coming to Nintendo Switch.* [https://www.eurogamer.net/acclaimed-puzzler-the-case-of-the-golden-idol-coming-to-nintendo-switch](https://www.eurogamer.net/acclaimed-puzzler-the-case-of-the-golden-idol-coming-to-nintendo-switch)
13. **Eurogamer (2024).** *The Case of the Golden Idol Redux announced, free update for existing owners.* [https://www.eurogamer.net/the-case-of-the-golden-idol-redux-announced-free-update-for-existing-owners](https://www.eurogamer.net/the-case-of-the-golden-idol-redux-announced-free-update-for-existing-owners)
14. **Saving Content (2024).** *The Rise of the Golden Idol Is Out Now.* [https://www.savingcontent.com/2024/11/12/sequel-to-the-case-of-the-golden-idol-with-the-rise-of-the-golden-idol-is-out-now/](https://www.savingcontent.com/2024/11/12/sequel-to-the-case-of-the-golden-idol-with-the-rise-of-the-golden-idol-is-out-now/)
15. **Golden Idol Fandom Wiki (2026).** *The Case of the Golden Idol.* [https://the-case-of-the-golden-idol.fandom.com/wiki/The_Case_of_the_Golden_Idol](https://the-case-of-the-golden-idol.fandom.com/wiki/The_Case_of_the_Golden_Idol)
16. **Golden Idol Fandom Wiki (2026).** *The Rise of the Golden Idol.* [https://the-case-of-the-golden-idol.fandom.com/wiki/The_Rise_of_the_Golden_Idol](https://the-case-of-the-golden-idol.fandom.com/wiki/The_Rise_of_the_Golden_Idol)
17. **StrategyWiki (2023).** *The Dramatic Departure of an Outsider.* [https://strategywiki.org/wiki/The_Case_of_the_Golden_Idol/The_Dramatic_Departure_of_an_Outsider](https://strategywiki.org/wiki/The_Case_of_the_Golden_Idol/The_Dramatic_Departure_of_an_Outsider)
18. **Steam Community (2023).** *The Case of the Golden Idol Walkthrough with Full Explanations.* [https://steamcommunity.com/sharedfiles/filedetails/?id=3100279123](https://steamcommunity.com/sharedfiles/filedetails/?id=3100279123)
19. **Bonus Action (2024).** *The Rise of the Golden Idol Walkthrough.* [https://bonus-action.com/guides/the-rise-of-the-golden-idol-walkthrough/](https://bonus-action.com/guides/the-rise-of-the-golden-idol-walkthrough/)
20. **RPGFan (2024).** *The Rise of the Golden Idol Review.* [https://www.rpgfan.com/review/the-rise-of-the-golden-idol/](https://www.rpgfan.com/review/the-rise-of-the-golden-idol/)
21. **But Why Tho? (2024).** *The Rise of the Golden Idol PC Review.* [https://butwhytho.net/2024/11/the-rise-of-the-golden-idol-pc-review/](https://butwhytho.net/2024/11/the-rise-of-the-golden-idol-pc-review/)
22. **Bullet Haven (2024).** *The Rise of the Golden Idol Review.* [https://bullethaven.com/review/the-rise-of-the-golden-idol](https://bullethaven.com/review/the-rise-of-the-golden-idol)
23. **Thinky Games (2024).** *The Rise of the Golden Idol.* [https://thinkygames.com/games/the-rise-of-the-golden-idol/](https://thinkygames.com/games/the-rise-of-the-golden-idol/)
24. **Adrian Hon / Substack (2023).** *Golden Idol Mysteries: The Spider of Lanka.* [https://adrianhon.substack.com/p/golden-idol-mysteries-the-spider](https://adrianhon.substack.com/p/golden-idol-mysteries-the-spider)
25. **TV Tropes (2026).** *The Case of the Golden Idol.* [https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/TheCaseOfTheGoldenIdol](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/TheCaseOfTheGoldenIdol)
26. **Maka91Productions / YouTube (2023).** *The Case of the Golden Idol - 100% Full Game Walkthrough.* [https://www.youtube.com/watch?v=oX3EExoh9nI](https://www.youtube.com/watch?v=oX3EExoh9nI)
27. **Chocoholie / YouTube (2022).** *The Case Of The Golden Idol 100% Full Gameplay Walkthrough.* [https://www.youtube.com/watch?v=3BoawzumZYQ](https://www.youtube.com/watch?v=3BoawzumZYQ)
28. **Allbyone'slonesome / YouTube (2023).** *The Case of the Golden Idol : Full Walkthrough.* [https://www.youtube.com/watch?v=rQi9TyuVyvQ](https://www.youtube.com/watch?v=rQi9TyuVyvQ)
29. **CarbonCarl / YouTube (2024).** *The Case Of The Golden Idol - 100% Achievement Guide.* [https://www.youtube.com/watch?v=WbsneU8DVPw](https://www.youtube.com/watch?v=WbsneU8DVPw)
30. **PsyOn Gamer / YouTube (2023).** *The Case of the Golden Idol + DLCs 100% Walkthrough.* [https://www.youtube.com/watch?v=c8ZBb-5lMuw](https://www.youtube.com/watch?v=c8ZBb-5lMuw)
31. **Adventure Vault / YouTube (2024).** *The Rise of the Golden Idol | Gameplay Walkthrough - Full Game.* [https://www.youtube.com/watch?v=DxlvPny1D8U](https://www.youtube.com/watch?v=DxlvPny1D8U)
32. **UntilTammaro / YouTube (2025).** *Sins of New Wells DLC Walkthrough Solutions.* [https://www.youtube.com/watch?v=0B9Zs5coIl8](https://www.youtube.com/watch?v=0B9Zs5coIl8)
33. **Wikipedia (2026).** *The Rise of the Golden Idol.* [https://en.wikipedia.org/wiki/The_Rise_of_the_Golden_Idol](https://en.wikipedia.org/wiki/The_Rise_of_the_Golden_Idol)

[← Topic Index](../README.md) | [← Previous](./17_tunic.md) | [Next →](./19_chants_of_sennaar.md)
