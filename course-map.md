# Grade 9 course map — AI + Python B

Official numbering and hours from [`docs/ministry-source/python-b-ai.pdf`](docs/ministry-source/python-b-ai.pdf)
(master syllabus table, pp. 3–4; one chapter per unit, pp. 5–23). Full framing strategy, provisional meeting outline and
depth boundaries: [`docs/annual-strategy.md`](docs/annual-strategy.md).

> **Hours rule (teacher's decision):** theory/practice hours come from the master table. The chapter tables of program units 1, 3,
> 5 and 7 give a different split (1: 2 / 4, 3: 1 / 5, 5: 3 / 5, 7: 4 / 6); they are used only for the order and weight of topics.

> **Layout (14 Nov 2026):** unit folders are now `lessons/`, `teacher/`, `exercises/`, `assessment/` with entry pages and a [`CONTENTS.md`](CONTENTS.md) hub; the file names in the tables below that read `m<K>-…` are the old flat names, mapped in [`units/README.md`](units/README.md).

## Time budget

1 academic hour = 45 minutes, so the course is 60 hours = **2,700 minutes** = 30 double meetings of 90 minutes.
Minutes are written as **total (theory / practice)**. "Planned" counts only meetings that are built in the repo.

Status: ✅ built and approved by the teacher · 🔶 built, awaiting teacher approval (lesson notes, brief, code and slides all done) ·
⚠️ partly built (lesson notes, brief and code done for every meeting; slides not yet prepared) · ❌ / ⏳ not built yet.

| # | Program unit (block) | Official hours (T/P) | Official minutes (T/P) | Meetings | Planned minutes (T/P) | Remaining | Built |
|---|---|---:|---:|---:|---:|---:|---|
| 1 | [Python A Review](units/u1-python-a-review) (lessons 1.0–2.3) | 6 (1 / 5) | 270 (45 / 225) | 3 | 270 (45 / 225) | 0 | ✅ 1/3 (Lessons 1.2–1.4) · 🔶 2/3 (Lessons 1.0–1.1 rebuilt 15 Dec 2026 to the Ministry `for`-loop scope; Lessons 2.0–2.3 reworked) |
| 2 | [AI2 Year Opening](units/u2-ai2-year-opening) (lessons 3.0–3.2) | 4 (2 / 2) | 180 (90 / 90) | 2 | 180 (90 / 90) | 0 | 🔶 2/2 (reworked) |
| 3 | [Functions](units/u3-functions) (lessons 4.1–4.6) | 6 (2 / 4) | 270 (90 / 180) | 3 | 270 (90 / 180) | 0 | 🔶 consolidated review deck + first lab approved (12 Dec 2026); parameters/`return` recapped and completed 20 Dec 2026; local/global scope deck (`scope-review-slides-he.html`, built 20 Dec 2026) + second lab (`scope-practice-lab-he.md`, built 19 Dec 2026) planned 27 Dec 2026, not yet approved; superseded 3-meeting plan not separately approved |
| 4 | [Bringing AI into Code (API)](units/u4-api) (lessons 5.0–6.2) | 4 (1 / 3) | 180 (45 / 135) | 2 | 180 (45 / 135) | 0 | 🔶 2/2 (reworked) |
| 5 | [Strings](units/u5-strings) (lessons 7.1–8.7) | 8 (2 / 6) | 360 (90 / 270) | 4 | 360 (135 / 225) | 0 | 🔶 4/4 (reworked); Lessons 8.0–8.1 taught as 45 / 45 (teacher's decision) — 45 more theory, 45 less practice than official |
| 6 | [Advanced Language Model](units/u6-advanced-language-model) (lessons 10.0–11.3) | 6 (2 / 4) | 270 (90 / 180) | 3 | 270 (90 / 180) | 0 | 🔶 3/3 (reworked 8 Nov 2026 to Ministry 10–11) |
| 7 | [Lists](units/u7-lists) (lessons 9.1–9.5, 12.0–14.5) | 10 (3 / 7) | 450 (135 / 315) | 5 | 450 (135 / 315) | 0 | 🔶 5/5 (reworked 8 Nov 2026 to Ministry 12–14); **`m4`+`m5` to be folded into 1 meeting (decided 30 Dec 2026, not yet rebuilt — see `docs/plan-to-year-end-2027.md`); once built this unit becomes 4 meetings, 360 (135/225), 90 min short of official** |
| 8 | [Classification](units/u8-classification) (lessons 16.0–19.1) | 8 (4 / 4) | 360 (180 / 180) | 4 | 360 (180 / 180) | 0 | 🔶 4/4 (reworked 8 Nov 2026 to Ministry 16–19) |
| 9 | [Recommender Systems](units/u9-recommender-systems) (lessons 20.0–22.1) | 8 (4 / 4) | 360 (180 / 180) | 4 | 360 (180 / 180) | 0 | 🔶 4/4 (reworked 8 Nov 2026 to Ministry 20–22) |
|  | **TOTAL** | **60 (21 / 39)** | **2,700 (945 / 1,755)** | **30** | **2,700 (990 / 1,710)** | **0** | **30/30 built; 29 meetings reworked or rebuilt to the Ministry materials (🔶 awaiting re-approval), 1 approved (✅: Lessons 1.2–1.4)** |

A unit has one Knowledge + Lab meeting (45 / 45) per theory hour; its other meetings are Lab + Lab (0 / 90).
Folders (`units/u<N>-<slug>/`) keep their names; the file key `u<N>/m<M>` below points to the folder and file (`u5/m4` = `units/u5-strings/m4-…`). The official lesson numbers are the numbers of this repo ([`docs/official-numbering.md`](docs/official-numbering.md)).

## Deadline and pace

- **Assessment:** the Ministry exam (בחינת מפמ"ר) for "בינה מלאכותית בשילוב מדעי המחשב חלק ב'" is on **Wednesday 17 March 2027**
  ([focus document](docs/ministry-source/focus-python-b-tashpaz-he.pdf); the earlier "May 2027" in the circular is obsolete). Printed notes are allowed; calculators are not
  ([`ministry-circular-tashpaz-he.pdf`](docs/ministry-source/ministry-circular-tashpaz-he.pdf), p. 3). Exam length and format: not yet known.
- **Plan:** [`docs/plan-to-mafmar-2027-03-17.md`](docs/plan-to-mafmar-2027-03-17.md), approved by the teacher on 18 Nov 2026, **resequenced from P8 onward 30 Dec 2026** (see "Schedule" below and [`docs/plan-to-year-end-2027.md`](docs/plan-to-year-end-2027.md)): the originally-approved "nothing out of scope before 17 Mar" rule is now deliberately broken for three non-exam meetings (AI2 opening, the language-model block including Semantle, the first Lists meeting), moved earlier to make the real post-mafmar calendar fit; focus chapters (1, 3, 4, 5, 6) are still what's tested.
- **Meetings available:** 17 Sundays, 22 Nov 2026 – 14 Mar 2027, **two of them real risks** (31 Jan AMAT week, 7 Feb AMAT trip — found 30 Dec 2026 from the shared school calendar, see `docs/school-calendar-2026-27.md`). **Meetings needed, after the 30 Dec resequencing:** 12 of teaching (including the 3 moved-earlier ones) + 1 rehearsal (down from 2 tests + 4 rehearsal/review meetings) — see the schedule.
- **Check after every lesson:** meetings left in the exam-first schedule below ≤ Sundays left before 17 Mar; if 31 Jan or 7 Feb is actually lost to AMAT, there is no banked slack left (both tests and 3 of 4 rehearsals were already given up on 30 Dec 2026) — something else has to move or shrink.

## Open coverage gaps

- **Teaching order differs from the schedule (teacher, 2 Nov 2026):** the strings block (lessons 7.1–8.7) is being taught **before the functions block
  (lessons 4.1–4.6)** — the class has not learned `def` yet. The countdown edition of Lessons 8.2–8.7 is written without functions. All lab
  versions of the strings block (lessons 7.1–8.7) were converted to plain code the same day (a variable, the code, `print`). Only the Lessons 8.0–8.1 classwork
  worksheet (already taught) still asks for functions; its rubric gives plain code full marks. Revisit the strings block's "function
  that takes a string" goal (goal 9) after the functions block. **The NotebookLM prep folders for the strings block (lessons 7.1–8.7) (on the Windows machine) were
  made before this change** — regenerate their slide content before building the new decks. The AI2-opening, functions and API blocks (lessons 3.0–6.2) were skipped for now (6 Nov 2026, see
  [`class-progress.md`](class-progress.md)).
- **Source of truth (31 Oct 2026):** the Ministry's published teaching materials
  ([`docs/ministry-teaching-materials.md`](docs/ministry-teaching-materials.md)). Lessons 2.0–2.3 and the AI2-opening, functions, API and strings blocks (lessons 3.0–8.7) were reworked to
  match them (🔶, awaiting re-approval; new NotebookLM decks pending — the old patched decks are marked superseded).
- **Ministry lessons 10–22 arrived 8 Nov 2026**, were audited (see [`docs/ministry-teaching-materials.md`](docs/ministry-teaching-materials.md),
  "Audit of lessons 10–22") and **the advanced-language-model, lists, classification and recommender blocks were all reworked the same day (🔶; new NotebookLM prep folders ready, decks pending)**.
  Still open: Lists parts A and E and many worksheets and keys were not delivered (the reworks assume nothing the Ministry did not show);
  defaults chosen without the teacher (change if wrong): `def` allowed in the blocks after functions (they follow the functions block in the schedule); no nested loops and no lists
  of lists in the lists block; the recommender block keeps 4 meetings (the Ministry has 3). Live runs needed before class: Lessons 19.0–19.1 (TensorFlow + a real exported model),
  Lessons 20.0–20.1 (Google Forms export) and 22.0–22.1 (incognito demo), the model download of lessons 10.0–11.3.
- **Converged to the classroom-downloader program (13 Nov 2026):** every block was audited against the official files
  (`docs/ministry-teaching-materials.md`, "Reconciliation") and patched; Lessons 8.2–8.7 were rebuilt (cases: first-star-last, middle character,
  initials, number cipher); the lists block now integrates lists part A and the official worksheets (slide prep folders: 20/20/20/15/16);
  Lessons 8.0–8.1 are recorded as 45/45 as taught vs 0/90 official (block total 360 min either way). Decks for all patched meetings need
  regeneration. Open teacher decisions are listed in the Reconciliation section.
- **Lists-block notes** (superseded by the 13 Nov rework above) need a small update *if* the 90-minute lab version of Lessons 8.2–8.7 is taught (it shows `split`/`join` first). The
  countdown edition of Lessons 8.2–8.7 leaves `split`/`join` to Lessons 9.3, 9.5, 12.0–12.1, so no change is needed if that edition is taught.
- Every official topic is covered (see each unit's `unit-strategy.md`). The tool choices flagged during planning were
  settled during each block's build; the live-service steps are in each unit folder's README (the API block, lessons 5.0–6.2, now uses Gemini).

## Waiting for the teacher (as of 2 Nov 2026)

- Dates Lessons 7.1–8.1 were taught, the weekly meeting day and the first meeting date (for the pace check).
- When lessons 3.0–6.2 will be taught (skipped so far, 6 Nov 2026; the API block uses functions, so it must follow the functions block) — see [`class-progress.md`](class-progress.md).
- Re-approval of the 13 reworked/rebuilt meetings (Lessons 1.0–1.1, 2.0–2.3, 3.0–3.1, 3.1–3.2, 4.1–4.2, 4.4–4.5, 4.3 and 4.6, 5.0–5.2, 6.1–6.2, 7.1, 7.1–7.2, 8.0–8.1, 8.2–8.7) and their new NotebookLM decks or hand-built decks.
- Lesson + lab packages of Lessons 7.1–7.2 and 8.0–8.1 (built 6 Nov 2026 with the Lesson 7.1 recipe): confirm the themes, that Lessons 8.0–8.1 use `find`/slicing/`count` from Lessons 7.1–7.2 in stage 6 and the lab, and that Lessons 7.1–7.2 leave `lower`/`upper` to Lessons 8.0–8.1.
- Lesson 7.1 live lesson: it brings `for … in range(len(name))` and `while` into Lesson 7.1 (the unit plan teaches the `for` loop over strings in Lessons 8.0–8.7) — confirm that is wanted, and whether the deck stays at 54 minutes.
- Lessons 8.2–8.7 countdown: which loop per case is shown first, whether the worksheet is collected at the end of class, whether a deck is wanted.
- Thonny's comment shortcut (Ctrl+3, written in `Cipher_Starter.py`) — confirm.
- After grading: Lessons 8.0–8.1 classwork and Lessons 8.2–8.7 worksheet aggregates (in their keys); Form B results after 11 Nov 2026.

## Schedule

**Resequenced 30 Dec 2026, from P8 onward** — a full-syllabus-and-calendar review (with access to the
shared school calendar, see [`docs/school-calendar-2026-27.md`](docs/school-calendar-2026-27.md)) found
that the exam-first plan's own testing/rehearsal structure (2 full tests + 4 rehearsal/review meetings)
could not both fit the real calendar risk at Jan 31/Feb 7 (AMAT) **and** leave enough post-mafmar Sundays
for the rest of the syllabus. Confirmed by the teacher 30 Dec 2026: **Test T1, Test T2 and 3 of the 4
rehearsal/review meetings are dropped**; their Sundays instead carry the AI2-opening, advanced-language-model
(including Semantle) and first-Lists meetings **moved forward from after the exam** — all of it **already
built** (🔶), just resequenced, not freshly written. Only **one** rehearsal (P17, 14 Mar) remains before the
exam. This breaks the original "nothing out of scope before 17 Mar" rule on purpose: none of the moved
content is examined, so it costs no exam-study time, but it does mean the pre-mafmar meetings are no longer
100% exam-focused. **Real cost:** no full mixed-chapter test under exam timing before the mafmar, and only one
rehearsal instead of two with separate feedback — confirm this trade is still acceptable. Full writeup and the
post-mafmar consequences: [`docs/plan-to-year-end-2027.md`](docs/plan-to-year-end-2027.md).
[`docs/plan-to-mafmar-2027-03-17.md`](docs/plan-to-mafmar-2027-03-17.md) is now superseded from P8 onward (P1–P7
are already taught/approved and unaffected); its own table is left as the historical record of what was approved
18 Nov 2026, not rewritten in place.

**Exam-first schedule (originally approved 18 Nov 2026).** Sundays; "Built": ✅ approved · 🔶 built, awaiting approval · ❌ to build.
What the class has actually completed is in [`class-progress.md`](class-progress.md). Quizzes (בחנים) are teacher-only.

| # | Sunday | Meeting (file key, official lessons) / content | Quiz / test | Built | Taught on |
|---:|---|---|---|---|---|
| P1 | 22 Nov 2026 | `u5/m4` Lessons 8.2–8.7 Strings: exam review of the מיקוד strings topics (5 slides) + 5-question lab, index vs content loops (completes the strings block) | — | ✅ | 22 Nov 2026 |
| P2 | 29 Nov | 40-min loops-in-depth review (trace tables, explain+modify, one logical bug, a stepped `while` loop — 7 slides, none of them the quiz's own algorithms) | ~~Quiz Q1~~ dropped — content merges into the 5 Jan test (teacher, 12 Dec) | ✅ approved | 29 Nov 2026 (review only; quiz not given) |
| P3 | 6 Dec | Lessons 4.1–4.6 Functions: one consolidated review deck (`functions-review-slides-draft-he.html` — parameters and order, `return` vs `print`/`None`, local vs global, `global`), replacing the `u3/m1`–`u3/m3` three-meeting plan (teacher, 12 Dec) | — | ✅ approved 12 Dec 2026 | |
| P4 | 13 Dec | Lessons 4.1–4.6 Functions, part 1: deck slides 1–9 (what a function is, the call trace, parameter order, return values) + lab `functions-review-lab-he.md` questions 1–4 as classwork | — | ✅ approved 12 Dec 2026 | 13 Dec 2026 |
| P5 | 20 Dec | Lessons 4.1–4.6 Functions, recap and completion: deck slides 1–9 recapped and strengthened + a lab exercise (parameters, `return`) — **not** the planned local/global scope slides | — | ✅ | 20 Dec 2026 |
| P6 | 27 Dec | **Test-prep review, 90 minutes** (not local/global scope — teacher's decision, 20 Dec): six questions adapted from real official מפמ"ר papers (May 2022, May 2025), solved together in class — conditions, loop traces, string traces, a 3-bug find-and-fix, two fill-in-the-blank functions (params/`return`). [`exam-prep/2026-12-27-pre-test-review/`](exam-prep/2026-12-27-pre-test-review/README.md) | — | 🔶 built 20 Dec 2026 (worksheet/answer key); study-guide deck `focus-slides-he.html` added and polished 27 Dec 2026 (reveal-answer button, line-numbered code, readable worked examples); not yet taught | |
| P7 | 3 Jan 2027 | **Test** (loops + strings; absorbs the dropped Quiz Q1) — corrected from a separate "Tue 5 Jan" date to this regular Sunday slot (teacher, 20 Dec) | **Test** | ⏳ build needed | |
| P8 | 10 Jan | Lessons 4.3, 4.6 local/global scope (deferred from before the test): the deck and lab already built for this, [`units/u3-functions/scope-review-slides-he.html`](units/u3-functions/scope-review-slides-he.html) + [`scope-practice-lab-he.md`](units/u3-functions/assessment/scope-practice-lab-he.md) | Quiz Q2 (functions; relation to the test TBD) | 🔶 built 20 Dec 2026, not yet approved or taught | |
| P9 | 17 Jan | `u4/m1` Lessons 5.0–5.2 API: the key, the call, prompts | — | 🔶 (live run with a key) | |
| P10 | 24 Jan | `u4/m2` Lessons 6.1–6.2 API: "Balanced Day" project | Quiz Q3 (API, prompts) | 🔶 | |
| P11 | 31 Jan | **Resequenced 30 Dec 2026** — `u2/m1`+`u2/m2` Lessons 3.0–3.2 AI2 Year Opening, consolidated to 1 meeting (decided 30 Dec 2026), moved here from after the exam; ⚠️ tentative Sunday (AMAT week — confirm the class meets, see `docs/school-calendar-2026-27.md`) | ~~Test T1~~ dropped (30 Dec 2026) | 🔶 | |
| P12 | 7 Feb | **Resequenced 30 Dec 2026** — reserve: ⚠️ real risk of an AMAT trip taking the whole class (09:30–13:30); if confirmed usable, an extra Mafmar-rehearsal slot or gap-closing; no core content banked on it | — | n/a | |
| P13 | 14 Feb | **Resequenced 30 Dec 2026** — `u6/m1` Lessons 10.0–10.2 tokens, moved here from after the exam; ⚠️ tentative Sunday (school exam window 14 Feb–8 Mar) | ~~Quiz Q4~~ TBD whether it still fits here | 🔶 | |
| P14 | 21 Feb | **Resequenced 30 Dec 2026** — `u6/m2` Lessons 11.1–11.2 meaning map, self-attention, moved here from after the exam; ⚠️ tentative Sunday (same exam window) | ~~Test T2~~ dropped (30 Dec 2026) | 🔶 | |
| P15 | 28 Feb | **Resequenced 30 Dec 2026** — `u6/m3` Lesson 11.3 Semantle, moved here from after the exam (unit checkpoint); ⚠️ tentative Sunday (same exam window) | ~~retake quizzes / Quiz Q5~~ dropped (30 Dec 2026) | 🔶 | |
| P16 | 7 Mar | **Resequenced 30 Dec 2026** — `u7/m1` Lessons 9.1, 9.4 Lists (first meeting of the block), moved here from after the exam; ⚠️ tentative Sunday (last day of the same exam window) | — | 🔶 | |
| P17 | 14 Mar | **Mafmar rehearsal and feedback** — the one rehearsal kept (down from Rehearsal R1+review+R2+review, four meetings); past-exam items or a mock, exam technique, aids sheet, logistics, quick-fire Q&A per chapter. **No new material.** Detail (which past exam, timing) not yet built | Rehearsal | ❌ | |
| — | **Wed 17 Mar 2027** | **Mafmar exam** | | | |

**12 Dec 2026 (teacher):** Lessons 4.1–4.6 Functions are now taught as **one consolidated review session** from
[`units/u3-functions/functions-review-slides-draft-he.html`](units/u3-functions/functions-review-slides-draft-he.html)
and [`units/u3-functions/assessment/functions-review-lab-he.md`](units/u3-functions/assessment/functions-review-lab-he.md)
— the **source of truth for this lesson**, approved by the teacher after two rounds of external pedagogical review —
instead of the three built `u3/m1`–`u3/m3` meetings (`L01`–`L03`), which are superseded for teaching and kept only as
archived reference, not separately approved. **It did not fit in P3's single meeting**: the teacher taught deck
slides 1–9 and lab questions 1–4 as P4 (13 Dec 2026); **20 Dec 2026 (teacher): P5 recapped and completed the
parameters/`return` material** (deck slides 1–9 again plus a lab exercise) — local/global scope was **not** reached.
A focused deck and lab for it were built the same day,
[`units/u3-functions/scope-review-slides-he.html`](units/u3-functions/scope-review-slides-he.html) and
[`units/u3-functions/assessment/scope-practice-lab-he.md`](units/u3-functions/assessment/scope-practice-lab-he.md),
but **the teacher then changed plans again (20 Dec):** P6 (27 Dec) becomes a 90-minute test-prep review instead
(see below), so local/global scope is deferred further, to P8 (10 Jan 2027). Neither the scope deck/lab nor the
test-prep review is yet taught. See the unit [`README.md`](units/u3-functions/README.md) for the full status.

**20 Dec 2026 (teacher): the test moves from Tuesday 5 Jan to Sunday 3 Jan 2027** (a regular Sunday slot, P7, not an
extra day), and **P6 (27 Dec) becomes a 90-minute test-prep review** — not local/global scope as planned a moment
earlier the same day. The review ([`exam-prep/2026-12-27-pre-test-review/`](exam-prep/2026-12-27-pre-test-review/README.md))
uses six questions adapted from real official מפמ"ר papers (May 2022, May 2025; only parts that need no lists, since
the class hasn't learned them), solved together in class — not graded. Local/global scope moves to P8 (10 Jan),
using the deck/lab already built. This uses up two Sundays (27 Dec test-prep, 3 Jan the test) that would otherwise
have held new content, on top of the 20 Dec local/global slip — pushing every later meeting down and leaving **only
two Sundays (7, 14 Mar) for what were four meetings (Rehearsal R1, its review, Rehearsal R2, its review)**. **This is
a real capacity shortfall the teacher needs to resolve** — for example by merging each rehearsal with its own review
into one meeting, or by cutting a review. Nothing past P8 has content changes beyond the date shift; see the table
above for exactly which meeting now falls on which Sunday.

**28 Nov 2026 reshuffle:** splitting a 40-minute loops review + 40-minute Quiz Q1 out of P2 (no longer sharing the
meeting with Lessons 4.1–4.2) bumped functions and everything after it down by one Sunday. Absorbed by dropping the
old P13 ("flex: second gap closing") per the plan's own "if a Sunday is lost" rule — see
[`docs/plan-to-mafmar-2027-03-17.md`](docs/plan-to-mafmar-2027-03-17.md) for the full account of all four review
rounds the quiz and its review deck went through before approval.

**After the exam (from 21 Mar 2027), 12 meetings — revised 30 Dec 2026 (second pass, same day).**
AI2 Year Opening, Semantle and the first Lists meeting **moved before the exam** (see the Schedule table
above); what's left after 21 Mar is: `u7/m2`–`u7/m5` (lists, **`m4`+`m5` already folded to 1, decided 30 Dec
2026** — 3 meetings remaining), `u8/m1`–`u8/m4` (classification, 4 meetings), `u9/m1`–`u9/m4` (recommender
systems, 4 meetings), plus **the school-mandated end-of-year final exam** — confirmed by the teacher
30 Dec 2026, **additive with the mafmar** (also retests chapters 1,3,4,5,6). The full-syllabus review is
now folded into the Recommenders block's last meeting rather than into the final's own meeting (see
`docs/plan-to-year-end-2027.md`, "Superseded 30 Dec 2026" note) — **superseding** the earlier same-day
"fold review into final" decision. Final's placeholder date: **Sun 13 Jun 2027** (moved off 20 Jun, which
turned out to be report-card day — see the calendar doc — still arbitrary, to move closer to the date).
Real Sunday-by-Sunday calendar, holidays **and real school events** included:
[`docs/school-calendar-2026-27.md`](docs/school-calendar-2026-27.md) — **12 Sundays total, but only 9 are
safe** (21 Mar, 2 May and 20 Jun are reserve/at-risk, found 30 Dec 2026 from the shared school calendar).
**12 meetings needed (3 + 4 + 4 + final) exactly fits the optimistic 12-Sunday count, but is 3 over the
conservative 9-Sunday count** — the three reserve Sundays are exactly the swing factor; full writeup,
options and the priority-work list: [`docs/plan-to-year-end-2027.md`](docs/plan-to-year-end-2027.md).

The file keys and built status of all 30 meetings stay in the **Meeting log** below; the pre-18-Nov block-order schedule is in the git history.

## Meeting log

One row per built meeting. Minutes come from the **Duration** and **Structure** lines of its lesson notes.

| Program unit | Meeting (file key, official lessons) | Minutes | Theory / Practice | Structure | Source | Notes |
|---|---|---:|---:|---|---|---|
| 1 | `u1/m1` Lessons 1.0–1.1 Python A Review | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-the-shirt-order-notes.md`](units/u1-python-a-review/teacher/L01-the-shirt-order-notes.md) | Rebuilt 15 Dec 2026 from the Ministry's own 1.0/1.1 files (`for`-loop review: range forms, counting, categorizing); previous conditions-themed build archived (taught/tested, kept as historical record); slides: `slides-draft-he.html` (13 slides, hand-built, draft) |
| 1 | `u1/m2` Lessons 1.2–1.4 Python A Review | 90 | 0 / 90 | Lab + Lab | [`L02-counting-rounds-notes.md`](units/u1-python-a-review/teacher/L02-counting-rounds-notes.md) | From the codex deck + the raw Lessons 1.2–1.4 (lab unchanged, approved); slides: `slides-he.pdf` (17 slides, NotebookLM, patched, approved) plus a new hand-built deck draft `slides-draft-he.html` (10 slides, 15 Dec 2026, awaiting review) |
| 1 | `u1/m3` Lessons 2.0–2.3 Python A Review | 90 | 0 / 90 | Lab + Lab | [`L03-until-its-done-notes.md`](units/u1-python-a-review/teacher/L03-until-its-done-notes.md) | Reworked to Ministry 2.0, 2.1 and the loop-trap deck; unit checkpoint (`cubes_sum`); slides: `slides-draft-he.html` (13 slides, 15 Dec 2026, hand-built, draft) replaces the retired PDF. |
| 2 | `u2/m1` Lessons 3.0–3.1 AI2 Year Opening | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-ai-or-not-notes.md`](units/u2-ai2-year-opening/teacher/L01-ai-or-not-notes.md) | Rebuilt 12 Dec 2026 against the Ministry source files read directly; classic Python greeting (no `def`, before the functions block) vs an AI greeting; slides: hand-built animated deck, draft (`slides-draft-he.html`, 13 slides), old NotebookLM PDF kept as fallback. |
| 2 | `u2/m2` Lessons 3.1–3.2 AI2 Year Opening | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L02-quick-draw-notes.md`](units/u2-ai2-year-opening/teacher/L02-quick-draw-notes.md) | Rebuilt 12 Dec 2026 against the Ministry source files read directly (deck 3.1, worksheet 3.2, solution 3.2.0); slides: hand-built animated deck, draft (`slides-draft-he.html`, 13 slides), old NotebookLM PDF kept as fallback. |
| 3 | `u3/m1` Lessons 4.1–4.2 Functions | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-parameters-and-return-notes.md`](units/u3-functions/teacher/L01-parameters-and-return-notes.md) | Reworked to Ministry 4.1, 4.2; slides: superseded — pending new NotebookLM deck (prep folder ready, 20 slides, 90 min). **Superseded for teaching (12 Dec 2026):** not taught — see the P3 note above and the unit README. |
| 3 | `u3/m2` Lessons 4.4–4.5 Functions | 90 | 0 / 90 | Lab + Lab | [`L02-returning-functions-practice-notes.md`](units/u3-functions/teacher/L02-returning-functions-practice-notes.md) | Reworked to Ministry 4.2, 4.4, 4.5; slides: superseded — pending new NotebookLM deck (prep folder ready, 16 slides, 90 min). **Superseded for teaching (12 Dec 2026):** not taught — see the P3 note above and the unit README. |
| 3 | `u3/m3` Lessons 4.3, 4.6 Functions | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L03-local-and-global-notes.md`](units/u3-functions/teacher/L03-local-and-global-notes.md) | Reworked to Ministry 4.3, 4.5, 4.6; `global` is taught; unit checkpoint; slides: superseded — pending new NotebookLM deck (prep folder ready, 20 slides, 90 min). **Superseded for teaching (12 Dec 2026):** not taught — the content is taught instead via [`scope-review-slides-he.html`](units/u3-functions/scope-review-slides-he.html) (12 slides, built 20 Dec 2026: a short recap of P5's functions content, then local vs global, `global`, the `UnboundLocalError` trap, function composition) and the lab [`scope-practice-lab-he.md`](units/u3-functions/assessment/scope-practice-lab-he.md), planned as P8 (10 Jan 2027, deferred from P6 when P6 became a test-prep review instead — teacher, 20 Dec), not yet
taught or approved — see the P8 row above and the unit README. |
| 4 | `u4/m1` Lessons 5.0–5.2 Bringing AI into Code (API) | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-the-gemini-call-notes.md`](units/u4-api/teacher/L01-the-gemini-call-notes.md) | Reworked to Ministry 5.0–5.2 (Gemini); classroom stand-in `ask_the_ai()`; needs a live run with a real key; lab brief re-verified 12 Dec 2026 against Ministry 5.1/5.2/5.2.0 line by line, no changes needed; slides: hand-built animated deck, draft (`slides-draft-he.html`, 15 slides, 12 Dec 2026 — uses a movie-recommendation example, deliberately distinct from the lab's grandma example), old NotebookLM PDF kept as fallback. |
| 4 | `u4/m2` Lessons 6.1–6.2 Bringing AI into Code (API) | 90 | 0 / 90 | Lab + Lab | [`L02-balanced-day-notes.md`](units/u4-api/teacher/L02-balanced-day-notes.md) | Reworked to Ministry 6.1, 6.2 ("Balanced Day"); unit checkpoint; stand-in for verification; lab brief re-verified 12 Dec 2026 against Ministry 6.1/6.2/6.2.0 line by line, no changes needed; slides: hand-built animated deck, draft (`slides-draft-he.html`, 10 slides, 12 Dec 2026, kept short for the 0/90 Lab+Lab format), old NotebookLM PDF kept as fallback. |
| 5 | `u5/m1` Lesson 7.1 Strings | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-a-string-is-a-sequence-notes.md`](units/u5-strings/teacher/L01-a-string-is-a-sequence-notes.md) | Reworked to Ministry 7.1, 7.2; lab brief re-verified 12 Dec 2026 against the official 7.1 deck and 7.2 worksheet line by line, no changes needed; slides: hand-built animated deck, draft (`slides-draft-he.html`, 13 slides, 12 Dec 2026), old NotebookLM prep folder and superseded PDF kept as fallback. **Live-lesson edition** prepared 6 Nov 2026 for the 45-minute frontal part: one problem ("Robot ID Card", six stages with `while`/`for` loops), a 20-slide deck built directly as a PDF ([`live-slides-he.pdf`](units/u5-strings/lessons/L01-a-string-is-a-sequence/live-slides-he.pdf), 54 minutes — the lab part is shorter, ~35), problem text ([`L01-a-string-is-a-sequence-live-problem-he.md`](units/u5-strings/teacher/L01-a-string-is-a-sequence-live-problem-he.md)), full solution and five cumulative demo files (`Live_Step1`–`Live_Step5`); NotebookLM prep folder `unit5-m1-live-slides` also ready. |
| 5 | `u5/m2` Lessons 7.1–7.2 Strings | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L02-slicing-and-searching-notes.md`](units/u5-strings/teacher/L02-slicing-and-searching-notes.md) | Reworked to Ministry 7.1, 7.2; now Knowledge + Lab (official 90 / 270 split); lab brief re-verified 12 Dec 2026 against the official 7.1 deck and 7.2 worksheet line by line, no changes needed; slides: hand-built animated deck, draft (`slides-draft-he.html`, 12 slides, 12 Dec 2026), old NotebookLM prep folder and superseded PDF kept as fallback. **Live-lesson edition** prepared 6 Nov 2026: problem "Email Desk" in six stages (slicing, `find`, `count`, `in`, `replace`), 20-slide deck [`live-slides-he.pdf`](units/u5-strings/lessons/L02-slicing-and-searching/live-slides-he.pdf) (54 min), five `Live2_Step` files, handwritten paper lab (file name and item code; [key](units/u5-strings/teacher/L02-slicing-and-searching-paper-lab-answer-key.md)). |
| 5 | `u5/m3` Lessons 8.0–8.1 Strings | 90 | 45 / 45 | 45 knowledge + 45 lab (paper-classwork edition, as taught) | [`L03-string-methods-and-for-notes.md`](units/u5-strings/teacher/L03-string-methods-and-for-notes.md) | Reworked to Ministry 8.0, 8.1; paper-classwork edition (45-min lesson + worksheet, [plan](units/u5-strings/teacher/L03-string-methods-and-for-classwork-lesson-plan.md)) prepared 31 Oct 2026 (its own 20-slide NotebookLM prep files, loose in `Downloads\python-b\`; the Word worksheet is `Downloads\Unit 5.3 - Strings classwork worksheet.docx`; plus a one-page [string commands table](units/u5-strings/lessons/L03-string-methods-and-for/string-commands-table-he.md) for the whole unit); lab brief re-verified 12 Dec 2026 against the official 8.0/8.1 decks line by line, no changes needed; slides of the 90-minute lab version: hand-built animated deck, draft (`slides-draft-he.html`, 10 slides, 12 Dec 2026, kept short for the plain Lab+Lab format), old NotebookLM prep folder and superseded PDF kept as fallback. **Live-lesson edition** prepared 6 Nov 2026 (separate from the paper-classwork edition): problem "Account safety checker" in six stages (`lower`, `startswith`, `endswith`, `isalpha`, `isdigit`, `for` over a string, `+=`), 20-slide deck [`live-slides-he.pdf`](units/u5-strings/lessons/L03-string-methods-and-for/live-slides-he.pdf) (54 min), five `Live3_Step` files, handwritten paper lab (message analysis and ticket code; [key](units/u5-strings/teacher/L03-string-methods-and-for-paper-lab-answer-key.md)). |
| 5 | `u5/m4` Lessons 8.2–8.7 Strings | 90 | 0 / 90 | Lab + Lab | [`L04-string-algorithms-and-cipher-notes.md`](units/u5-strings/teacher/L04-string-algorithms-and-cipher-notes.md) | Reworked to Ministry 8.1, 8.2, 8.7; unit checkpoint; lab brief re-verified 12 Dec 2026 against the official 8.0/8.1 decks and 8.2 worksheet line by line, no changes needed; **countdown edition** prepared 2 Nov 2026 (4 timed cases on a projected page, `for` and `while` solutions — the DP1/PDP countdown method — then a graded 5-question worksheet; [plan](units/u5-strings/teacher/L04-string-algorithms-and-cipher-countdown-lesson-plan.md), Word worksheet `Downloads\python-b\Unit 5.4 - Strings countdown worksheet.docx`; Mashov zip `Downloads\python-b\Unit 5.4 - Strings.zip`); slides of the lab version: hand-built animated deck, draft (`slides-draft-he.html`, 10 slides, 12 Dec 2026, kept short for the 0/90 Lab+Lab format), old NotebookLM prep folder and superseded PDF kept as fallback. |
| 6 | `u6/m1` Lessons 10.0–10.2 Advanced Language Model | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-tokens-notes.md`](units/u6-advanced-language-model/teacher/L01-tokens-notes.md) | Reworked 8 Nov 2026 to Ministry 10.0–10.2: real tokenizer (`model.tokenizer`), token quiz, playground; slides: superseded — pending new NotebookLM deck (prep folder ready in `Downloads\פדגוגיה\python-b\lessons\unit6-m1-slides`, 17 slides, 90 min). |
| 6 | `u6/m2` Lessons 11.1–11.2 Advanced Language Model | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L02-meaning-map-and-similarity-notes.md`](units/u6-advanced-language-model/teacher/L02-meaning-map-and-similarity-notes.md) | Reworked 8 Nov 2026 to Ministry 11.1, 11.2: meaning map, self-attention, real `calculate_similarity`, thresholds, playground; slides: superseded — pending new NotebookLM deck (prep folder ready in `Downloads\פדגוגיה\python-b\lessons\unit6-m2-slides`, 16 slides, 90 min). |
| 6 | `u6/m3` Lesson 11.3 Advanced Language Model | 90 | 0 / 90 | Lab + Lab | [`L03-semantle-notes.md`](units/u6-advanced-language-model/teacher/L03-semantle-notes.md) | Reworked 8 Nov 2026 to Ministry 11.3: unit checkpoint ("Semantle", real model, 20-emoji thermometer); slides: superseded — pending new NotebookLM deck (prep folder ready in `Downloads\פדגוגיה\python-b\lessons\unit6-m3-slides`, 13 slides, 90 min). |
| 7 | `u7/m1` Lessons 9.1, 9.4 Lists | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-what-is-a-list-notes.md`](units/u7-lists/teacher/L01-what-is-a-list-notes.md) | Reworked 8 Nov 2026 to Ministry 12.0, 12.1: `[]`, `list()`, `in`, `+`, slicing `[a:b:c]` and `[::-1]`; slides: superseded — pending new NotebookLM deck (prep folder ready in `Downloads\פדגוגיה\python-b\lessons\unit7-m1-slides`, 19 slides, 90 min). |
| 7 | `u7/m2` Lessons 9.3, 9.5, 12.0–12.1 Lists | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L02-list-operations-notes.md`](units/u7-lists/teacher/L02-list-operations-notes.md) | Reworked to Ministry 12.0–12.7: list methods, `split`/`join`, `random.choice`; the Ministry's `append(i)` bug as the warm-up; slides: superseded — pending new NotebookLM deck (prep folder ready in `Downloads\פדגוגיה\python-b\lessons\unit7-m2-slides`, 18 slides, 90 min). |
| 7 | `u7/m3` Lessons 12.6, 13.0–13.1 Lists | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L03-walking-a-list-notes.md`](units/u7-lists/teacher/L03-walking-a-list-notes.md) | Reworked to Ministry 13.0, 13.1: index vs value traversal, accumulation, the change-while-looping trap; slides: superseded — pending new NotebookLM deck (prep folder ready in `Downloads\פדגוגיה\python-b\lessons\unit7-m3-slides`, 19 slides, 90 min). |
| 7 | `u7/m4` Lessons 13.2, 14.0–14.2 Lists | 90 | 0 / 90 | Lab + Lab | [`L04-counting-and-filters-notes.md`](units/u7-lists/teacher/L04-counting-and-filters-notes.md) | Reworked to Ministry 13.1, 14.0, 14.1: counters, filters, the flat menu, parallel lists; Ministry slide errors noted in the lesson notes; slides: superseded — pending new NotebookLM deck (prep folder ready in `Downloads\פדגוגיה\python-b\lessons\unit7-m4-slides`, 13 slides, 90 min). |
| 7 | `u7/m5` Lessons 12.5, 14.4 Lists | 90 | 0 / 90 | Lab + Lab | [`L05-search-and-capstone-notes.md`](units/u7-lists/teacher/L05-search-and-capstone-notes.md) | Reworked: linear search, `index()`, phone numbers with `random`; unit checkpoint ("AI Experiment Analyzer", 20-point rubric); slides: superseded — pending new NotebookLM deck (prep folder ready in `Downloads\פדגוגיה\python-b\lessons\unit7-m5-slides`, 14 slides, 90 min). |
| 8 | `u8/m1` Lessons 16.0–16.2 Classification | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-classification-by-rules-notes.md`](units/u8-classification/teacher/L01-classification-by-rules-notes.md) | Reworked 8 Nov 2026 to Ministry 16.0–16.2.0: Louvre boundary-bug trace, two-feature separating line, `classify_fruit(softness, color)`; slides: superseded — pending new NotebookLM deck (prep folder ready in `Downloads\פדגוגיה\python-b\lessons\unit8-m1-slides`, 20 slides, 90 min). |
| 8 | `u8/m2` Lessons 17.0–17.1 Classification | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L02-training-and-test-notes.md`](units/u8-classification/teacher/L02-training-and-test-notes.md) | Reworked to Ministry 17.0–17.1: training vs test, bias, first Teachable Machine try; slides: superseded — pending new NotebookLM deck (prep folder ready in `Downloads\פדגוגיה\python-b\lessons\unit8-m2-slides`, 20 slides, 90 min). |
| 8 | `u8/m3` Lessons 18.0–18.1 Classification | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L03-accuracy-and-project-notes.md`](units/u8-classification/teacher/L03-accuracy-and-project-notes.md) | Reworked to Ministry 18.0, 18.1: accuracy, the fist/OK project (the Ministry's image zips stay outside the repo); photography privacy rules kept; slides: superseded — pending new NotebookLM deck (prep folder ready in `Downloads\פדגוגיה\python-b\lessons\unit8-m3-slides`, 20 slides, 90 min). |
| 8 | `u8/m4` Lessons 19.0–19.1 Classification | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L04-connecting-the-model-notes.md`](units/u8-classification/teacher/L04-connecting-the-model-notes.md) | Reworked to Ministry 19.0, 19.1: SavedModel + `TFSMLayer`, 85% rule; **needs a live run with TensorFlow and a real exported model**; stand-in `classify_image()` keeps the files runnable; slides: superseded — pending new NotebookLM deck (prep folder ready in `Downloads\פדגוגיה\python-b\lessons\unit8-m4-slides`, 20 slides, 90 min). |
| 9 | `u9/m1` Lessons 20.0–20.1 Recommender Systems | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-feed-riddle-and-twin-notes.md`](units/u9-recommender-systems/teacher/L01-feed-riddle-and-twin-notes.md) | Reworked 8 Nov 2026 to Ministry 20.0, 20.1: feed riddle, culinary-twin game, V/X/0 survey (privacy rules kept); slides: superseded — pending new NotebookLM deck (prep folder ready in `Downloads\פדגוגיה\python-b\lessons\unit9-m1-slides`, 20 slides, 90 min). |
| 9 | `u9/m2` Lesson 21.1 Recommender Systems | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L02-the-table-and-similarity-notes.md`](units/u9-recommender-systems/teacher/L02-the-table-and-similarity-notes.md) | Reworked to Ministry 21.1: table, similarity points, the twin (V/X/0; no tuples or defaults); slides: superseded — pending new NotebookLM deck (prep folder ready in `Downloads\פדגוגיה\python-b\lessons\unit9-m2-slides`, 19 slides, 90 min). |
| 9 | `u9/m3` Lessons 21.1–21.2 Recommender Systems | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L03-from-twin-to-recommendation-notes.md`](units/u9-recommender-systems/teacher/L03-from-twin-to-recommendation-notes.md) | Reworked to Ministry 21.1: `find_twin`, `recommend_item`; unit checkpoint with a new 20-point rubric; slides: superseded — pending new NotebookLM deck (prep folder ready in `Downloads\פדגוגיה\python-b\lessons\unit9-m3-slides`, 18 slides, 90 min). |
| 9 | `u9/m4` Lessons 22.0–22.1 Recommender Systems | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L04-traps-of-recommendations-notes.md`](units/u9-recommender-systems/teacher/L04-traps-of-recommendations-notes.md) | Reworked to Ministry 22.0, 22.1: fact or fake, incognito demo, Plato's cave, three traps; offline card-simulation fallback; slides: superseded — pending new NotebookLM deck (prep folder ready in `Downloads\פדגוגיה\python-b\lessons\unit9-m4-slides`, 19 slides, 90 min). |

