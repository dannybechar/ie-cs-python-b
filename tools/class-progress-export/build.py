"""Export the course for offline/local use, organized by syllabus unit, plus a
progress dashboard for the one Grade 9 class.

    python -I tools/class-progress-export/build.py                 # default: ~/Downloads/2027_IE_ME/python-b
    python -I tools/class-progress-export/build.py --out DIR        # write elsewhere

This never touches the repository's own `units/` tree (that stays the source of
truth). It writes unit-named folders plus a few extra (non-unit) folders under
the output directory:

    <out>/<unit-dir>/...              one folder per unit (copied from units/<unit-dir>)
    <out>/exam-prep/...                the pre-test review and mock exams (3 Jan 2027 test)
    <out>/README.md                   unit -> meeting index
    <out>/grade9-progress.html        editable progress dashboard (one class)

The meeting list (id, date, unit, files, starting status) is hand-maintained
below from `course-map.md` / `class-progress.md` / `docs/school-calendar-2026-27.md`
/ `docs/plan-to-year-end-2027.md`; update all four when the plan changes, then
re-run this script. Status is a starting point only -- the generated dashboard
is then edited independently in-browser (click the badge to cycle status; type
an actual date or note); none of that writes back to this repo. The permanent
record stays `class-progress.md`.

Post-mafmar meetings (status "draft") have **no confirmed date and no confirmed
meeting count** -- see `docs/plan-to-year-end-2027.md` for the capacity shortfall
that needs the teacher's decision first. They are listed under a placeholder
date so the dashboard can show them, not because the date is real.
"""
import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
UNITS_SRC = ROOT / "units"
EXAM_PREP_SRC = ROOT / "exam-prep"
DEFAULT_OUT = Path.home() / "Downloads" / "2027_IE_ME" / "python-b"

UNIT_TITLES = {
    "u1-python-a-review": "יחידה 1 — חזרה על פייתון א'",
    "u2-ai2-year-opening": "יחידה 2 — פתיחת שנת AI2",
    "u3-functions": "יחידה 3 — פעולות",
    "u4-api": "יחידה 4 — להכניס בינה לקוד (API)",
    "u5-strings": "יחידה 5 — מחרוזות",
    "u6-advanced-language-model": "יחידה 6 — מודל שפה מתקדם",
    "u7-lists": "יחידה 7 — רשימות",
    "u8-classification": "יחידה 8 — סיווג",
    "u9-recommender-systems": "יחידה 9 — מערכות המלצה",
}

