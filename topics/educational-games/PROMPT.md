# Monograph Prompt Archive — Educational, Constructivist & Skill-Acquisition Games (1971–2026)

> [!NOTE]
> **Section 1 preserves the author's original verbatim prompt** (provided 2027-01-01). Section 2 records the four clarifying interview decisions, and Section 3 documents the finalized 37-chapter monograph specification.

Use [genre_monograph.md](../../prompts/genre_monograph.md) and [new_chapter.md](../../prompts/new_chapter.md) alongside this archive when adding future chapters or interactive companions.

## 1. Original Verbatim Prompt

```text
You are a senior product manager at a game design company. You are going to build education games but need to compile a very detailed (almost PhD thesis level) explaining: 

The history of this genre. The different types of mechanics, what worked well, what didn't. 

A overview of the games with critics pros and cons. What new mechanism they had. 

Then for the top games, a very detailed look at the features of the game. Use walk through videos to compile as much information. 

(I expect each game to be roughly 5 pages of concise research)

Then I need a overview of things like, art styles, platform etc. For each category (and you can define more) talk about what worked, what didn't, again with detailed summaries, screenshots, etc. The "Cross-Cutting Thematic Analysis & Senior PM Commercial Strategy" section is especially useful.


All in all I think this task will take a few sub agents, watching YouTube, doing deep research. The result should be one long compiled document. Use the same format / output as the existing game analysis documentation.

I would like references cited, and ideally you re-read reference material than doing it from memory


And you can ask me questions before you get started
```

## 2. Clarifying Interview Decisions (2027-01-01)

