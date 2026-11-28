# Strings quiz Q1 (lessons 7.1–8.7, comprehension-first format) — answer key

**Status:** Approved 🔶→✅ (through four rounds of pedagogical review on 28 Nov 2026 — round 4 approved the content,
algorithm, input string and 75/25 split as final; see "Why this format" below for all four)
**Given:** Sun 29 Nov 2026 (P2), **40 minutes**, paper, no computer, after a 40-minute loops-in-depth review. Student
sheet: [`strings-quiz-he.md`](../assessment/strings-quiz-he.md) (5 pages). Practice version for the students (Mashov):
[`strings-quiz-mock-he.md`](../assessment/strings-quiz-mock-he.md) (5 pages) with
[answers](L04-string-algorithms-and-cipher-quiz-mock-answers.md).
**Solutions (run, Python 3.14):** [`StringsQuiz_Solution.py`](solutions/StringsQuiz_Solution.py). Plain code only: no
functions, no lists, no `break`. Uses `int()` for Q2c — confirmed already taught (Python A review, `u1`) and used
within this unit's own teacher materials.

## Why this format (four rounds)

**Round 1** replaced an earlier 4-question loop-mix format (each `for`/`while` × trace-debug/write-code) that tested
isolated mechanisms — counting, searching, replacing — as disconnected exercises, with one substantial algorithm
carrying most of the grade.

**Round 2** refined that: split "explain" into variable-roles (easier) vs. general purpose (harder, graded
separately); replaced a crash-based bug (`IndexError`) with a **logical** bug that runs to completion but gives the
wrong answer; replaced the independent-coding question with three scaffolded steps; replaced the input string with
one of irregular run lengths (`"AaabbCaac"`, not `"AAbbAAcc"`) so it can't be pattern-matched; targeted a five-tier
achievement curve (struggling ≈50%, average ≈70%, good ≈80%, excellent ≈90%, mastery ≈100%).

**Round 3** was a conditional approval with four corrections — the main algorithm, input string, point split (75/25)
and Q1/Q2 structure stayed unchanged throughout:
1. The trace table gives **two** rows for free (before the loop, and `i = 1`), not just one — scaffolding so a
   struggling student has a second worked example before being asked to continue alone.
2. The algorithm is shown **with line numbers**, and is **repeated** (still numbered) right before question ה/ו so
   students modifying/debugging it don't have to flip back a page.
3. The logical-bug question is split into **explain (3 pts) and write the corrected line (2 pts)** — previously one
   5-point question that only asked for an explanation.
4. The page count was reduced from 6 pages to 4.

**Round 4** approved all content (algorithm, input string, questions, difficulty, point allocation) as final, with
five corrections purely about presentation and pacing, not content:
1. **Duration changed from 25 to 40 minutes** (both PDFs) — no questions added, no difficulty increased.
2. Handwriting space increased to **≥4 lines** for the logical-bug explanation (ו) and for Q2ב/Q2ג's "what you
   add/change" boxes.
3. **The page-count target was relaxed: 4 pages is no longer required, 5 is fine** if that's what proper trace-table
   size and writing space need — round 3's compression (removing the page break before ו) was reversed so the
   complete logical-bug question (code + both parts) stays together on one page.
4. **Error-carried-forward (ECF) marking made explicit** (see "Marking policy" below) — a student should not be
   penalized twice for one conceptual mistake carried consistently through later, otherwise-correct steps.
5. The achievement targets are restated as **exact** figures (not "≈"): struggling 50%, average 70%, good 80%,
   excellent 90%, complete mastery 100% — understood as calibration targets for question design, not promised grades.

## Point table (100, unchanged from round 2)

| Part | Points |
|---|---:|
| Q1א — trace table | 30 |
| Q1ב — program output | 10 |
| Q1ג — variable roles | 10 |
| Q1ד — general algorithm purpose | 10 |
| Q1ה — modify existing code | 10 |
| Q1ו — logical bug: explain (3) + corrected line (2) | 5 |
| **Q1 total** | **75** |
| Q2א — complete partially-written code | 10 |
| Q2ב — extend the code | 5 |
| Q2ג — advanced modification (numeric sum) | 10 |
| **Q2 total** | **25** |

## Timing (teacher pacing guide, sums to 40 min)

| Part | Minutes |
|---|---|
| Q1א trace table (2 rows free, 7 to fill) | 8 |
| Q1ב output | 2 |
| Q1ג variable roles | 3 |
| Q1ד general purpose | 5 |
| Q1ה modify | 5 |
| Q1ו logical bug (explain + correct) | 5 |
| Q2א–ג construct | 12 |

## Layout (5 pages — round 4 relaxed the earlier 4-page target)