# status: "done" | "next" | "planned" | "draft"
#   done    - taught (class-progress.md marks it ✅)
#   next    - the immediately upcoming meeting, date fixed
#   planned - scheduled, date fixed, not yet taught
#   draft   - post-mafmar content: real lesson files exist, but neither its
#             date nor whether it survives the capacity shortfall is decided
#             (docs/plan-to-year-end-2027.md) -- edit the date once it is.
MEETINGS = [
    # Taught before this plan's P1 (22 Nov 2026) -- the syllabus itself starts
    # at u1 (Python A Review), not u2. Exact Sundays are not confirmed in the
    # repo (course-map.md, "Waiting for the teacher": "dates Lessons 7.1-8.1
    # were taught, the weekly meeting day and the first meeting date" are all
    # still open) -- "2026-10" is month-level, not a specific Sunday.
    dict(id="u1/m1", date="2026-10", unit="u1-python-a-review", status="done",
         title="Lessons 1.0–1.1 Python A Review",
         files=[("brief", "lessons/L01-the-shirt-order.md"),
                ("notes", "teacher/L01-the-shirt-order-notes.md"),
                ("slides (draft)", "lessons/L01-the-shirt-order/slides-draft-he.html")]),
    dict(id="u1/m2", date="2026-10", unit="u1-python-a-review", status="done",
         title="Lessons 1.2–1.4 Python A Review",
         files=[("brief", "lessons/L02-counting-rounds.md"),
                ("notes", "teacher/L02-counting-rounds-notes.md"),
                ("slides", "lessons/L02-counting-rounds/slides-he.pdf")]),
    dict(id="u1/m3", date="2026-10", unit="u1-python-a-review", status="done",
         title="Lessons 2.0–2.3 Python A Review — unit checkpoint",
         files=[("brief", "lessons/L03-until-its-done.md"),
                ("notes", "teacher/L03-until-its-done-notes.md"),
                ("slides", "lessons/L03-until-its-done/slides-he.pdf")]),
    dict(id="u1-test", date="2026-10", unit="u1-python-a-review", status="done",
         title="Python A Review written test (lessons 1.0–2.3), 60 min, 100 pts — Form A given/graded; Form B retest 11 Nov 2026",
         files=[("test (Form A)", "assessment/unit-1-test-he.md"),
                ("key", "teacher/unit-1-test-answer-key.md"),
                ("Form B (retest)", "assessment/unit-1-test-form-b-he.md")]),
    dict(id="u5/m1", date="2026-11", unit="u5-strings", status="done",
         title="Lesson 7.1 Strings — a string is a sequence (date to confirm)",
         files=[("brief", "lessons/L01-a-string-is-a-sequence.md"),
                ("notes", "teacher/L01-a-string-is-a-sequence-notes.md"),
                ("paper lab", "lessons/L01-a-string-is-a-sequence/paper-lab-worksheet-he.md")]),
    dict(id="u5/m2", date="2026-11", unit="u5-strings", status="done",
         title="Lessons 7.1–7.2 Strings — slicing and searching (date to confirm)",
         files=[("brief", "lessons/L02-slicing-and-searching.md"),
                ("notes", "teacher/L02-slicing-and-searching-notes.md"),
                ("paper lab", "lessons/L02-slicing-and-searching/paper-lab-worksheet-he.md")]),
    dict(id="u5/m3", date="2026-11", unit="u5-strings", status="done",
         title="Lessons 8.0–8.1 Strings — string methods and for (paper-classwork edition; worksheets to be graded)",
         files=[("brief", "lessons/L03-string-methods-and-for.md"),
                ("notes", "teacher/L03-string-methods-and-for-notes.md"),
                ("classwork worksheet", "lessons/L03-string-methods-and-for/classwork-worksheet-he.md"),
                ("commands table", "lessons/L03-string-methods-and-for/string-commands-table-he.md")]),
    dict(id="P1", date="2026-11-22", unit="u5-strings", status="done",
         title="Lessons 8.2–8.7 Strings — exam-review edition (completes the strings block)",
         files=[("brief", "lessons/L04-string-algorithms-and-cipher.md"),
                ("notes", "teacher/L04-string-algorithms-and-cipher-notes.md"),
                ("slides (draft)", "slides-draft-he.html")]),
    dict(id="P2", date="2026-11-29", unit="u5-strings", status="done",
         title="40-min loops-in-depth review (Quiz Q1 dropped, merged into the 3 Jan test)",
         files=[("review slides source", "teacher/p2-loops-review-source-slides.md"),
                ("review deck (7 slides)", "lessons/L04-string-algorithms-and-cipher/p2-loops-review-slides-he.pdf"),
                ("quiz (built, not given)", "assessment/strings-quiz-he.md")]),
    dict(id="P3", date="2026-12-06", unit="u3-functions", status="done",
         title="Lessons 4.1–4.6 Functions — consolidated review deck approved",
         files=[("review deck (draft)", "functions-review-slides-draft-he.html"),
                ("lab", "assessment/functions-review-lab-he.md")]),
    dict(id="P4", date="2026-12-13", unit="u3-functions", status="done",
         title="Functions, part 1: deck slides 1–9 + lab questions 1–4 as classwork",
         files=[("review deck (draft)", "functions-review-slides-draft-he.html"),
                ("lab", "assessment/functions-review-lab-he.md")]),
    dict(id="P5", date="2026-12-20", unit="u3-functions", status="done",
         title="Functions recapped and completed (slides 1–9 again + a lab exercise); local/global not reached",
         files=[("review deck (draft)", "functions-review-slides-draft-he.html"),
                ("lab", "assessment/functions-review-lab-he.md"),
                ("scope deck, built not taught", "scope-review-slides-he.html"),
                ("scope lab, built not taught", "assessment/scope-practice-lab-he.md")]),
    dict(id="P6", date="2026-12-27", unit=None, status="next",
         title="Test-prep review, 90 min: six questions adapted from real מפמ\"ר papers (May 2022, 2025)",
         files=[("study-guide deck", "exam-prep/2026-12-27-pre-test-review/focus-slides-he.html"),
                ("review worksheet", "exam-prep/2026-12-27-pre-test-review/review-worksheet-he.md"),
                ("answer key", "exam-prep/2026-12-27-pre-test-review/teacher/answer-key-he.md")]),
    dict(id="P7", date="2027-01-03", unit=None, status="planned",
         title="Test (loops + strings; absorbs the dropped Quiz Q1)",
         files=[("sample exam 1", "exam-prep/2026-12-26-mock-exam-1"),
                ("sample exam 2", "exam-prep/2026-12-26-mock-exam-2"),
                ("sample exam 3", "exam-prep/2026-12-26-mock-exam-3")]),
    dict(id="P8", date="2027-01-10", unit="u3-functions", status="planned",
         title="Lessons 4.3, 4.6 local/global scope (deferred from before the test)",
         files=[("scope deck", "scope-review-slides-he.html"),
                ("scope lab", "assessment/scope-practice-lab-he.md")]),
    dict(id="P9", date="2027-01-17", unit="u4-api", status="planned",
         title="Lessons 5.0–5.2 API: the key, the call, prompts (needs a live run with a real key)",
         files=[("notes", "teacher/L01-the-gemini-call-notes.md"),
                ("slides (draft)", "slides-draft-he.html")]),
    dict(id="P10", date="2027-01-24", unit="u4-api", status="planned",
         title="Lessons 6.1–6.2 API: \"Balanced Day\" project",
         files=[("notes", "teacher/L02-balanced-day-notes.md"),
                ("slides (draft)", "slides-draft-he.html")]),
    # Resequenced 30 Dec 2026 (second pass): a full-syllabus-and-calendar review found Jan 31/
    # Feb 7 at risk (AMAT week/trip) and the post-mafmar calendar tighter than first assumed.
    # Test T1, Test T2 and 3 of the 4 rehearsal/review meetings are dropped; their Sundays now
    # carry AI2 Year Opening, the language-model block (incl. Semantle) and Lists' first
    # meeting, moved forward from after the exam -- all already built, just resequenced.
    dict(id="P11", date="2027-01-31", unit="u2-ai2-year-opening", status="planned",
         title="⚠️ AMAT week — Lessons 3.0–3.2 AI2 Year Opening, consolidated to 1 meeting, "
               "moved here from after the exam (resequenced 30 Dec 2026); Test T1 dropped",
         files=[("notes (3.0–3.1)", "teacher/L01-ai-or-not-notes.md"),
                ("notes (3.1–3.2)", "teacher/L02-quick-draw-notes.md")]),
    dict(id="P12", date="2027-02-07", unit=None, status="planned",
         title="⚠️ Reserve — real risk of an AMAT trip (09:30–13:30) taking the whole class; "
               "no core content banked on it (resequenced 30 Dec 2026)",
         files=[]),
    dict(id="P13", date="2027-02-14", unit="u6-advanced-language-model", status="planned",
         title="⚠️ Exam window — Lessons 10.0–10.2 tokens, moved here from after the exam "
               "(resequenced 30 Dec 2026)",
         files=[("notes", "teacher/L01-tokens-notes.md")]),
    dict(id="P14", date="2027-02-21", unit="u6-advanced-language-model", status="planned",
         title="⚠️ Exam window — Lessons 11.1–11.2 meaning map, self-attention, moved here from "
               "after the exam (resequenced 30 Dec 2026); Test T2 dropped",
         files=[("notes", "teacher/L02-meaning-map-and-similarity-notes.md")]),
    dict(id="P15", date="2027-02-28", unit="u6-advanced-language-model", status="planned",
         title="⚠️ Exam window — Lesson 11.3 Semantle (unit checkpoint), moved here from after "
               "the exam (resequenced 30 Dec 2026)",
         files=[("notes", "teacher/L03-semantle-notes.md")]),
    dict(id="P16", date="2027-03-07", unit="u7-lists", status="planned",
         title="⚠️ Exam window — Lessons 9.1, 9.4 Lists (first meeting), moved here from after "
               "the exam (resequenced 30 Dec 2026)",
         files=[("notes", "teacher/L01-what-is-a-list-notes.md")]),
    dict(id="P17", date="2027-03-14", unit=None, status="planned",
         title="Mafmar rehearsal and feedback — one meeting, down from Rehearsal R1+review+"
               "R2+review (resequenced 30 Dec 2026); past-exam items, exam technique, aids sheet",
         files=[]),
    dict(id="EXAM", date="2027-03-17", unit=None, status="planned",
         title="🏆 מבחן המפמ\"ר — Python B + AI (Wednesday, not a Sunday)",
         files=[]),
    # Post-mafmar: real files exist, but whether the 3 reserve Sundays below survive
    # (21 Mar, 2 May, 20 Jun) is still open -- see docs/plan-to-year-end-2027.md. Dates
    # below are placeholders in content-dependency order only, except EXAM-FINAL.
    dict(id="TBD-4", date="2027-04-TBD", unit="u7-lists", status="draft",
         title="Lessons 9.3, 9.5, 12.0–12.1 Lists — list operations",
         files=[("notes", "teacher/L02-list-operations-notes.md")]),
    dict(id="TBD-5", date="2027-04-TBD", unit="u7-lists", status="draft",
         title="Lessons 12.6, 13.0–13.1 Lists — walking a list",
         files=[("notes", "teacher/L03-walking-a-list-notes.md")]),
    dict(id="TBD-6", date="2027-04-TBD", unit="u7-lists", status="draft",
         title="Lessons 13.2, 14.0–14.2, 12.5, 14.4 Lists — counting/filters + search/capstone, "
               "folded into 1 meeting (decided 30 Dec 2026, not yet rebuilt — ~90 min of practice content cut)",
         files=[("notes (counting/filters)", "teacher/L04-counting-and-filters-notes.md"),
                ("notes (search/capstone)", "teacher/L05-search-and-capstone-notes.md")]),
    dict(id="TBD-8", date="2027-05-TBD", unit="u8-classification", status="draft",
         title="Lessons 16.0–16.2 Classification — by rules",
         files=[("notes", "teacher/L01-classification-by-rules-notes.md")]),
    dict(id="TBD-9", date="2027-05-TBD", unit="u8-classification", status="draft",
         title="Lessons 17.0–17.1 Classification — training and test",
         files=[("notes", "teacher/L02-training-and-test-notes.md")]),
    dict(id="TBD-10", date="2027-05-TBD", unit="u8-classification", status="draft",
         title="Lessons 18.0–18.1 Classification — accuracy and project",
         files=[("notes", "teacher/L03-accuracy-and-project-notes.md")]),
    dict(id="TBD-11", date="2027-05-TBD", unit="u8-classification", status="draft",
         title="Lessons 19.0–19.1 Classification — connecting the model (needs a live TF run)",
         files=[("notes", "teacher/L04-connecting-the-model-notes.md")]),
    dict(id="TBD-12", date="2027-06-TBD", unit="u9-recommender-systems", status="draft",
         title="Lessons 20.0–20.1 Recommender Systems — feed, riddle and twin",
         files=[("notes", "teacher/L01-feed-riddle-and-twin-notes.md")]),
    dict(id="TBD-13", date="2027-06-TBD", unit="u9-recommender-systems", status="draft",
         title="Lesson 21.1 Recommender Systems — the table and similarity",
         files=[("notes", "teacher/L02-the-table-and-similarity-notes.md")]),
    dict(id="TBD-14", date="2027-06-TBD", unit="u9-recommender-systems", status="draft",
         title="Lessons 21.1–21.2 Recommender Systems — from twin to recommendation",
         files=[("notes", "teacher/L03-from-twin-to-recommendation-notes.md")]),
    dict(id="TBD-15", date="2027-06-TBD", unit="u9-recommender-systems", status="draft",
         title="Lessons 22.0–22.1 Recommender Systems — traps of recommendations, plus a "
               "compressed full-syllabus review (quick-fire, all 9 units + a second pass at "
               "1,3,4,5,6), folded into this, the block's last meeting (decided 30 Dec 2026, "
               "second pass -- moved here from the final's own meeting, to give the final a "
               "full, undiluted 90 minutes)",
         files=[("notes", "teacher/L04-traps-of-recommendations-notes.md")]),
    dict(id="EXAM-FINAL", date="2027-06-13", unit=None, status="draft",
         title="🏆 Year-end final exam, whole Python B + AI syllabus (additive with the mafmar), "
               "standalone 90-minute meeting -- school-mandated, date moved off 20 Jun (that's "
               "report-card day, found 30 Dec 2026) to this arbitrary placeholder; teacher will "
               "move it closer to the date",
         files=[]),
]