1. **Subgenre Boundaries & Exclusions (Full-Spectrum 1971–2026, 56 Surveyed Titles across 7 Lineages):**
   - **Included:**
     1. *Historical, Geographic & Civic Discovery Sims* (*The Oregon Trail*, *Where in the World Is Carmen Sandiego?*, *The Amazon Trail*, *Sid Meier's Civilization* series, *Democracy 3 / 4*, *Valiant Hearts: The Great War*, *Eco*, *Assassin's Creed Discovery Tour*)
     2. *Foundational Early Literacy, Numeracy & Edutainment Suites* (*Reader Rabbit*, *Math Blaster!*, *Number Munchers*, *JumpStart 1st Grade*, *The Magic School Bus Explores the Human Body*, *Freddi Fish and the Case of the Missing Kelp Seeds*, *ABCmouse.com Early Learning Academy*, *Endless Alphabet*)
     3. *Constructivist Logic, Algebraic Toys & Montessori/Tactile Math* (*Rocky's Boots*, *Robot Odyssey*, *Logical Journey of the Zoombinis*, *ST Math*, *DragonBox Algebra 5+ / 12+*, *Slice Fractions*, *Brilliant*, *Pok Pok Playroom*)
     4. *Programming, Computational Thinking & Hardware Engineering* (*Logo / Apple Logo*, *The Incredible Machine*, *Lightbot*, *Shenzhen I/O*, *Human Resource Machine*, *7 Billion Humans*, *Swift Playgrounds*, *Turing Complete*)
     5. *Physics, Scientific Systems & "Stealth Learning" Sandboxes* (*SimCity*, *Widget Workshop*, *Spore*, *Universe Sandbox*, *Minecraft & Minecraft Education*, *Kerbal Space Program*, *Plague Inc.*, *Terra Nil*)
     6. *Language, Typing, Music & Cognitive Daily-Habit Skill Apps* (*Mavis Beacon Teaches Typing*, *The Typing of the Dead*, *Brain Age: Train Your Brain in Minutes a Day!*, *Duolingo*, *Rocksmith 2014*, *Yousician*, *Epistory: Typing Chronicles*, *Wagotabi: A Japanese Journey*)
     7. *Synchronous Social Game Shows, Meta-RPG Wrappers & Home-B2C Flywheels* (*You Don't Know Jack*, *Big Brain Academy*, *Prodigy Math*, *Kahoot!*, *QuizUp*, *Gimkit*, *Blooket*, *ChessKid*)
   - **Excluded / Cross-Linked:** Non-game corporate HR/compliance slideshows, military/surgical/FAA VR procedural simulators, and un-gamified static LMS flashcard utilities. Narrative deduction/language-decipherment mysteries (*Chants of Sennaar*, *Return of the Obra Dinn*) cross-link to [Detective, Deduction & Information-Gated Mystery Games ("Metroidbrainias")](../deduction-and-metroidbrainias/README.md); classic adventure grammar cross-links to [Point-and-Click Adventure Games](../point-and-click/README.md); general storefront discovery, convention ROI, publisher waterfalls, and regional PPP pricing cross-link to [The Indie Game Marketing, Conventions & Publishing Playbook](../indie-marketing-publishing/README.md).
2. **B2C Consumer Direct Commercial Priority:**
   - Part IV commercial unit economics, pricing, UA, retention benchmarks, product profiles, execution playbooks, and Part V's 25-point greenlight rubric prioritize **B2C Consumer Direct** (App Store / Google Play parent-paid kids apps & adult self-learner subscriptions + Steam / Switch / PC / Console premium indie "stealth learning" and constructivist games).
   - Institutional K–12 district RFP procurement is excluded as a primary GTM target; classroom multiplayer & meta-RPG titles (*Prodigy Math*, *Kahoot!*, *Blooket*, *Gimkit*, *Minecraft Education*) are analyzed for their **social/party game mechanics** and **school-to-home viral B2C consumer subscription flywheels**.
3. **All Five Education-Specific Design, Learning-Science & PM Pillars Included:**
   - Intrinsic mechanical integration vs. "chocolate-covered broccoli" (Habgood & Ainsworth, Papert constructionism).
   - Adaptive mastery, Bayesian Knowledge Tracing (BKT), Item Response Theory / Elo (*Birdbrain*), and Spaced Repetition (SRS / Half-Life Regression / FSRS).
   - Synchronous social game shows, multiplayer catch-up loops, and meta-RPG wrappers (*Kahoot!*, *Blooket*, *Gimkit*, *Prodigy Math*).
   - Efficacy measurement, Randomized Controlled Trials (RCTs), Valerie Shute's Stealth Assessment, and translating learning-gain claims into B2C conversion without violating FTC deceptive-claim law (*Lumosity* \$2M FTC settlement vs. *Brain Age* / *Duolingo* / *DragonBox*).
   - Buyer-vs.-User split UX, COPPA (including 2025–2026 updates) / GDPR-K / Apple Kids Category & Google Families Policy compliance, ethical monetization, and parent/learner progress telemetry dashboards.
4. **Scale & Per-Case-Study Depth:**
   - **37-chapter monograph** (`topics/educational-games/`): **56 surveyed games** across 7 lineages, **20 walkthrough-grounded 11-section case studies** (~2,800–3,500 words / ~5–6 concise pages each) across 4 chronological eras, **13 Part IV cross-cutting craft, learning-science, engineering, B2C monetization, profile, playbook, GTM, and scorecard chapters**, and **Part V Executive Synthesis, 25-Point B2C Senior PM Greenlight Rubric & Master Consolidated Bibliography**, compiled into bound Typst PDF + EPUB 3.3 editions and the GitHub Pages static site.

## 3. Finalized Monograph Specification

- **Category & Slug:** `"category": "genre"` · `topics/educational-games/`
- **Series Volume:** **Volume VII** of *Video Game Design Research*
- **Compiled Output Stem:** `educational_games_thesis` (PDF & EPUB 3.3 + HTML Pages)
- **Coverage Window:** `1971–2026`
- **Total Chapters:** **37 chapters across 5 parts**
  - **Part I (Ch. 1–2):** 55-year historical evolution (`01_history_of_genre.md`) & pedagogical-mechanical taxonomy (`02_mechanics_taxonomy.md`).
  - **Part II (Ch. 3):** Critical compendium of **56 landmark games** across 7 evolutionary branches (`03_critical_game_compendium.md`).
  - **Part III (Eras 1–4, 20 Case Studies, 11-Section Anatomy):**
    - *Era 1 (1971–1989):* *The Oregon Trail*, *Rocky's Boots & Robot Odyssey*, *Math Blaster! & Number Munchers*, *Where in the World Is Carmen Sandiego?*, *SimCity*
    - *Era 2 (1993–2005):* *The Incredible Machine*, *Freddi Fish and the Case of the Missing Kelp Seeds & Humongous Junior Adventures*, *Logical Journey of the Zoombinis*, *Mavis Beacon Teaches Typing vs. The Typing of the Dead*, *Brain Age: Train Your Brain in Minutes a Day!*
    - *Era 3 (2011–2018):* *Minecraft & Minecraft Education*, *Kerbal Space Program*, *DragonBox Algebra 5+ / 12+ & DragonBox Numbers*, *Rocksmith 2014*, *Human Resource Machine & 7 Billion Humans*
    - *Era 4 (2018–2026):* *Assassin's Creed Discovery Tour*, *Duolingo*, *Prodigy Math, Kahoot! & Blooket*, *Turing Complete* *(2.0 July 2026 Early Access overhaul)*, *Endless Alphabet & Pok Pok Playroom*
  - **Part IV (Ch. 4–16, 13 Chapters):** Intrinsic integration vs. "chocolate-covered broccoli" · Adaptive mastery, BKT/IRT/Elo & SRS · Synchronous social game shows & RPG wrappers · Efficacy, RCTs, stealth assessment & FTC claim law · Buyer-vs.-user split, COPPA/GDPR-K/Kids Category & parent telemetry · Art styles, cognitive load & age-banded craft · Target B2C platforms & developmental motor UX · Zero-shame onboarding, scaffolding fade, productive failure & instructional audio · Engine/tooling stacks, deterministic sandboxes & 2026 AI tutors · B2C consumer monetization & unit economics · 5 contrasting B2C product profiles · Execution playbooks, 90-day comprehension slices & GTM · 100-Point BARS comparative evaluation scorecard across 20 calibrated benchmarks.
  - **Part V (`37_synthesis_rubric_and_master_bibliography.md`):** Executive synthesis (8 structural laws), dual-track B2C 25-point Senior PM stage-gate greenlight rubric, gate-by-gate operationalization guide, colophon, and deduplicated master consolidated bibliography.
