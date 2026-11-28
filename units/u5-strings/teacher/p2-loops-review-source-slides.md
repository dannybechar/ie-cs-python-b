# P2 (29 Nov 2026) loops-in-depth review deck — 7 slides, 40 minutes

Opens P2, before the strings quiz Q1. Revised 28 Nov 2026 (fourth pass). Every example here is a different algorithm
from both the real and practice quiz (space-to-underscore, an overwrite-vs-increment bug, a pair-swap `while` loop) —
none of them share the quiz's hidden mechanisms, even with different strings. Build:
`python -X utf8 tools/live-deck/build_deck.py units/u5-strings/teacher/p2-loops-review-source-slides.md deck.html --footer "מפגש P2 – מחרוזות ולולאות" --no-title`

No timers on the slides; the teacher time is noted per slide and sums to 40 minutes. Practice and the quiz follow.
Code font size on every slide is checked to render at ≥26px against the generated HTML. **A real HTML table's layout
cost is fixed regardless of row count, so pairing one with more than a few lines of code can crush the code font well
below the floor — the fix here is a dedicated slide for the table, not a smaller font**, for slides 2 and 4.

### Slide 1 — טבלת מעקב: איך עוקבים אחרי משתנה בלולאה

No timer on the slide (teacher time: 6 minutes)

- טבלת מעקב: כל שורה סיבוב אחד, כל עמודה משתנה. רושמים את הערך **אחרי** כל סיבוב — גם אם לא השתנה.
- בשקף הבא: הטבלה המלאה עבור הקוד הזה.
```python
word = "kiwi"
vowels = 0

for i in range(len(word)):
    if word[i] in "aeiou":
        vowels = vowels + 1

print(vowels)
```

### Slide 2 — הטבלה המלאה, והפלט לעומתה

No timer on the slide (teacher time: 4 minutes)

- `word = "kiwi"` — אותו קוד שבשקף הקודם.
- **הפלט** (מה ש-`print` מדפיס בסוף) **הוא לא שורה בטבלה** — הוא רק התוצאה הסופית, כאן `2`. הטבלה עוקבת אחרי הדרך לשם.
| i | word[i] | vowels |
|---|---|---|
| לפני הלולאה | — | 0 |
| 0 | k | 0 |
| 1 | i | 1 |
| 2 | w | 1 |
| 3 | i | 2 |

### Slide 3 — טבלת מעקב עם שני משתנים

No timer on the slide (teacher time: 5 minutes)

- כאן יש שני משתנים: `result` ו-`count`. בשקף הבא תשלימו יחד בזוגות את 5 הסיבובים הראשונים.
```python
text = "a big dog"
result = ""
count = 0

for i in range(len(text)):
    if text[i] == " ":
        result = result + "_"
        count = count + 1
    else:
        result = result + text[i]

print(result)
print(count)
```

### Slide 4 — השלימו: 5 הסיבובים הראשונים בלבד

No timer on the slide (teacher time: 6 minutes)

- השלימו רק `i = 0` עד `i = 4` (לא עד הסוף), בזוגות — 3 דקות.
- `result` משתנה **בכל סיבוב**; `count` משתנה **רק** כשיש רווח.
| i | text[i] | result | count |
|---|---|---|---|
| לפני הלולאה | — | "" | 0 |
| 0 | a | "a" | 0 |
| 1 | ? | ? | ? |
| 2 | ? | ? | ? |
| 3 | ? | ? | ? |
| 4 | ? | ? | ? |

### Slide 5 — מהקוד למילים: מה הוא עושה, ואיך משנים אותו

No timer on the slide (teacher time: 7 minutes)

- הסבירו במשפט אחד: מה התפקיד של `result`? ומה התפקיד של `count`?
- שינוי: שכל רווח יוחלף ב**שני** קווים תחתיים במקום אחד — `result = result + "__"`.
```python
text = "a big dog"
result = ""
count = 0
for i in range(len(text)):
    if text[i] == " ":
        result = result + "_"
        count = count + 1
    else:
        result = result + text[i]

print(result)
print(count)
```
```text
a_big_dog
2
```

### Slide 6 — באג לוגי: לא קורס, אבל טועה

No timer on the slide (teacher time: 6 minutes)

- התוכנית **לא קורסת** — היא מדפיסה `1` במקום `3`. זה באג לוגי, לא שגיאת ריצה.
- `count = 1` בתוך הלולאה **קובע** את הערך מחדש כל פעם, במקום להוסיף לו — לכן התוצאה האחרונה "מנצחת".
- שאלה: איך מתקנים שורה אחת כדי שהספירה תהיה נכונה?
```python
word = "banana"
count = 0
for ch in word:
    if ch == "a":
        count = 1
print(count)
```
```text
1
```

### Slide 7 — לולאת while שמתקדמת יותר ממקום אחד

No timer on the slide (teacher time: 6 minutes)

- בכל סיבוב מוסיפים **שני** תווים ל-`result`, בסדר הפוך (קודם `text[i+1]`, ואז `text[i]`) — ואז מתקדמים 2 מקומות.
- שאלה: אם המחרוזת מכילה 6 תווים, כמה סיבובים תרוץ הלולאה הזאת?
```python
text = "abcdef"
result = ""
i = 0

while i < len(text):

    result = result + text[i + 1]
    result = result + text[i]

    i = i + 2

print(result)
```
```text
badcfe
```