STATUS_LABEL = {
    "done": "✓ נלמד", "next": "▶ הבא בתור", "planned": "⏳ מתוכנן",
    "draft": "❓ טיוטה — תאריך/היקף לא סופי",
}


def export_units(out_dir: Path) -> set[str]:
    used = {m["unit"] for m in MEETINGS if m["unit"]}
    for unit_dir in sorted(used):
        src = UNITS_SRC / unit_dir
        if not src.is_dir():
            print(f"skip (not found in repo): {unit_dir}")
            continue
        dst = out_dir / unit_dir
        shutil.copytree(src, dst, dirs_exist_ok=True)
        print(f"copied {src} -> {dst}")
    if any(m["id"] in ("P6", "P7") for m in MEETINGS):
        dst = out_dir / "exam-prep"
        if EXAM_PREP_SRC.is_dir():
            shutil.copytree(EXAM_PREP_SRC, dst, dirs_exist_ok=True)
            print(f"copied {EXAM_PREP_SRC} -> {dst}")
    return used


def render_dashboard() -> str:
    rows_html = []
    for m in MEETINGS:
        unit = m["unit"]
        links = ""
        if unit:
            chips = "".join(
                f'<a class="chip" href="{unit}/{path}" target="_blank" rel="noopener">{label}</a>'
                for label, path in m["files"]
            )
            links = f'<div class="chips">{chips}<a class="chip unit" href="{unit}/" target="_blank" rel="noopener">תיקיית היחידה ↗</a></div>'
        elif m["files"]:
            chips = "".join(
                f'<a class="chip" href="{path}" target="_blank" rel="noopener">{label}</a>'
                for label, path in m["files"]
            )
            links = f'<div class="chips">{chips}</div>'
        unit_title = UNIT_TITLES.get(unit, "") if unit else ""
        rows_html.append(f'''
    <div class="row" data-id="{m['id']}" data-date="{m['date']}" data-status="{m['status']}">
      <div class="when">
        <b>{m['date']}</b>
        <span class="plan">{m['id']}</span>
        <span class="status-badge" title="לחצו להחלפת סטטוס">{STATUS_LABEL[m['status']]}</span>
      </div>
      <div class="what">
        <h4>{m['title']}</h4>
        <p class="unit-name">{unit_title}</p>
        {links}
        <div class="editable">
          <label>תאריך בפועל: <span class="actual-date" contenteditable="true" data-placeholder="טרם נלמד"></span></label>
          <label>הערות: <span class="note" contenteditable="true" data-placeholder="הערות למעקב..."></span></label>
        </div>
      </div>
    </div>''')

    return f"""<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>מעקב התקדמות — כיתה ט' — AI + פייתון ב'</title>
<style>
  :root {{
    --bg:#f4f7fb; --ink:#1d2433; --muted:#5b6579; --card:#fff; --line:#dfe5f0;
    --brand:#4f46e5; --brand2:#06b6d4;
    --done:#15803d; --done-bg:#e8f8ee;
    --next:#ea7a00; --next-bg:#fff1dc;
    --planned:#5b6579; --planned-bg:#eef1f6;
    --draft:#b91c1c; --draft-bg:#fde8e8;
  }}
  * {{ box-sizing: border-box; }}
  body {{ margin:0; background:var(--bg); color:var(--ink); font-family:"Segoe UI","Arial Hebrew",Arial,Tahoma,sans-serif; font-size:16px; line-height:1.5; }}
  header.hero {{ background:linear-gradient(135deg,#4f46e5 0%,#7c3aed 45%,#06b6d4 100%); color:#fff; padding:28px 16px 36px; text-align:center; }}
  header.hero h1 {{ margin:0 0 6px; font-size:clamp(22px,4vw,32px); }}
  header.hero p {{ margin:0; opacity:.95; }}
  .wrap {{ max-width:960px; margin:0 auto; padding:20px 16px 56px; }}
  .tl {{ display:grid; gap:10px; }}
  .row {{ display:grid; grid-template-columns:150px 1fr; background:var(--card); border:1px solid var(--line); border-radius:14px; overflow:hidden; box-shadow:0 3px 10px rgba(30,41,80,.07); }}
  .row .when {{ background:#eef1fb; padding:10px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:4px; text-align:center; }}
  .row .when b {{ font-size:15px; }}
  .row .when .plan {{ font-size:12px; color:var(--muted); font-weight:700; }}
  .row .what {{ padding:10px 16px 14px; }}
  .row .what h4 {{ margin:0 0 2px; font-size:17px; }}
  .row .unit-name {{ margin:0 0 6px; color:var(--muted); font-size:13.5px; }}
  .status-badge {{ cursor:pointer; user-select:none; border-radius:99px; padding:2px 10px; font-size:12.5px; font-weight:700; background:var(--planned-bg); color:var(--planned); }}
  .row[data-status="done"] .status-badge {{ background:var(--done-bg); color:var(--done); }}
  .row[data-status="next"] .status-badge {{ background:var(--next-bg); color:var(--next); }}
  .row[data-status="next"] {{ outline:3px solid var(--next); outline-offset:1px; }}
  .row[data-status="draft"] .status-badge {{ background:var(--draft-bg); color:var(--draft); }}
  .row[data-status="draft"] {{ outline:2px dashed var(--draft); outline-offset:1px; }}
  .chips {{ display:flex; flex-wrap:wrap; gap:6px; margin:4px 0; }}
  .chip {{ background:#fff; border:1px solid var(--line); border-radius:99px; padding:3px 10px; font-size:13px; text-decoration:none; color:var(--brand); }}
  .chip.unit {{ color:var(--muted); border-style:dashed; }}
  .editable {{ display:flex; flex-wrap:wrap; gap:14px; margin-top:6px; font-size:13.5px; color:var(--muted); }}
  .editable span[contenteditable] {{ display:inline-block; min-width:90px; border-bottom:1px dashed var(--line); color:var(--ink); padding:0 2px; }}
  .editable span[contenteditable]:empty::before {{ content: attr(data-placeholder); color:var(--muted); }}
  .legend {{ display:flex; flex-wrap:wrap; gap:8px; margin:0 0 16px; font-size:13.5px; color:var(--muted); }}
  .note-top {{ background:var(--card); border:1px solid var(--line); border-radius:12px; padding:10px 14px; margin-bottom:16px; font-size:13.5px; color:var(--muted); }}
</style>
</head>
<body>
<header class="hero">
  <h1>מעקב התקדמות — כיתה ט'</h1>
  <p>AI + פייתון ב' · לחצו על הסטטוס כדי להחליף, וכתבו תאריך בפועל/הערות — נשמר בדפדפן הזה</p>
</header>
<div class="wrap">
  <div class="note-top">עמוד זה נוצר על ידי <code>tools/class-progress-export/build.py</code> מתוך <code>course-map.md</code>, <code>class-progress.md</code>,
  <code>docs/school-calendar-2026-27.md</code> ו-<code>docs/plan-to-year-end-2027.md</code>. שורות "טיוטה" (לאחר המפמ"ר) הן תוכן בנוי אך ללא תאריך
  או היקף סופי — ראו <code>docs/plan-to-year-end-2027.md</code> לפער הקיבולת שטרם הוכרע. עריכות כאן (סטטוס/תאריך בפועל/הערות) נשמרות מקומית בדפדפן
  (localStorage) ולא חוזרות לריפו — לעדכון קבוע בריפו ערכו את <code>class-progress.md</code>.</div>
  <div class="legend">
    <span>{STATUS_LABEL['done']}</span><span>{STATUS_LABEL['next']}</span><span>{STATUS_LABEL['planned']}</span><span>{STATUS_LABEL['draft']}</span>
  </div>
  <div class="tl">{''.join(rows_html)}
  </div>
</div>
<script>
(function () {{
  var KEY = 'pb_progress_grade9';
  var ORDER = ['done', 'next', 'planned', 'draft'];
  var LABEL = {{done: {STATUS_LABEL['done']!r}, next: {STATUS_LABEL['next']!r}, planned: {STATUS_LABEL['planned']!r}, draft: {STATUS_LABEL['draft']!r}}};

  function load() {{ try {{ return JSON.parse(localStorage.getItem(KEY) || '{{}}'); }} catch (e) {{ return {{}}; }} }}
  function save(state) {{ try {{ localStorage.setItem(KEY, JSON.stringify(state)); }} catch (e) {{}} }}

  var state = load();
  document.querySelectorAll('.row[data-id]').forEach(function (row) {{
    var id = row.getAttribute('data-id');
    var s = state[id] || {{}};
    if (s.status) {{ row.setAttribute('data-status', s.status); }}
    var badge = row.querySelector('.status-badge');
    badge.textContent = LABEL[row.getAttribute('data-status')];
    var dateEl = row.querySelector('.actual-date');
    var noteEl = row.querySelector('.note');
    if (s.actualDate) dateEl.textContent = s.actualDate;
    if (s.note) noteEl.textContent = s.note;

    function persist() {{
      state[id] = {{
        status: row.getAttribute('data-status'),
        actualDate: dateEl.textContent.trim(),
        note: noteEl.textContent.trim()
      }};
      save(state);
    }}

    badge.addEventListener('click', function () {{
      var cur = ORDER.indexOf(row.getAttribute('data-status'));
      var next = ORDER[(cur + 1) % ORDER.length];
      row.setAttribute('data-status', next);
      badge.textContent = LABEL[next];
      persist();
    }});
    dateEl.addEventListener('blur', persist);
    noteEl.addEventListener('blur', persist);
  }});
}})();
</script>
</body>
</html>
"""


