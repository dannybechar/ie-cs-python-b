# Lessons 1.0–2.3 — Python A Review

**6h = 1 Theory + 5 Practice = 3 double meetings**
Source: [`python-b-ai.pdf`](../../docs/ministry-source/python-b-ai.pdf) Chapter 1 (pp. 5–8); hours from the master table (p. 3).
Framing: [`../../docs/annual-strategy.md`](../../docs/annual-strategy.md).

**Build status:** 🔶 1.2–1.4 built and approved; **1.0–1.1 rebuilt on 15 Dec 2026 around the Ministry's own classroom-downloader files for lessons 1.0/1.1 ([`docs/ministry-teaching-materials.md`](../../docs/ministry-teaching-materials.md)) — built, awaiting fresh teacher review (its previous, conditions-themed build was approved and taught, and is kept as historical record, see `teacher/archived-1.0-1.1-conditions/`); 2.0–2.3 reworked on 31 Oct 2026 around the Ministry teaching materials — built, awaiting approval.**
Lessons 1.2–1.4 is inspired by two sets of raw material: the codex decks (`Downloads\python-b-codex\python_b_unit01_m01–m03_*.pptx`,
the main source) and the teacher's raw meetings (`Downloads\python-b-raw-meterials\ie-cs-python-b\U1_M1–M3`).

## Official topics and hours

Unit totals from the master table (1 theory / 5 practice). The chapter's own table (pp. 7–8) splits the unit as
conditions 2 h, counted loops 1 h … and totals 2 / 4 — used only for the order and weight of topics (hours rule, `CLAUDE.md`).
Minutes = hours × 45.
Status: ✅ built and approved · 🔶 built, awaiting approval · ⏳ planned, not built · ⚠️ gap to resolve.

| Topic (Ministry, p. 7) | Chapter-table hours (T / P) | Planned in | Minutes (T / P) | Status |
|---|---:|---|---:|---|
| ביצוע חוזר באורך ידוע מראש — counted repetition (`for`) | 1 / 1 | 1.0–1.1 (45 T + 45 P), 1.2–1.4 (90 P) | 45 / 135 | 🔶 / ✅ |
| ביצוע חוזר מותנה — conditional repetition (`while`) | 1 / 1 | 2.0–2.3 (90 P) | 0 / 90 | 🔶 |
| **Total (master table)** | **1 / 5** | | **45 / 225** | |

**Logical conditions (`תנאים לוגיים וביצוע מותנה`), 15 Dec 2026:** the chapter table lists this as a topic (0/2 h),
but the Ministry's own classroom-downloader files for the official lesson-number range 1.0–1.1 (and 1.2, 1.4) are
entirely about the `for` loop — no Ministry lesson in this unit's number range is dedicated to conditions. As of
15 Dec 2026 this unit no longer gives conditions its own meeting; compound conditions were already taught in
Python A, and `if`/`elif`/`else` is reviewed here only as a tool used *inside* a `for` loop (the 1.0–1.1 shirt-order
task), matching exactly how the Ministry's own 1.0 deck uses it. The unit's one official theory hour moves to the
`for`-loop topic instead. **The original conditions-themed 1.0–1.1 meeting is archived, not deleted** — see
`teacher/archived-1.0-1.1-conditions/`; it is what the class was actually taught and tested on.

Also required by the chapter's goals (pp. 5–7):

- `elif` review ("ביצוע מותנה מתגלגל", CS 6) inside a loop, not as new teaching → 1.0–1.1 (the shirt-order task) 🔶
- `range(n)` and `range(start, stop, step)` (teaching 3) → 1.0–1.1 🔶, 1.2–1.4 ✅
- A loop that never ends; correctness = the goal holds and the loop ends (teaching 4–5) → 2.0–2.3 warm-up, Task 4 and the Safe Loop Checklist 🔶
- A loop whose stop depends on a variable (CS 8) → 2.0–2.3 Tasks 2, 6, 8 🔶
- A function without parameters that contains a loop (Py 3) → every lab task is such a function ✅ / 🔶
- Trace tables, counting rounds, choosing the loop type (assessment 1–6) → 1.0–1.1 🔶, 1.2–1.4 ✅, 2.0–2.3 🔶

## Lessons 1.0–1.1 — Knowledge + Lab: `for`-loop review (range forms, counting, categorizing) 🔶 (rebuilt 15 Dec 2026 from the Ministry's own 1.0/1.1 files)
- the three forms of `range`: `range(stop)`, `range(start, stop)`, `range(start, stop, step)`; `stop` is never included; a negative step needs `start` greater than `stop`.
- predicting values before running; two different loops that produce identical output.
- counting into categories inside a `for` loop with `if` / `elif` / `else` (Python A review: the first `True` branch runs, the rest are skipped; `else` catches invalid input) — the shirt-order problem, straight from the Ministry's own 1.0 deck.
- lab: a range off-by-one warm-up bug, `sign_reader()`, `divisible_by_5()`, `echo()`; if time `digit_sums()`.

