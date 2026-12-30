# Plan after the mafmar to year-end — Python B, 2027

Continues `plan-to-mafmar-2027-03-17.md` past Wed 17 Mar 2027. Calendar source:
[`school-calendar-2026-27.md`](school-calendar-2026-27.md) (settled 30 Dec 2026 — adopted
as the working calendar, not a confirmed school bulletin). Course status:
[`../class-progress.md`](../class-progress.md), [`../course-map.md`](../course-map.md).

**Status: draft, partly decided 30 Dec 2026 (see §3); the remaining shortfall still needs
the teacher's decision before every post-mafmar meeting is built.** Nothing in this file
has been taught or approved.

**Decided 30 Dec 2026:**
- The final exam is **purely additive**: it covers everything, including a second pass at
  the mafmar's own chapters 1, 3, 4, 5, 6 — not just the post-mafmar blocks.
- Its date, length and format are **not fixed and don't need to be yet** ("I can move it
  around as we get closer") — this file uses **Sun 20 Jun 2027** (the adopted last teaching
  day) as an arbitrary placeholder; move it once there's real visibility.
- One shortfall option is taken: **consolidate AI2 Year Opening (`u2/m1`–`u2/m2`) into one
  meeting**, the same way the functions block was consolidated.
- A second is taken: **fold Lists' two Lab+Lab meetings (`u7/m4`, `u7/m5`) into one**. This
  is the *only* place this option could apply as a pure slot-merge — Classification and
  Recommenders have no Lab+Lab meetings to fold, only Knowledge+Lab ones, so applying this
  option there would mean cutting K+L content, a different decision not yet made. **Real
  cost, not just scheduling:** `u7/m4` (counting, filters, parallel lists) and `u7/m5`
  (linear search, the "AI Experiment Analyzer" unit checkpoint) were planned as 90 minutes
  of practice *each* (180 min total); merged into one 90-minute meeting, roughly half that
  practice time is gone. Whoever builds this meeting needs to actually trim the two labs
  into one, not just schedule them back to back — flag this to the teacher before building.
- A third is taken: **fold the full-syllabus review into the final exam's own meeting**
  (one 90-minute slot: a compressed review, then the final itself), rather than a separate
  review meeting before it. **Real cost:** the review was meant to cover all nine blocks,
  including a second pass at the mafmar's own chapters 1,3,4,5,6 — compressed into perhaps
  the first 20–30 minutes of one meeting, it can realistically only be a quick-fire
  per-chapter pass (same shape as the pre-mafmar rehearsal reviews), not real re-teaching of
  weak spots. If students need substantive gap-closing before the final, it has to happen
  inside the 14 teaching meetings themselves, not here.

## 1. What's left after the exam

The mafmar covers only focus chapters 1, 3, 4, 5, 6 (`plan-to-mafmar-2027-03-17.md` §1).
Not examined, and not yet taught:

| Block | File key | Meetings | Official lessons |
|---|---|---:|---|
| AI2 Year Opening — **consolidated to 1 meeting (decided 30 Dec 2026)** | `u2/m1`–`u2/m2` | ~~2~~ **1** | 3.0–3.2 |
| Advanced Language Model — Semantle | `u6/m3` | 1 | 11.3 |
| Lists — **`m4`+`m5` folded into 1 meeting (decided 30 Dec 2026)** | `u7/m1`–`u7/m5` | ~~5~~ **4** | 9.1, 9.4 · 9.3, 9.5, 12.0–12.1 · 12.6, 13.0–13.1 · 13.2+12.5, 14.0–14.2+14.4 |
| Classification | `u8/m1`–`u8/m4` | 4 | 16.0–19.1 |
| Recommender Systems | `u9/m1`–`u9/m4` | 4 | 20.0–22.1 |
| **Total new teaching** | | **14** | |

Plus, for a year-end final covering the **entire** Python B + AI syllabus — including a
second pass at the mafmar's own chapters 1,3,4,5,6, confirmed additive and school-mandated,
30 Dec 2026, date placeholder **Sun 20 Jun 2027** (arbitrary, to be moved closer to the
date): one combined review-then-final meeting (folded, decided 30 Dec 2026 — see above).

