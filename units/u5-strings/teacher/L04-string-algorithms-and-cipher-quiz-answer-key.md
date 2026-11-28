# Strings quiz Q1 (lessons 7.1–8.7, comprehension-first format) — answer key

**Status:** Built, awaiting teacher approval 🔶 (revised twice on 28 Nov 2026 after two rounds of pedagogical review —
see "Why this format" below for both rounds)
**Given:** Sun 29 Nov 2026 (P2), 25 minutes, paper, no computer, after a 40-minute loops-in-depth review and a practice
block. Student sheet: [`strings-quiz-he.md`](../assessment/strings-quiz-he.md). Practice version for the students
(Mashov): [`strings-quiz-mock-he.md`](../assessment/strings-quiz-mock-he.md) with
[answers](L04-string-algorithms-and-cipher-quiz-mock-answers.md).
**Solutions (run, Python 3.14):** [`StringsQuiz_Solution.py`](solutions/StringsQuiz_Solution.py). Plain code only: no
functions, no lists, no `break`. Uses `int()` for Q2c — confirmed already taught (Python A review, `u1`) and used
within this unit's own teacher materials.

## Why this format

**Round 1** replaced an earlier 4-question loop-mix format (each `for`/`while` × trace-debug/write-code) that tested
isolated mechanisms — counting, searching, replacing — as disconnected exercises, with one substantial algorithm
carrying most of the grade, assessed via trace → predict → explain → modify → debug.

**Round 2** (this version) refined that structure after a second review found three remaining problems, now fixed:

1. **The achievement curve was too coarse** (three tiers: ~50/75/95%). This version targets five tiers — struggling
   ≈50%, average ≈70%, good ≈80%, excellent ≈90%, full mastery ≈100% — by splitting large sub-questions into smaller,
   independently-gradable steps (see the point table below) so a student's score tracks how far their understanding
   goes, not an all-or-nothing jump.
2. **The debugging question used a crash (`IndexError`).** A quiz should test whether students can reason about a
   program that runs to completion but gives the *wrong answer* — a far more common real bug, and a better test of
   whether they understand what the algorithm is supposed to do. The bug is now purely logical (see sub-question ו).
3. **The input string was too regular** (`"AAbbAAcc"` — four groups, all exactly 2 characters). A uniform pattern lets
   a student pattern-match the answer without truly tracing the loop. The new string (`"AaabbCaac"`, groups of size
   3/2/1/2/1) forces a genuine run-through.

Also new in round 2: question ג (variable roles) is split from question ד (general algorithm purpose) so a student
with partial understanding can still earn credit for the easier of the two; and the independent-coding question (was
one 30-point open task) is now three progressive, scaffolded steps so partial progress is visible and gradable.

## Point table (100)

| Part | Points |
|---|---:|
| Q1א — trace table | 30 |
| Q1ב — program output | 10 |
| Q1ג — variable roles | 10 |
| Q1ד — general algorithm purpose | 10 |
| Q1ה — modify existing code | 10 |
| Q1ו — logical bug | 5 |
| **Q1 total** | **75** |
| Q2א — complete partially-written code | 10 |
| Q2ב — extend the code | 5 |
| Q2ג — advanced modification (numeric sum) | 10 |
| **Q2 total** | **25** |

## Timing (teacher pacing guide, sums to 25 min)

| Part | Minutes |
|---|---|
| Q1א trace table | 6 |
| Q1ב output | 1 |
| Q1ג variable roles | 2 |
| Q1ד general purpose | 3 |
| Q1ה modify | 3 |
| Q1ו logical bug | 2 |
| Q2א–ג construct | 8 |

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

### א. Completed trace table (30 pts — grade per correct row/cell, not all-or-nothing)

`text = "AaabbCaac".lower()` → `"aaabbcaac"`: `a a a b b c a a c`, indices 0–8.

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