## Assessments

Written tests made outside the 30-meeting plan (they do not change the time budget), and graded classwork.

| Program unit | Test | Length | Status | Files |
|---|---|---:|---|---|
| 1 | Python A Review (lessons 1.0–2.3) — Grade 9 test | 60 min, 100 points | ✅ given 18/24 Oct 2026, graded (mean 77.1, median 80.75); Q5b wording and Q6b answer space fixed in Form B — see the key | [`unit-1-test-he.md`](units/u1-python-a-review/assessment/unit-1-test-he.md), [key](units/u1-python-a-review/teacher/unit-1-test-answer-key.md), [`Test_Reference.py`](units/u1-python-a-review/teacher/solutions/Test_Reference.py) |
| 1 | Python A Review (lessons 1.0–2.3) — Form B (retest, 2 students) | 60 min, 100 points | 🔶 prepared 29 Oct 2026; mirrors Form A, Q5b/Q6b wording fixed; Word copies and a PDF in `Downloads\python-b`; **to be given 11 Nov 2026** by another teacher | [`unit-1-test-form-b-he.md`](units/u1-python-a-review/assessment/unit-1-test-form-b-he.md), [key](units/u1-python-a-review/teacher/unit-1-test-form-b-answer-key.md), [`Test_B_Reference.py`](units/u1-python-a-review/teacher/solutions/Test_B_Reference.py) |
| 5 | `u5/m1` Lesson 7.1 Strings — handwritten paper lab | 45 min; 2 questions × 4 sub-questions, one sheet (two sides); 100 points | 🔶 prepared 6 Nov 2026 for the lab half of Lesson 7.1; code written by hand beside each problem and handed in on paper; Word + PDF in `Downloads` (root); built with [`tools/problem_sheet_docx.py`](tools/problem_sheet_docx.py) | [worksheet](units/u5-strings/lessons/L01-a-string-is-a-sequence/paper-lab-worksheet-he.md), [key and rubric](units/u5-strings/teacher/L01-a-string-is-a-sequence-paper-lab-answer-key.md), [`PaperLab_Starter.py`](units/u5-strings/exercises/PaperLab_Starter.py), [`PaperLab_Q1_Solution.py`](units/u5-strings/teacher/solutions/PaperLab_Q1_Solution.py), [`PaperLab_Q2_Solution.py`](units/u5-strings/teacher/solutions/PaperLab_Q2_Solution.py) |
| 5 | `u5/m2` Lessons 7.1–7.2 Strings — handwritten paper lab | 45 min; 2 questions × 4 sub-questions, one sheet (two sides); 100 points | 🔶 prepared 6 Nov 2026; handed in on paper; Word + PDF in `Downloads\פדגוגיה\python-b\מעבדות-יחידה-5.2` | [worksheet](units/u5-strings/lessons/L02-slicing-and-searching/paper-lab-worksheet-he.md), [key and rubric](units/u5-strings/teacher/L02-slicing-and-searching-paper-lab-answer-key.md), [`PaperLab2_Q1_Solution.py`](units/u5-strings/teacher/solutions/PaperLab2_Q1_Solution.py), [`PaperLab2_Q2_Solution.py`](units/u5-strings/teacher/solutions/PaperLab2_Q2_Solution.py) |
| 5 | `u5/m3` Lessons 8.0–8.1 Strings — handwritten paper lab | 45 min; 2 questions × 4 sub-questions, one sheet (two sides); 100 points | 🔶 prepared 6 Nov 2026; handed in on paper; Word + PDF in `Downloads\פדגוגיה\python-b\מעבדות-יחידה-5.3` | [worksheet](units/u5-strings/lessons/L03-string-methods-and-for/paper-lab-worksheet-he.md), [key and rubric](units/u5-strings/teacher/L03-string-methods-and-for-paper-lab-answer-key.md), [`PaperLab3_Q1_Solution.py`](units/u5-strings/teacher/solutions/PaperLab3_Q1_Solution.py), [`PaperLab3_Q2_Solution.py`](units/u5-strings/teacher/solutions/PaperLab3_Q2_Solution.py) |
| 5 | `u5/m4` Lessons 8.2–8.7 Strings — live deck, paper lab, challenge, teacher guide | live deck 10 slides (five content + code pairs, 54 min); paper lab 45 min, 5 separate questions, one sheet (2 + 3 per side, tools boxes), 100 points; early-finisher challenge (1 projected slide) | 🔶 prepared 13–14 Nov 2026 for the lesson planned Sun 15 Nov 2026; Downloads: `Lessons 8.2-8.7 - Strings - lesson/lab/challenge/teacher guide` | [deck](units/u5-strings/lessons/L04-string-algorithms-and-cipher/live-slides-he.pdf), [worksheet](units/u5-strings/lessons/L04-string-algorithms-and-cipher/paper-lab-worksheet-he.md), [key and rubric](units/u5-strings/teacher/L04-string-algorithms-and-cipher-paper-lab-answer-key.md), [teacher guide](units/u5-strings/teacher/L04-string-algorithms-and-cipher-paper-lab-teacher-guide-he.md), [challenge](units/u5-strings/lessons/L04-string-algorithms-and-cipher/challenge-he.pdf), [`PaperLab4_Q1_Solution.py`](units/u5-strings/teacher/solutions/PaperLab4_Q1_Solution.py) … `Q5`, [`PaperLab4_Challenge_Solution.py`](units/u5-strings/teacher/solutions/PaperLab4_Challenge_Solution.py) |
| 5 | `u5/m3` Lessons 8.0–8.1 Strings — paper classwork (worksheet) | 45-min lesson + ~46 min classwork, rest at home; 100 points + 10 bonus | 🔶 taught; worksheets handed in next week, to be graded with the rubric (plain code without `def` gets full marks — functions not taught yet; exit item 3, `print` vs `return`, not graded) | [worksheet](units/u5-strings/lessons/L03-string-methods-and-for/classwork-worksheet-he.md), [key and rubric](units/u5-strings/teacher/L03-string-methods-and-for-classwork-answer-key.md), [`Classwork_Reference.py`](units/u5-strings/teacher/solutions/Classwork_Reference.py) |
| 5 | `u5/m4` Lessons 8.2–8.7 Strings — countdown edition worksheet | 37 min in class + 5-min exit check; 100 points + 5 bonus | 🔶 prepared 2 Nov 2026 for the next lesson | [worksheet](units/u5-strings/lessons/L04-string-algorithms-and-cipher/countdown-worksheet-he.md), [key and rubric](units/u5-strings/teacher/L04-string-algorithms-and-cipher-countdown-answer-key.md), [`Worksheet_Reference.py`](units/u5-strings/teacher/solutions/Worksheet_Reference.py) |
| 5 | `u5` Strings block (lessons 7.1–8.7) — **Quiz Q1** (built, not given) and a student **mock quiz** | 40 min, paper, 100 points: one ~10-line undisclosed algorithm via trace table (30) / output (10) / variable roles (10) / general purpose (10) / modify (10) / logical bug, split explain+correct (5) for 75%, a 3-step scaffolded `while` construction for 25% | ✅ content approved 28 Nov 2026 after 4 rounds of pedagogical review (see [`docs/plan-to-mafmar-2027-03-17.md`](docs/plan-to-mafmar-2027-03-17.md)); **on 12 Dec 2026 the teacher dropped it as a standalone quiz** — only the 40-min loops-review deck (7 slides) was given on Sun 29 Nov (P2); the quiz's material now rolls into a single test on **Tue 5 Jan 2027** instead (build TBD — may reuse this quiz's questions); mock quiz uses a genuinely different algorithm (word initials, not consecutive-duplicate removal), PDF + Thonny starter, zipped, no solutions, for Mashov, answers released after practice; error-carried-forward marking | [quiz](units/u5-strings/assessment/strings-quiz-he.md) · [mock](units/u5-strings/assessment/strings-quiz-mock-he.md) · [key](units/u5-strings/teacher/L04-string-algorithms-and-cipher-quiz-answer-key.md) · [mock answers](units/u5-strings/teacher/L04-string-algorithms-and-cipher-quiz-mock-answers.md) · [review deck](units/u5-strings/teacher/p2-loops-review-source-slides.md) |

