# Table of contents

[Repository home](README.md) · [Units layout and rules](units/README.md) · [Standards](docs/standards/README.md)

Python B (Grade 8, AI + Python), in the order of the Ministry master table. Every unit has an entry page; the unit name links to it. The strings, lists and later blocks are taught in a different order than listed: see [`course-map.md`](course-map.md) ("Teaching order") and [`class-progress.md`](class-progress.md). The background paper is not yet added for any unit.

## Course units

| # | Unit (official lessons) | Hours | Background paper | Unit plan | Lessons | Assessment | Status |
|---|---|---|---|---|---|---|---|
| 1 | [Python A Review, lessons 1.0–2.3](units/u1-python-a-review/README.md) | 6 academic hours | planned | [plan](units/u1-python-a-review/unit-plan.md) | 3 lessons | [test sheets](units/u1-python-a-review/assessment) | 2 of 3 approved, rest awaiting approval |
| 2 | [AI2 Year Opening, lessons 3.0–3.2](units/u2-ai2-year-opening/README.md) | 4 academic hours | planned | [plan](units/u2-ai2-year-opening/unit-plan.md) | 2 lessons | - | built, awaiting approval |
| 3 | [Functions, lessons 4.1–4.6](units/u3-functions/README.md) | 6 academic hours | planned | [plan](units/u3-functions/unit-plan.md) | 1 consolidated review deck (3 lessons superseded) | [computer lab](units/u3-functions/assessment/functions-review-lab-he.md) | approved (12 Dec 2026) |
| 4 | [Bringing AI into Code (API), lessons 5.0–6.2](units/u4-api/README.md) | 4 academic hours | planned | [plan](units/u4-api/unit-plan.md) | 2 lessons | - | built, awaiting approval |
| 5 | [Strings, lessons 7.1–8.7](units/u5-strings/README.md) | 8 academic hours | planned | [plan](units/u5-strings/unit-plan.md) | 4 lessons | - | built, awaiting approval |
| 6 | [Advanced Language Model, lessons 10.0–11.3](units/u6-advanced-language-model/README.md) | 6 academic hours | planned | [plan](units/u6-advanced-language-model/unit-plan.md) | 3 lessons | - | built, awaiting approval |
| 7 | [Lists, lessons 9.1–9.5, 12.0–14.5](units/u7-lists/README.md) | 10 academic hours | planned | [plan](units/u7-lists/unit-plan.md) | 5 lessons | - | built, awaiting approval |
| 8 | [Classification, lessons 16.0–19.1](units/u8-classification/README.md) | 8 academic hours | planned | [plan](units/u8-classification/unit-plan.md) | 4 lessons | - | built, awaiting approval |
| 9 | [Recommender Systems, lessons 20.0–22.1](units/u9-recommender-systems/README.md) | 8 academic hours | planned | [plan](units/u9-recommender-systems/unit-plan.md) | 4 lessons | - | built, awaiting approval |

"Background paper: planned" means it is to be supplied by the owner; there is no link until the file exists.

## Other components

| Component | What it is |
|---|---|
| [`course-map.md`](course-map.md) | Schedule, minute budget and meeting log for all 30 meetings |
| [`class-progress.md`](class-progress.md) | What the class has actually been taught |
| [`docs/official-numbering.md`](docs/official-numbering.md) | Official lesson numbers: how every meeting is named |
| [`docs/annual-strategy.md`](docs/annual-strategy.md) | Year-wide pedagogical strategy |
| [`docs/instructions-exam-focus-plan.md`](docs/instructions-exam-focus-plan.md) | Instructions for a session that builds the exam-focus plan, trackers and student page for the 17 Mar 2027 mafmar |
| [`docs/plan-to-mafmar-2027-03-17.md`](docs/plan-to-mafmar-2027-03-17.md) | Exam-first teaching plan to the mafmar of Wed 17 Mar 2027: scope, dated meetings, tests and rehearsals |
| [`docs/mafmar-plan-python-b-he.html`](docs/mafmar-plan-python-b-he.html) | Student page (Hebrew): what is on the exam, what is not, the dated timeline |
| [`docs/ministry-teaching-materials.md`](docs/ministry-teaching-materials.md) | Index of the Ministry decks and worksheets (source of truth) and the rulebook |
| [`docs/ministry-source/`](docs/ministry-source) | The official Ministry PDFs (program, circular, clarifications, the mafmar focus document) |
| [`docs/standards/`](docs/standards/README.md) | Governing standards for this repository |
| [`python-b-built/`](python-b-built/README.md) | Empty staging folder kept as a record of the build process (not a unit) |
| [`exam-prep/`](exam-prep) | Cross-unit test-prep review sessions (mixed labs), not tied to one unit — starts with [`2026-12-27-pre-test-review/`](exam-prep/2026-12-27-pre-test-review/README.md) |
| [`tools/`](tools) | Deck patch kit, live-deck, countdown, worksheet builders, lesson-deck generator, structure checks |

## Lessons by unit

