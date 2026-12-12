# Lessons 1.0–1.1 — Python A Review

## Grade 8 / AI + Python B · Lesson Strategy v2 (rebuilt 15 Dec 2026)
### Topic: `for`-Loop Review — Range Forms, Counting and Categorizing

**Status:** Built, awaiting teacher approval 🔶 (rebuilt on 15 Dec 2026 to match the official Ministry scope)
**Duration:** 90 minutes
**Structure:** 45 min Knowledge + Guided Practice, then 45 min Lab
**Minutes (theory / practice):** 45 / 45
**Current tool:** Thonny
**Source of inspiration:** the Ministry's own classroom-downloader files for lessons 1.0 and 1.1
(`Materials/1.0 … ביצוע חוזר.pptx`, the teacher deck; `Materials/1.1 … חזרה על לולאת for.pptx`, the trimmed
student-facing cut of the same deck) — read directly from the download, not the earlier "codex deck" source.
**Tool-dependence rule:** Keep lesson content IDE-neutral. Any tool-specific instruction must be isolated and
labeled **Tool Note – Thonny**.

---

## Why this meeting was rebuilt (15 Dec 2026)

`docs/official-numbering.md` had long flagged a scope mismatch: *"1.1 and 1.2 have only a partial official match
(official 1.x reviews the `for` loop; ours also covers conditions and counters)."* The original build of this
meeting ("Who Can Come In?") was a reasonable interpretation of the chapter's theory-hour budget for conditions,
but it used the official lesson-number label 1.0–1.1 for content the Ministry's own 1.0/1.1 files never cover —
those two files are **entirely** about the `for` loop (range forms, counting, categorizing); `if`/`elif` appears in
them exactly once, as incidental reuse of already-known Python A conditions inside one counting example (the
shirt-order problem below), never as new teaching. The teacher chose, on 15 Dec 2026, to rebuild this meeting
around the Ministry's actual 1.0–1.1 content, matching the official lesson numbers literally.

**The original conditions-themed build (compound conditions, `elif`, input validation — "Who Can Come In?") is
archived, not deleted**, at
[`teacher/archived-1.0-1.1-conditions/`](archived-1.0-1.1-conditions/README.md) — it is what the class was
**actually taught and tested on** in October–November 2026 (the Lessons 1.0–2.3 written test covered compound
conditions and `elif`). That historical record stands; only the *current, go-forward* build of this lesson slot
changes. Do not reconcile the two.

**What carries forward from the old build:** the `if` / `elif` / `else` "runs exactly one branch" rule is still
reviewed here (Python A material, reused inside the shirt-counting task, exactly as the Ministry's own deck does
it) — it just isn't the lesson's own topic anymore.

---

## 1. Position in the Python A review block (lessons 1.0–2.3)

| Meeting | Focus | Theory / practice minutes |
|---|---|---|
| **1.0–1.1 (this)** | **`range` forms (`stop`, `start, stop`, `start, stop, step`) → predicting values → counting into categories with `elif`** | 45 / 45 |
| 1.2–1.4 | more `for` practice: trace tables, the five-scores analyzer, worksheet-style problems | 0 / 90 |
| 2.0–2.3 | `while` → stop condition → ask until valid → three-try locker → unit checkpoint | 0 / 90 |

---

## 2. Official Scope Used in This Meeting

| Official goal / concept (`python-b-ai.pdf` pp. 6–7; Ministry files 1.0, 1.1) | Covered here |
|---|---|
| Counted repetition with any step size, the loop variable's range | ✅ the three `range` forms, predict tasks |
| `for item in range(n)` / `range(start, stop)` / `range(start, stop, step)` | ✅ |
| Recognizing that different code can produce the same output | ✅ the `range(0,17,3)` vs. `for`+`if %3==0` equivalence |
| A function without parameters that contains a loop | ✅ every task |
| Trace a loop; predict its values before running | ✅ predict tasks, exit check |
| Review of Python A conditions (`if`/`elif`/`else`, "first `True` branch only") used *inside* a loop | ✅ the shirt-order task (matches the Ministry's own worked example) |

### Deliberate exclusions
`while` (2.0–2.3); compound conditions (`and`/`or`/`not`) and input validation as *new* teaching — not official
content for 1.0–1.1, see "Why this meeting was rebuilt" above (the archived build covered these; they are not
retaught elsewhere in this unit, since Python A already taught them); `random` module (Ministry slide uses it for
an optional sub-task, skipped here to stay in scope); `ord`/`chr` (the Ministry's own 1.0 deck defers this to the
strings unit, lessons 7.1–8.7 — excluded here too); the Ministry's function-call-inside-a-function variant of the
digit-sum solution (uses `def`/`return` with parameters — not taught until lessons 4.1–4.6).

---

## 3. Lesson Goal

**`range(start, stop, step)` decides the loop variable's values — `start` is included, `stop` never is, and a
negative `step` needs `start` greater than `stop`. A `for` loop can count values into categories using a chain of
`if` / `elif` / `else` that runs exactly one branch per round.**

---

## 4. Core Mental Models

```python
for item in range(100, 120, 5):
    print(item, end=" ")
```

- `range(stop)` / `range(start, stop)` / `range(start, stop, step)` — three forms, same idea.
- `start` is included, `stop` is excluded **always** — even when the step does not land exactly on `stop`.
- A negative `step` counts down; then `start` must be **greater** than `stop`, or there are no values at all.
- Two very different-looking `for` loops can print identical output — there is more than one way to write the same loop.
- Inside a loop, an `if` / `elif` / `else` chain still runs exactly one branch — the first whose condition is `True`
  (Python A review, used here to sort values into categories and to catch invalid input with `else`).

---

# 5. First 45 Minutes — Knowledge + Guided Practice

| Clock | Activity |
|---|---|
| 0–2 | Title: שיעורים 1.0–1.1 – חזרה על פייתון א' · "לולאת for מחדש" |
| 2–8 | **Recap (Python A):** the beach-cleanup problem (5 classes, find the heaviest trash bag) — discussion only, no code shown; names the counter + "biggest so far" pattern as already known |
| 8–10 | Goals slide |
| 10–16 | The three `range` forms, with the stop-always-excluded rule and the negative-step rule |
| 16–20 | **Predict (pairs):** `range(100, 110)` and `range(100, 120, 5)` — values and count, then check |
| 20–24 | **Written checkpoint (2 min):** write what `range(150, 120, -5)` prints, on paper, before the reveal — negative step, so `start` must be greater than `stop` |
| 24–32 | **Same-or-different (written then revealed):** `range(0,17,3)` vs. `range(17)` + `if item % 3 == 0` — both print `0,3,6,9,12,15` then `Done` |
| 32–45 | **Guided build, together: the shirt order** — 15 students, sizes S/M/L, counters, `elif` inside the loop, totals after the loop (see §6 below for the full code, built in the same three steps as the deck) |

The guided-build code (32–45), built on the board in three steps exactly as the deck shows it:

```python
def shirt_order():
    count_s = 0
    count_m = 0
    count_l = 0
    for i in range(15):
        size = input("Enter shirt size for student (S/M/L): ")
        if size == "S":
            count_s = count_s + 1
        elif size == "M":
            count_m = count_m + 1
        elif size == "L":
            count_l = count_l + 1
        else:
            print("Invalid size! Not counted")
    total_price = count_s * 20 + count_m * 30 + count_l * 40
    print("Size S count:", count_s)
    print("Size M count:", count_m)
    print("Size L count:", count_l)
    print("Total paid:", total_price, "NIS")
```

Ask along the way: "why do the three counters need to start at 0 *before* the loop, not inside it?" and "what
happens if a student types `m` in lowercase?" (falls to `else` — `==` is case-sensitive; matches the deck's closing
comprehension check).

