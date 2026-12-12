# Standards

[Table of contents](../../CONTENTS.md) · [Repository home](../../README.md)

Governing rules for the whole repository. They are summarised here and kept where they were written; nothing was moved.

| Standard | Where it lives |
|---|---|
| Content authority: the official Python B program in the classroom-downloader folder and the Ministry's published teaching materials decide topics, order, terminology and exercises; the program PDF decides official hours (master table) | [`CLAUDE.md`](../../CLAUDE.md), [`docs/ministry-teaching-materials.md`](../ministry-teaching-materials.md), [`docs/ministry-source/`](../ministry-source) |
| Year-wide pedagogy: phases, depth boundaries, tools, exit profile | [`docs/annual-strategy.md`](../annual-strategy.md) |
| Naming rule: meetings are named by the range of **official lesson numbers** (Lessons 8.0–8.1 — Strings; Hebrew שיעורים 8.0–8.1 – מחרוזות), the theme only as a subtitle; never "מפגש" or "פרק" | [`docs/official-numbering.md`](../official-numbering.md) |
| Code conventions: every `.py` compiles; `_Starter` / `_Reference`; only what the class has been taught; no API keys | [`CLAUDE.md`](../../CLAUDE.md) ("Conventions") |
| Hebrew in Markdown: start each line with a Hebrew word, code in fenced blocks, tables and lists in `<div dir="rtl">` | [`CLAUDE.md`](../../CLAUDE.md) ("Conventions") |
| Time budget: every lesson states Duration and Structure; unit minutes equal official minutes (1 academic hour = 45 min) | [`course-map.md`](../../course-map.md) |
| Unit layout and teacher-only rule | [`units/README.md`](../../units/README.md) |
| Presentation slide-deck standard (hand-built, animated — optional, for when a meeting needs one beyond the patched NotebookLM deck) | below |

## Lesson deck standard (HTML)

Every lesson page `lessons/L<NN>-<slug>.md` has a generated `L<NN>-<slug>.html` beside it (same stem).

- One self-contained file: inline CSS and JavaScript, no external fonts, scripts or images; works offline from a double-click.
- One idea per slide (split at each `##` heading); Previous and Next buttons; keyboard navigation (in these right-to-left decks the left arrow, space and Page Down go forward, the right arrow and Page Up go back).
- Readable in light and dark (`prefers-color-scheme`) and on a phone (no horizontal scrolling); printing gives one slide per page.
- Student-safe: built only from the student lesson page, never from `teacher/`; any section headed Solution, Answer key or Teacher (also in Hebrew) is dropped.
- Start with `<!doctype html>`, `<meta charset="utf-8">` and a viewport meta; the `<title>` is the lesson's title.
- No new PDF or PowerPoint is produced for the generated lesson page. The existing PDFs (NotebookLM decks, live-lesson decks, printed worksheets) are course deliverables kept in `lessons/L<NN>-<slug>/`; the patch workflow is in [`tools/deck-patch-kit/`](../../tools/deck-patch-kit/README.md).

GitHub shows `.html` files as source, not as a rendered page: open a downloaded copy in a browser.

## Presentation slide-deck standard (hand-built, animated)

