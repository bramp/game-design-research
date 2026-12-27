[← Topic Index](../README.md) | [← Previous](./20_sam_and_max_s1.md) | [Next →](./22_machinarium.md)

# Case Study 18: Edna & Harvey: The Breakout (2008)

*From a Hamburg Java thesis to Daedalic Entertainment's flagship: brute-force combinatorial comedy, pre-1994 SCUMM verbs, and Germany's modern 2D adventure renaissance.*

---

## 1. Metadata & Critical Dossier Table

| Field | Verified Data |
| :--- | :--- |
| **Title** | *Edna & Harvey: The Breakout* (German: *Edna bricht aus*, lit. *"Edna breaks out"*) ([Wikipedia EN, 2026](https://en.wikipedia.org/wiki/Edna_%26_Harvey:_The_Breakout)) |
| **Developer** | Daedalic Entertainment GmbH, Hamburg (originated as HAW Hamburg thesis) ([Wikipedia DE, 2026](https://de.wikipedia.org/wiki/Edna_bricht_aus)) |
| **Creator / Co-Founder** | Jan Müller-Michaelis (now Jan Baumann), **"Poki"** (design, writing, coding, score); Carsten Fichtelmann, ex-dtp marketing director (co-founder, 2007) ([Game Developer, 2023](https://www.gamedeveloper.com/game-platforms/deponia-creator-daedalic-co-founder-poki-cult-classic); [Wikipedia ES, 2026](https://es.wikipedia.org/wiki/Daedalic_Entertainment)) |
| **Publishers** | Daedalic (DE & *AE*); Lace Mamba Global / Viva Media (EN Win); ASH (Mac) ([Wikipedia EN, 2026](https://en.wikipedia.org/wiki/Edna_%26_Harvey:_The_Breakout); [HLTB, 2026](https://howlongtobeat.com/game/3060)) |
| **Engine Evolution** | Custom **Java** (`800×600`, 4:3, 2008) -> **Unity** (16:9 *Anniversary Edition* 2019 & Patch 1.4) ([Wikipedia DE, 2026](https://de.wikipedia.org/wiki/Edna_bricht_aus); [Daedalic Support](https://www.daedalicsupport.com/en/)) |
| **Releases** | Win DE: Jun 5/6, 2008; Mac DE: Apr 2, 2009; Win NA: Feb 8, 2011; UK: Feb 11, 2011; iOS: Aug 10, 2012; *AE*: Win Dec 4, 2019, Linux/Mac Jan 31, 2020, Switch/PS4/XONE Jun 17, 2020, Luna Oct 20, 2020 ([Wikipedia EN, 2026](https://en.wikipedia.org/wiki/Edna_%26_Harvey:_The_Breakout); [Wikipedia DE, 2026](https://de.wikipedia.org/wiki/Edna_bricht_aus)) |
| **Pricing** | *AE* Steam \$19.99 MSRP; classic iOS \$5.99 ([Steam, 2026](https://store.steampowered.com/app/959000/); [COGconnected, 2012](https://cogconnected.com/review/edna-harvey-the-breakout-ios-review/)) |
| **Critical Split** | **DE**: critify **84%** (34 reviews); 4Players **88/100**; Adventure-Treff **83%**; PC Games **82%**; GameStar **76/100**; GamesTM **66%**. **EN**: Metacritic PC **56** (7), iOS **72** (8); Eurogamer **5/10**; *AE* XONE Metacritic **76** (5) ([Wikipedia DE, 2026](https://de.wikipedia.org/wiki/Edna_bricht_aus); [Eurogamer, 2011](https://www.eurogamer.net/edna-and-harvey-the-breakout-review?page=2); [Metacritic AE, 2020](https://www.metacritic.com/game/edna-and-harvey-the-breakout-10th-anniversary/critic-reviews/?platform=xbox-one)) |
| **Steam Reviews (*AE*)** | Very Positive — 90% of 863 direct purchaser reviews ([Steam, 2026](https://store.steampowered.com/app/959000/)) |
| **Awards** | Deutscher Entwicklerpreis 2008 (*Jugendspiel* & Audience *Best Adventure*); GameStar/4Players Adventure of 2008; Red Dot Design Award 2009 ([Wikipedia DE, 2026](https://de.wikipedia.org/wiki/Edna_bricht_aus); [Chocoholie, 2026](https://www.youtube.com/watch?v=Xrz3esgd6GI)) |
| **Audio / Cast** | ~**14 hours** voice acting (Hamburg theater newcomers). DE: Alianne Diehl (Edna), Alexander Grimm (Harvey), Thomas Fitschen (Marcel), Martin Sabel (Key Master), Sönke Städtler (Aluman), Mike Nikitin (Droggelbecher/Alfred/Chauffeur) ([Wikipedia DE, 2026](https://de.wikipedia.org/wiki/Edna_bricht_aus)) |
| **HLTB Playtime** | Main: **9h 10m** (n=73); Main+: **12h 38m**; 100%: **10h 39m**; Retirement: **3.6%** ([HLTB, 2026](https://howlongtobeat.com/game/3060)) |

Originating as Poki's diploma thesis *"Das Computerspiel als nichtlineare Erzählform"* at HAW Hamburg, *Edna & Harvey* sparked the founding of Daedalic Entertainment in 2007 alongside ex-dtp veteran Carsten Fichtelmann ([Wikipedia DE, 2026](https://de.wikipedia.org/wiki/Edna_bricht_aus); [Game Developer, 2023](https://www.gamedeveloper.com/game-platforms/deponia-creator-daedalic-co-founder-poki-cult-classic); [Wikipedia ES, 2026](https://es.wikipedia.org/wiki/Daedalic_Entertainment)). While Anglophone publishers abandoned 2D adventures, Germany's robust domestic market propelled *Edna bricht aus* to critical acclaim even after Valve initially rejected it and *A New Beginning* from Steam **three times** ([Wikipedia EN, 2026](https://en.wikipedia.org/wiki/Edna_%26_Harvey:_The_Breakout)). Crucially, *The Breakout* remained Daedalic's **sole Java flagship**: after wrestling with `800×600` limits, save stalls, and heap-space fragmentation ([Wikipedia DE, 2026](https://de.wikipedia.org/wiki/Edna_bricht_aus); [Daedalic Support](https://www.daedalicsupport.com/en/)), the studio shifted *The Whispered World* (2009), *A New Beginning* (2010), *Harvey's New Eyes* (2011), *Deponia* (2012–2013), *Memoria*, and *Pillars of the Earth* (2017) onto **Visionaire Studio** ([Visionaire](https://www.visionaire-studio.net/cms/references.html?lang=en); [Wikipedia DE *Harveys neue Augen*](https://de.wikipedia.org/wiki/Harveys_neue_Augen)). Community fixes (*Open Edna Bugfix Project*, Patch 1.2, May 2012) eventually preceded the 2019 **Unity** rebuild ([Wikipedia DE, 2026](https://de.wikipedia.org/wiki/Edna_bricht_aus)).

---

## 2. Walkthrough Video & Re-Read Primary Source Corpus

| Video | Channel | Runtime / Date | Segment Timestamps |
| :--- | :--- | :--- | :--- |
| [100% Full Game Walkthrough + All Achievements](https://www.youtube.com/watch?v=Xrz3esgd6GI) | Chocoholie | `6:59:21` (Sep 24, 2026) | `00:00:00` Cell; `01:06:50` Asylum; `04:28:22` Grounds; `05:14:00` Finale; `06:43:48` Credits; `06:47:08` Ending 2; `06:57:16` *Workeress* ([Chocoholie, 2026](https://www.youtube.com/watch?v=Xrz3esgd6GI)) |
| [Full Game Walkthrough (No Commentary)](https://www.youtube.com/watch?v=W_rcNsS60QM) | GAMESPUB | Full Game (Jun 1, 2019) | Classic original-art PC capture ([GAMESPUB, 2019](https://www.youtube.com/watch?v=W_rcNsS60QM)) |

Chocoholie's run highlights a massive midgame belly: Act I (Cell) **16.5%**, Act II-A (Asylum interior) **50.0%**, Act II-B (Grounds) **11.3%**, Act III (Crash/Church/Home) **22.2%** ([Chocoholie, 2026](https://www.youtube.com/watch?v=Xrz3esgd6GI)).

Browsed sources: Wikipedia ([EN](https://en.wikipedia.org/wiki/Edna_%26_Harvey:_The_Breakout), [DE](https://de.wikipedia.org/wiki/Edna_bricht_aus)), GameFAQs ([Gray, 2012](https://gamefaqs.gamespot.com/iphone/678915-edna-and-harvey-the-breakout/faqs/64912)), Just Adventure ([Alina](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)), *Game Developer* Poki interview ([Sridhar, 2023](https://www.gamedeveloper.com/game-platforms/deponia-creator-daedalic-co-founder-poki-cult-classic)), *Eurogamer* ([p.1](https://www.eurogamer.net/edna-and-harvey-the-breakout-review), [p.2](https://www.eurogamer.net/edna-and-harvey-the-breakout-review?page=2)), *RPS* ([2011](https://www.rockpapershotgun.com/eurogamer-review-edna-harvey)), Steam AE ([959000](https://store.steampowered.com/app/959000/)), HLTB ([3060](https://howlongtobeat.com/game/3060)), Visionaire ([References](https://www.visionaire-studio.net/cms/references.html?lang=en)), and *Edna & Harvey* Wiki ([Characters](https://ednaandharvey.fandom.com/wiki/Characters), [Bruce Broker](https://ednaandharvey.fandom.com/wiki/Bruce_Broker)).

---

## 3. Macro-Structure, Act Topology & Mermaid Puzzle Dependency Graph

Guided by Poki's *Narrenfreiheit* ("freedom of the jester") ethos ([Game Developer, 2023](https://www.gamedeveloper.com/game-platforms/deponia-creator-daedalic-co-founder-poki-cult-classic)), *The Breakout* escalates from a compact cell puzzle into a five-floor asylum sandbox before inverting tone into psychological horror ([Eurogamer p.2, 2011](https://www.eurogamer.net/edna-and-harvey-the-breakout-review?page=2)). Three playable **Tempomorphing / Chronomorphing** flashbacks let players toggle between Edna and Harvey, turning childhood memories into permanent abilities (Skill 1: **Toenail**; Skill 2: **Forgery**) ([GameFAQs, 2012](https://gamefaqs.gamespot.com/iphone/678915-edna-and-harvey-the-breakout/faqs/64912); [Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)).

```mermaid
flowchart TD
    c1["Act I: Padded Cell"] --> tm1["Tempomorph 1: Harvey 1 Toenail"]
    tm1 --> v1["Vent Shaft -> Marcel Office -> Roof Aerial -> Trap 5F Guard"]
    v1 --> rec["Act II-A: Locked Rec Wing"]
    rec --> r_tkt["Amber Fly Chain -> Hanger #3 -> Swap #2"]
    r_tkt --> lift["Laundry Lift -> Key Master 3-Part Plan"]
    lift --> cross["Cut Twins Sweater + Dirty Sheet Drop"]
    cross --> asym["Free-Roam 5-Floor Asylum"]
    asym --> tm2["Tempomorph 2: Harvey 2 Forgery"]
    asym --> wc["Multi-Floor Lights -> WC Monitors -> Clay Imprint"]
    tm2 --> adr["Forge Form + Hanger #1 + Shock -> King's Gold Medal"]
    wc --> kiln["Furnace Mold + Molten Gold -> Gold Master Key"]
    adr --> kiln
    kiln --> gar["Act II-B: Grounds, Van & Limo"]
    gar --> food["Food Fight (Twins Tire) + Zen Stones (Aluman Battery)"]
    food --> gate["Watchtower Stealth + Cut Gate Cable"]
    gar --> gate
    gate --> crash["Act III: Limo Crash into Lake"]
    crash --> ch["Shock Aluman + Neutral Van + Rope -> Church"]
    ch --> org["Organ Headphones + Bell Drop (Key Master)"]
    org --> home["Home: Gnome Key Breaks -> Re-forge Gold Key"]
    home --> tm3["Tempomorph 3: August 3 Murder Reveal"]
    tm3 --> choice{"Finale Choice"}
    choice -->|"Obey Marcel"| e_doc["Ending A: Cut Harvey -> Alfredine"]
    choice -->|"Obey Harvey"| e_hrv["Ending B: Mallet Marcel -> Vanish"]
```

---

## 4. Comprehensive Room & Spatial Atlas

Spanning ~50+ interconnected 2D screens across a vertical five-floor asylum, grounds, town finale, and memory overlays, the building acts as a unified physical puzzle box (using European floor numbering from Just Adventure alongside GameFAQs notes):

### Dr. Marcel's Sanatorium (Interior)

| Level | Rooms & Key Hotspots | Function / Access Gate |
| :--- | :--- | :--- |
| **Basement** | Laundry Room (sheet landing, Hanger #1), File Archive (inmate dossiers, form), Furnace Room (forge), Digging-Hole Sub-Cellar, Rear Door | Entered via laundry lift cushion drop; rear exit uses Gold Master Key ([Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)) |
| **Ground Floor** | Entrance Lobby (front-door guard), Kitchen (stove, pan, oven gloves, knife/fork, food trolley, order board), Dining Room (ketchup/mustard), Therapy Wing (Marcel portrait, group circle) | Trying front door triggers Rec Room capture; trolley bypasses lockdown guards ([Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)) |
| **Rec Wing (Locked)** | Rec Room (Aluman, payphone, Droggelbecher, Adrian's pillow fort), Lift Office (Ticket Inspector), Public WC (Petra, chips), Bee Man's Room (shears), Bar & Coffee Room (Peter, menu, barrel shovel, coffee machine), Yuppie's dead end, Prof. Nock's TV Room | Sealed until laundry-lift + dirty-sheet drop; Mr. Frock occupies the moving lift ([GameFAQs, 2012](https://gamefaqs.gamespot.com/iphone/678915-edna-and-harvey-the-breakout/faqs/64912)) |
| **2nd Floor (`2F`)** | Barred Corridor (Bruce Broker / Yuppie w/ ripped receiver), Alfred's Memorial Room (ledger -> TM2) | Old office-drawer key opens Alfred's room; Gold Master Key unlocks gate ([Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)) |
| **3rd Floor (`3F`)** | **Electroshock Therapy Room** (chair, server rack, red lever), Fuse Room (lift stop), Men's WC (3 sinks), Security Room (Key Master cell), Hoti & Moti's Ward | Houses shock power-up & `"WC"` light targets ([Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)) |
| **4th Floor (`4F`)** | Surveillance Room (guard, cooler, monitors, master key), Staff WC (sink), Break Room (window over limo, gum machine, cornflakes badge) | Guard departs only when antenna off + monitors read `"WC"` ([GameFAQs, 2012](https://gamefaqs.gamespot.com/iphone/678915-edna-and-harvey-the-breakout/faqs/64912)) |
| **5th Floor (`5F`) / Roof** | Padded Cell (chair, AC, grille), Vent Shaft & Red Pipe, Dr. Marcel's Office (mallet, dictionary, pen, wardrobe, drawer key), Storeroom (brain, comics), Roof Ledge (TV aerial, pipe grille) | Act I stealth/shaft tutorial loop ([Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)) |

### Grounds, Town Finale & Flashbacks

| Zone | Key Scenes | Role |
| :--- | :--- | :--- |
| **Asylum Grounds** | Courtyard, Garage (van, wrench, cables), Marcel's Limo (alarm, spare), Zen Garden (rake, 5 stones), Watchtower (locker, gate button/cable) | Act II-B multi-inmate escape assembly ([Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)) |
| **Crash & Church** | Flooded Riverbank Wreck, Roadblock Slope (guard van), Hilltop (Aluman), Rusted Gate, Cemetery, Church Nave/Pulpit, Reverend's Room, Organ Gallery (`E-A-D-B-G`), Belfry | Transitions slapstick to homicide; bell drop kills Key Master ([Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)) |
| **Konrad House** | Front Yard (5 gnomes, rain barrel), Back Yard/Shed (spade, pliers), Basement (stove), Kitchen, Study (lighter), Bathroom (tub), Attic/Edna's Room | Replays gold-key forge to reach childhood truth ([Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)) |
| **Tempomorphs (3)** | TM1 (basement/yard newspaper), TM2 (classroom/closet letter), TM3 (August 3 room/ledge/veranda murder) | Dual-character Edna/Harvey overlays ([GameFAQs, 2012](https://gamefaqs.gamespot.com/iphone/678915-edna-and-harvey-the-breakout/faqs/64912)) |

---

## 5. Complete NPC Cast & Dialogue Mechanics Ledger

Exploiting the asylum setting, *almost every world prop and inventory combination triggers unique voiced dialogue* (~14 hours recorded)—from speaking to furniture to using a straw on a roof aerial ([Wikipedia DE, 2026](https://de.wikipedia.org/wiki/Edna_bricht_aus); [Eurogamer p.2, 2011](https://www.eurogamer.net/edna-and-harvey-the-breakout-review?page=2)).

| Character (EN / DE) | Role & Puzzle Hook |
| :--- | :--- |
| **Edna Konrad** | Amnesiac rebel protagonist; optional vandalism across rooms ([Wikipedia EN, 2026](https://en.wikipedia.org/wiki/Edna_%26_Harvey:_The_Breakout)) |
| **Harvey** | Plush rabbit representing destructive subconscious; Tempomorph conduit + Skills 1 & 2 ([Wikipedia DE, 2026](https://de.wikipedia.org/wiki/Edna_bricht_aus); [Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)) |
| **Dr. Horatio Marcel** | Director executing "character correction" after Alfred's death; final ultimatum ([Wikipedia DE, 2026](https://de.wikipedia.org/wiki/Edna_bricht_aus)) |
| **Key Master** (*Schlüsselmeister*) | Green-haired solitary prisoner; supplies 3-step blueprint, crashes limo, hangs pastor ([Wikipedia DE, 2026](https://de.wikipedia.org/wiki/Edna_bricht_aus); [Keymaster Wiki](https://ednaandharvey.fandom.com/wiki/Keymaster)) |
| **Aluman** (*Alumann*) | Tin-foil ex-janitor; trades hanger #2, sets up shock therapy, jump-starts van via Zen Garden, yields rust remover ([Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)) |
| **Hoti & Moti** | Sweater-bound fake Siamese twins; leave dirty cushion blanket, mount spare tire, shock card game ([GameFAQs, 2012](https://gamefaqs.gamespot.com/iphone/678915-edna-and-harvey-the-breakout/faqs/64912)) |
| **King Adrian & Droggeljug** (*Droggelbecher*) | Pillow-fort monarch holding Gold Medal; meme guard answering only *"Droggeljug!"* until shown badge ([Wikipedia DE, 2026](https://de.wikipedia.org/wiki/Edna_bricht_aus)) |
| **Mr. Frock** (*Herr Mantel*) | Laundry-lift resident holding Ticket #1 (stained w/ ketchup to drop hanger) ([Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)) |
| **Prof. Nock & Bee Man** | Dinosaur TV fan (Ticket #3) wanting amber fly; bee-suit earwax/shears + food-fight trigger ([GameFAQs, 2012](https://gamefaqs.gamespot.com/iphone/678915-edna-and-harvey-the-breakout/faqs/64912)) |
| **Bruce Broker / "Yuppie"** | Patient on severed phone line; yields receiver after fake stock loss ([Bruce Broker Wiki](https://ednaandharvey.fandom.com/wiki/Bruce_Broker)) |
| **Petra, Peter, Bar Keeper, Inspector** | Rec Wing supply chain (dip, chips, fly cocktail, shovel, lift access) ([Characters Wiki](https://ednaandharvey.fandom.com/wiki/Characters)) |
| **Hulgor, Guards, Chauffeur, Therapist & Devs** | Asylum staff plus fourth-wall Daedalic devs (including Poki) in group therapy ([Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)) |
| **Alfred, Mattis Konrad, Hornbush, Reverend** | Past/Act III cast carrying the tragic core ([Wikipedia DE, 2026](https://de.wikipedia.org/wiki/Edna_bricht_aus)) |

---

## 6. Puzzle Taxonomy & Quantitative Breakdown

The 2008 release revived pre-1994 **SCUMM verb bars** (*Look*, *Take*, *Talk*, *Use*, full inventory matrix) ([Wikipedia EN, 2026](https://en.wikipedia.org/wiki/Edna_%26_Harvey:_The_Breakout)). Across ~**38 core progression gates**:

| Archetype | Count | Share | Examples |
| :--- | :---: | :---: | :--- |
| **Rube Goldberg Chains** | 12 | ~32% | 9-step amber fly chain; two gold-key furnace forges ([Eurogamer p.2, 2011](https://www.eurogamer.net/edna-and-harvey-the-breakout-review?page=2); [GameFAQs, 2012](https://gamefaqs.gamespot.com/iphone/678915-edna-and-harvey-the-breakout/faqs/64912)) |
| **Social-Engineering Dialogue** | 7 | ~18% | Mini-golf guard manipulation; Broker sabotage; Adrian/Droggeljug dossier swap ([GameFAQs, 2012](https://gamefaqs.gamespot.com/iphone/678915-edna-and-harvey-the-breakout/faqs/64912)) |
| **Spatial / Environmental** | 6 | ~16% | All-floor `"WC"` lights; Zen Garden stone fingerprints; organ pipe headphones + melody ([Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)) |
| **Light Stealth / Timing** | 5 | ~13% | 5F guard lock-in; gum alarm; watchtower locker; van neutral roll ([Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)) |
| **Tempomorphing Flashbacks** | 3 | ~8% | TM1 (Toenail), TM2 (Forgery), TM3 (Murder reveal) ([GameFAQs, 2012](https://gamefaqs.gamespot.com/iphone/678915-edna-and-harvey-the-breakout/faqs/64912)) |
| **Observation Mini-Games** | 2 | ~5% | Hoti eye-roll Ace of Hearts; forced gnome smash order ([Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)) |
| **Binary Ending Choice** | 1 | ~3% | Marcel vs. Harvey finale ([Wikipedia EN, 2026](https://en.wikipedia.org/wiki/Edna_%26_Harvey:_The_Breakout)) |
| **Optional Vandalism Matrix** | Bonus | — | Defacing portraits/cars/sinks (*Big Litterbug*, *Small Mucky Pup*) ([Wikipedia EN, 2026](https://en.wikipedia.org/wiki/Edna_%26_Harvey:_The_Breakout)) |

---

## 7. Exhaustive Act-by-Act Puzzle Breakdown

### Act I — Padded Cell & Upper Asylum (`00:00:00`–`01:06:50`)
Sharpen detached chair leg on table -> slash padding to reveal AC -> flatter guard's mini-golf "athleticism" to turn fan on. Use Harvey twice on screw -> **TM1**: Harvey drags window/rake to Edna, grabs chestnut-thief newspaper outside, returns so Edna uses toenail on basement door. Present: **Harvey 1 (Toenail)** unscrews 4 grate screws -> insult guard's father's club to shut fan off -> crawl shaft, eavesdrop on Marcel/Hulgor -> enter Marcel's office (mallet, dictionary, pen) -> knockout/closet Hulgor -> roof aerial/grate -> trap 5F guard in storeroom with pedestal + dictionary. Grab 4F cornflakes badge, kitchen pan/gloves/cutlery, dining ketchup/mustard -> caught at front door ([GameFAQs, 2012](https://gamefaqs.gamespot.com/iphone/678915-edna-and-harvey-the-breakout/faqs/64912); [Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)).

### Act II-A — Rec Wing & Five-Floor Asylum (`01:06:50`–`04:28:22`)
Switch Nock's TV to stocks (`buy, buy, sell`), mislead **Bruce Broker** to win severed receiver -> payphone coin -> coffee -> Bee Man earwax + shears. Bean dip moves Peter -> Skunk Cocktail + straw = fly -> amber fly trades Nock for **Hanger #3** -> swap Aluman for **#2** -> laundry lift to 3F. Learn Key Master's 3-part plan -> cut Hoti/Moti sweater -> spill Petra's chips on blanket -> drop into basement laundry to unlock whole asylum. Unlock 2F Alfred's room w/ Marcel's drawer key -> **TM2**: drag 4 fairground props to Edna -> Hornbush locks her in closet -> pass letter out -> drag Hornbush + father's note -> unlocks **Harvey 2 (Forgery)**. Forge Bartender menu drink -> snag shovel -> digger clay. Disconnect roof aerial + set *only* Fuse Room & TV Room lights OFF -> monitors spell `"WC"` -> press wet clay to master key. Show badge to Droggeljug -> stain Mr. Frock w/ ketchup for **Hanger #1** -> Aluman electroshocks Edna (1-1 tie w/ Adrian). Read Archive (*Adrian: red cat, 2nd; Droggeljug: green dog, 3rd*), forge Marcel's diploma on therapy form, pick **"green"** in therapy, cure Adrian -> win **Gold Medal**. Bake mold in furnace, melt medal in pan, cool under tap -> **Gold Master Key** -> free Key Master ([GameFAQs, 2012](https://gamefaqs.gamespot.com/iphone/678915-edna-and-harvey-the-breakout/faqs/64912); [Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)).

### Act II-B — Grounds & Gate (`04:28:22`–`05:14:00`)
Unlock rear door -> garage: hanger opens van, grab wrench/cables, pull limo spare tire. Gum-spit from 4F Break Room trips limo alarm -> distracts chauffeur -> recruit Key Master. Sneak kitchen trolley -> swap menu cards (English bug may require temp German switch!) -> fork Bee Man's foot -> food fight -> twins fit tire. Memorize Aluman's fingerprints on TV -> arrange 5 Zen Garden stones + rake -> Aluman jump-starts van. Watchtower: locker stealth past guard -> press green gate button, cut cable w/ shears ([GameFAQs, 2012](https://gamefaqs.gamespot.com/iphone/678915-edna-and-harvey-the-breakout/faqs/64912); [Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)).

### Act III — Crash, Church & Konrad House (`05:14:00`–`06:43:48`)
Key Master crashes limo into lake. Pull tow rope -> win Hoti/Moti Ace of Hearts 3x (eye-roll tell) for electric charge -> shock Aluman for rust remover -> release guard van (`clutch`, `neutral`, `handbrake`) -> swing rope across bridge -> dissolve church gate rust. Church: grab headphones/amp/hymn (`E-A-D-B-G`), plug amp, feed headphones through organ cassette/hatch (`B` key fires upstairs), play melody so Key Master dons headphones, strike belfry bell w/ mallet -> hanged pastor knocks him off balcony. House: smash 5 gnomes for key (snaps in lock) -> shed spade/pliers -> extract key -> basement window -> lighter -> wet gnome shards -> **re-forge Gold Master Key** into house key -> attic **TM3** (Aug 3): read diary, woodpecker + knock + closet hide traps Alfred; Harvey walks to veranda witnessing Edna shove Alfred downstairs over Harvey, for which her father died. Final choice: **Ending A** (cut Harvey -> renamed *Alfredine*, happily scrubbing dishes) or **Ending B** (mallet Marcel downstairs -> vanish; blue plush scraps wash ashore; Marcel returns wheelchair-bound in *Harvey's New Eyes*) ([Wikipedia EN, 2026](https://en.wikipedia.org/wiki/Edna_%26_Harvey:_The_Breakout); [Wikipedia DE, 2026](https://de.wikipedia.org/wiki/Edna_bricht_aus); [Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)).

---

## 8. Design Post-Mortem — Peak Brilliance vs. Worst Friction Point

### Peak Brilliance: Maximalist Reactivity & Comedy-to-Tragedy Twist
Turning every absurd verb pairing into voiced psychiatric banter (~14 hours) elevated trial-and-error into genuine joy ([Wikipedia DE, 2026](https://de.wikipedia.org/wiki/Edna_bricht_aus); [Eurogamer p.2, 2011](https://www.eurogamer.net/edna-and-harvey-the-breakout-review?page=2)). That warmth makes the bleak final third hit twice as hard—exposing Edna's complicity in Alfred's death with no easy happy ending ([Eurogamer p.2, 2011](https://www.eurogamer.net/edna-and-harvey-the-breakout-review?page=2)).

### Worst Friction Point: Java Fragility, Scripting Bugs & Moon-Logic Chains
The 2008 Java build suffered locked `800×600` display, alt-tab crashes, slow saves, missing hotkeys, **50% dropped mouse clicks**, heap-space fragmentation, and stiff *"Germlish"* (*Drachen* kite translated as *"dragon"*) ([Eurogamer, 2011](https://www.eurogamer.net/edna-and-harvey-the-breakout-review); [Daedalic Support](https://www.daedalicsupport.com/en/)). Add the menu-card locale bug, vanishing Steam saucepan glitch, and 9-step/all-floor `"WC"` chains, and the **28-point German-vs.-international gap** (84% critify vs. 56 Metacritic PC) becomes completely transparent ([Wikipedia DE, 2026](https://de.wikipedia.org/wiki/Edna_bricht_aus); [Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)).

---

## 9. Visual & UI Evidence

All captures show Daedalic's *Anniversary Edition* Unity rebuild in 16:9 ([Steam App 959000](https://store.steampowered.com/app/959000/)).

![Edna & Harvey Anniversary Edition — Electroshock Therapy Room](../screenshots/edna_and_harvey_01.jpg)
*Figure 1 — Third-floor Electroshock Therapy room (`edna_and_harvey_01.jpg`, [Steam App 959000](https://store.steampowered.com/app/959000/)). Redrawn ink lines and ochre lighting frame the lime-padded restraint chair, overhead helmet dome, blinking red-framed server banks tangled with red/blue cables, dual green CRT consoles, and red master breaker switch. Crucially, the entire 2008 SCUMM verb bar is retired in favor of a bottom-right `"Harvey"` sketch icon + notepad chevron and a four-way crosshair cursor.*

![Edna & Harvey Anniversary Edition — Second-floor barred corridor and Bruce Broker](../screenshots/edna_and_harvey_02.jpg)
*Figure 2 — Second-floor corridor (`edna_and_harvey_02.jpg`, [Steam App 959000](https://store.steampowered.com/app/959000/)). Yellow triangle wallpaper frames a prominent gold-padlocked iron gate splitting Bruce Broker ("Yuppie", left, purple jacket, blue glasses, frayed severed phone cord at his ear) from Edna (right, beside the dark wood stairwell linking floors).*

![Edna & Harvey Anniversary Edition — Nighttime car crash](../screenshots/edna_and_harvey_03.jpg)
*Figure 3 — Act III lake crash (`edna_and_harvey_03.jpg`, [Steam App 959000](https://store.steampowered.com/app/959000/)). Palette swings violently from institutional ochre to nocturnal teal gloom: Marcel's grey-and-white sedan (red seats visible through shattered windows) plunges past snapped guardrails down a wooded embankment, headlights glowing beneath the water beside a submerged fence post.*

---

## 10. Senior PM Product Takeaways

**Adopt**
1. **Standardize Engines Post-Prototype**: Pivoting off Poki's thesis Java engine to **Visionaire Studio** (and later Unity) unlocked a decade of multi-platform releases ([Visionaire](https://www.visionaire-studio.net/cms/references.html?lang=en); [Daedalic Support](https://www.daedalicsupport.com/en/)).
2. **Scoped Expression Verbs**: Optional rebellion/vandalism gags cement character voice without complicating critical-path logic ([Wikipedia EN, 2026](https://en.wikipedia.org/wiki/Edna_%26_Harvey:_The_Breakout)).
3. **Diegetic Companion Verbs**: Turning Harvey into the Tempomorphing & skill-memory tool marries narrative twist to mechanics ([GameFAQs, 2012](https://gamefaqs.gamespot.com/iphone/678915-edna-and-harvey-the-breakout/faqs/64912)).
4. **Transcreation Over Literal Translation**: Comedy crashes fast under unproofed "Germlish" ([Eurogamer p.2, 2011](https://www.eurogamer.net/edna-and-harvey-the-breakout-review?page=2)).

**Retire / Modernize**
1. **Hotkeyless Pre-1994 Verb Grids**: Retire bottom-screen verb lists as Daedalic did in the *Anniversary Edition* ([Steam AE](https://store.steampowered.com/app/959000/)).
2. **Blind Multi-Floor Toggle Sweeps**: Keep global light/state indicators accessible from one screen rather than forcing 15-room hikes ([GameFAQs, 2012](https://gamefaqs.gamespot.com/iphone/678915-edna-and-harvey-the-breakout/faqs/64912)).
3. **Unchecked Cross-Locale State Bugs**: Automated state-invariant tests prevent vanishing saucepans and stuck menu cards ([Just Adventure](https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/)).
4. **Stigmatizing Asylum Labels**: Ditch *"mental"* / *"loonies"* punch-down jargon in dark psychological stories ([Eurogamer p.2, 2011](https://www.eurogamer.net/edna-and-harvey-the-breakout-review?page=2)).

---

## 11. References & Primary Sources

1. Wikipedia (EN) — *Edna & Harvey: The Breakout*: https://en.wikipedia.org/wiki/Edna_%26_Harvey:_The_Breakout
2. Wikipedia (DE) — *Edna bricht aus*: https://de.wikipedia.org/wiki/Edna_bricht_aus
3. Wikipedia (DE) — *Harveys neue Augen*: https://de.wikipedia.org/wiki/Harveys_neue_Augen
4. Wikipedia (ES) — *Daedalic Entertainment*: https://es.wikipedia.org/wiki/Daedalic_Entertainment
5. Steam — *Anniversary Edition* (App 959000): https://store.steampowered.com/app/959000/
6. Metacritic — *10th Anniversary Edition* (Xbox One): https://www.metacritic.com/game/edna-and-harvey-the-breakout-10th-anniversary/critic-reviews/?platform=xbox-one
7. HowLongToBeat — *Edna & Harvey: The Breakout*: https://howlongtobeat.com/game/3060
8. Sridhar, Priya (2023) — Poki interview (*Game Developer*): https://www.gamedeveloper.com/game-platforms/deponia-creator-daedalic-co-founder-poki-cult-classic
9. Walker, John (2011) — *Eurogamer* Review (pp. 1–2): https://www.eurogamer.net/edna-and-harvey-the-breakout-review | https://www.eurogamer.net/edna-and-harvey-the-breakout-review?page=2
10. Walker, John (2011) — *Rock Paper Shotgun*: https://www.rockpapershotgun.com/eurogamer-review-edna-harvey
11. Visionaire Studio — References: https://www.visionaire-studio.net/cms/references.html?lang=en
12. Daedalic Support Center: https://www.daedalicsupport.com/en/
13. Gray, Michael (2012) — *GameFAQs* Walkthrough: https://gamefaqs.gamespot.com/iphone/678915-edna-and-harvey-the-breakout/faqs/64912
14. Alina — *Just Adventure* Walkthrough: https://www.justadventure.com/walkthrough/edna-harvey-the-breakout/
15. Edna & Harvey Wiki — *Characters*, *Bruce Broker*, *Keymaster*: https://ednaandharvey.fandom.com/wiki/Characters | https://ednaandharvey.fandom.com/wiki/Bruce_Broker | https://ednaandharvey.fandom.com/wiki/Keymaster
16. COGconnected (2012) — iOS Review: https://cogconnected.com/review/edna-harvey-the-breakout-ios-review/
17. YouTube — Chocoholie (2026): https://www.youtube.com/watch?v=Xrz3esgd6GI
18. YouTube — GAMESPUB (2019): https://www.youtube.com/watch?v=W_rcNsS60QM

---

[← Topic Index](../README.md) | [← Previous](./20_sam_and_max_s1.md) | [Next →](./22_machinarium.md)
