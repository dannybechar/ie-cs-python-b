# P2 (29 Nov 2026) loops-in-depth review deck — 5 slides, 40 minutes

Opens P2, before the strings quiz Q1. Revised 28 Nov 2026 (third pass, after the quiz's own third pedagogical review
revision) so none of the deck's worked examples are the quiz's or practice quiz's actual algorithms — a previous
version used an adjacent-duplicate-removal example ("aabcc") that was structurally identical to the real quiz's
hidden algorithm, which a review flagged as too revealing. Every example here is a different algorithm from both the
real and practice quiz, chosen to teach the same transferable skills: filling a multi-variable trace table,
explaining an algorithm in words, making a one-line targeted modification, spotting one logical bug (not a crash),
and writing a `while` loop that advances by more than one position. Build:
`python -X utf8 tools/live-deck/build_deck.py units/u5-strings/teacher/p2-loops-review-source-slides.md deck.html --footer "מפגש P2 – מחרוזות ולולאות" --no-title`

No timers on the slides; the teacher time is noted per slide and sums to 40 minutes. Practice and the quiz follow.
Code font size on every slide is checked to render at ≥26px.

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
```text
i=0 word[i]=k vowels=0
i=1 word[i]=i vowels=1
i=2 word[i]=w vowels=1
i=3 word[i]=i vowels=2
```

### Slide 2 — טבלת מעקב עם שני משתנים — בואו ננסה

No timer on the slide (teacher time: 8 minutes)

- השלימו בזוגות (3 דק') — כל שורה: `i`, התו, `result`, `count`. `result` משתנה כמעט תמיד, `count` רק כשיש רווח.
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
i=0 a "a" 0
i=1 ? ? ?
i=2 ? ? ?
i=3 ? ? ?
i=4 ? ? ?
```

### Slide 3 — מהקוד למילים: מה הוא עושה, ואיך משנים אותו

No timer on the slide (teacher time: 8 minutes)

- הסבירו במשפט אחד: מה התפקיד של `result`? ומה התפקיד של `count`?
- שינוי: להוסיף `stars = stars + "*"` בתוך ה-`if`, כדי לבנות גם `stars` — כוכבית על כל רווח שהוחלף.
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

### Slide 4 — באג לוגי: לא קורס, אבל טועה

No timer on the slide (teacher time: 8 minutes)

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

### Slide 5 — לולאת while שמתקדמת יותר ממקום אחד

No timer on the slide (teacher time: 8 minutes)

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
