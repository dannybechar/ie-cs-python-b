# Strings quiz Q1 (lessons 7.1–8.7, loop focus) — answer key

**Status:** Built, awaiting teacher approval 🔶 (revised 28 Nov 2026 — loop-mix format, replaces the 25 Nov version)
**Given:** Sun 29 Nov 2026 (P2), 25 minutes, paper, no computer, after a 40-minute loops-in-depth review and a practice block.
Student sheet: [`strings-quiz-he.md`](../assessment/strings-quiz-he.md). Practice version for the students (Mashov):
[`strings-quiz-mock-he.md`](../assessment/strings-quiz-mock-he.md) with [answers](L04-string-algorithms-and-cipher-quiz-mock-answers.md).
**Solutions (run, Python 3.14):** [`StringsQuiz_Solution.py`](solutions/StringsQuiz_Solution.py). Plain code only: no functions, no lists, no `break`.

## Format

Four questions, 25 points each: Q1 (`for`, trace + debug), Q2 (`while`, trace + debug), Q3 (`for`, write code),
Q4 (`while`, write code). Each question has an **a** (10 pts, easy — everyone should get this), a **b** (10 pts, medium —
separates weak from medium), and a **c** (5 pts, hard — a genuine stretch even for strong students). This calibration
targets roughly 50% for a struggling student (the a's, plus partial b's), 75% for a medium student (a+b, partial c),
95% for an excellent student (c is deliberately hard enough that even they may drop a few points). The quiz's reference
table (`.lower()`, `.find()`, `.replace()`, `.count()`, each with a worked example) is printed on the student sheet so
every "hard" (c) sub-question — which asks students to reimplement a method's behaviour by hand in a loop — is testing
transfer, not memory of the method's name.

## Answers and points (100)

| Q | Part | Answer | Pts |
|---|---|---|---:|
| 1a | `word = "PaPaya"`, count `"a"` after `.lower()` | `3` | 10 |
| 1b | `range(len(word) + 1)` | `IndexError: string index out of range` — 5; fix `range(len(word))` — 5 | 10 |
| 1c | guarded `for`, first `"i"` in `"guitar"` (manual `.find()`) | `2` | 5 |
| 2a | `while`, slice-window count of `"is"` in `"mississippi"` (manual `.count()`) | `2` | 10 |
| 2b | `while` with no `i = i + 1` | infinite loop; fix: add `i = i + 1` inside the loop | 10 |
| 2c | `while`, manual `"s"` → `"z"` build on `"mississippi"` (manual `.replace()`) | `mizzizzippi` | 5 |
| 3a | `for` count of `"a"` in `"abracadabra"` | `5` | 10 |
| 3b | `for` + `range`, first `"c"` in `"abracadabra"`, no `.find()` | `4` | 10 |
| 3c | `for` + `range`, count of `"ab"` in `"abracadabra"`, no `.count()` | `2` | 5 |
| 4a | `while` printing every character of `"hippopotamus"` | 12 lines, `h i p p o p o t a m u s` | 10 |
| 4b | `while` count of `"p"` in `"hippopotamus"` | `3` | 10 |
| 4c | `while`, last `"o"` in `"hippopotamus"`, no `.find()`/`.count()` | `6` | 5 |

### Model code (Q1–Q4)