### [Python A Review, lessons 1.0–2.3](units/u1-python-a-review/README.md)

- Lessons 1.0–1.1 · `for`-Loop Review — Range Forms, Counting and Categorizing: [md](units/u1-python-a-review/lessons/L01-the-shirt-order.md) · [html](units/u1-python-a-review/lessons/L01-the-shirt-order.html)
- Lessons 1.2–1.4 · Counting Rounds — `for`, `range` and the Five-Scores Analyzer: [md](units/u1-python-a-review/lessons/L02-counting-rounds.md) · [html](units/u1-python-a-review/lessons/L02-counting-rounds.html)
- Lessons 2.0–2.3 · Until It's Done — the `while` Loop, the Stop Condition and Loops That Never End (Unit Checkpoint): [md](units/u1-python-a-review/lessons/L03-until-its-done.md) · [html](units/u1-python-a-review/lessons/L03-until-its-done.html)

### [AI2 Year Opening, lessons 3.0–3.2](units/u2-ai2-year-opening/README.md)

- Lessons 3.0–3.1 · AI or Not? A Greeting for Grandma Sarah — Classic Code vs AI: [md](units/u2-ai2-year-opening/lessons/L01-ai-or-not.md) · [html](units/u2-ai2-year-opening/lessons/L01-ai-or-not.html) · [slide deck draft](units/u2-ai2-year-opening/lessons/L01-ai-or-not/slides-draft-he.html)
- Lessons 3.1–3.2 · How Does a Computer See Without Eyes? Quick, Draw!, Data and the Road Ahead: [md](units/u2-ai2-year-opening/lessons/L02-quick-draw.md) · [html](units/u2-ai2-year-opening/lessons/L02-quick-draw.html) · [slide deck draft](units/u2-ai2-year-opening/lessons/L02-quick-draw/slides-draft-he.html)

### [Functions, lessons 4.1–4.6](units/u3-functions/README.md)

**Taught as one consolidated session, approved by the teacher (12 Dec 2026)** after two rounds of external pedagogical review: [`functions-review-slides-draft-he.html`](units/u3-functions/functions-review-slides-draft-he.html) — parameters and their order, `return` vs `print`/`None`, local vs global, `global`. It did not fit one meeting: parameters/`return` were taught 13 Dec and recapped/completed 20 Dec; local/global scope is planned for its own meeting, 10 Jan 2027 (P8 — pushed from 27 Dec, which became a 90-minute test-prep review for the 3 Jan test instead, see [`exam-prep/2026-12-27-pre-test-review/`](exam-prep/2026-12-27-pre-test-review/README.md)), with a new focused deck, [`scope-review-slides-he.html`](units/u3-functions/scope-review-slides-he.html) (not yet approved or taught). The three lessons below are superseded for teaching and kept only as archived background material, not separately approved. Computer labs: [`assessment/functions-review-lab-he.md`](units/u3-functions/assessment/functions-review-lab-he.md) · [`.docx`](units/u3-functions/assessment/functions-review-lab-he.docx) (parameters/`return`) and [`assessment/scope-practice-lab-he.md`](units/u3-functions/assessment/scope-practice-lab-he.md) (local/global, planned 10 Jan 2027).

- *(superseded)* Lessons 4.1–4.2 · Several Parameters and `return`: [md](units/u3-functions/lessons/L01-parameters-and-return.md) · [html](units/u3-functions/lessons/L01-parameters-and-return.html)
- *(superseded)* Lessons 4.4–4.5 · Practice — Returning Functions and Loops Inside Functions: [md](units/u3-functions/lessons/L02-returning-functions-practice.md) · [html](units/u3-functions/lessons/L02-returning-functions-practice.html)
- *(superseded)* Lessons 4.3, 4.6 · Local and Global Variables: [md](units/u3-functions/lessons/L03-local-and-global.md) · [html](units/u3-functions/lessons/L03-local-and-global.html)

### [Bringing AI into Code (API), lessons 5.0–6.2](units/u4-api/README.md)

- Lessons 5.0–5.2 · What Is an API? The Gemini Call, f-Strings, and the `ask_the_ai` Wrapper: [md](units/u4-api/lessons/L01-the-gemini-call.md) · [html](units/u4-api/lessons/L01-the-gemini-call.html)
- Lessons 6.1–6.2 · The "Balanced Day" Project: [md](units/u4-api/lessons/L02-balanced-day.md) · [html](units/u4-api/lessons/L02-balanced-day.html)

### [Strings, lessons 7.1–8.7](units/u5-strings/README.md)

- Lesson 7.1 · A String Is an Ordered Sequence: [md](units/u5-strings/lessons/L01-a-string-is-a-sequence.md) · [html](units/u5-strings/lessons/L01-a-string-is-a-sequence.html)
- Lessons 7.1–7.2 · Slicing and Searching — `[start:end:jump]`, `count`, `replace`, `in`, `find`: [md](units/u5-strings/lessons/L02-slicing-and-searching.md) · [html](units/u5-strings/lessons/L02-slicing-and-searching.html)
- Lessons 8.0–8.1 · More String Methods and Walking Over a String with `for`: [md](units/u5-strings/lessons/L03-string-methods-and-for.md) · [html](units/u5-strings/lessons/L03-string-methods-and-for.html)
- Lessons 8.2–8.7 · String Algorithms, a Secret Code, and the Unit Checkpoint: [md](units/u5-strings/lessons/L04-string-algorithms-and-cipher.md) · [html](units/u5-strings/lessons/L04-string-algorithms-and-cipher.html)