**Minimum slots needed: 14 (new teaching) + 1 (combined review + final) = 15.**

## 2. What's available

From `school-calendar-2026-27.md` §3, post-mafmar Sundays (21 Mar onward), adopted 30 Dec
2026: **12** (18 and 25 Apr lost to Pesach; 20 Jun kept as the last day — see that file for
the "if this turns out to be wrong" note).

## 3. The shortfall — 3 of 4 options taken 30 Dec 2026, 3 meetings still unaccounted for

**15 slots needed vs. 12 available: a shortfall of 3 meetings**, now that the final has no
separate review meeting of its own. Down from the original ~6, but still open.

Options, not mutually exclusive, roughly in the order I'd reach for them:

1. **Drop Semantle (`u6/m3`, Lesson 11.3).** Already on record as "beyond the focus"
   (`plan-to-mafmar-2027-03-17.md` §1) — the most natural first cut. Saves 1 meeting. **Open.**
2. ~~Consolidate AI2 Year Opening (`u2/m1`–`u2/m2`) into one meeting~~ — **decided 30 Dec
   2026, applied above.** Saved 1 meeting.
3. ~~Fold each block's Lab+Lab meetings into the neighboring Knowledge+Lab meeting~~ —
   **decided 30 Dec 2026, applied to Lists only** (`u7/m4`+`u7/m5` → 1 meeting; see the
   "real cost" note above). Classification and Recommenders have no Lab+Lab meeting to fold
   — extending this option to them would mean cutting Knowledge+Lab content instead, which
   is **still open, not decided**, and is a different kind of cut than this one. Saved 1
   meeting so far; more only if the teacher also wants to cut into `u8`/`u9`.
4. ~~Give the final exam on a date outside the normal Sunday grid~~ — **not taken**: the
   final's date is a free placeholder for now (see the 30 Dec decision above), but it still
   occupies one of the 12 Sundays in this count until the teacher says otherwise.
5. ~~Drop or shorten gap-closing/review time inside the post-mafmar blocks~~ — **decided
   30 Dec 2026**: the full-syllabus review is folded into the final's own meeting (see the
   "real cost" note above — this is a real compression of review depth, not a free cut).
   Saved 1 meeting. **Nothing left to shrink here** — there was only ever the one review
   slot in this plan; any further gap-closing now has to come out of the 14 teaching
   meetings themselves, which this option's text already flagged as a different kind of cut
   (same as extending option 3 into Classification/Recommenders).

**3 of the original ~6-meeting gap remain**, and the easy, low-cost cuts are now used up —
what's left (dropping Semantle, or cutting into Classification/Recommenders/the 14 teaching
meetings) all trades away actual content, not just schedule. This file stops here and asks
the teacher which to apply, rather than silently cutting a syllabus block.

## 4. Sequencing, once the teacher decides

Proposed order (content-dependency order only, not yet fit to specific Sundays):

1. AI2 Year Opening (`u2`, 1 consolidated meeting) — short, mostly conceptual, a natural
   restart after the exam.
2. Lists (`u7`, 4 meetings — `m4`+`m5` folded) — needed before classification and
   recommenders, which both build on list operations.
3. Classification (`u8`).
4. Recommender Systems (`u9`).
5. Semantle (`u6/m3`), if kept — fits anywhere after the language-model block (already
   taught pre-mafmar), best as a lighter meeting near a Sunday close to a break.
6. Combined review + final: a compressed quick-fire pass over all nine blocks (including
   1,3,4,5,6 again), then the final itself, in one meeting, **Sun 20 Jun 2027 (placeholder)**.

This order is unchanged by which remaining options in §3 the teacher picks — only the
meeting count per block changes.

## 5. Open questions

1. Which of §3's still-open options (1, extending 3 to classification/recommenders, or
   trimming the 14 teaching meetings) does the teacher want, and in what combination — 3
   meetings still need to come from somewhere.
2. The final's real date, length and format, once there's more visibility (placeholder for
   now: Sun 20 Jun 2027).
3. If the school's own bulletin ends up differing from the adopted calendar
   (`school-calendar-2026-27.md` §4) — re-run this file's slot count if so.
