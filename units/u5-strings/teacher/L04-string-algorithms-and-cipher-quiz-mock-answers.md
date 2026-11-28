# Mock quiz — answers (release to students after they practise)

Practice sheet: [`strings-quiz-mock-he.md`](../assessment/strings-quiz-mock-he.md). Verified code:
[`StringsQuizMock_Solution.py`](solutions/StringsQuizMock_Solution.py) (Python 3.14). Same structure, same point split
as the real quiz (Q1 75: 30/10/10/10/10/5, Q2 25: 10/5/10) — see
[`L04-string-algorithms-and-cipher-quiz-answer-key.md`](L04-string-algorithms-and-cipher-quiz-answer-key.md) for the
accepted variants and what to look for; they apply here too. The algorithm here (word initials) is deliberately
**not** the real quiz's algorithm (consecutive-duplicate removal) — different mechanism, comparable difficulty, so
practising this does not hand you the real quiz's answers.

## Q1 — the algorithm

```python
text = "a big day"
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

`text = "a big day"`: `a ␣ b i g ␣ d a y`, indices 0–8.

| `i` | `text[i]` | `text[i+1]` | `initials` | `count` |
|:---:|:---:|:---:|:---:|:---:|
| before the loop | — | — | `"A"` | `1` |
| `0` | `a` | `␣` | `"A"` | `1` |
| `1` | `␣` | `b` | `"AB"` | `2` |
| `2` | `b` | `i` | `"AB"` | `2` |
| `3` | `i` | `g` | `"AB"` | `2` |
| `4` | `g` | `␣` | `"AB"` | `2` |
| `5` | `␣` | `d` | `"ABD"` | `3` |
| `6` | `d` | `a` | `"ABD"` | `3` |
| `7` | `a` | `y` | `"ABD"` | `3` |

### ב. Output

```text
ABD
3
```

### ג. Variable roles

`initials` holds the capitalized first letter of every word found so far. `count` holds how many words have been
found (including the first one, counted before the loop starts).

### ד. General algorithm purpose

For any non-empty sentence (words separated by single spaces), the program builds the capitalized initials of every
word, in order, and counts how many words there are.

### ה. Modify

Add **one line**, `initials = initials + "."`, right before the existing append line inside the `if` branch:

```python
    if text[i] == " ":
        initials = initials + "."                      # the line to add
        initials = initials + text[i + 1].upper()
        count = count + 1
```

(Or combine both into one line: `initials = initials + "." + text[i + 1].upper()`.) Verified output after the change:
`A.B.D`.

### ו. Logical bug

If `count` starts at `0` instead of `1`, the final `count` printed is `2`, not `3` — one less than the real number of
words. The reason: the **first** word's initial is already placed into `initials` **before the loop starts** (it's
never detected by the `if text[i] == " "` check inside the loop, since there's no space before the first word), so it
is never counted by the loop either. Starting `count` at `1` accounts for that first word; starting it at `0`
undercounts by exactly one, every time.

## Q2 — progressive construction

```python
text = "m1n6p4q9"
```

### א. Complete the code

```python
letters = ""
i = 0
while i < len(text):
    letters = letters + text[i]
    i = i + 2
print(letters)
```

Output: `mnpq`.

### ב. Extend

```python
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

Output: `mnpq` / `1649`.

### ג. Advanced modification

```python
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

Output: `mnpq` / `20` (1 + 6 + 4 + 9 = 20).

Common mistakes: using a `for` loop instead of completing the given `while`; forgetting `int(...)` in part ג and
either crashing (`TypeError`) or summing characters as if they were a string.