### ג. Variable roles (10 pts — the easier of the two explanation questions)

`result` holds the string being built — every character that was **not** a repeat of the one before it. `count`
holds how many characters **were** repeats (and so were skipped). Full credit for naming both roles correctly, even
without describing the overall algorithm (that's question ד).

### ד. General algorithm purpose (10 pts — requires generalizing beyond this one example)

For any non-empty string, the program collapses every run of consecutive identical characters (ignoring case) down to
a single copy, and counts how many characters were removed in the process. A student who only restates "it compares
`text[i]` to `text[i-1]`" without saying *what that accomplishes* (the collapsing/deduplication effect) earns partial
credit (4–6/10) — this question specifically tests the jump from mechanism to purpose, which question ג does not.

### ה. Modify (10 pts)

Add **one line**, `result = result + "*"`, inside the `if` branch — right after `count = count + 1`:

```python
    if text[i] == text[i - 1]:
        count = count + 1
        result = result + "*"          # the line to add
    else:
        result = result + text[i]
```

Verified output after the change: `a**b*ca*c` (same `count`, `4`). Accept `result += "*"` (equivalent, also taught).
Accept the line placed anywhere inside the `if` branch. No credit if the student rewrites the whole program instead
of adding one line, even if the final logic happens to work.

### ו. Logical bug (5 pts)

```python
if text[i] == text[0]:
```

This compares every character to the **first** character of the string instead of to the character **right before
it**. The program still runs to completion (no crash) but gives the wrong answer: it only collapses repeats of
whatever the first character happens to be (here, `"a"`), and fails to collapse adjacent repeats of any other
character — e.g. the `"bb"` at positions 3–4 is **not** collapsed (both `b`s get appended to `result`, since neither
equals `text[0] = "a"`). Verified buggy output: `abbcc`, `4` (same `count` by coincidence of this input, but a
**different, wrong** `result`). Full credit requires identifying that the comparison is against the wrong reference
character **and** giving a concrete symptom (e.g. "the double b doesn't get collapsed") — not just "it's wrong."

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
a `step` that isn't 2 (won't produce the right output anyway).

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

Output: `abcd` / `3725`.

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

Output: `abcd` / `17`. Full credit requires `int(text[i + 1])` (or an equivalent conversion) — a student who writes
`total = total + text[i + 1]` gets a `TypeError` (string + int), and a student who writes
`total = total + digits` (summing a string) doesn't get the right type at all. Partial credit (4–6/10) for a correct
`total` variable and loop structure with a conversion mistake.

## Rubric notes

- Grade the final answer including a correction in another colour. A handwriting slip (colon, quote) costs nothing.
- **Q1א (trace table):** grade per cell/row — a table that goes wrong from row 3 onward because of one earlier mistake
  should still earn credit for the correct early rows and for a *consistent* (even if wrong) pattern afterward.
- **Q1ג vs Q1ד:** these are graded independently — a student can earn full marks on ג and zero on ד, or vice versa (if
  they jump straight to the general description without naming the variables, infer the roles from their answer).
- **Q1ה / Q1ו:** accept any phrasing/placement that demonstrates the same understanding as the model answer.
- **Q2:** grade each part on its own printed output for the sample input; ג does not require א/ב to be fully correct
  first if the final `total` logic is right.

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
  branch that doesn't touch them runs.
- **Q1ג / Q1ד:** a student who can name what `result` and `count` hold (ג) but cannot say *why* the algorithm does
  that (ד) has located the mechanism without the concept — worth a brief follow-up conversation.
- **Q1ו:** watch for "it's comparing the wrong thing" as a complete answer — it must also state *what goes wrong as a
  result* (the `bb` example, or an equivalent concrete symptom).
- **Q2ג:** a student using `digits + text[i+1]` instead of `int(text[i+1])` has the right loop structure but missed
  that strings concatenate while a *sum* needs numbers — exactly the distinction the question is testing.