A separate standard from the one above, and from the patched NotebookLM deck (`tools/deck-patch-kit/`). The generated
`L<NN>-<slug>.html` is a student-safe handout, one idea per heading, built mechanically from the lesson page — it is
**not** a presentation deck, and the patched NotebookLM PDF is not either (it's a fixed, non-interactive deck). A
hand-built, in-class presentation deck (what a teacher actually projects, with click-to-reveal and small interactive
checks) is a third, optional artifact — build one only when a meeting's content genuinely benefits from interactivity
the NotebookLM deck can't give (a toggleable scenario, a multi-step evaluation, many short code/output demos), not as
a default replacement for the patched deck. This standard was worked out building Grade 7 Python A's Unit 4 meeting in
[`ie-cs-python-a`](https://github.com/dannybechar/ie-cs-python-a) — `units/u4-conditional-execution/lessons/L01-comparisons/slides-draft-he.html`
and `L02-connectives/slides-draft-he.html` are the reference example for every rule below (cross-repo: open the file
there and copy its shape, the same way `CLAUDE.md` already points to that repo as the working example for everything
else). No meeting in this repo has one yet; this section exists so the format is ready and consistent the first time
one is built.

**Where it lives.** Beside the lesson's own PDF deck, as `lessons/L{NN}-{slug}/slides-draft-he.html`, while it is
unreviewed. Link it from the unit's `CONTENTS.md` row and README marked "draft, not yet teacher-reviewed." Once the
teacher approves it, drop "draft" from the filename, update those links, and agree with the teacher whether it
replaces or supplements the patched NotebookLM PDF for that meeting.

**Opening sequence — Title → Hook (optional) → Recap → Today's goals.** Every deck opens the same way, in this order:
the title slide; then, optionally, a short **hook** — a motivating question or concrete scenario with no definitions
yet — then a **recap slide** of the immediately preceding relevant material (the previous meeting for a deck's first
part, or the deck's own earlier part for a later one), then the **goals slide** ("מה נלמד בשיעור?") scoped to just
that deck's own content. Recap is always the first slide of *definitional* content — apply this automatically to
every deck. The hook doesn't break that rule: it asks a question, it defines nothing. The recap itself is a short
(2-4 item) `.frag`-revealed `.goal-list`, sourced from already-approved material (the prior meeting's own lesson page,
or — across parts of the same meeting — the earlier part's own `.takeaway` sentences, reused verbatim), never
invented; end it with a one-line bridge into today's topic.

**Split a dense meeting into two decks when one doesn't fit the available time.** A meeting can need more real class
time than a single sitting comfortably allows, even when the official lesson range budgets only one block for it —
don't try to force everything into one deck just because it's one file-key meeting. Checking first whether the
official materials (`docs/ministry-teaching-materials.md`, `docs/official-numbering.md`) already split that content
across multiple official lessons is good supporting evidence either way. Split at a real conceptual seam (not an
arbitrary slide count), and give each resulting file its own Title → Recap → Goals opening per the rule above.

**Naming — pull from the official materials, no invented theme.** Pull every slide title and section label straight
from the official teaching materials (`docs/ministry-teaching-materials.md`, the Ministry's own decks and worksheets,
or the program PDF read directly) — not an invented phrase. Give the deck its own narrative theme or mascot only where
the course's existing official-lesson themes already use one (see the "Theme" column in `docs/official-numbering.md`
— several meetings already carry an approved project theme, e.g. "AI or not," "Quick, Draw!," "Balanced Day," "Semantle")
and keep to that same theme rather than inventing a new one on top of it. The meeting's own Lessons-N.N–N.N label still
follows the existing naming rule above; only the deck's internal titles, subtitles and worked examples should mirror
the official material's own wording instead of a freshly invented frame.

**Visual style — plain and minimal, not an imitation of the official PDF's look.** The deck must not imitate the
official deck's own visual look (no copied color scheme, no torn-paper or themed banner) — only its *content*
(naming, terminology, structure, the approved theme if one exists) follows the official material; the visual design
is ours to choose, kept clean and minimal (a plain palette: white card, light-gray neutrals, a single accent color,
soft green/red outline badges for True/False or correct/incorrect, or whatever binary the content needs):
- One self-contained file: inline CSS/JS, no external fonts, scripts or images.
- A plain header on every content slide: the title in the body's ink color, a thin accent-colored bottom border
  under it — no background fill, gradient or clip-path shape. A plain white/neutral title slide (no full-bleed color).
- A binary result (True/False, correct/incorrect, yes/no) always shown as a pill badge (soft tint + colored
  text/border, not a loud solid fill), never plain text, and never recolored to neutral gray — a neutral-gray pair
  reads as "nothing is colored" rather than as a deliberate choice; keep the colored pair even when one side (e.g.
  `False`) is just as valid an answer as the other.
- A single short token (an operator, a variable or function name) inline as `<code>`; a runnable snippet in a plain
  bordered `.codebox` (light neutral background, thin gray border, a `dir="ltr"` block, not inline).
- A bottom task-info bar (`.taskbar`) on an exercise/lab slide, holding the time or submission note — plain soft-tint
  background, not a colored gradient.
- Keep it lean: fold a minor aside into the related concept's slide instead of giving it its own, *unless* the aside
  is itself a skill students need to produce independently — that earns its own slide with a worked, step-by-step
  evaluator rather than being folded in as a remark. There is no fixed slide-count cap — the point is to stop static
  walls of slides, not to block written checkpoints (see Animation below); splitting a concept's explanation from its
  worked code examples into two slides is fine when together they'd crowd one slide.
- **Teach a new operator/rule from a concrete, toggleable scenario before the formal abstract version.** Lead with a
  named real-world question backed by an interactive widget (below) the student can flip, with a live result pill and
  a one-line Hebrew verdict — *then* show the abstract general-case version (a table, a formula) underneath, already
  `.frag`-revealed. Demonstrating the abstract version first, with no hands-on step, risks an "illusion of
  understanding" — students can follow a worked example without being able to produce one themselves.
- **Don't put a "run the file"/task-overview slide where students watch without a laptop open.** If a meeting's
  lecture portion has no laptops, any slide whose content only makes sense with a computer in front of the student
  ("open `X.py` and run it", a task-card overview naming files, a save-file taskbar) belongs in the lab materials,
  not the projected deck — even if it's otherwise a good "predict before running" checkpoint. The same content
  belongs in the lab brief / teacher notes instead.
- **Closing self-check slide:** check the official materials' own vocabulary for this kind of slide before defaulting
  to a literal translation of an English pedagogical term (e.g. "exit ticket") — prefer whatever natural Hebrew phrase
  the Ministry's own decks actually use for a closing recap or self-check, the same way python-a found `בדיקת הבנה`
  fit better than a literal `בדיקת יציאה` once checked against the Ministry's own extracts. Note this is a deck-slide
  naming choice only; it doesn't require renaming the per-lesson `.md`/`.html` handout's own section headings, which
  are a separate, repo-wide naming question — don't change those without asking the user to scope it first.
- When a shared fact underlies a whole slide (one variable's value every row is evaluated against), give it its own
  prominent, large callout near the top of the slide rather than burying it as a small parenthetical.
- **Minimal instructional text — don't over-explain.** Drop a label or hint once the slide already makes the
  interaction obvious without it. If removing a label wouldn't confuse someone seeing the slide for the first time,
  leave it out.
- **Written checkpoints, not just click-reveal.** After at most two information slides, give students a short
  (1–2 minute) task to actually write in their paper notebook, as its own slide titled `כתבו במחברת: …`, before moving
  to the next concept. Prefer reusing an activity the teacher's own approved lesson notes already budget time for,
  rather than inventing new content; reuse the `.qa`/`.hint`/`.frag` pattern (question first, click reveals the model
  answer) and a `.taskbar` stating the time. Each such checkpoint is individual (every student writes their own),
  even if the lesson notes describe the classroom activity as done in pairs.
- **Essential-sentence callouts, a second and different mechanism.** Mark the single most concise, essential defining
  sentence of a concept slide — the one a teacher would say "copy this exact sentence into your notebook" — with a
  `.takeaway` box: a bordered, tinted callout holding a small pill-shaped kicker (`העתיקו למחברת`) before the
  sentence. Visible immediately (not a `.frag`); at most one per slide; prefer wording verbatim or a direct
  translation of the matching line in the teacher's own notes, rather than inventing new phrasing.

**Prefer real code over a Hebrew question describing it.** When a worked example is about what code does, show the
actual left-aligned snippet as the prompt instead of paraphrasing it as a question — the code itself is the question,
and it's also exactly what students see in their editor. Pair this with a reveal whose visual weight matches the
moment: a routine table-row/list answer stays a small inline pill (plain `.frag`); a single climactic answer — the
whole point of a slide or example — earns a large pop-in badge (below). The two concrete patterns for this are the
carousel (many examples) and the big pop-in reveal (one standout answer):

**Code→output carousel, for many short demonstrations of one concept.** The `.frag`/`.qa` pattern above stacks
fragments — fine for a handful, but not for ~10 short code/output demonstrations of the same point (they'd run ~3x a
slide's height even one at a time). For that many, use a carousel instead: only one `.example` is ever visible, and
advancing *replaces* it with the next rather than stacking. CSS hard-swaps examples (`display:none` /
`.shown{display:block}` — not opacity, they don't coexist), while an answer/bullet fragment keeps the normal `.frag`
fade within the visible example; force every example to `display:block` under `@media print` so a printed copy shows
all of them stacked. `advance()`/`back()`/`enter()` each need one extra branch, scoped to *slides containing a
carousel* only — step through the current example's own fragments first, then swap to the next/previous example
instead of changing slide; every other slide's logic is untouched. Give a bullet only to an example that teaches
something new — a plain reinforcement of the immediately preceding point doesn't need one. Keep a carousel to a
handful of examples (around 4) rather than ~10 — more than that runs long even one-at-a-time; split the rest out as
their own plain code+reveal slides instead.

**Large pop-in reveal, for a single punchy answer.** When a code snippet's result *is* the whole point of a slide
(not one of a table/list of many), show the code alone, left-aligned in a `.codebox`, with no question text — then
reveal the result as a big, centered badge rather than a small inline pill (a large bold font in a coloured badge,
with a bouncier scale-in pop transition rather than the usual fade-up). Re-check the slide doesn't overflow after
adding it — trim the badge's own padding/margin rather than the surrounding content. Use it for one or two answers
per slide at most — for three or more sequential data points demonstrating the same rule, fall back to the small
inline pill instead.

**Interactive widgets, decoupled from the `.frag`/carousel navigation.** Each gets its own buttons (not the global
space/arrow keys), is initialized once at page load by its own `querySelectorAll` pass, and every output is a
**precomputed lookup**, never a live arbitrary-expression evaluator — this keeps the risk (and the code) small. A
slide using one of these should still open with at least one `.frag` (an intro line or caption) even though the
widget itself needs none, so the presenter's first space-press doesn't skip straight past the slide.
- **A toggle widget** — one or two named button-pairs (e.g. True/False, or two states relevant to the content),
  live-recomputing a result pill plus a one-line Hebrew verdict.
- **A preset picker** — a row of 2-3 discrete buttons (e.g. ages, or any other varying input) that swap a precomputed
  set of outputs for that value: table cells, or which whole stepper variant is visible.
- **A stepper** — Previous/Next/Reset buttons revealing one of a fixed sequence of steps at a time (the same
  show/hide mechanic as the carousel, but index-based and self-contained per instance). Give each step a small
  caption above its codebox naming the stage of evaluation. Reserve it for a genuinely multi-stage evaluation —
  several distinct operators or steps resolving in sequence. A single one-step substitution doesn't need one; a
  plain codebox + one reveal, with a one-line note, is enough. A step counter with no anchoring Hebrew text around it
  (a bare "N / M") needs `direction:ltr;unicode-bidi:isolate` explicitly, or it can reverse itself under the page's
  RTL context. When a preset picker switches between several pre-built stepper instances, give the CSS-visible one's
  wrapper the active/shown class **in the markup itself**, matching the preset picker's own default-active button —
  a mismatch there (the wrong variant visible on load) is a real bug; catch it by screenshotting the slide's
  untouched initial state, not only after clicking through it.
- **A stepper's final result is always a colored pill, never plain text in a codebox** — the intermediate steps are
  plain monospace in a neutral codebox on purpose, but the *last* step, the actual answer, must look like every other
  result pill in the deck; a plain codebox has no color rules, so a bare "True"/"False" (or similar) inside one
  always renders gray regardless of value.
- **Print:** toggle and preset-picker controls hide on print; a stepper's steps all force to `display:block` so a
  printed copy shows every stage stacked — but do **not** also force every preset-picker-switched stepper variant to
  print (that stacks all of them and overflows pagination); let the normal shown-class rule decide which single
  variant prints, same as on screen.

**Keyboard focus: a widget button must not also trigger slide navigation.** The global `keydown` listener (space/
arrow keys advance or go back) must check where focus is first — clicking a widget button leaves keyboard focus on
it, so a presenter's next space-press would both re-trigger that button (native button behavior) *and* advance the
slide, unless the listener early-returns when `e.target.closest('.bool-toggle, .preset-picker, .stepper')` (or
whatever classes the widgets use) before the usual key checks.

**Give a stepper's own Prev/Next buttons different wording from the slide-nav buttons.** If both say the equivalent
of "previous"/"next," it's unclear which "next" a click affects — give the stepper its own wording (e.g. `צעד קודם`/
`צעד הבא`, "previous/next step") distinct from the bottom nav bar's plain `הקודם`/`הבא`.

**A lower-resolution / non-16:9 projector still needs every slide to fit without scrolling.** If the stage uses a
fixed `aspect-ratio:16/9`, a 4:3 projector resolution (e.g. 1024×768) makes *width*, not height, the limiting
dimension, squeezing the body vertically. Add a `max-height` media query a notch down from the base font size,
distinct from the usual phone breakpoint, so dense slides still fit without triggering a scrollbar. Verify by
rendering at both the deck's primary target resolution and a 4:3 fallback, fully revealing every fragment/example,
and checking the body's actual scroll height against its visible height at each.

**Animation — use it, don't just lay text out statically:**
- A bullet list, or any other "series" (table rows, task cards), reveals one item at a time as the presenter
  advances, never all at once. Mark each revealable element a fragment; it starts invisible and fades/slides in when
  revealed.
- Any question-then-answer moment — a worked example, **or one cell inside a row/bullet that is itself a
  fragment** — shows only the question first; the next advance reveals the answer. Nest a fragment-class answer
  element inside the row's own fragment: since a fragment starts hidden regardless of an ancestor's own revealed
  state, it stays hidden until its own turn in the flat, document-order fragment list, even though its parent row is
  already shown. Don't reveal a row/bullet and its answer in the same step — give the student a beat to answer out
  loud first. A hint line like "(הקשה לתשובה)" can be included but default to leaving it out once a slide or section
  already signals that pressing reveals an answer — only add it where nothing else on the slide implies it.
- Advancing (space / left arrow / Page Down, matching the right-to-left convention above) reveals the current slide's
  next hidden fragment if any remain; only once all are shown does it move to the next slide. Going back is the
  mirror: hide the last-revealed fragment first; only once none remain does it move to the previous slide — entering
  it with every fragment already shown, so the presenter is never stuck on a blank slide after stepping back.
- Force every fragment to full opacity under `@media print`, and hide any `.hint` line there, so a printed or
  exported copy always shows everything.
- Slide-to-slide transitions can fade: stack every slide absolutely inside one fixed-aspect stage and toggle a class
  that animates opacity (`display:none` cannot transition).

**Tone.** Never use "מלכודת" (trap) for a tricky or error-prone point on any slide — use neutral "heads up" phrasing
instead ("שימו לב", "נקודה שדורשת תשומת לב"). This mirrors python-a's repo-wide tone rule; adopt it here too for any
Hebrew student- or teacher-facing material, not just slides.

**Verify by rendering, not by reading the markup.** Before calling a deck done: screenshot every slide headlessly
(e.g. `google-chrome --headless --disable-gpu --screenshot=out.png "file://…#N"`) and actually look at each image —
RTL/bidi mixing and CSS clashes only show up visually. Drive the reveal/back interaction with a real browser too
(Playwright works fully offline) rather than trusting the JS by inspection alone — a same-document hash navigation on
an already-open page does **not** re-run the slide script; open a fresh page per test instead.
