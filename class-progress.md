# Class progress — Grade 9, AI + Python B

Where the class actually is in the course (the planned order, target weeks and the time budget are in [`course-map.md`](course-map.md)).
Updated on the teacher's say-so after each lesson.

Status: ✅ taught · ▶ next · ⏭ skipped for now (to be taught later) · ⏳ planned.

Repository layout changed on 14 Nov 2026 (lessons/teacher/exercises/assessment per unit): file names mentioned below may use the old flat `m<K>-…` names; see [`units/README.md`](units/README.md).

## Where we are (30 Dec 2026)

- **Update 30 Dec, second pass (teacher):** a full-syllabus-and-calendar review (with access
  to the real shared school calendar, יומן בית ספרי אלתרמן) corrected two things the first
  pass (below) got wrong: (1) **this class is Grade 9, not Grade 8** — renamed throughout the
  repo; (2) the real calendar has more risk than "Pesach only" — Jan 31/Feb 7 pre-mafmar
  (AMAT week/trip) and Mar 21/2 May/20 Jun post-mafmar (Purimon, a Grade 9 trip, report cards)
  are real school events, found in the shared calendar, confirmed by the teacher. **20 Jun
  specifically cannot host the final** (report cards) — its placeholder moves to **13 Jun**.
  Resequenced, 30 Dec 2026: Test T1, Test T2 and 3 of the 4 pre-mafmar rehearsal/review
  meetings are **dropped**; their Sundays (P11, P13–P16) now carry AI2 Year Opening, the whole
  advanced-language-model block (tokens, meaning map, **Semantle**) and the first Lists
  meeting, **moved forward from after the exam** — all already built, just resequenced, not
  freshly written. This also retires "drop Semantle" as a future option (it's now already
  scheduled) and **moves the full-syllabus-review fold from the final's own meeting to the
  last Recommenders meeting (`u9/m4`)**, giving the final a full, undiluted 90 minutes
  instead. Net effect: the post-mafmar remainder drops from 15 slots/12 Sundays (shortfall 3)
  to **12 slots needed vs. 12 Sundays optimistically available (9 if the 3 new post-mafmar
  reserves don't come through)** — see [`docs/plan-to-year-end-2027.md`](docs/plan-to-year-end-2027.md)
  and [`course-map.md`](course-map.md) ("Schedule") for the full detail and the one real open
  question left: **confirm the three reserve Sundays (21 Mar, 2 May, 20 Jun) with the school.**
- **Update 30 Dec, first pass (teacher):** confirmed a **school-mandated end-of-year final exam** over
  the entire Python B + AI syllabus, **additive with the mafmar** (also retests chapters
  1,3,4,5,6), date not yet fixed and not urgent to fix ("I can move it around as we get
  closer" — this plan used Sun 20 Jun 2027 as an arbitrary placeholder, **since moved, see
  the update above**). Built the real
  Sunday-by-Sunday calendar through the adopted year-end,
  [`docs/school-calendar-2026-27.md`](docs/school-calendar-2026-27.md) (Jewish-calendar
  dates solid; the Pesach-break and year-end-date rows were **adopted as settled, by the
  teacher's decision**, rather than waiting on the school office), and a sequencing draft
  for everything after the mafmar, [`docs/plan-to-year-end-2027.md`](docs/plan-to-year-end-2027.md).
  That draft found a capacity shortfall of ~6 meetings (17 slots vs. 12 Sundays); **three
  cuts taken — consolidate AI2 Year Opening into 1 meeting (same move as the functions
  block); fold Lists' two Lab+Lab meetings (`u7/m4`+`u7/m5`) into one** (the only place that
  fold applies cleanly — Classification and Recommenders have no spare Lab+Lab meeting;
  real cost: ~90 minutes of practice content is gone, not just a schedule merge); **and fold
  the full-syllabus review into the final exam's own meeting** (real cost: the review
  becomes a quick-fire per-chapter pass, same shape as the pre-mafmar rehearsal reviews, not
  substantive re-teaching) — leaving a shortfall of 3 meetings open **(resolved differently
  by the second-pass update above — see there)**. Also
  ported Python A's by-unit export tool
  ([`tools/class-progress-export/`](tools/class-progress-export/README.md)): a full-year,
  one-class progress dashboard covering all 30 official meetings (u1/m1 and u5/m1–m3, taught
  before this plan's own P1, were caught missing on a second pass and added).
- **Update 27 Dec:** built the P6 review's projected study-guide deck,
  [`exam-prep/2026-12-27-pre-test-review/focus-slides-he.html`](exam-prep/2026-12-27-pre-test-review/focus-slides-he.html)
  (10 slides, one per subject, scoped against the official מיקוד and what's actually been taught), then polished it
  over several rounds of teacher feedback the same day: reveal-on-keypress/button answers, readable worked-example
  answers with reasoning (not just values), green answer coloring, line-numbered code boxes, and a complete runnable
  example on the string-methods slide. Not yet taught — see the folder's README for the full change log.
- **Update 26 Dec (teacher):** confirmed — all the material due before the test that isn't AI/ML is taught.
  Tomorrow, **P6 (Sun 27 Dec 2026), is the 90-minute test-prep review (no lab)**; next week, **P7 (Sun 3 Jan
  2027), is the test** (loops + strings, with functions recapped — see the P7 row in **Exam-first order**
  below). Local/global scope, the API block, and the AI/ML-flavored blocks further out (Advanced Language
  Model, Classification, Recommender Systems) are untaught and not part of this test or this review; they
  stay on their existing schedule (`course-map.md`, **Next, in order** below).
- **Update 20 Dec, second note (teacher):** the teacher then changed plans again: **P6 (27 Dec) is a 90-minute
  test-prep review**, not local/global scope — six questions adapted from real official מפמ"ר papers (May 2022,
  May 2025), solved together in class ahead of **the test, corrected from "Tue 5 Jan" to Sunday 3 Jan 2027** (a
  regular Sunday, P7, not an extra day). See [`exam-prep/2026-12-27-pre-test-review/README.md`](exam-prep/2026-12-27-pre-test-review/README.md).
  Local/global scope (the deck and lab built earlier the same day, see below) is deferred again, to **P8
  (10 Jan 2027)**. This uses up two Sundays that would otherwise have held new content (27 Dec, 3 Jan), on top of
  the slip already below — pushing every later meeting down and leaving **only two Sundays for what were four
  rehearsal/review meetings** before the 17 Mar exam. **This capacity shortfall needs the teacher's decision** — see
  [`course-map.md`](course-map.md) for the full table and options.
- **Update 20 Dec, first note (teacher):** P5 **recapped and completed the functions material** (parameters,
  `return`) with a lab exercise, strengthening what was taught 13 Dec — but **did not reach local/global scope** as
  planned. A focused deck and lab for it were built the same day,
  [`units/u3-functions/scope-review-slides-he.html`](units/u3-functions/scope-review-slides-he.html) (12 slides:
  local vs global, `global`, the `UnboundLocalError` trap, function composition) and
  [`units/u3-functions/assessment/scope-practice-lab-he.md`](units/u3-functions/assessment/scope-practice-lab-he.md)
  (built 19 Dec 2026) — **superseded by the second note above** before being taught. See the unit
  [`README.md`](units/u3-functions/README.md) for the full breakdown.
- **Update 19 Dec (teacher):** the functions consolidated review (P4, 13 Dec 2026) **did not fit in one meeting** —
  the teacher got through deck slides 1–9 (what a function is, the call trace, parameter order, return values) and
  lab questions 1–4 (classwork) and planned to complete the unit at P5 (20 Dec 2026); see the update above for what
  actually happened.
- **Update 12 Dec (teacher):** lessons 4.1–4.6 Functions are now taught as **one consolidated review session** from
  `units/u3-functions/functions-review-slides-draft-he.html` — the **source of truth for this lesson** (parameters
  and their order, `return` vs `print`/`None`, local vs global, `global`), still a draft being improved directly.
  This replaces the previously built three-meeting plan (`u3/m1`–`u3/m3`, lessons L01–L03), which is now superseded
  for teaching and kept only as archived reference — do not rebuild it or reconcile it against the review deck. This
  frees two of the three functions meeting slots (P4, P5 in `course-map.md`); **what fills them is not yet decided**
  — confirm with the teacher. See the unit [`README.md`](units/u3-functions/README.md) for the full status.
- **Update 12 Dec (teacher):** P2 (loops-in-depth review + strings) was taught, **without Quiz Q1** — the teacher is
  folding that content into a single test in the first week of January, now set for **Tuesday 5 Jan 2027**. Quiz Q1
  as a standalone checkpoint is dropped; its material (loops `for i in range(len(st))` vs `for ch in st`, and the
  strings-block content it covered) rolls into the 5 Jan test instead. The exact relationship between this test and
  the plan's existing **Quiz Q2** (P5, 20 Dec) and **Test T1** (P8, 10 Jan) is not yet settled — confirm with the
  teacher before relying on those rows. **Next up: the functions block (lessons 4.1–4.6), as one consolidated review
  session (`functions-review-slides-draft-he.html`, P3) — see the update above.**
- **Update 28 Nov — P2 plan changed (teacher):** P2 (29 Nov) is now a full strings session, not strings+functions: a
  40-minute loops-in-depth review deck, then the strings quiz Q1 — **now 40 minutes too** (round 4, was 25; absorbs
  what used to be a separate practice block, so P2 is review(40) + quiz(40) with a short buffer, not review+practice+quiz).
  **Quiz Q1 went through four rounds of pedagogical review on 28 Nov**, approved as final after round 4. Round 1
  replaced a 4-question loop-mix format (isolated mechanisms, not algorithmic thinking) with one substantial algorithm.
  Round 2 set the achievement curve (struggling 50%, average 70%, good 80%, excellent 90%, mastery 100%), made the
  debug sub-question a **logical bug** (wrong output, not a crash), and split the independent-coding question into
  three scaffolded steps. Round 3 added a second free trace-table row (`i = 1`), line numbers repeated before the
  modify/bug questions, split the bug question into explain (3) + correct (2), cut the page count 6→4, and (practice
  quiz only) replaced a Q2 flagged as "identical to the real quiz except for the string" with groups of 3 characters
  stepped by 3 (renaming `initials`→`result` to match the real quiz). **Round 4 approved the content as final**,
  correcting only presentation: duration 25→40 min; ≥4 handwritten lines for the bug explanation and Q2ב/Q2ג; the
  page-count target relaxed 4→5 pages so the logical-bug question (code + both parts) stays on one page; explicit
  error-carried-forward marking. Current format: **Q1 (75 pts)** — one ~10-line undisclosed algorithm (input
  deliberately irregular) via trace table (30) / output (10) / variable roles (10) / general purpose (10, graded
  separately) / modify (10) / logical bug (5, split 3+2). **Q2 (25 pts)** — complete given code (10) / extend it (5) /
  harder modification needing `int()` (10, confirmed already taught). See the unit README and the answer key's "Why
  this format" section for the full rationale, the partial-credit scheme and the ECF marking policy.
  The loops-review deck was rebuilt a fourth time: slide 3 referenced an uninitialized `stars` variable (replaced with
  a clean "double the underscore" modify task); slide 1 needed a real completed trace table (not a text summary) with
  output shown separately from the trace; slide 2 needed to explicitly cover only its first 5 iterations with
  corrected wording (`result` changes every iteration, `count` only on a space). Restoring real tables crushed the
  code font back below 26px (a table's layout cost doesn't scale down with content), so slides 1 and 2 were each split
  into a code slide + a table slide — **the deck is now 7 slides**, still 40 minutes, every slide's code still ≥26px.
  Built: `units/u5-strings/teacher/p2-loops-review-source-slides.md` + `lessons/L04-string-algorithms-and-cipher/p2-loops-review-slides-he.pdf`
  (7 slides), revised `units/u5-strings/assessment/strings-quiz-he.md` + mock + answer keys. **Lessons 4.1–4.2 Functions no
  longer fits in P2** — it moves to P3 (6 Dec), which pushes every later row of the exam-first table
  ([`docs/plan-to-mafmar-2027-03-17.md`](docs/plan-to-mafmar-2027-03-17.md)) back by one Sunday. **Needs the teacher's
  decision:** absorb the slack at P13 (14 Feb, already marked as slack), or compress two topics into one meeting
  somewhere, so the schedule still ends by 14 Mar.
- **25 Nov:** Lessons 8.2–8.7 were taught on 22 Nov (P1, teacher confirmed); the strings block is complete.

## Earlier status (18 Nov 2026)

- **Exam:** the mafmar is on **Wednesday 17 March 2027**. The approved exam-first plan is [`docs/plan-to-mafmar-2027-03-17.md`](docs/plan-to-mafmar-2027-03-17.md): Sundays 22 Nov – 14 Mar (17 meetings), only focus chapters 1, 3, 4, 5, 6 before the exam; the non-exam blocks come after it.
- **Done:** the Python A review block (Lessons 1.0–2.3, with its written test), and Lessons 7.1, 7.1–7.2 and 8.0–8.1 (strings).
- **Not taught yet:** **Lessons 8.2–8.7 were not taught on 15 Nov** (teacher, 18 Nov 2026); they are **P1 on Sun 22 Nov 2026** and complete the strings block. On 20 Nov the teacher chose the **exam-review edition**: a 5-slide consolidation of the מיקוד strings topics plus a five-question lab (the countdown and live-problem editions are optional extra practice); the strings quiz is Q1 on 29 Nov. Form B retest (11 Nov): not confirmed.
- **Next, in order (resequenced 30 Dec 2026, second pass):** test-prep review (P6, 27 Dec), the test
  (P7, Sun 3 Jan 2027), local/global scope (P8, 10 Jan), API (P9–P10), AI2 Year Opening (P11, 31 Jan,
  ⚠️ AMAT week — moved forward from after the exam), reserve (P12, 7 Feb, ⚠️ AMAT trip), tokens
  (P13, 14 Feb), meaning map/self-attention (P14, 21 Feb), Semantle (P15, 28 Feb), Lists' first
  meeting (P16, 7 Mar) — the last four all moved forward from after the exam, and Test T1/Test T2
  are dropped — then one mafmar rehearsal (P17, 14 Mar, down from four rehearsal/review meetings).
- **Teaching-order consequence:** the class has **not learned functions** or the API / f-strings. Strings-block material stays plain code (no `def`, `return` or parameters) until the functions block is done; the API block follows the functions block.
- **After the exam (from 21 Mar):** Lists' remaining 3 meetings, classification, recommender systems
  (its last meeting also carries the full-syllabus review), and the new end-of-year final (placeholder
  13 Jun) — see the 30 Dec, second-pass update above for the real calendar and the one open question
  (confirm the three reserve Sundays with the school).

## Progress table

| # | Meeting | Class | Notes |
|---:|---|:---:|---|
| 1 | `u1/m1` Lessons 1.0–1.1 Python A Review | ✅ | Taught Oct 2026 under the original conditions-themed build (archived 15 Dec 2026 at `teacher/archived-1.0-1.1-conditions/`); the repo's current build of this meeting was rebuilt the same day to the official Ministry `for`-loop scope — the class was **not** retaught under the new content |
| 2 | `u1/m2` Lessons 1.2–1.4 Python A Review | ✅ | |
| 3 | `u1/m3` Lessons 2.0–2.3 Python A Review | ✅ | Unit checkpoint |
| — | **Python A review written test (lessons 1.0–2.3)** | ✅ | Form A given Oct 2026 and graded; Form B retest (2 students) on 11 Nov 2026. Results stay outside the repo; see [`course-map.md`](course-map.md), Assessments |
| 4 | `u2/m1` Lessons 3.0–3.1 AI2 Year Opening | ⏭ | Built; not taught yet |
| 5 | `u2/m2` Lessons 3.1–3.2 AI2 Year Opening | ⏭ | Built; not taught yet |
| 6 | `u3/m1` Lessons 4.1–4.2 Functions | ✅ | Superseded by the consolidated review session (see update above); its content (parameters, `return`) taught 13 Dec 2026, recapped and completed 20 Dec 2026 |
| 7 | `u3/m2` Lessons 4.4–4.5 Functions | ⏭ | Superseded by the consolidated review session; not separately taught (its topics are folded into the single deck, not a distinct meeting) |
| 8 | `u3/m3` Lessons 4.3, 4.6 Functions | ▶ | Superseded by the consolidated review session; its content (local/global scope, `global`) planned for its own meeting, P8, 10 Jan 2027 (new deck `scope-review-slides-he.html`; deferred from P6 when P6 became a test-prep review instead), not yet taught |
| 9 | `u4/m1` Lessons 5.0–5.2 Bringing AI into Code (API) | ⏭ | Built; functions block prerequisite now fully satisfied once local/global (planned P8, 10 Jan 2027) is taught; not yet taught; still needs a live run with a real key before class |
| 10 | `u4/m2` Lessons 6.1–6.2 Bringing AI into Code (API) | ⏭ | Built; functions block prerequisite only partly satisfied — see row 9; not yet taught |
| 11 | `u5/m1` Lesson 7.1 Strings | ✅ | Date to confirm; live-lesson edition and a handwritten paper lab (45 min, one sheet, 2 questions × 4 sub-questions, [worksheet](units/u5-strings/lessons/L01-a-string-is-a-sequence/paper-lab-worksheet-he.md)) prepared 6 Nov 2026 |
| 12 | `u5/m2` Lessons 7.1–7.2 Strings | ✅ | Date to confirm; live-lesson edition and a handwritten paper lab prepared 6 Nov 2026 ([worksheet](units/u5-strings/lessons/L02-slicing-and-searching/paper-lab-worksheet-he.md)) |
| 13 | `u5/m3` Lessons 8.0–8.1 Strings | ✅ | Paper-classwork edition (45 / 45); worksheets to be graded; a separate live-lesson edition and paper lab prepared 6 Nov 2026 ([worksheet](units/u5-strings/lessons/L03-string-methods-and-for/paper-lab-worksheet-he.md)) |
| 14 | `u5/m4` Lessons 8.2–8.7 Strings | ✅ | **Taught as P1, Sun 22 Nov 2026 (not on 15 Nov); completes the strings block (lessons 7.1–8.7).** Exam-review edition: 5-slide deck of the מיקוד strings topics + five-question paper lab (2 + 3 per side) + answer key; the older 10-slide live deck, challenge and countdown editions remain as optional extras |
| 15–17 | `u6/m1`–`u6/m3` Lessons 10.0–10.2, 11.1–11.2, 11.3 Advanced Language Model | ⏳ | |
| 18–22 | `u7/m1`–`u7/m5` Lessons 9.1, 9.4 · 9.3, 9.5, 12.0–12.1 · 12.6, 13.0–13.1 · 13.2, 14.0–14.2 · 12.5, 14.4 Lists | ⏳ | |
| 23–26 | `u8/m1`–`u8/m4` Lessons 16.0–16.2, 17.0–17.1, 18.0–18.1, 19.0–19.1 Classification | ⏳ | |
| 27–30 | `u9/m1`–`u9/m4` Lessons 20.0–20.1, 21.1, 21.1–21.2, 22.0–22.1 Recommender Systems | ⏳ | |

## Exam-first order (plan P1–P17)

| P | Sunday | Content | Quiz / test | Class |
|---|---|---|---|:---:|
| P1 | 22 Nov | Lessons 8.2–8.7 Strings | — | ✅ |
| P2 | 29 Nov | Loops-in-depth review (40 min, strings) | Quiz Q1 dropped — merged into the 5 Jan test | ✅ |
| P3 | 6 Dec | Lessons 4.1–4.6 Functions: consolidated review deck approved | — | ✅ |
| P4 | 13 Dec | Functions, part 1: deck slides 1–9 + lab questions 1–4 | — | ✅ |
| P5 | 20 Dec | Functions recapped and completed (slides 1–9 again + a lab exercise) — local/global **not** reached | Quiz Q2 (relation to the 3 Jan test TBD) | ✅ |
| P6 | 27 Dec | **Test-prep review, 90 min**: six questions from real official מפמ"ר papers (May 2022, 2025), solved together in class — not local/global scope as planned a moment earlier the same day | — | 🔶 built 20 Dec (worksheet/key); study-guide deck `focus-slides-he.html` added and polished 27 Dec, not yet taught |
| P7 | **Sun 3 Jan 2027** | **Test (loops + strings; content formerly Quiz Q1)** — corrected from a separate "Tue 5 Jan" date to this regular Sunday slot | **Test** | ⏳ |
| P8 | 10 Jan | Lessons 4.3, 4.6 local/global scope: recap of P5 + full lesson (`scope-review-slides-he.html`) + lab `scope-practice-lab-he.md` — deferred from P6 | Quiz Q2 (relation to the test TBD) | 🔶 built 20 Dec, not yet approved |
| P9 | 17 Jan | Lessons 5.0–5.2 API | — | ⏳ |
| P10 | 24 Jan | Lessons 6.1–6.2 API project | Quiz Q3 | ⏳ |
| P11 | 31 Jan | **Resequenced 30 Dec:** `u2` Lessons 3.0–3.2 AI2 Year Opening, consolidated to 1 meeting, moved from after the exam; ⚠️ AMAT week | ~~Test T1~~ dropped | 🔶 |
| P12 | 7 Feb | **Resequenced 30 Dec:** reserve — ⚠️ AMAT trip, likely lost | — | n/a |
| P13 | 14 Feb | **Resequenced 30 Dec:** `u6/m1` Lessons 10.0–10.2 tokens, moved from after the exam; ⚠️ exam window | — | 🔶 |
| P14 | 21 Feb | **Resequenced 30 Dec:** `u6/m2` Lessons 11.1–11.2, moved from after the exam; ⚠️ exam window | ~~Test T2~~ dropped | 🔶 |
| P15 | 28 Feb | **Resequenced 30 Dec:** `u6/m3` Lesson 11.3 Semantle, moved from after the exam; ⚠️ exam window | — | 🔶 |
| P16 | 7 Mar | **Resequenced 30 Dec:** `u7/m1` Lessons 9.1, 9.4 Lists (first meeting), moved from after the exam; ⚠️ exam window | — | 🔶 |
| P17 | 14 Mar | **One mafmar rehearsal** (down from Rehearsal R1+review+R2+review) | Rehearsal | ❌ |

**Resequenced 30 Dec 2026 (second pass):** a full-syllabus-and-calendar review found the real school calendar
puts Jan 31 and Feb 7 at risk (AMAT week/trip) and that the post-mafmar calendar has less safe capacity than
first assumed — see `course-map.md` ("Schedule") and [`docs/plan-to-year-end-2027.md`](docs/plan-to-year-end-2027.md)
for the full account. Test T1, Test T2 and 3 of the 4 rehearsal/review meetings are dropped; their Sundays carry
AI2 Year Opening, the language-model block (including Semantle) and Lists' first meeting instead — content that
was already built for after the exam, just moved forward. This also resolves the shortfall flagged by the
20 Dec reshuffle below (only 2 Sundays for 4 rehearsal/review meetings) by cutting the rehearsal count to 1,
rather than squeezing four meetings into two.

**Reshuffle (20 Dec 2026):** the test moves to Sunday 3 Jan 2027 (P7, a regular Sunday, not an extra Tuesday) and
P6 (27 Dec) becomes a test-prep review instead of local/global scope, which moves to P8 (10 Jan). Together these use
two Sundays that would have held new content, on top of the slip already absorbed by merging "T2 feedback and gap
closing" with "exam-style programs" into one meeting (P15, 28 Feb — the same slack used by the 28 Nov reshuffle
below). This originally left only 7 Mar and 14 Mar for the two rehearsals and their reviews — **resolved by the
30 Dec, second-pass resequencing above**, not by merging rehearsals as this note once suggested.

