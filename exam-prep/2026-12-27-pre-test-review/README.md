# Test-prep review — P6, 27 Dec 2026

A 90-minute in-class review before the Sunday 3 Jan 2027 test, built on the teacher's instruction (20 Dec 2026):
solve questions "similar to former official mafmar tests" together in class for the whole meeting, not local/global
scope as originally planned for this date (that moved to P8, 10 Jan — see [`course-map.md`](../../course-map.md)).

Six questions, adapted from real official מפמ"ר papers supplied by the teacher (May 2022, May 2025; a May 2023
paper was also checked but every question in it needs lists, not yet taught, so none of it is used here) — only
parts that need no lists are used, since the class hasn't learned them yet. Covers conditions, loop traces, string
traces, a 3-bug find-and-fix, and two fill-in-the-blank functions (parameters, `return`). This is **practice, not a
graded test** — the real test is 3 Jan.

| For | File | What it is |
|---|---|---|
| Student | [`focus-slides-he.html`](focus-slides-he.html) | Projected study-guide deck, one slide per subject (what's in/out of scope, with example syntax) — open in a browser |
| Student | [`review-worksheet-he.md`](review-worksheet-he.md) · [`.docx`](review-worksheet-he.docx) | Hebrew worksheet, six questions |
| Student | [`TestPrepReview_Starter.py`](TestPrepReview_Starter.py) | Scratch file to test answers in Thonny |
| Teacher | [`teacher/answer-key-he.md`](teacher/answer-key-he.md) | Solutions, source of each question, timing guidance |
| Teacher | [`teacher/TestPrepReview_Reference.py`](teacher/TestPrepReview_Reference.py) | Full reference solutions (every output verified by running it) |

`focus-slides-he.html` (10 slides) scopes the 3 Jan test against the official מיקוד for the AI2-combined Python B
mafmar exam (`/home/danb/Downloads/IE ME Python/python-b/בחינה מסכמת פייתון/01 - מיקוד/מיקוד פייתון ב.pdf`, read by
rendering it to images — color-coded exclusions are lost by plain text extraction) and against what the class has
actually been taught (`class-progress.md`): conditions, `for`/`while`, string access/slicing/core methods (not
`startswith`/`endswith`/`isalpha`/`isnumeric`, per the מיקוד's own red exclusions), the four function
shapes (param/no-param × return/no-return), and a trace/debug skill slide drawn directly from this folder's own
review worksheet. Explicitly flags as out of scope: `list`, local/global scope (`global`), API/AI-ML content —
matching what's deferred past this test. Visually verified slide-by-slide and print-to-PDF with headless Chrome; one
inline-code bidi-reordering bug (several adjacent `<code>` tokens separated only by `/`/`,` visually reversing in
RTL text, the same class of bug as [[feedback-hebrew-docx-code-span-bidi-bug]]) was found and fixed by merging each
at-risk token sequence into a single isolated span.

**Status:** 🔶 built 20 Dec 2026 (worksheet/answer key), focus deck added 27 Dec 2026; not yet taught.