def render_readme(used_units: set[str]) -> str:
    lines = ["# Python B — by-unit export (generated, not the repo)", "",
             "Generated by `tools/class-progress-export/build.py` from the repo's `units/` tree.",
             "Re-run the script after the repo's materials change; do not hand-edit files in here.",
             "", "## Units included", ""]
    for unit_dir in sorted(used_units):
        lines.append(f"- [{UNIT_TITLES.get(unit_dir, unit_dir)}]({unit_dir}/) (`{unit_dir}/`)")
    lines += ["", "## Progress dashboard", "",
              "- [grade9-progress.html](grade9-progress.html)",
              "", "Edited independently from here on (status/actual date/notes are saved in this browser's "
              "local storage); the permanent record stays `class-progress.md` in the repository.",
              "", "## Still open (see `docs/plan-to-year-end-2027.md`)", "",
              "- Which post-mafmar meetings (the \"draft\" rows) are kept, merged or dropped.",
              "- The year-end final exam's date, length and format.",
              "- Confirm `docs/school-calendar-2026-27.md`'s Pesach-break and year-end-date rows with the school office."]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="output folder (default: %(default)s)")
    args = parser.parse_args()

    out_dir = args.out
    out_dir.mkdir(parents=True, exist_ok=True)

    used_units = export_units(out_dir)

    (out_dir / "grade9-progress.html").write_text(render_dashboard(), encoding="utf-8")
    (out_dir / "README.md").write_text(render_readme(used_units), encoding="utf-8")

    print(f"\nDone: {out_dir}")


if __name__ == "__main__":
    main()
