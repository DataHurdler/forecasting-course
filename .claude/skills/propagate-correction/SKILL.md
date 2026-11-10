---
name: propagate-correction
description: Carries one correction (a number, a claim, a wording) from a lecture deck through every copy that repeats it, in a fixed order with the check for each step - Quarto mirror, narration, lab, assignment, book and workbook, the published site, the student repo's assignment copy, and the private instructor repo's key, recording script, PDF and Canvas pages. Use when the owner reports or approves a correction to course content, when a review finding is accepted, or when a number printed in a deck, lab or assignment changes.
argument-hint: "[LectureNN or HWxx] [what is wrong, and what is right]"
allowed-tools: ["Read", "Grep", "Glob", "Edit", "Write", "Bash", "Agent", "Task"]
---

# Propagate a Correction

One correction, every copy, in order. Three repos: this one (public), `../Forecasting-Env` (public,
the students' copy) and `../forecasting-instructor` (private). Read `CLAUDE.md` first: Writing,
Working with the owner, Commands and Sibling Repos bind every step.

**Run every `python` and every `git commit` here with the venv on `PATH`**
(`source .venv/bin/activate`, or `PATH="$PWD/.venv/bin:$PATH" <command>`): the gate scripts and the
pre-commit hook fail on the system interpreter (`CLAUDE.md`, Commands, Interpreter).

## The hard rule

**No key text enters a public repo:** not a tracked file here or in `../Forecasting-Env`, not
`docs/`, not a commit message of either. `Homework/solutions/` and
`Narration/HW*_solutions_script.md` here are ignored copies, not the source: never `git add -f`
them, and do not edit them. Before each commit in a public repo,
`git diff --cached --name-only | grep -i solution` must print nothing.

## Where the owner's explicit go is required

Any assignment edit (Step 0). Publishing to `docs/` (Step 8). Writing into the student repo
(Step 9) or the instructor repo, and regenerating Canvas pages (Step 10). A commit past a failing
gate. Every push. At each: show what will change, then wait.

## Step 0. State it, find it, get the ruling

1. Write the correction as one sentence, wrong then right, with its evidence (the code output, the
   source page). A plain fact with evidence gets fixed; whether something *should* change is the
   owner's (`CLAUDE.md`, Working with the owner). If it is a decision, stop and ask.
2. Find every copy. Search the old value and its spoken form (narration writes numbers in words,
   `Narration/STYLE_GUIDE.md` rule 8):

   ```bash
   grep -rn -e 'OLD' Slides/*.tex Quarto/*.qmd Narration/*.md Labs/*.qmd Labs/README.md \
     Homework/*.qmd ECON8310_*.md book/index.qmd workbook/index.qmd CLAUDE.md \
     ../Forecasting-Env/assignments ../forecasting-instructor/solutions \
     ../forecasting-instructor/narration ../forecasting-instructor/walkthroughs/*.qmd \
     ../forecasting-instructor/canvas/outcomes.yml
   ```

3. Show the owner the list: file, line, what changes. Mark the instructor-repo hits and any
   assignment already due.
4. Assignments (`quality_reports/plans/2026-10-18_next-term-changes.md`): fix only those not yet
   due; a correction to a graded one goes on that list. If an open assignment's premise is false,
   correct it, make the key accept either reasoning, and tell the owner a Canvas note is needed.

## Steps 1 to 7. This repo, in order

Skip a step the correction does not reach, and say so in the report.

| # | Where | Do | Check |
|---|---|---|---|
| 1 | Code | If a number changes, change the code that prints it first: the figure generator or the lab. `python scripts/figures/lectureNN_figures.py [figure]` rewrites `Figures/<Deck>/` and its `measured.json`. Never type a number no code produces | the generator's assertions pass |
| 2 | `Slides/<Deck>.tex` | Edit; compile with the four lines under `CLAUDE.md`, Commands | 0 errors, no overfull box, expected page count. The PDF is committed, not published |
| 3 | `Quarto/<Deck>.qmd` | The same edit, same task | `python scripts/check_mirror_parity.py <Deck>`; `python scripts/check_slide_separators.py`; `python scripts/slide_word_counts.py <Deck>` if text grew |
| 4 | `Narration/LectureNN_script.md` | Say what the slide now says; spoken numbers; keep each `# ▶ SLIDE n — Exact Frame Title` header in step with the deck | dispatch the `house-style-checker` agent on it; a finding is a candidate, not a verdict |
| 5 | `Labs/LectureNN_lab.qmd` and `Narration/LectureNN_lab_script.md` | Edit both | `quarto render Labs/LectureNN_lab.qmd` runs end to end |
| 6 | `Homework/HWxx_*.qmd` | Only with the go from Step 0 | it renders; then Step 9 |
| 7 | Other copies | `ECON8310_*.md`, `Labs/README.md`, the Lecture 13 scoreboard, the two tables in `CLAUDE.md`, the prefaces `book/index.qmd` and `workbook/index.qmd` | `python scripts/check-book-claims.py` |

## Step 8. Publish to `docs/` (`scripts/sync_to_docs.sh`)

- One deck: `./scripts/sync_to_docs.sh Lecture09_Part2`. The argument is a prefix and the first
  match wins, so `Lecture09` publishes Part 1. It does not copy `Figures/`: if a figure changed,
  run `./scripts/sync_to_docs.sh slides` (all mirrors, plus figures).
- One lab or assignment: no single-file target. Run `./scripts/sync_to_docs.sh labs` (all 14,
  slow) or `homework`; or the two lines the script runs per file
  (`quarto render Labs/<lab>.qmd --to html`, then `cp Labs/<lab>.html docs/labs/`; likewise
  `Homework/` to `docs/homework/`) and then `python scripts/build_index.py`.
- Course documents: `./scripts/sync_to_docs.sh docs`. Book and workbook:
  `./scripts/sync_to_docs.sh books`; any deck, narration, lab or assignment edit leaves them
  stale, and the build is slow, so ask whether it runs now or waits.
- Every run rebuilds `docs/index.html` and runs `scripts/check-site-index.py`. After a by-hand
  copy run `python scripts/check-site-index.py` yourself; run `python scripts/check_links.py` if a
  link changed (a host that refuses is reported as CHECK, not BROKEN).

## Step 9. The student repo copy

`cp Homework/HWxx_*.qmd ../Forecasting-Env/assignments/` (the fix line that
`scripts/check-assignment-sync.py` prints), and `cp scripts/prep_*.py ../Forecasting-Env/scripts/`
if a prep script changed. Then `python scripts/check-assignment-sync.py` must report every copy
identical. Leave `AGENTS.md` and `policy/` there alone.

## Step 10. The instructor repo (`../forecasting-instructor`; its `README.md` is the authority)

1. The key `solutions/HWxx_solutions.qmd` and its script `narration/HWxx_solutions_script.md`. A
   key grades against what the students' own code prints.
2. The script's PDF: `python3 build_narration_pdfs.py HWxx`, run in that repo.
3. A walkthrough that shows the number: `cd walkthroughs && quarto render HWxx_walkthrough.qmd`;
   its `.html` is committed only alongside a `.qmd` change.
4. A dated entry in the README's record of corrections.
5. Canvas pages. **Ask first whether any page was edited in Canvas**: regenerating overwrites it.
   Then `python3 build_canvas_pages.py --week N` (the week is in this repo's `scripts/site.yml`).
   Edit `canvas/outcomes.yml` by hand if an outcome or a review pointer names what changed. The
   rubric, points and guideline pages have no generator. Pasting into Canvas is the owner's.

## Step 11. Commit, one repo at a time

- **Here: one lecture per commit** (`CLAUDE.md`, Working with the owner). A deck travels with its
  `.pdf`, its mirror `.qmd` and `.html`, its narration, its lab and lab script, its figures and
  generator, and their `docs/` copies. A second lecture, a script or an agent gets its own commit.
- Stage files by name (the guard hook blocks blanket staging). The subject says what is now true;
  the evidence goes in the body. `python scripts/review_diff.py <file>` shows an edit as paragraphs.
- The pre-commit hook runs `./scripts/backtest.sh` and scores staged `.tex` and `.qmd` files. If a
  gate unrelated to the change fails, stop and tell the owner.
- `../Forecasting-Env`: the assignment copy only. `../forecasting-instructor`: key, script, PDF,
  README entry, regenerated pages. One commit in each. **No push anywhere until the owner says "push".**

## Report

One row per place found in Step 0: fixed, held for next term, not applicable, or open. Then the
commits by repo, what is published, and what is left for the owner (Canvas, the push).

## Not verified

- Step 8's by-hand lines are read from `sync_labs` and `sync_homework` in the script; the history
  shows single labs republished, not which command did it.
- Step 0's `grep` finds literal text only; a number restated in other words needs a read.
