# Class progress export

Exports the course for offline/local use, organized by syllabus unit instead
of by date, plus a small progress dashboard for the one Grade 9 class.

| File | What it is |
|---|---|
| `build.py` | Copies each referenced `units/<unit>/` folder and `exam-prep/`, then renders `grade9-progress.html` + a `README.md` index |

## Build

```
python -I tools/class-progress-export/build.py                # default out: ~/Downloads/2027_IE_ME/python-b
python -I tools/class-progress-export/build.py --out DIR       # write elsewhere
```

The script only writes to the output folder (default outside the repo, under
`~/Downloads/`); it never modifies `units/` or `exam-prep/`.

The meeting list (dates, unit, files, starting status) is hand-maintained at
the top of `build.py` from `course-map.md` / `class-progress.md` /
`../../docs/school-calendar-2026-27.md` / `../../docs/plan-to-year-end-2027.md`
— update all four when the plan changes, then re-run the script.

Post-mafmar meetings carry status `"draft"` (shown with a dashed red outline):
real lesson files exist, but neither their date nor whether all of them
survive the capacity shortfall is decided — see `docs/plan-to-year-end-2027.md`.
Their `date` field is a placeholder (`"2027-0X-TBD"`), not a real date.

The generated dashboard is then edited independently from the build (status,
actual-taught date, notes are typed directly into the HTML and autosaved to
that browser's `localStorage`); the permanent record stays `class-progress.md`
in this repository.
