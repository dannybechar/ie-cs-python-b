# Mock quiz — answers (release to students after they practise)

Practice sheet: [`strings-quiz-mock-he.md`](../assessment/strings-quiz-mock-he.md) (5 pages, **40 minutes**). Verified
code: [`StringsQuizMock_Solution.py`](solutions/StringsQuizMock_Solution.py) (Python 3.14). Same structure, point
split, timing and grading notes as the real quiz (Q1 75: 30/10/10/10/10/5, Q2 25: 10/5/10; apply error-carried-forward
marking) — see
[`L04-string-algorithms-and-cipher-quiz-answer-key.md`](L04-string-algorithms-and-cipher-quiz-answer-key.md) for the
full partial-credit scheme and marking policy; it applies here too. **Round 3 changes from the earlier practice
version:** the algorithm's accumulator variable is renamed `initials` → `result` (matching the real quiz's naming),
the trace table gives the `i = 0` row for free in addition to "before the loop", the input assumptions are stated
explicitly, the code has line numbers and is repeated before ה/ו, the logical bug is split into explain (3) + correct
(2), and **Q2 is a genuinely different task from the real quiz** (groups of three characters stepped by 3, not pairs
stepped by 2). **Round 4** approved all content; its only changes were presentation/pacing: duration 25→40 minutes,
more handwriting space for ו/ב/ג, the logical-bug question kept together on one page, and explicit error-carried-forward
marking.

## Q1 — the algorithm

```python
text = "a big day"
result = text[0].upper()
count = 1
for i in range(len(text) - 1):
    if text[i] == " ":
        result = result + text[i + 1].upper()
        count = count + 1
print(result)
print(count)
```

It builds the initials of every word in a (space-separated) sentence, capitalized, and counts the words.

### א. Completed trace table

`text = "a big day"`: `a " " b i g " " d a y`, indices 0–8. Rows "before" and `i = 0` are given; grade the remaining 7
rows (`i = 1`–`7`) the same way as the real quiz's א (≈4 pts/row fully correct, ≈1 pt/cell partial).

| `i` | `text[i]` | `text[i+1]` | `result` | `count` |
|:---:|:---:|:---:|:---:|:---:|
| before the loop | — | — | `"A"` | `1` |
| `0` | `a` | `" "` | `"A"` | `1` |
| `1` | `" "` | `b` | `"AB"` | `2` |
| `2` | `b` | `i` | `"AB"` | `2` |
| `3` | `i` | `g` | `"AB"` | `2` |
| `4` | `g` | `" "` | `"AB"` | `2` |
| `5` | `" "` | `d` | `"ABD"` | `3` |
| `6` | `d` | `a` | `"ABD"` | `3` |
| `7` | `a` | `y` | `"ABD"` | `3` |

### ב. Output

```text
ABD
3
```

### ג. Variable roles

`result` holds the capitalized first letter of every word found so far. `count` holds how many words have been found
(including the first one, counted before the loop starts).

### ד. General algorithm purpose

For any sentence meeting the stated assumptions (non-empty, no leading/trailing space, exactly one space between
words), the program builds the capitalized initials of every word, in order, and counts how many words there are.

### ה. Modify

Add **one line**, `result = result + "."`, right before the existing append line inside the `if` branch (after line 5
in the numbered listing):

```python
    if text[i] == " ":
        result = result + "."                      # the line to add
        result = result + text[i + 1].upper()
        count = count + 1
```

(Or combine both into one line: `result = result + "." + text[i + 1].upper()`.) Verified output after the change:
`A.B.D`.

### ו. Logical bug

**Explain (3 pts):** if `count` starts at `0` instead of `1`, the final `count` printed is `2`, not `3` — one less
than the real number of words. The reason: the **first** word's initial is already placed into `result` **before the
loop starts** (it's never detected by the `if text[i] == " "` check inside the loop, since there's no space before
the first word), so it is never counted by the loop either. Starting `count` at `1` accounts for that first word.

**Correct the line (2 pts):** `count = 1`.

## Q2 — progressive construction (a different task from the real quiz)

```python
text = "ab3cd5ef2"
```

Three groups of three characters each (two letters, one digit): `"ab3"`, `"cd5"`, `"ef2"`.

### א. Complete the code

```python
result = ""
i = 0
while i < len(text):
    result = result + text[i]
    i = i + 3
print(result)
```

Output: `ace` (the first letter of each group).

### ב. Extend

```python
result = ""
i = 0
while i < len(text):
    result = result + text[i] + text[i + 1]
    i = i + 3
print(result)
```

Output: `abcdef` (both letters of each group, in order).

### ג. Advanced modification

```python
result = ""
total = 0
i = 0
while i < len(text):
    result = result + text[i] + text[i + 1]
    total = total + int(text[i + 2])
    i = i + 3
print(result)
print(total)
```

Output: `abcdef` / `10` (3 + 5 + 2 = 10).

Common mistakes: stepping by 2 instead of 3 (a habit from other string problems — remind students the step must
match the group size); forgetting `int(...)` in part ג.