```python
# Q1
word = "PaPaya"
count = 0
for ch in word.lower():
    if ch == "a":
        count = count + 1
print(count)                       # 3

word = "guitar"
for i in range(len(word)):         # fix: drop + 1
    print(word[i])

word = "guitar"
found = -1
for i in range(len(word)):
    if word[i] == "i" and found == -1:
        found = i
print(found)                       # 2

# Q2
text = "mississippi"
i = 0
total = 0
while i < len(text) - 1:
    if text[i:i + 2] == "is":
        total = total + 1
    i = i + 1
print(total)                       # 2

text = "violin"
i = 0
while i < len(text):
    print(text[i])
    i = i + 1                      # the missing line

text = "mississippi"
new_text = ""
i = 0
while i < len(text):
    if text[i] == "s":
        new_text = new_text + "z"
    else:
        new_text = new_text + text[i]
    i = i + 1
print(new_text)                    # mizzizzippi

# Q3
text = "abracadabra"
count = 0
for ch in text:
    if ch == "a":
        count = count + 1
print(count)                       # 5

text = "abracadabra"
found = -1
for i in range(len(text)):
    if text[i] == "c" and found == -1:
        found = i
print(found)                       # 4

text = "abracadabra"
count = 0
for i in range(len(text) - 1):
    if text[i:i + 2] == "ab":
        count = count + 1
print(count)                       # 2

# Q4
text = "hippopotamus"
i = 0
while i < len(text):
    print(text[i])
    i = i + 1

text = "hippopotamus"
i = 0
count = 0
while i < len(text):
    if text[i] == "p":
        count = count + 1
    i = i + 1
print(count)                       # 3

text = "hippopotamus"
i = 0
last = -1
while i < len(text):
    if text[i] == "o":
        last = i
    i = i + 1
print(last)                        # 6
```

## Accepted variants

- **1a:** `ch in "aA"` or `ch == "a" or ch == "A"` instead of `.lower()` — full marks; it still avoids memorising the
  string's exact case layout.
- **1c / 3b:** a flag variable instead of comparing `found == -1` (e.g. a boolean `done`) — full marks if it still stops
  updating after the first match; a version that keeps overwriting with every later match (wrong for "first") gets half
  credit on the logic, full output credit lost.
- **2a / 3c:** `range(len(text) - 1)` vs `range(len(text) - len(sub) + 1)` written generally — both fine here since the
  substring is always 2 characters; do not penalise for not generalising the `len(sub)` part.
- **2c / 4b:** `+=` instead of `= ... +` — equivalent, full marks (both are taught).
- **4c:** a version that scans backward from `len(text) - 1` to `0` and stops at the first match from the end — equally
  valid, full marks (same idea, opposite direction).

## Rubric notes

- Grade the final answer including a correction in another colour. A wrong prediction in a trace question (1a, 2a, 2c)
  costs only that row. A handwriting slip (colon, quote) costs nothing. Plain code without `def` gets full marks; a
  value built but never printed costs 1 point.
- **The "without `.find()`/`.replace()`/`.count()`" instruction is graded strictly on the c parts and on 3b/3c/4c (the
  "no method" parts of the write-code questions):** a solution that calls the forbidden method instead of writing the
  loop gets at most 3 of the available points for that part (shows the right idea of what is being asked, not the
  loop skill being tested).
- Q1b / Q2b: a fix that only works for this particular string (e.g. hard-coding `range(6)`) earns partial credit — the
  fix must work for any string.

## Grading scale and marking sheet

90–100 excellent · 75–89 good · 60–74 fair · below 60: reteach slides 1–3 of the loops-review deck
([`p2-loops-review-source-slides.md`](p2-loops-review-source-slides.md)). Record only aggregates in the repo (never names).

| Q1 /25 | Q2 /25 | Q3 /25 | Q4 /25 | Total /100 |
|---|---|---|---|---|
| | | | | |

## What to look for

- **1c / 3b / 4c:** the "stop at the first match" vs "keep scanning to the end" confusion — the single idea this quiz
  is built to separate good students from excellent ones on.
- **1b / 2b:** an off-by-one fix that removes the `+ 1` instead of understanding why `range(len(word))` is the valid
  range of indices; a "fix" to 2b that adds `i = i + 1` in the wrong place (outside the loop) still runs forever.
- **2a / 3c:** checking `text[i] == "i"` and `text[i] == "s"` separately instead of comparing the two-character slice
  `text[i:i+2]` — a sign the student has not connected slicing to the loop.
- **2c / 4b:** writing `new_text = "z"` (overwrite) instead of `new_text = new_text + "z"` (append) — the most common
  "build a new string in a loop" mistake.
