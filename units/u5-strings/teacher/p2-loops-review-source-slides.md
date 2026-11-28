# P2 (29 Nov 2026) loops-in-depth review deck — 5 slides, 40 minutes

Opens P2, before the strings quiz Q1. It does not re-teach slicing and methods from scratch (the Lessons 8.2–8.7
exam-review deck already did that on 22 Nov) — it goes deep on the one thing the quiz is built to test: writing a
loop (`for` or `while`) over a string, including by hand reproducing what `.find()` / `.count()` / `.replace()` do.
Every slide is a content part plus complete code the teacher copies into Thonny. Build:
`python -X utf8 tools/live-deck/build_deck.py units/u5-strings/teacher/p2-loops-review-source-slides.md deck.html --footer "מפגש P2 – מחרוזות ולולאות" --no-title`

No timers on the slides; the teacher time is noted per slide and sums to 40 minutes. Practice and the quiz follow.

### Slide 1 — שתי לולאות על מחרוזת: `for ch` ו-`for i`

No timer on the slide (teacher time: 8 minutes)

- `for ch in text:` — עובר על **התווים**. טוב כשלא חשוב איפה התו, רק מה הוא.
- `for i in range(len(text)):` — עובר על **המקומות**. טוב כשצריך את האינדקס: שכן, דילוג, "המקום האחרון".
- שתי הלולאות עוברות על כל אורך המחרוזת — אותו תוכן, שתי זוויות.
- שאלה: אם צריך רק לספור כמה פעמים מופיעה אות, איזו משתי הלולאות קלה יותר?
```python
text = "octopus"
for ch in text:
    print(ch)
for i in range(len(text)):
    print(i, text[i])
```
```text
o
c
t
o
p
u
s
0 o
1 c
2 t
3 o
4 p
5 u
6 s
```

### Slide 2 — אותה לולאה, הפעם `while`

No timer on the slide (teacher time: 8 minutes)

- `while` לא סופר בשבילנו: `i = 0` לפני הלולאה, `i = i + 1` **בתוך** הלולאה — בלעדיו, לולאה שלא נגמרת.
- `for` בוחר את המקומות בעצמו; ב-`while` יש יותר שליטה, ויותר סיכון לבאג.
- שאלה: אם נמחק את `i = i + 1`, מה קורה כשמריצים?
```python
text = "octopus"
i = 0
while i < len(text):
    print(i, text[i])
    i = i + 1
```
```text
0 o
1 c
2 t
3 o
4 p
5 u
6 s
```

### Slide 3 — סופרים ובונים מחרוזת חדשה בלולאה

No timer on the slide (teacher time: 8 minutes)

- סופרים: `count` מתחיל ב-0, ועולה ב-1 כשהתנאי מתקיים.
- בונים מחרוזת חדשה: `new_text` מתחיל ב-`""`, מצטרף אליו תו בכל סיבוב — `new_text = new_text + ...`, לא `new_text = text[i]` (דריסה).
- שאלה: מה ההבדל בין `new_text = "z"` ל-`new_text + "z"`?
```python
text = "giraffe"
count = 0
for ch in text:
    if ch == "f":
        count = count + 1
print(count)

new_text = ""
i = 0
while i < len(text):
    if text[i] != "a":
        new_text = new_text + text[i]
    i = i + 1
print(new_text)
```
```text
2
girffe
```

### Slide 4 — מה הפעולות המוכנות עושות, ואיך לכתוב את זה בעצמנו

No timer on the slide (teacher time: 8 minutes)

- `.find(sub)` נותן את המקום הראשון של `sub`, או `-1` אם אין. `.count(sub)` נותן כמה פעמים `sub` מופיע. `.replace(old, new)` מחזיר מחרוזת חדשה עם ההחלפה.
- בבוחן אסור להשתמש בחלק מהפעולות האלה בחלק מהשאלות — צריך לכתוב בעצמנו את מה שהן עושות, בלולאה.
- "המקום הראשון" בלולאה: משתנה `found = -1`, ומעדכנים אותו **רק אם הוא עדיין -1** (כלומר רק בפעם הראשונה).
- שאלה: אם נרצה את המקום ה**אחרון**, ולא הראשון, מה צריך לשנות בקוד הזה?
```python
text = "tangerine"
found = -1
for i in range(len(text)):
    if text[i] == "g" and found == -1:
        found = i
print(found)
print(text.find("g"))
```
```text
3
3
```

### Slide 5 — באגים נפוצים בלולאות על מחרוזות

No timer on the slide (teacher time: 8 minutes)

- **טווח שגוי:** `range(len(text) + 1)` → `IndexError`; תיקון: `range(len(text))`.
- **לולאה שלא נגמרת:** `while` בלי `i = i + 1` בתוך הלולאה.
- **"לא השתנה":** `.replace()` מחזיר עותק; בלי שמירה — כלום לא השתנה.
```python
word = "cactus"
for i in range(len(word) + 1):
    print(word[i])
```
```text
c
a
c
t
u
s
Traceback (most recent call last):
IndexError: string index out of range
```
