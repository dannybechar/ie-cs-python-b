# Plan after the mafmar to year-end — Python B, 2027

Continues `plan-to-mafmar-2027-03-17.md` past Wed 17 Mar 2027. Calendar source:
[`school-calendar-2026-27.md`](school-calendar-2026-27.md) (❓ rows there are estimates,
not yet confirmed with the school office). Course status:
[`../class-progress.md`](../class-progress.md), [`../course-map.md`](../course-map.md).

**Status: draft, needs the teacher's decision on the capacity shortfall below before any
of it is built.** Nothing in this file has been taught or approved.

## 1. What's left after the exam

The mafmar covers only focus chapters 1, 3, 4, 5, 6 (`plan-to-mafmar-2027-03-17.md` §1).
Not examined, and not yet taught:

| Block | File key | Meetings | Official lessons |
|---|---|---:|---|
| AI2 Year Opening | `u2/m1`–`u2/m2` | 2 | 3.0–3.2 |
| Advanced Language Model — Semantle | `u6/m3` | 1 | 11.3 |
| Lists | `u7/m1`–`u7/m5` | 5 | 9.1, 9.4 · 9.3, 9.5, 12.0–12.1 · 12.6, 13.0–13.1 · 13.2, 14.0–14.2 · 12.5, 14.4 |
| Classification | `u8/m1`–`u8/m4` | 4 | 16.0–19.1 |
| Recommender Systems | `u9/m1`–`u9/m4` | 4 | 20.0–22.1 |
| **Total new teaching** | | **16** | |

Plus, for a year-end final covering the **entire** Python B + AI syllabus (confirmed
school-mandated, 30 Dec 2026, date not yet fixed): at least one consolidation/review
meeting across all nine blocks, and the final itself.

**Minimum slots needed: 16 (new teaching) + 1 (full-syllabus review) + 1 (the final) = 18.**

## 2. What's available

From `school-calendar-2026-27.md` §3, post-mafmar Sundays (21 Mar onward) as currently
estimated: **11–14**, most likely **12** (18 and 25 Apr lost to Pesach; 20 Jun kept as the
last day). This is itself provisional pending the school office's actual Pesach and
year-end dates.

## 3. The shortfall — needs the teacher's decision

**18 slots needed vs. ~12 available: a shortfall of roughly 6 meetings**, even before
allowing a Sunday for review of the final or any retest. This is larger than any shortfall
flagged so far in this course and should be resolved before building any of these 16
meetings, not discovered partway through (the same principle `course-map.md` already
applies to the pre-mafmar rehearsal shortfall).

Options, not mutually exclusive, roughly in the order I'd reach for them:

1. **Drop Semantle (`u6/m3`, Lesson 11.3).** Already on record as "beyond the focus"
   (`plan-to-mafmar-2027-03-17.md` §1) — the most natural first cut. Saves 1 meeting.
2. **Consolidate AI2 Year Opening (`u2/m1`–`u2/m2`) into one meeting**, the same way the
   functions block was consolidated from 3 meetings into 1 review session on 12 Dec 2026
   (`class-progress.md`). Saves 1 meeting.
3. **Fold each block's Lab+Lab meetings into the neighboring Knowledge+Lab meeting as an
   extended lab**, rather than a separate 90-minute slot — e.g. lists (3 K+L + 2 L+L) to 4,
   classification and recommenders (4 K+L each, no L+L currently) are harder to compress
   this way without the teacher's say-so on which content to cut, not just merge.
4. **Give the final exam on a date the school sets outside the normal Sunday grid**
   (common for a mandated school final) rather than treating it as one of the 12 Sundays —
   frees 1 slot from this count, though the review meeting before it still needs one.
5. **If the shortfall remains:** drop or shorten gap-closing/review time inside the
   post-mafmar blocks themselves (same fallback style as
   `plan-to-mafmar-2027-03-17.md` §5's "if a Sunday is lost" rule), or ask the school
   whether additional sessions (e.g., a Tuesday) can be added for this class.

Applying options 1+2 alone brings the need down to 16 slots vs. ~12 available — still a
gap of about 4. **This file stops here and asks the teacher which of the above to apply**,
rather than silently cutting a syllabus block.

## 4. Sequencing, once the teacher decides

Proposed order (content-dependency order only, not yet fit to specific Sundays):

1. AI2 Year Opening (`u2`) — short, mostly conceptual, a natural restart after the exam.
2. Lists (`u7`) — needed before classification and recommenders, which both build on list
   operations.
3. Classification (`u8`).
4. Recommender Systems (`u9`).
5. Semantle (`u6/m3`), if kept — fits anywhere after the language-model block (already
   taught pre-mafmar), best as a lighter meeting near a Sunday close to a break.
6. Full-syllabus review, then the final.

This order is unchanged by which options in §3 the teacher picks — only the meeting count
per block changes.

## 5. Open questions

1. Which options in §3 does the teacher want, and in what combination?
2. Is the final exam's date, length and format known yet (needed to size the review
   meeting and to place it on the calendar)?
3. Confirm `school-calendar-2026-27.md`'s ❓ rows (Pesach break, year-end date) with the
   school office — this entire file's slot count moves if they change.
4. Does the final exam replace or sit alongside the mafmar for the AI/ML blocks, or is it
   purely additive (mafmar for chapters 1,3,4,5,6; final for everything, including a
   second pass at 1,3,4,5,6)?
