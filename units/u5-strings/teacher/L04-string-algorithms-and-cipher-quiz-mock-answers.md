# Mock quiz — answers (release to students after they practise)

Practice sheet: [`strings-quiz-mock-he.md`](../assessment/strings-quiz-mock-he.md). Verified code:
[`StringsQuizMock_Solution.py`](solutions/StringsQuizMock_Solution.py) (Python 3.14). Same structure, same point split
(70/30, with Q1 split 30/10/15/10/5) and the same grading notes as the real quiz — see
[`L04-string-algorithms-and-cipher-quiz-answer-key.md`](L04-string-algorithms-and-cipher-quiz-answer-key.md). The
algorithm here (word initials) is deliberately **not** the real quiz's algorithm (consecutive-duplicate removal) —
different mechanism, comparable difficulty, so practising this does not hand you the real quiz's answers.

## Q1 — the algorithm

```python
text = "we go up"
initials = text[0].upper()
count = 1
for i in range(len(text) - 1):
    if text[i] == " ":
        initials = initials + text[i + 1].upper()
        count = count + 1
print(initials)
print(count)
```

It builds the initials of every word in a (space-separated) sentence, capitalized, and counts the words.

### א. Completed trace table

`text = "we go up"`: `w e ␣ g o ␣ u p`, indices 0–7.

| `i` | `text[i]` | `text[i+1]` | `initials` | `count` |
|:---:|:---:|:---:|:---:|:---:|
| before the loop | — | — | `"W"` | `1` |
| `0` | `w` | `e` | `"W"` | `1` |
| `1` | `e` | `␣` | `"W"` | `1` |
| `2` | `␣` | `g` | `"WG"` | `2` |
| `3` | `g` | `o` | `"WG"` | `2` |
| `4` | `o` | `␣` | `"WG"` | `2` |
| `5` | `␣` | `u` | `"WGU"` | `3` |
| `6` | `u` | `p` | `"WGU"` | `3` |

### ב. Output

```text
WGU
3
```

### ג. Explanation

The program scans the sentence left to right. Whenever it finds a space, it takes the character right after it,
capitalizes it, and appends it to `initials`; each time this happens, `count` goes up by one. `initials` ends up
holding the capitalized first letter of every word, and `count` holds the number of words.

### ד. Modify

Add **one line**, `initials = initials + "."`, right before the existing append line inside the `if` branch:

```python
    if text[i] == " ":
        initials = initials + "."                      # the line to add
        initials = initials + text[i + 1].upper()
        count = count + 1
```

(Or combine both into one line: `initials = initials + "." + text[i + 1].upper()`.) Verified output after the change:
`W.G.U`.

### ה. Bug

If `count` starts at `0` instead of `1`, the final `count` printed is `2`, not `3` — one less than the real number of
words. The reason: the **first** word's initial is already placed into `initials` **before the loop starts** (it's
never detected by the `if text[i] == " "` check inside the loop, since there's no space before the first word), so it
is never counted by the loop either. Starting `count` at `1` accounts for that first word; starting it at `0`
undercounts by exactly one, every time.

## Q2 — construction

```python
text = "a.b,c!d?"
letters = ""
marks = ""
i = 0
while i < len(text):
    letters = letters + text[i]
    marks = marks + text[i + 1]
    i = i + 2
print(letters)
print(marks)
```

Verified output:

```text
abcd
.,!?
```

Common mistakes: using a `for` loop instead of `while`; stepping by 1 instead of 2 and ending up with letters and
marks mixed together; forgetting `i = i + 2` (infinite loop).