---

# 6. Second 45 Minutes — Lab

Starter: [`Shirts_Starter.py`](../exercises/Shirts_Starter.py). Reference: [`Shirts_Reference.py`](solutions/Shirts_Reference.py).

## 0–7 — Warm-up: the even numbers that stop early

```python
# Warm-up: this should print the even numbers from 2 to 20. Run it, check the last
# number that was printed, then fix one line.
def even_numbers():
    for num in range(2, 20, 2):
        print(num)
```

Run it: the last number printed is 18, not 20 — `range(2, 20, 2)` stops **before** 20. Fix: `range(2, 22, 2)` (any
stop from 21 to 22 works). Run again and confirm 20 is now printed.

## 7–17 — Task 1: `sign_reader()`

Reads how many numbers follow, then that many numbers; prints `+` for each one that is 0 or more, `-` otherwise.
Test with 5 numbers: 3, −5, 6, −7, 0 → `+`, `-`, `+`, `-`, `+` (0 counts as `+`).

## 17–27 — Task 2: `divisible_by_5()`

Reads how many numbers follow, then that many numbers; for each prints whether it divides by 5, and at the end the
total count that do. Test with 3 numbers — 15, 7, 20:

```text
15 - Divided by 5
7 - Not divided by 5
20 - Divided by 5
Total divided by 5: 2
```

## 27–37 — Task 3: `echo()`

Reads one character and a count; prints the character that many times, all on one line, using
`print(ch, end="")` inside the loop. Test: `x`, 4 → `xxxx`.

## 37–39 — Document and save

Save As `G8_U1_M1_Shirts_<Name>.py`.

## 39–45 — Exit check

1. How many values does `range(3, 9)` give, and what is the first and last one? (6 values: 3, 4, 5, 6, 7, 8 — 9 is `stop`, excluded)
2. What does `range(10, 2, -2)` give? (`10, 8, 6, 4`)
3. In the shirt-sorting function, a student typed `m` in lowercase. Which branch runs, and why? (`else` — `"m"` matches none of `"S"`, `"M"`, `"L"`, since `==` is case-sensitive)

## If time: `digit_sums()`

Reads how many numbers follow, then that many three-digit numbers, and prints the sum of the digits of each
(`num % 10`, `num // 10 % 10`, `num // 100`). Test: 789 → 24, 123 → 6.

### Tool Note – Thonny
Thonny's **Variables** view (View › Variables) shows each counter update after every input — useful for the
`sign_reader()` and `divisible_by_5()` tasks.

---

# 7. Misconception Risks

| Misconception | Correction |
|---|---|
| `range(2, 20, 2)` includes 20 | `stop` is never included, regardless of whether the step lands on it exactly |
| A negative step works with `start < stop` | Then there are no values at all — `start` must be greater than `stop` |
| Different-looking loops must give different output | Two loops can produce identical output through different mechanisms |
| An `elif` chain checks every branch | It stops at the first `True` branch |
| `"S"` and `"s"` are the same to `==` | String comparison is case-sensitive |
| The counters can be reset inside the loop | They must start at 0 **before** the loop, once |

---

# 8. Assessment Evidence (formative)

- The `range` predict tasks, written before running
- The same-or-different task explained, not just answered
- The shirt-order counters built step by step, with the "why before the loop" question answered
- `divisible_by_5()` and `sign_reader()` passing their tests
- Exit check, including the lowercase-`m` question