Page 1: title, instructions, method table. Page 2: the numbered algorithm, trace table, output. Page 3: variable
roles, general purpose, the repeated numbered algorithm, and the modify question (ה). Page 4: the complete logical-bug
question (ו) — code and both graded parts kept together on their own page (a page break was added before ו
specifically for this). Page 5: all of Q2 (א/ב/ג together). If your printer paginates slightly differently that's
fine — what matters is that ו never splits across a page boundary, and that every handwritten answer has at least the
space shown in the student sheet.

## Marking policy: error-carried-forward (ECF)

Apply ECF throughout, not only to the trace table: if a student's mistake in an early step is then used
**consistently and correctly** in a later, dependent step, do not penalize the later step for inheriting the earlier
error. Examples:
- **Q1א (trace table):** an error in one row carried consistently into later rows costs credit once (for the
  conceptual mistake), not once per row — see the per-row scoring note below.
- **Q1ד (general purpose):** if a student's row in Q1א was already (consistently) wrong, judge Q1ד against *their*
  (wrong) algorithm's behavior, not the correct one — if their explanation accurately describes what their own traced
  version does, that is still worth credit for the *reasoning* even though the premise was wrong.
- **Q2:** if Q2א has a small bug (e.g. an off-by-one in the increment) but Q2ב/Q2ג correctly build on top of that same
  (buggy) Q2א logic, Q2ב/Q2ג should be graded on whether the *new* piece of logic is correct, not re-penalized for
  Q2א's already-counted mistake.

## Q1 — the algorithm

```python
text = "AaabbCaac".lower()
result = text[0]
count = 0
for i in range(1, len(text)):
    if text[i] == text[i - 1]:
        count = count + 1
    else:
        result = result + text[i]
print(result)
print(count)
```

It removes **consecutive** duplicate characters from a string (case-insensitive), replacing each run of the same
character with a single instance, and counts how many characters were dropped. Not disclosed to students — discovering
it is part of question ד.

### א. Completed trace table (30 pts) — explicit partial-credit scheme

`text = "AaabbCaac".lower()` → `"aaabbcaac"`: `a a a b b c a a c`, indices 0–8. **Rows "before the loop" and `i = 1`
are given to students and are not graded** — the 30 points are spread over the **7 remaining rows** (`i = 2` to `i =
8`), each with 4 trackable cells (`text[i]`, `text[i-1]`, `result`, `count`):

- Award **≈4 points per fully-correct row** (7 rows × ≈4 ≈ 28, round the last row or two up to reach exactly 30 —
  e.g. rows `i = 2–5` worth 4 each, rows `i = 6–8` worth ≈4.7 each; any consistent rounding that sums to 30 is fine).
- Within a row, if not fully correct, award **≈1 point per correct cell** (of the 4 tracked cells) rather than zero
  for the row.
- **Do not penalize the same mistake twice.** If a student's error in one row (e.g. comparing `text[i]` to `text[i+1]`
  instead of `text[i-1]` throughout) is carried **consistently** into later rows, deduct for that conceptual error
  once, then grade the remaining rows for internal consistency with the student's (wrong) rule, not against the
  correct answer every time. A student who is "consistently wrong in an understandable way" should score noticeably
  higher than one with scattered, inconsistent errors.

| `i` | `text[i]` | `text[i-1]` | `result` | `count` |
|:---:|:---:|:---:|:---:|:---:|
| before the loop | — | — | `"a"` | `0` |
| `1` | `a` | `a` | `"a"` | `1` |
| `2` | `a` | `a` | `"a"` | `2` |
| `3` | `b` | `a` | `"ab"` | `2` |
| `4` | `b` | `b` | `"ab"` | `3` |
| `5` | `c` | `b` | `"abc"` | `3` |
| `6` | `a` | `c` | `"abca"` | `3` |
| `7` | `a` | `a` | `"abca"` | `4` |
| `8` | `c` | `a` | `"abcac"` | `4` |

### ב. Output (10 pts)

```text
abcac
4
```

Partial credit: 5/10 if only one of the two lines is correct.

### ג. Variable roles (10 pts — the easier of the two explanation questions)