## Lessons 1.2–1.4 — Lab + Lab: Counting rounds (`for` and `range`)
- `range(stop)`, `range(start, stop)`, `range(start, stop, step)`; stop is never included; a negative step.
- counter vs total; set up before the loop, report after it.
- lab: overwritten-total warm-up bug, countdown and evens, a trace table, the five-scores analyzer.

## Lessons 2.0–2.3 — Lab + Lab: Until it's done (`while`) + unit checkpoint 🔶 (reworked from the Ministry materials)
- the loop variable (sentinel): start value before the loop, condition, update inside the loop; 10 rounds = 11 checks; trace tables.
- asking again until the input is valid (3-digit number); counting inside a conditional loop (3 even numbers); counting forward (score) and backward (timer).
- finite and infinite loops: the Safe Loop Checklist (start value, condition can become `False`, update inside, right direction), the three traps (frozen clock, wrong direction, always-true condition), stopping a runaway program in Thonny.
- `for i in range(0, 5, 1)` = `while`; three snippets with the same output; `+=` allowed.
- a loop with a compound condition (the three-try locker); the exam task "exciting number" done as a shared trace-then-run; a series with a stop condition on the sum (the unit checkpoint).
- lab: never-ending validation warm-up bug, `three_digit()`, `three_evens()`, `score_and_timer()`, `loop_a`-`loop_d`, `for_to_while()`, `locker()`, `exciting_number()`, `cubes_sum()` (checkpoint); if time `count_red()` and `twos()`.
- sources: Ministry 2.0 (deck), 2.1 (worksheet), "מלכודת הלולאה האינסופית" (deck); see the lesson notes.

### Scope decisions
- **1.0–1.1 (15 Dec 2026):** rebuilt directly from the Ministry's own classroom-downloader files for lessons 1.0
  and 1.1 (a `for`-loop review), replacing the earlier conditions-themed build ("Who Can Come In?", built from a
  "codex deck" and the teacher's raw materials, approved and taught Oct–Nov 2026 — archived, not deleted, at
  `teacher/archived-1.0-1.1-conditions/`). Kept from the Ministry deck: the three `range` forms, the predict tasks
  (`range(100,110)`, `range(100,120,5)`, `range(150,120,-5)`), the same-or-different equivalence task
  (`range(0,17,3)` vs. `range(17)` + `if item % 3 == 0`), and the shirt-order counting-with-`elif` problem (used
  here as the guided-practice build; the Ministry's own worksheet 1.2 reuses the same problem for independent
  student practice — kept for 1.2–1.4, not duplicated into this meeting's lab). Dropped from the Ministry deck: the
  `random` module sub-task (out of scope), `ord`/`chr` (deferred to the strings block per the Ministry's own
  placement), and the function-call-inside-a-function digit-sum variant (uses `def`/`return` with parameters —
  not taught until lessons 4.1–4.6).
- **Codex decks were the source for 1.2–1.4** — its examples, trace tables, bug hunts and core tasks follow the
  official chapter closely. Changed: "מפגש" labels removed; `+=` / `-=` → `x = x + 1` (Python A style; `+=` needs
  the teacher's approval); recast from Knowledge + Lab to **Lab + Lab** (the master table's one theory hour is now
  used in 1.0–1.1).
- **Raw meetings:** kept the countdown (1.2–1.4 Task 1) and the points-goal diagnostic (2.0–2.3 checkpoint).
  Dropped the English-only scaffolding slides and the 1.2–1.4 "for + while" mix (while is 2.0–2.3's topic).
- **1.3 (31 Oct 2026):** 2.0–2.3 reworked to follow the Ministry teaching materials (2.0, 2.1, loop-trap deck); `+=` and `-=` are now allowed (Ministry rule); the old robot hook, `value = 5` prediction, "for or while?" quiz and `points_goal()` checkpoint were replaced; worksheet 2.1 questions 3 (logic-bug snippets) and 4 (prime numbers, a nested loop) are not used.
- **Not taught:** nested loops (dropped from the new program — clarifications p. 3), `break`, `while True`, lists,
  string methods (lessons 7.1–8.7), functions with parameters or `return` (lessons 4.1–4.6). Compound conditions
  (`and`/`or`/`not`) and input validation are not retaught as new material in this unit — Python A already covered
  them, and no Ministry lesson in the 1.0–2.3 range is dedicated to them (see "Logical conditions" above).

## Exit criteria
The student predicts `range` values in all three forms (including a negative step), recognizes that different
loops can give identical output, uses `if` / `elif` / `else` to count values into categories inside a loop, chooses
`for` or `while` for a problem, traces a loop (including the last `False` check) and explains why it stops.

## Checkpoint
2.0–2.3 Task 8 (`cubes_sum()`) plus the 2.0–2.3 exit check are the unit's **diagnostic** checkpoint — evidence of what each
student brings from Python A, not a grade.

## Enrichment
- `digit_sums()` (1.0–1.1), `sevens()` (1.2–1.4), `guess_number()` (secret 7, `Too high` / `Too low`, `Correct in N tries`) and `count_red()` / `twos()` (2.0–2.3) — harder problems with no new syntax.
