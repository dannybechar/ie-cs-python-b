# Mock quiz — answers (release to students after they practise)

Practice sheet: [`strings-quiz-mock-he.md`](../assessment/strings-quiz-mock-he.md). Verified code:
[`StringsQuizMock_Solution.py`](solutions/StringsQuizMock_Solution.py) (Python 3.14). Same 25/25/25/25 split,
same a (10) / b (10) / c (5) structure as the real quiz — see
[`L04-string-algorithms-and-cipher-quiz-answer-key.md`](L04-string-algorithms-and-cipher-quiz-answer-key.md) for the
accepted variants and what to look for; they apply here too.

| Q | Part | Answer |
|---|---|---|
| 1a | `word = "AvocAdo"`, count `"a"` after `.lower()` | `2` |
| 1b | `range(len(word) + 1)` on `"pepper"` | `IndexError: string index out of range`; fix `range(len(word))` |
| 1c | guarded `for`, first `"e"` in `"pepper"` | `1` |
| 2a | `while`, slice-window count of `"ko"` in `"kokomo"` | `2` |
| 2b | `while` on `"lantern"` with no `i = i + 1` | infinite loop; fix: add `i = i + 1` inside the loop |
| 2c | `while`, manual `"o"` → `"0"` build on `"kokomo"` | `k0k0m0` |
| 3a | `for` count of `"a"` in `"kalamazoo"` | `3` |
| 3b | `for` + `range`, first `"z"` in `"kalamazoo"`, no `.find()` | `6` |
| 3c | `for` + `range`, count of `"oo"` in `"kalamazoo"`, no `.count()` | `1` |
| 4a | `while` printing every character of `"popsicle"` | 8 lines, `p o p s i c l e` |
| 4b | `while` count of `"p"` in `"popsicle"` | `2` |
| 4c | `while`, last `"p"` in `"popsicle"`, no `.find()`/`.count()` | `2` |

```python
# Q1
word = "AvocAdo"
count = 0
for ch in word.lower():
    if ch == "a":
        count = count + 1
print(count)                       # 2

word = "pepper"
for i in range(len(word)):         # fix: drop + 1
    print(word[i])

word = "pepper"
found = -1
for i in range(len(word)):
    if word[i] == "e" and found == -1:
        found = i
print(found)                       # 1

# Q2
text = "kokomo"
i = 0
total = 0
while i < len(text) - 1:
    if text[i:i + 2] == "ko":
        total = total + 1
    i = i + 1
print(total)                       # 2

text = "lantern"
i = 0
while i < len(text):
    print(text[i])
    i = i + 1                      # the missing line

text = "kokomo"
new_text = ""
i = 0
while i < len(text):
    if text[i] == "o":
        new_text = new_text + "0"
    else:
        new_text = new_text + text[i]
    i = i + 1
print(new_text)                    # k0k0m0

# Q3
text = "kalamazoo"
count = 0
for ch in text:
    if ch == "a":
        count = count + 1
print(count)                       # 3

text = "kalamazoo"
found = -1
for i in range(len(text)):
    if text[i] == "z" and found == -1:
        found = i
print(found)                       # 6

text = "kalamazoo"
count = 0
for i in range(len(text) - 1):
    if text[i:i + 2] == "oo":
        count = count + 1
print(count)                       # 1

# Q4
text = "popsicle"
i = 0
while i < len(text):
    print(text[i])
    i = i + 1

text = "popsicle"
i = 0
count = 0
while i < len(text):
    if text[i] == "p":
        count = count + 1
    i = i + 1
print(count)                       # 2

text = "popsicle"
i = 0
last = -1
while i < len(text):
    if text[i] == "p":
        last = i
    i = i + 1
print(last)                        # 2
```

Common mistakes: forgetting `i = i + 1` in question 2b (infinite loop); calling `.find()`/`.count()`/`.replace()`
directly on the parts that forbid it (full marks need the hand-written loop); stopping at the first match in 1c/3b/4c
instead of understanding when to keep scanning (4c specifically needs scanning to the *end*, not stopping early).