**Provisional reshuffle (28 Nov 2026):** bumping Lessons 4.1–4.2 out of P2 pushed every later row down by one Sunday,
absorbed by shrinking the gap-closing/flex block from 3 meetings to 2 — the exact slack the plan
([`docs/plan-to-mafmar-2027-03-17.md`](docs/plan-to-mafmar-2027-03-17.md)) said was available for a lost Sunday.

## Exam coverage: done and still missing

Per focus chapter (✅ taught · ◐ partly · ⏳ not yet). "Missing" = still to teach before 17 Mar.

| Focus ch. | Topic on the exam | Taught so far | Still missing |
|---|---|---|---|
| 1 | Algorithmic concepts, variables, conditions, `for`, `while` | ✅ Lessons 1.0–2.3 | exam-style practice (tests) |
| 3 | Four kinds of function (with / without parameters, with / without return) | ◐ parameters and `return` taught P3–P5 | local/global scope, `global` (P8, 10 Jan 2027) |
| 4 | AI in code, API key (with functions), prompts, project | ⏳ | all of it (P9–P10); live run with a key |
| 5 | Empty string, `+` `*`, `in`, slicing `[]` and `[::]`, `len` `find` `upper` `lower` `count` `replace` | ✅ Lessons 7.1–8.1 | — |
| 5 | Loops: `for i in range(len(st))` vs `for ch in st` | ◐ Lessons 8.0–8.1; in-depth review taught P2 (29 Nov); Quiz Q1 dropped, content moves to the 3 Jan test; a test-prep review of conditions/loops/strings/functions is P6 (27 Dec) | index-vs-content practice (P15) |
| 5 | Not on the exam: `startswith`, `endswith`, `isalpha`, `isnumeric` | taught in 8.0–8.1 (optional) | never examined |
| 6 | Tokens; meaning map; self-attention | ⏳ | P13–P14 (resequenced 30 Dec 2026, moved earlier from after the exam) |
| 2, 7, 8, 9 | Not on the exam | — | after 17 Mar |

## How to update

After each lesson: set that meeting to ✅, move ▶ to the next one, and update **Where we are**. When a skipped block is
taught, change its rows from ⏭ to ✅. Meetings are named by official lesson numbers ([`docs/official-numbering.md`](docs/official-numbering.md)). Keep student names and grades out of this file (aggregates only).