### Planned assessments before the exam (teacher-only; Q1 built but not given — see 12 Dec update)

**12 Dec 2026 (teacher):** Quiz Q1 dropped as a standalone checkpoint; its content (loops + strings) moves to a single test on **Tue 5 Jan 2027** (off the regular Sunday cadence). How this test relates to the already-planned Quiz Q2 (P5, 20 Dec) and Test T1 (P8, 10 Jan) is not yet settled — confirm with the teacher.

Quizzes Q2–Q5 (P5, P7, P10, P13), tests T1 (10 Jan, 45 min) and T2 (31 Jan, 60 min, full scope), rehearsals R1 (21 Feb) and R2 (7 Mar). Items stay inside the focus: no `startswith`, `endswith`, `isalpha`, `isdigit`, lists, classification or recommender questions.

## Keeping this up to date

When a meeting is added or its timing changes:
1. Add or update its row in the **Meeting log**, and mark its **Built** column in the **Schedule** (✅ only after the teacher approves it).
2. Update that unit's **Planned minutes**, **Remaining** and **Built** in the time budget, and the totals.
3. A unit's planned minutes must not exceed its official minutes. If they would, cut the lesson or
   note the overrun in the unit row with the reason.
4. Update the status of the topics it covers in the unit's `unit-strategy.md` ("Official topics and hours"),
   and remove any gap it closes from **Open coverage gaps**.

After each lesson is taught:
1. Fill in **Taught on** in the **Schedule**.
2. Recheck **Deadline and pace**: meetings left in the schedule must not exceed meetings left before the exam.
