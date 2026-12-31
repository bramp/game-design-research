[← Topic Index](../README.md) | [← Previous](./12_candy_crush_saga.md) | [Next →](./14_tetris_effect.md)

# Case Study 10: Threes! (2014) & the 2048 Viral Fork

## 1. Metadata & Critical Dossier Table

| Field | *Threes!* (Original) | *2048* (Viral Open-Source Fork) |
| :--- | :--- | :--- |
| **Developer / Creator** | Sirvo LLC — Asher Vollmer (design/code), Greg Wohlwend (art), Jimmy Hinson (music); Hidden Variable Studios (ports) | Gabriele Cirulli (19-year-old Italian web developer); adapted from Veewo Studio's *1024* and Saming's *2048* |
| **Publisher & License** | Self-published (Sirvo LLC), proprietary commercial IP | GitHub / MIT License (open-source web build, Solebon LLC listed on later mobile publishing) |
| **Release Dates** | **iOS:** Feb 6, 2014 · **Android:** Mar 12, 2014 · **Xbox One:** Dec 5, 2014 · **Win Phone:** Apr 27, 2015 · **Web:** Dec 18, 2015 · **Steam (10th Anniv.):** Feb 6, 2024 | **Web (GitHub):** Mar 9, 2014 · **Official iOS & Android:** May 2014 (after Ketchapp's ad-supported App Store clone) |
| **Engine / Stack** | Unity (2D mobile/console/PC) | Vanilla JavaScript, HTML, CSS (built in a single weekend) |
| **Grid & Movement** | 4×4 grid; **1-cell shift** per swipe with live **peek drag** preview | 4×4 grid; **full-row ballistic slide** to grid edge or blocker |
| **Monetization Model** | **Paid premium (\$1.99 launch / £1.49 intro)**; *Threes! Free* (June 2015) added opt-in rewarded-video play credits | **\$0 free-to-play, zero ads** at web launch (author refused to profit off a borrowed concept); massive ad monetization captured by **Ketchapp** & clones |
| **Critical Reception** | **Metacritic (iOS):** `92/100` (*Universal Acclaim*, 19 reviews) · **Eurogamer:** `10/10` · **TouchArcade:** `5/5` · **Game Informer:** `9/10` · **Edge:** `8/10` · **Apple Design Award 2014** & Apple iPhone Game of the Year | No formal Metacritic consensus; praised by *WSJ* ("*Candy Crush* for math geeks") & *Business Insider* ("*Threes* on steroids"), criticized by *Wired* & *The Independent* ("clone of a clone") |
| **Commercial Scale (Labeled)** | Topped US App Store paid charts, Top-25 grossing early 2014 (`Disclosed Actual`, via Re/code & Wikipedia) · **93%** of players in China used unlicensed copies (`Disclosed Actual`, Sirvo infographic) | **4M+ visitors in `<1` week** (`Disclosed Actual`, Cirulli via *LA Times*/Wikipedia) · **15 new *Threes!*/2048 clones/day** on App Store in April 2014 (`Third-Party Estimate`, Pocket Gamer) |

---

## 2. Walkthrough Video & Re-Read Primary Source Corpus

Both games are uniquely documented by open-source code, creator correspondence, and mathematical AI analyses rather than secret corporate postmortems:

- **Creator Archives & Video Footage:** Sirvo's landmark **~45,000-word**, 570-email development chronicle [*THREES — The Threes Emails*](https://asherv.com/threes/threemails/) (plus official site [asherv.com/threes](https://asherv.com/threes/)), Game Informer's historic video [*Tetris' Creators Meet The Designer Of Threes*](https://www.youtube.com/watch?v=clLybEo72FU) (HTTP-200 oEmbed verified), AppleNApps' portrait capture [*Threes! iOS Gameplay 'N Action*](https://www.youtube.com/watch?v=_BaHsPeAlww), and DavidPlays' comparative run [*THREES! The Original Puzzle Number Game (2048 Game)*](https://www.youtube.com/watch?v=WfVN3PTgV0A).
- **Reviews, Clone Fallout & Free Pivot:** [*Threes* on Wikipedia](https://en.wikipedia.org/wiki/Threes), [*2048 (video game)* on Wikipedia](https://en.wikipedia.org/wiki/2048_(video_game)), [Eurogamer's report on *Threes! Free*](https://www.eurogamer.net/you-can-now-play-threes-free-on-ios-android), [Game Informer's June 2015 free-edition note](https://gameinformer.com/b/news/archive/2015/06/11/free-version-of-threes-hits-ios-and-google-play-today), [Pocket Gamer's Starbucks App of the Week note](https://www.pocketgamer.com/threes/threes-is-the-free-ios-app-of-the-week-at-starbucks/), [MobileSyrup's Feb 2014 launch review](https://mobilesyrup.com/2014/02/07/threes-is-the-flappy-bird-of-good-games/), and [*The New Disruptors* Ep. 74 with Greg Wohlwend](https://newdisrupt.org/2014/05/08/2014-5-8-threes-a-magic-number-with-greg-wohlwend-episode-74/).
- **Algorithms, Scoring & AI Research:** Nick Bickford's [*Algorithms for Threes and 2048*](https://nbickford.wordpress.com/2014/04/18/how-to-beat-threes-and-2048/) (documenting the 12-card stack & `Threesus` heuristics), Walt Destler's [*Threesus!* dev post](http://blog.waltdestler.com/2014/04/threesus.html), Bitsplitting's [*Threes Scoring* derivation](https://bitsplitting.org/2014/02/11/threes-scoring/), and [Gamezebo's *Threes!* walkthrough](https://www.gamezebo.com/walkthroughs/threes-walkthrough/).

---

## 3. Macro-Structure / Lineage, Iteration & Viral Fork Topology

Few pairs in video game history contrast **craft iteration** against **meme-speed open-source mutation** as cleanly as *Threes!* and *2048*. Inspired by two years playing *Drop7*, Asher Vollmer wrote the first 4×4 prototype in a single night in December 2012 ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Threes); [Threes Emails](https://asherv.com/threes/threemails/)). Yet Sirvo then spent **14 months**—chronicled across 570 emails—trying to *avoid* minimalist numbers because they feared the grid looked too plain. Greg Wohlwend mocked up nearly **two dozen themes**—sushi (fish + rice), chess pieces, broccoli-and-cheese soup, military insignia, hydrogen atoms, textile patterns, hungry tile-eating monsters, and blocking walls—before fellow indie designer Zach Gage urged them in November 2013 to strip away the noise and return to pure numbers with subtle character faces tucked beneath each card ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Threes); [Threes Emails](https://asherv.com/threes/threemails/)).

```mermaid
flowchart LR
    A["Drop7 Inspiration (2011-2012)"] --> B["Threes! Prototype (Dec 2012, 1 Night)"]
    B --> C["14 Months Iteration: Sushi, Walls, Monsters (570 Emails)"]
    C --> D["Threes! iOS Launch (Feb 6, 2014, USD 1.99 Paid)"]
    D --> E["App Store Clones: Fives & Veewo 1024 (Feb-Mar 2014)"]
    E --> F["Saming's 2048 (Web Adaptation)"]
    F --> G["Gabriele Cirulli's 2048 (Mar 9, 2014, MIT GitHub)"]
    G --> H["4M+ Players in <1 Week + Ketchapp Ad-Funded Clone"]
    G --> I["15 Clones/Day -> Doge / Tetris / AI Expectiminimax"]
    D --> J["Threes! Free Opt-In Video Credits (Jun 2015) + Steam (Feb 2024)"]
```

Within **weeks** of *Threes!*'s February 6, 2014 launch, free imitators flooded mobile stores—most blatantly Veewo Studio's *1024*, whose App Store copy initially boasted **"No need to pay for Threes"** ([Wikipedia, 2026](https://en.wikipedia.org/wiki/2048_(video_game))). A developer known as Saming adapted *1024* to the browser as *2048*, and nineteen-year-old **Gabriele Cirulli** rewrote his own polished CSS/JS edition over one weekend to test whether he could code a game from scratch, releasing it on GitHub under the **MIT License** on March 9, 2014 ([Wikipedia, 2026](https://en.wikipedia.org/wiki/2048_(video_game))). Zero friction (instant desktop/mobile URL, no \$1.99 paywall, snappy full-slide animations, and a shareable tweet button) detonated across Hacker News and Reddit, pulling **4 million+ visitors in under a week**—and inadvertently clearing a runway for Ketchapp's ad-monetized App Store clone, while *Threes!* developers felt "puzzled" and compared *2048* to *Commander Keen* eclipsing *Super Mario Bros.* ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Threes)).

---

## 4. Spatial Grid / Board Atlas & Readability Analysis

Both games share a **4×4 (16-cell)** board with zero obstacles, zero levels, and zero timers—every ounce of strategic richness emerges from **movement topology**, **spawn location**, and **visual hierarchy**.

- **1-Tile Shift vs. Full-Row Slide:** In *Threes!*, swiping left moves every unblocked card **at most one square left**. This granular control forces *local* planning: you can leave an empty gap open inside a row or nudge a pair together slowly while holding back a third card. Crucially, *Threes!* supports **live peek dragging**: as your thumb slides halfway across the glass, movable cards slide partially while blocked cards lock with subtle resistance, and viable merges pulse with brightness—effectively serving as a real-time tactile legality validator with zero text rules. By contrast, *2048* **slams every tile to the far wall** along the swipe vector until colliding with an edge or different value. That single change lowers execution friction and produces exhilarating multi-merge domino cascades (`2+2→4`, `4+4→8` in one swipe), making *2048* dramatically easier to parse at a glance—and far more vulnerable to degenerate corner camping.
- **Deterministic Edge Entry vs. Blind Random Spawn:** In *Threes!*, the incoming tile enters **strictly from the opposite edge of your swipe**, and **only into a row or column that actually shifted** ([Bickford, 2014](https://nbickford.wordpress.com/2014/04/18/how-to-beat-threes-and-2048/)). A preview tray above the board explicitly reveals the next card's color (blue = `1`, red/pink = `2`, white = `3+`, and a `+` sign when a bonus high card is queued). Players therefore *choose* where the next piece lands. In *2048*, the newly spawned `2` or `4` pops blindly into **any random empty square** with zero advance preview—trading surgical spatial control for tension during tight late-game recoveries.
- **Color, Typography & Personality:** *Threes!* separates its asymmetric addends (`1` = sky blue, `2` = coral-red/magenta) from white `3×2^n` cards via **high-contrast color blocks**, cream beveled card rims housing tiny minimalist eyes and mouths, and distinctive voice clips recorded by indie-developer friends (e.g., the `384` tile's pirate personality with an eyepatch, [Wikipedia, 2026](https://en.wikipedia.org/wiki/Threes)). *2048* strips away character art completely in favor of warm beige/taupe UI cards ramping sequentially from pale sand (`2`, `4`) through peach/orange (`8`, `16`) into glowing saturated gold (`2048`), yielding instant heatmap readability at the cost of emotional charm.

---

## 5. Tile / Deck Roster & Rule Behavior Ledger

The divergence between the two games is crystalized in their **card registries** and **RNG draw architectures**.

| Game / Tile Class | Values / Visual Cue | Merge Rule & Spawn Probability | Scoring Contribution |
| :--- | :--- | :--- | :--- |
| ***Threes!* Blue `1`** | Solid sky-blue card, white `1` | Merges **only with `2`** to form `3`; **4 copies** per 12-card deck | **`0` points** (space-wasting liability if stranded) |
| ***Threes!* Red/Pink `2`** | Solid coral/magenta card, white `2` | Merges **only with `1`** to form `3`; **4 copies** per 12-card deck | **`0` points** (asymmetric partner to `1`) |
| ***Threes!* White `3`** | White card, dark numeral `3`, tiny bottom-rim face | Merges with identical `3` → `6`; **4 copies** per 12-card deck | **`3` points** (`3^1`) |
| ***Threes!* Bonus High Cards** | White cards (`6` through `768`, shown as `+` preview) | When max board tile ≥ `48` (early analysis noted `>24`), **1-in-21** (`~4.76%`) draw pulls from `6` up to `max_tile / 8` ([Bickford, 2014](https://nbickford.wordpress.com/2014/04/18/how-to-beat-threes-and-2048/)) | Scales exponentially (`9` to `19,683` pts) |
| ***Threes!* Top Tier & Secret 13th Card** | `6,144` (max normal) → **Triangle (`12,288`)** | Merging two `6,144` cards reveals the **13th triangle character** and **ends the run immediately** (documented by `Threesporn` in 2017, [Wikipedia, 2026](https://en.wikipedia.org/wiki/Threes)) | `6,144` = **`531,441` points** (`3^11`) |
| ***2048* Spawn Tile `2`** | Matte light-beige tile, dark numeral `2` | Memoryless **`90%` spawn probability** in random empty square ([Wikipedia, 2026](https://en.wikipedia.org/wiki/2048_(video_game))) | `0` on spawn; `+4` on `2+2` |
| ***2048* Spawn Tile `4`** | Slightly warmer cream tile, dark numeral `4` | Memoryless **`10%` spawn probability** in random empty square | `0` on spawn; `+8` on `4+4` |
| ***2048* Merged Powers `8` → `131,072`** | Escalating orange/red/gold glowing squares | Equal pairs only; **one merge per tile per move** (`[2,2,2,2]` → `[4,4,_,_]`; `[2,2,2,_]` → `[4,2,_,_]`). Theoretical ceiling: **`131,072`** ([Wikipedia, 2026](https://en.wikipedia.org/wiki/2048_(video_game))) | **Cumulative merge sum** (`+C` when `A+B=C`) |

Notice the genius of *Threes!*'s **12-card deck randomizer** (`4×1, 4×2, 4×3`, reshuffled when exhausted—akin to *Tetris*'s 7-bag). Because memoryless RNG can dump seven `1`s consecutively and kill a skilled board, the deck guarantees parity between `1`s and `2`s every 12 turns, letting experts **count cards** ([Bickford, 2014](https://nbickford.wordpress.com/2014/04/18/how-to-beat-threes-and-2048/)).

---

## 6. Mechanical, Combo & Economy Taxonomy & Quantitative Breakdown

Below is *Threes!*'s exact scoring curve—where face value `x = 3 × 2^(k-1)` and **point value equals `3^k`**, i.e., `3^(log₂(x/3)+1)` ([Bitsplitting, 2014](https://bitsplitting.org/2014/02/11/threes-scoring/); [Gamezebo, 2014](https://www.gamezebo.com/walkthroughs/threes-walkthrough/))—contrasted against *2048*'s additive merge-score model.

| Merge Step `k` | *Threes!* Face Value | *Threes!* End-Board Score (`3^k`) | Net Gain vs. Two Parents (`3^k - 2×3^(k-1)`) | *2048* Power Tile (`2^(k+1)`) | *2048* Direct Merge Award |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 0 | `1` / `2` | `0` | — | `2` | `0` (spawn) |
| 1 | `3` | `3` | `+3` (from `1+2`) | `4` | `+4` |
| 2 | `6` | `9` | `+3` | `8` | `+8` |
| 3 | `12` | `27` | `+9` | `16` | `+16` |
| 4 | `24` | `81` | `+27` | `32` | `+32` |
| 5 | `48` | `243` | `+81` | `64` | `+64` |
| 6 | `96` | `729` | `+243` | `128` | `+128` |
| 7 | `192` | `2,187` | `+729` | `256` | `+256` |
| 8 | `384` | `6,561` | `+2,187` | `512` | `+512` |
| 9 | `768` | `19,683` | `+6,561` | `1,024` | `+1,024` |
| 10 | `1,536` | `59,049` | `+19,683` | `2,048` (**Win**) | `+2,048` |
| 11 | `3,072` | `177,147` | `+59,049` | `4,096` | `+4,096` |
| 12 | `6,144` | `531,441` | `+177,147` | `8,192` | `+8,192` |

**Why *Threes!* Feels Deeper Than *2048*:**
1. **The `3^k` Incentive Gradient:** Merging two `192`s (`4,374` combined) into a `384` (`6,561`) multiplies their score by **1.5×** (`+2,187` net). Because points are tallied *only* at run end from surviving cards, players are rewarded purely for **consolidation and survival**.
2. **Breaking the "Corner Snake":** In *2048*, parking the top tile in one corner with descending values along a snake path lets players stick to **three directions** (`Down`, `Right`, `Left`), rarely pressing `Up`. Both *Threes!* creators claimed to have **beaten *2048* on their first attempts** ([Wikipedia, 2026](https://en.wikipedia.org/wiki/2048_(video_game)); [Threes Emails](https://asherv.com/threes/threemails/)). Conversely, *Threes!*'s **1-cell shift** and **`1+2` impedance** punish camping—a stranded `1` next to a `96` blocks the corner until you intentionally pull a `2` beside it.

**AI Benchmarks:** Walt Destler's *Threesus* packed the board into a **64-bit integer** (4 bits/cell) using depth-6 search with survival weights (`+3` empty cell, `+2` matching pair, `-5` trapped low card, `+6` corner anchor) ([Bickford, 2014](https://nbickford.wordpress.com/2014/04/18/how-to-beat-threes-and-2048/); [Destler, 2014](http://blog.waltdestler.com/2014/04/threesus.html)). For *2048*, expectiminimax + endgame tablebases (1,200 simulated games, 2025) hit **`99.9%`** for `16,384`, **`86.1%`** for `32,768`, and **`8.4%`** for `65,536` (`Disclosed Actual` benchmark, [Wikipedia, 2026](https://en.wikipedia.org/wiki/2048_(video_game))).

---

## 7. Walkthrough-Grounded Signature-Systems Analysis

**1. Reading a Live *Threes!* Midgame Board ([AppleNApps, 2014](https://www.youtube.com/watch?v=_BaHsPeAlww)):**
Inspecting `threes_yt__BaHsPeAlww.jpg` exposes *Threes!*'s tactical tension in one frame: Row 1 `[_ | 3 | _ | 3]`, Row 2 `[3 | 2 | 96 | 1]`, Row 3 `[1 | 3 | 96 | 12]`, Row 4 `[_ | 3 | 3 | 6]`; **`next` shows a pink `2` card**. Two `96`s sit vertically in column 3 ready to fuse into `192` (`2,187` pts) on `Up` or `Down`—yet swiping **`Down`** opens the top edge across every shifting column, risking that the incoming **`2`** drops above `192` instead of above `1`. Sirvo deliberately cut **Undo** on November 27, 2013 ("Asher Kills Undos," [Threes Emails](https://asherv.com/threes/threemails/)) so every swipe carries weight.

**2. Reading a *2048* Victory Board (`game_2048_wiki_02.png`):**
Row 1 `[_ | _ | _ | 2]`, Row 2 `[_ | _ | 4 | _]`, Row 3 `[_ | 8 | 16 | 2]`, Row 4 `[4 | 4 | 4 | 2048]`, **`SCORE 20212` / `BEST 20212`**, with seven open squares and a glowing `2048` anchored bottom-right beneath **`You win!`** (`Keep going` / `Try again` / **`Tweet 79.8K`**). Where *Threes!* omits any "Game Over" screen and celebrates each newly unlocked number with confetti, *2048* hands casual players a clean, shareable **milestone victory** ~15 minutes in.

**3. Session Length & Free Pivot:** Sirvo targeted `<10`-minute commutes, yet telemetry showed **average sessions ran ~20 minutes** ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Threes)). In June 2015, Hidden Variable Studios launched *Threes! Free*—an **opt-in rewarded-video arcade model** (watch 1 ad = 3 play credits, zero forced pop-ups, zero IAP; buy premium to remove ads, [Eurogamer, 2015](https://www.eurogamer.net/you-can-now-play-threes-free-on-ios-android)).

---

## 8. Design Post-Mortem — Peak Brilliance vs. Worst Friction Point

**Peak Brilliance:** *Threes!* remains a benchmark of touchscreen elegance (`92` Metacritic, `10/10` Eurogamer): **live peek-drag**, **12-card balanced deck**, **1-tile surgical shift**, and **end-state `3^k` scoring**, elevated by warm audio and charming tiny card faces. Meanwhile, *2048*'s **accidental brilliance** lay in **zero-friction virality**: symmetric powers of two, full-row sliding, zero paywall, and an explicit `2048` finish line created an unforgettable browser sensation and CS/AI testbed.

**Worst Friction Point:** For *Threes!*, **IP exposure and slow cross-platform parity**: **game rules cannot be copyrighted**, and staggered **\$1.99** iOS exclusivity (skipping Android for 5 weeks and web for 22 months) left an open vacuum seized by *Fives*, *1024*, *2048*, and Ketchapp—worsened by **93% piracy in China**. Conversely, *2048*'s flaw is **solved corner-snake monotony**, where mastery reduces play to three repetitive directions punctured only by unlucky `4` spawns.

---

## 9. Visual & UI Evidence

![Threes! iOS portrait gameplay capture showing next pink card preview above a 4x4 grid with blue 1s, pink 2, white 3/6/12/96 cards, and two stacked 96 cards in column 3](../screenshots/threes_yt__BaHsPeAlww.jpg)

*Figure 10.1 — Original iOS portrait layout of* Threes! *(capture by [AppleNApps](https://www.youtube.com/watch?v=_BaHsPeAlww)). Top `next` chute previews an unnumbered pink card (`2`), flanked by `menu` and `challenges`. Two `96` cards sit stacked in column 3 ready to fuse; tiny eyes and mouths line the cream bottom bevels of the white `3`, `6`, `12`, and `96` cards.*

![2048 web edition victory screenshot showing a 4x4 beige grid, score and best 20212, You win! overlay, Keep going and Try again buttons, and a glowing gold 2048 tile in the bottom-right corner](../screenshots/game_2048_wiki_02.png)

*Figure 10.2 — Gabriele Cirulli's open-source web edition of* 2048 *(Wikimedia Commons archival capture, 2014). Score and Best read **`20212`**; seven empty squares remain beside the glowing gold **`2048`** tile behind the `You win!` modal (`Keep going`, `Try again`, and **`Tweet 79.8K`**).*

---

## 10. Senior PM Product Takeaways (Adopt Today vs. Retire / Modernize)

| Strategic Dimension | Adopt Today | Retire / Modernize |
| :--- | :--- | :--- |
| **Randomizer Fairness** | **Bag/deck randomizers** (*Threes!*'s 12-card stack) + visible `next` preview so players own mistakes. | Memoryless spawns that starve pairs or pop tiles blindly anywhere. |
| **Tactile Touch Input** | **Continuous peek-dragging** showing live movement previews as zero-text onboarding. | Post-swipe black-box resolution that obscures move legality. |
| **Milestone Psychology** | Clear **mid-run victory landmarks** (`2048`) + endless continuation (`Keep going`) + share widgets. | Endless grids with no celebratory midpoint to screenshot and share. |
| **Clone Defense** | **Simultaneous web/iOS/Android/Steam launch** + distinctive brand/audio craft (rules lack copyright). | Staggered \$1.99 single-platform launches inviting ad-funded clones to steal search intent. |
| **Ethical F2P Fallback** | Opt-in **rewarded-video credits** (*Threes! Free*) paired with a one-time premium buyout. | Unmonetized web vacuums handed over to third-party ad-wrapper cloners. |

---

## 11. References & Primary Sources

1. Sirvo LLC / Asher Vollmer & Greg Wohlwend (2014). *THREES — The Threes Emails* (~45,000-word development journal) & official site. [https://asherv.com/threes/threemails/](https://asherv.com/threes/threemails/) · [https://asherv.com/threes/](https://asherv.com/threes/)
2. Wikipedia. *Threes*. [https://en.wikipedia.org/wiki/Threes](https://en.wikipedia.org/wiki/Threes)
3. Wikipedia. *2048 (video game)*. [https://en.wikipedia.org/wiki/2048_(video_game)](https://en.wikipedia.org/wiki/2048_(video_game))
4. AppleNApps (YouTube capture, oEmbed verified). *Threes! iOS Gameplay 'N Action*. [https://www.youtube.com/watch?v=_BaHsPeAlww](https://www.youtube.com/watch?v=_BaHsPeAlww)
5. Game Informer (June 20, 2014). *Tetris' Creators Meet The Designer Of Threes* [Video]. [https://www.youtube.com/watch?v=clLybEo72FU](https://www.youtube.com/watch?v=clLybEo72FU)
6. DavidPlays (April 1, 2014). *THREES! The Original Puzzle Number Game (2048 Game)* [Video]. [https://www.youtube.com/watch?v=WfVN3PTgV0A](https://www.youtube.com/watch?v=WfVN3PTgV0A)
7. Nick Bickford (April 18, 2014). *Algorithms for Threes and 2048*. [https://nbickford.wordpress.com/2014/04/18/how-to-beat-threes-and-2048/](https://nbickford.wordpress.com/2014/04/18/how-to-beat-threes-and-2048/)
8. Walt Destler (April 5, 2014). *Threesus! — Walt Writes Games*. [http://blog.waltdestler.com/2014/04/threesus.html](http://blog.waltdestler.com/2014/04/threesus.html)
9. Bitsplitting.org (February 11, 2014). *Threes Scoring*. [https://bitsplitting.org/2014/02/11/threes-scoring/](https://bitsplitting.org/2014/02/11/threes-scoring/)
10. Gamezebo (February 10, 2014). *Threes! Walkthrough*. [https://www.gamezebo.com/walkthroughs/threes-walkthrough/](https://www.gamezebo.com/walkthroughs/threes-walkthrough/)
11. Eurogamer (June 12, 2015). *You can now play Threes! Free on iOS, Android*. [https://www.eurogamer.net/you-can-now-play-threes-free-on-ios-android](https://www.eurogamer.net/you-can-now-play-threes-free-on-ios-android)
12. Game Informer (June 11, 2015). *Free Version Of Threes Hits iOS And Google Play Today*. [https://gameinformer.com/b/news/archive/2015/06/11/free-version-of-threes-hits-ios-and-google-play-today](https://gameinformer.com/b/news/archive/2015/06/11/free-version-of-threes-hits-ios-and-google-play-today)
13. Pocket Gamer (July 7, 2014). *Threes! is the free iOS app of the week at Starbucks*. [https://www.pocketgamer.com/threes/threes-is-the-free-ios-app-of-the-week-at-starbucks/](https://www.pocketgamer.com/threes/threes-is-the-free-ios-app-of-the-week-at-starbucks/)
14. MobileSyrup (February 7, 2014). *Threes! is the Flappy Bird of good games*. [https://mobilesyrup.com/2014/02/07/threes-is-the-flappy-bird-of-good-games/](https://mobilesyrup.com/2014/02/07/threes-is-the-flappy-bird-of-good-games/)
15. The New Disruptors (May 8, 2014). *Threes A Magic Number with Greg Wohlwend (Episode 74)*. [https://newdisrupt.org/2014/05/08/2014-5-8-threes-a-magic-number-with-greg-wohlwend-episode-74/](https://newdisrupt.org/2014/05/08/2014-5-8-threes-a-magic-number-with-greg-wohlwend-episode-74/)

[← Topic Index](../README.md) | [← Previous](./12_candy_crush_saga.md) | [Next →](./14_tetris_effect.md)