### [Advanced Language Model, lessons 10.0–11.3](units/u6-advanced-language-model/README.md)

- Lessons 10.0–10.2 · Tokens, Tokenization and IDs: [md](units/u6-advanced-language-model/lessons/L01-tokens.md) · [html](units/u6-advanced-language-model/lessons/L01-tokens.html)
- Lessons 11.1–11.2 · The Meaning Map, Self-Attention and the Similarity Function: [md](units/u6-advanced-language-model/lessons/L02-meaning-map-and-similarity.md) · [html](units/u6-advanced-language-model/lessons/L02-meaning-map-and-similarity.html)
- Lesson 11.3 · The "Semantle" Project (Unit Checkpoint): [md](units/u6-advanced-language-model/lessons/L03-semantle.md) · [html](units/u6-advanced-language-model/lessons/L03-semantle.html)

### [Lists, lessons 9.1–9.5, 12.0–14.5](units/u7-lists/README.md)

- Lessons 9.1, 9.4 · What Is a List? Creating, Indexing, Slicing: [md](units/u7-lists/lessons/L01-what-is-a-list.md) · [html](units/u7-lists/lessons/L01-what-is-a-list.html)
- Lessons 9.3, 9.5, 12.0–12.1 · List Operations: [md](units/u7-lists/lessons/L02-list-operations.md) · [html](units/u7-lists/lessons/L02-list-operations.html)
- Lessons 12.6, 13.0–13.1 · Walking a List (by Index and by Value) and the Accumulation Pattern: [md](units/u7-lists/lessons/L03-walking-a-list.md) · [html](units/u7-lists/lessons/L03-walking-a-list.html)
- Lessons 13.2, 14.0–14.2 · Counting, Filters, Maximum, Flat Menus and Parallel Lists: [md](units/u7-lists/lessons/L04-counting-and-filters.md) · [html](units/u7-lists/lessons/L04-counting-and-filters.html)
- Lessons 12.5, 14.4 · Linear Search, "A New Phone Number", and the "AI Experiment Analyzer" (Unit Checkpoint): [md](units/u7-lists/lessons/L05-search-and-capstone.md) · [html](units/u7-lists/lessons/L05-search-and-capstone.html)

### [Classification, lessons 16.0–19.1](units/u8-classification/README.md)

- Lessons 16.0–16.2 · Classification by Rules — Features and a Separating Line: [md](units/u8-classification/lessons/L01-classification-by-rules.md) · [html](units/u8-classification/lessons/L01-classification-by-rules.html)
- Lessons 17.0–17.1 · Training Set and Test Set, Challenging Cases, Bias — a First Teachable Machine Model: [md](units/u8-classification/lessons/L02-training-and-test.md) · [html](units/u8-classification/lessons/L02-training-and-test.html)
- Lessons 18.0–18.1 · Accuracy and the Classification Project — Fist or OK: [md](units/u8-classification/lessons/L03-accuracy-and-project.md) · [html](units/u8-classification/lessons/L03-accuracy-and-project.html)
- Lessons 19.0–19.1 · Connecting the Trained Model to Python — Confidence and Acting on It (Unit Checkpoint): [md](units/u8-classification/lessons/L04-connecting-the-model.md) · [html](units/u8-classification/lessons/L04-connecting-the-model.html)

### [Recommender Systems, lessons 20.0–22.1](units/u9-recommender-systems/README.md)

- Lessons 20.0–20.1 · The Feed Riddle, Two Kinds of Recommender, the Culinary Twin, the Survey: [md](units/u9-recommender-systems/lessons/L01-feed-riddle-and-twin.md) · [html](units/u9-recommender-systems/lessons/L01-feed-riddle-and-twin.html)
- Lesson 21.1 · The Table, Similarity Points, the Twin: [md](units/u9-recommender-systems/lessons/L02-the-table-and-similarity.md) · [html](units/u9-recommender-systems/lessons/L02-the-table-and-similarity.html)
- Lessons 21.1–21.2 · From the Twin to a Recommendation — the Unit Checkpoint: [md](units/u9-recommender-systems/lessons/L03-from-twin-to-recommendation.md) · [html](units/u9-recommender-systems/lessons/L03-from-twin-to-recommendation.html)
- Lessons 22.0–22.1 · The Trap of Recommendations — Fact or Fake, the Cave, Three Traps, Controls: [md](units/u9-recommender-systems/lessons/L04-traps-of-recommendations.md) · [html](units/u9-recommender-systems/lessons/L04-traps-of-recommendations.html)