`result` holds the string being built — every character that was **not** a repeat of the one before it. `count`
holds how many characters **were** repeats (and so were skipped). 5 points per variable named correctly; full credit
for both, even without describing the overall algorithm (that's question ד).

### ד. General algorithm purpose (10 pts — requires generalizing beyond this one example)

For any non-empty string, the program collapses every run of consecutive identical characters (ignoring case) down to
a single copy, and counts how many characters were removed in the process. Partial credit (4–6/10) for a student who
only restates "it compares `text[i]` to `text[i-1]`" without saying *what that accomplishes* (the collapsing effect);
full credit (8–10/10) requires naming the effect (deduplication/collapsing of runs) for a general string, not just the
example.

### ה. Modify (10 pts)

Add **one line**, `result = result + "*"`, inside the `if` branch (after line 6 in the numbered listing, i.e. right
after `count = count + 1`):

```python
    if text[i] == text[i - 1]:
        count = count + 1
        result = result + "*"          # the line to add
    else:
        result = result + text[i]
```

Verified output after the change: `a**b*ca*c` (same `count`, `4`). Accept `result += "*"` (equivalent, also taught).
Accept the line placed anywhere inside the `if` branch. 10/10 for a correct line in the right branch; 5/10 for a
correct idea with the wrong placement (e.g. inside the `else`); 0 for rewriting the whole program instead of adding
one line, even if the final logic happens to work.

### ו. Logical bug — two parts (5 pts total)

```python
if text[i] == text[0]:
```

**Explain (3 pts):** this compares every character to the **first** character of the string instead of to the
character **right before it**. The program still runs to completion (no crash) but gives the wrong answer: it only
collapses repeats of whatever the first character happens to be (here, `"a"`), and fails to collapse adjacent repeats
of any other character — e.g. the `"bb"` at positions 3–4 is **not** collapsed (both `b`s get appended to `result`,
since neither equals `text[0] = "a"`). Verified buggy output: `abbcc`, `4` (same `count` by coincidence of this input,
but a **different, wrong** `result`). Scoring: 1 pt for identifying the comparison is against the wrong reference
character; 1 pt for a concrete symptom (the `bb` example or equivalent); 1 pt for overall clarity/completeness.

**Correct the line (2 pts):** `if text[i] == text[i - 1]:`. Full 2 pts for this exactly (or `text[i-1] == text[i]`,
order doesn't matter); 1 pt for a version that's directionally right but has a small syntax slip (e.g. `text[i - 1]`
written without the spaces — that's fine too, full credit; genuinely wrong indexing like `text[i + 1]` gets 0).

## Q2 — progressive construction (25 pts)

```python
text = "a3b7c2d5"
```

### א. Complete the code (10 pts)

```python
text = "a3b7c2d5"
letters = ""
i = 0
while i < len(text):
    letters = letters + text[i]
    i = i + 2
print(letters)
```

Output: `abcd`. Accept `letters += text[i]` (equivalent). No credit for a `for` loop (the scaffold is a `while`) or for
a step that isn't 2. 5 pts for each of the two correct lines (the accumulation line, the increment line).

### ב. Extend (5 pts)

```python
text = "a3b7c2d5"
letters = ""
digits = ""
i = 0
while i < len(text):
    letters = letters + text[i]
    digits = digits + text[i + 1]
    i = i + 2
print(letters)
print(digits)
```

Output: `abcd` / `3725`. All-or-nothing is fine here (it's a small, single addition) but award 2–3/5 for a
`digits`-building line with a correct idea but a small indexing error (e.g. `text[i]` instead of `text[i + 1]`).

### ג. Advanced modification (10 pts)

```python
text = "a3b7c2d5"
letters = ""
total = 0
i = 0
while i < len(text):
    letters = letters + text[i]
    total = total + int(text[i + 1])
    i = i + 2
print(letters)
print(total)
```

Output: `abcd` / `17`. Full credit requires `int(text[i + 1])` (or an equivalent conversion) and a correct running sum.
A student who writes `total = total + text[i + 1]` (no `int()`) gets a `TypeError` in their head/on paper — award
4–6/10 for correct loop structure and intent with the missing conversion named as the issue if they self-identify it,
otherwise 2–4/10. A student who sums a string (`total = total + digits`) gets 0–2/10 (wrong type entirely).

## Grading scale and marking sheet

90–100 excellent · 75–89 good · 60–74 fair · below 60: reteach the loops-in-depth review deck
([`p2-loops-review-source-slides.md`](p2-loops-review-source-slides.md)), focusing on tracing before writing code.
Record only aggregates in the repo (never names).

| Q1א /30 | Q1ב /10 | Q1ג /10 | Q1ד /10 | Q1ה /10 | Q1ו /5 | Q2א /10 | Q2ב /5 | Q2ג /10 | Total /100 |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

## What to look for

- **Q1א:** the two most common mistakes are (1) comparing `text[i]` to `text[i+1]` instead of `text[i-1]` (reading the
  loop backward), and (2) forgetting that `result` and `count` **keep their value** from the previous row when the
  branch that doesn't touch them runs. The two given rows (before + `i=1`) should prevent most students from
  misreading the table's direction; a student who still gets row `i=2` wrong in the same way as if `i=1` weren't given
  likely didn't use the scaffold — worth a quick check-in during the quiz if you notice it early.
- **Q1ג / Q1ד:** a student who can name what `result` and `count` hold (ג) but cannot say *why* the algorithm does
  that (ד) has located the mechanism without the concept — worth a brief follow-up conversation.
- **Q1ו:** watch for "it's comparing the wrong thing" as a complete answer to the explain part — it must also state
  *what goes wrong as a result*. For the correction part, watch for students who "fix" it by removing the comparison
  entirely rather than correcting the reference character.
- **Q2ג:** a student using `digits + text[i+1]` instead of `int(text[i+1])` has the right loop structure but missed
  that strings concatenate while a *sum* needs numbers — exactly the distinction the question is testing.
