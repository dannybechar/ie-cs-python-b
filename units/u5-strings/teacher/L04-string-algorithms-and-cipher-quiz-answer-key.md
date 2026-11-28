# Strings quiz Q1 (lessons 7.1–8.7, comprehension-first format) — answer key

**Status:** Built, awaiting teacher approval 🔶 (revised 28 Nov 2026 after a pedagogical review — replaces the earlier
loop-mix / four-question version entirely; see "Why this format" below)
**Given:** Sun 29 Nov 2026 (P2), 25 minutes, paper, no computer, after a 40-minute loops-in-depth review and a practice
block. Student sheet: [`strings-quiz-he.md`](../assessment/strings-quiz-he.md). Practice version for the students
(Mashov): [`strings-quiz-mock-he.md`](../assessment/strings-quiz-mock-he.md) with
[answers](L04-string-algorithms-and-cipher-quiz-mock-answers.md).
**Solutions (run, Python 3.14):** [`StringsQuiz_Solution.py`](solutions/StringsQuiz_Solution.py). Plain code only: no
functions, no lists, no `break`.

## Why this format

The first version of this quiz (4 questions, each `for`/`while` × trace-debug/write-code, a/b/c-scored for a target
score distribution) tested isolated mechanisms — counting, searching, replacing — as separate, disconnected exercises.
A pedagogical review (28 Nov 2026) found this measured knowledge of individual Python mechanisms rather than the
ability to trace, understand, explain and modify an algorithm. This version replaces it: **one substantial ~10-line
algorithm carries 70% of the grade**, assessed through a trace table, output, explanation, a small modification and
one bug — the progression **trace → predict → explain → modify → construct**. The remaining 30% is one independent
`while`-loop construction task. Debugging is capped at one 5-point sub-question (was 20% of the old format). The
practice quiz uses a **different algorithm** of comparable difficulty (word initials, not consecutive-duplicate
removal) so students cannot memorize answer patterns — only the method reference table (`.lower()`/`.upper()`, the
only two methods either algorithm actually uses) and the overall shape repeat.

## Timing (teacher pacing guide, sums to 25 min)

| Part | Minutes |
|---|---|
| Q1a trace table | 6 |
| Q1b output | 1 |
| Q1c explain | 3 |
| Q1d modify | 3 |
| Q1e bug | 2 |
| Q2 construct | 10 |

## Q1 — the algorithm

```python
text = "AAbbAAcc".lower()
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
character with a single instance, and counts how many characters were dropped. It is deliberately not disclosed to
students on the sheet — discovering it is part of question ג.

### א. Completed trace table (30 pts — grade per correct row/cell, not all-or-nothing)

`text = "aabbaacc"` (after `.lower()`): `a a b b a a c c`, indices 0–7.

| `i` | `text[i]` | `text[i-1]` | `result` | `count` |
|:---:|:---:|:---:|:---:|:---:|
| before the loop | — | — | `"a"` | `0` |
| `1` | `a` | `a` | `"a"` | `1` |
| `2` | `b` | `a` | `"ab"` | `1` |
| `3` | `b` | `b` | `"ab"` | `2` |
| `4` | `a` | `b` | `"aba"` | `2` |
| `5` | `a` | `a` | `"aba"` | `3` |
| `6` | `c` | `a` | `"abac"` | `3` |
| `7` | `c` | `c` | `"abac"` | `4` |

### ב. Output (10 pts)

```text
abac
4
```

### ג. Explanation (15 pts — accept any correct phrasing)

The program scans the (lowercased) string left to right and, whenever a character is the same as the one right before
it, skips it and counts it (`count`); otherwise it appends the character to `result`. The end result: `result` is the
string with every run of repeated characters collapsed to one copy, and `count` is how many repeated characters were
removed. Full credit requires naming the role of **both** `result` (the collapsed string) and `count` (how many
duplicates were dropped). Partial credit (8–10/15) for describing the mechanism (comparing to the previous character)
without stating the overall purpose.

### ד. Modify (10 pts)

Add **one line**, `result = result + "*"`, inside the `if` branch (where `count` is incremented) — right after
`count = count + 1`:

```python
    if text[i] == text[i - 1]:
        count = count + 1
        result = result + "*"          # the line to add
    else:
        result = result + text[i]
```

Verified output after the change: `a*b*a*c*` (same `count`, `4`). Accept `result += "*"` (equivalent, also taught).
Accept the line placed anywhere inside the `if` branch (order relative to `count = count + 1` doesn't matter). No
credit if the student rewrites the whole program instead of adding one line, even if the final logic happens to work —
the sub-question tests targeted modification of existing code.

### ה. Bug (5 pts)

Changing `range(1, len(text))` to `range(1, len(text) + 1)` means the loop's last value of `i` is `len(text)` (8 for
this string). The comparison `text[i] == text[i - 1]` is evaluated every iteration regardless of outcome (it's not
inside a further branch), so at `i = 8`, `text[8]` is accessed — but valid indices only go up to `7` — raising
`IndexError: string index out of range`. Full credit requires naming the error type (or describing "it crashes
because there's no character at that position") **and** explaining why (the off-by-one in the range, not just "the
loop is wrong").

## Q2 — construction (30 pts)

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

Verified output:

```text
abcd
3725
```

**Accepted variants:** any correct `while` loop that advances by 2 and separates letters from digits in order — e.g.
building with `+=`, using `i = i + 1` twice instead of `i = i + 2` with two separate `if` checks (still a `while`,
still correct), or starting `i` at 0 and checking `i % 2 == 0` instead of stepping by 2 (more complex than needed but
not wrong). No credit for a `for` loop (the question asks for `while` specifically) or for hard-coding the four
letters/digits instead of looping.

## Rubric notes

- Grade the final answer including a correction in another colour. A handwriting slip (colon, quote) costs nothing.
- **Q1a (trace table):** grade per cell/row, not all-or-nothing — a table that is wrong from row 3 onward because of
  one earlier mistake should still earn credit for the correct early rows and the correct *pattern* of reasoning in
  the later ones (e.g., consistently off by one row counts as a single, repeated error, not seven separate ones).
- **Q1d / Q1e:** accept any phrasing/placement that demonstrates the same understanding as described above; do not
  require the exact wording of the model answer.
- **Q2:** grade on the final output for the sample input and on whether a `while` loop (not a `for`) was used.

## Grading scale and marking sheet

90–100 excellent · 75–89 good · 60–74 fair · below 60: reteach the loops-in-depth review deck
([`p2-loops-review-source-slides.md`](p2-loops-review-source-slides.md)), focusing on tracing before writing code.
Record only aggregates in the repo (never names).

| Q1a /30 | Q1b /10 | Q1c /15 | Q1d /10 | Q1e /5 | Q2 /30 | Total /100 |
|---|---|---|---|---|---|---|
| | | | | | | |

## What to look for

- **Q1a:** the two most common mistakes are (1) comparing `text[i]` to `text[i+1]` instead of `text[i-1]` (reading the
  loop backward), and (2) forgetting that `result` and `count` **keep their value** from the previous row when the
  `else`/`if` branch that doesn't touch them runs.
- **Q1c:** a student who completed the trace table correctly but cannot explain the algorithm in words has located
  the mechanism without the concept — worth a brief follow-up conversation, not just a grade.
- **Q1e:** watch for "the loop will run one more time" as a complete answer — it must also say *why* that extra run
  fails (there is no character at that position).
- **Q2:** a solution using two separate `while i < len(text): ... i += 1` passes over the string twice (once for
  letters at even positions, once for digits at odd positions) — correct, but a different (less efficient) idea
  worth noting for class discussion, not a point deduction.
