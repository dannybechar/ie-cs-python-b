# P2 (29 Nov 2026) loops-in-depth review deck — 5 slides, 40 minutes

Opens P2, before the strings quiz Q1. Revised 28 Nov 2026 after Quiz Q1 itself was redesigned around one
algorithm assessed via a trace table / output / explanation / modification / one bug (70%) plus an independent
`while` construction task (30%) — see the quiz's answer key, "Why this format". This deck rehearses exactly those
skills: filling a multi-variable trace table (the single biggest point allocation on the quiz), explaining an
algorithm in words, making a one-line targeted modification, spotting one off-by-one bug, and writing a `while`
loop that advances by more than one position. It intentionally drops the previous version's "hand-write
`.find()`/`.count()`/`.replace()`" content — the quiz's algorithms don't use those methods at all now (only
`.lower()`/`.upper()`). Build:
`python -X utf8 tools/live-deck/build_deck.py units/u5-strings/teacher/p2-loops-review-source-slides.md deck.html --footer "מפגש P2 – מחרוזות ולולאות" --no-title`

No timers on the slides; the teacher time is noted per slide and sums to 40 minutes. Practice and the quiz follow.

### Slide 1 — טבלת מעקב: איך עוקבים אחרי משתנה בלולאה

No timer on the slide (teacher time: 8 minutes)

- טבלת מעקב: כל שורה סיבוב אחד, כל עמודה משתנה. רושמים את הערך **אחרי** כל סיבוב — גם אם לא השתנה.
- בבוחן: טבלת מעקב שווה יותר נקודות מכל שאלה אחרת — המיומנות המרכזית של היום.
```python
word = "kiwi"
vowels = 0
for i in range(len(word)):
    if word[i] in "aeiou":
        vowels = vowels + 1
print(vowels)
```
| i | word[i] | vowels |
|---|---|---|
| לפני | — | 0 |
| 0 | k | 0 |
| 1 | i | 1 |
| 2 | w | 1 |
| 3 | i | 2 |

### Slide 2 — טבלת מעקב עם שני משתנים — בואו ננסה

No timer on the slide (teacher time: 8 minutes)

- השלימו בזוגות (3 דק'): השוו `text[i]` ל-`text[i-1]` בכל סיבוב.
```python
text = "aabcc"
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
| i | text[i] | text[i-1] | result | count |
|---|---|---|---|---|
| לפני | — | — | "a" | 0 |
| 1 | ? | ? | ? | ? |
| 2 | ? | ? | ? | ? |
| 3 | ? | ? | ? | ? |
| 4 | ? | ? | ? | ? |

### Slide 3 — מהקוד למילים: מה הוא עושה, ואיך משנים אותו

No timer on the slide (teacher time: 8 minutes)

- הסבירו במשפט אחד: מה התפקיד של `result`? ומה התפקיד של `count`?
- שינוי: להוסיף `marks = marks + "-"` מיד אחרי `count = count + 1`, כדי שתו כפול יתווסף גם ל-`marks`.
- בבוחן: בדיוק זו המיומנות של סעיפים ג' (הסבר) ו-ד' (שינוי).
```python
text = "aabcc"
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
```text
abc
2
```

### Slide 4 — באג נפוץ: טווח שגוי

No timer on the slide (teacher time: 8 minutes)

- טווח שגוי: הבאג הכי נפוץ. מצאו באיזה `i` קורסת התוכנית, ולמה.
- לא מספיק לכתוב `IndexError` — צריך להסביר שאין תו במקום הזה.
- שאלה: מה הטווח התקין במקום `range(len(word) + 1)`?
```python
word = "lemon"
for i in range(len(word) + 1):
    print(word[i])
```
```text
l
e
m
o
n
Traceback (most recent call last):
IndexError: string index out of range
```

### Slide 5 — לולאת while שמתקדמת יותר ממקום אחד

No timer on the slide (teacher time: 8 minutes)

- לפעמים המחרוזת בנויה מזוגות קבועים, ואין טעם לבדוק כל תו בנפרד — אפשר לקפוץ בקפיצות של 2.
- `i = i + 2` במקום `i = i + 1`: בכל סיבוב מתקדמים שני מקומות, לא אחד.
- שאלה: אם המחרוזת מכילה 6 תווים, כמה סיבובים תרוץ הלולאה הזאת?
- בבוחן: זו בדיוק המיומנות של שאלה 2.
```python
text = "x1y2z3"
odds = ""
evens = ""
i = 0
while i < len(text):
    odds = odds + text[i]
    evens = evens + text[i + 1]
    i = i + 2
print(odds)
print(evens)
```
```text
xyz
123
```
