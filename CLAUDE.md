# CLAUDE.md — ECON 8310: Business Forecasting

**Project:** ECON 8310: Business Forecasting
**Institution:** University of Nebraska at Omaha
**Branch:** main

---

## Core Principles

- **Plan first** -- enter plan mode before non-trivial tasks; save plans to `quality_reports/plans/`
- **Verify after** -- compile/render and confirm output at the end of every task
- **Single source of truth** -- Beamer `.tex` is authoritative; Quarto `.qmd` derives from it
- **Quality gates** -- nothing ships below 80/100
- **Where decisions are recorded** -- standing rules go in this file (Writing, Working with the owner); design decisions in `quality_reports/decisions/` (ADRs); session notes in Claude's auto-memory for this project, which is local to one machine. `MEMORY.md` has not been written to since 2026-08-24 and still holds the template's entries
- **Python-first** -- labs and analysis use Python (statsmodels, scikit-learn, matplotlib); `random_state=42`

---

## Writing

Adopted from the owner's Ocarina Museum repo on October 31, 2026. These cover everything written in
this course's voice. `Narration/STYLE_GUIDE.md` adds the rules for scripts read aloud, and the
`house-style-checker` agent reads a file against both.

**Write it correctly the first time. Do not fix it with a sweep.** Owner, September 16, 2026: *"It's
easier if you have the rule already and always WRITE/CREATE in American English. That way, you don't
need to check whatever you copied because running a sweep could change more than you should."* A
sweep cannot tell the course's voice from a quotation. Apply these to new writing and to what a task
is already editing, and never respell someone else's words.

- American spelling.
- American dates: May 17, 2015, or May 2015. Never 17 May 2015.
- The serial comma, in `and` lists and `or` lists. Owner, September 22, 2026: *"I write with oxford
  commas too."*
- No em dash doing a comma's job. Frame titles keep theirs, because the tools match them exactly.
- No drafting history. A reader does not know there was an earlier version, so "the prompts now
  tell your assistant" becomes "the prompts tell your assistant." Change that happened in the world
  is fine to report.

**Hooks and bold lead-ins.** A hook is a sentence whose job is to make the next one sound important;
the test is to delete it and ask whether a fact was lost. Owner, October 13, 2026: *"There is no
reason to have so many 'hooks'."* Owner, October 21, 2026: *"I don't like those bolded lead-ins …
lead-ins should still be a full sentence."*

| Where | Hooks | Bold lead-ins |
|---|---|---|
| Documents, Canvas pages | none | none |
| Labs | none | labels stay, such as "Your turn" and "Notice" (owner, December 24, 2026) |
| Slides | none | bold labels stay |
| Narration | trim them; any that stays is a full sentence (owner, October 31, 2026: *"The hooks must be a full sentence."*) | bold speaker cues stay; no bold labels (style guide rule 2) |
| Messages to the owner | none | none |

**Working with the owner.**

- Queue only decisions. A plain fact with evidence gets fixed, and the evidence goes in the commit
  message. Whether something should change is the owner's; whether a number or a date is right is not.
- Before reporting a correction, or leaving one out of a report, ask: *"Could a reader have carried
  away a conclusion that is false, and had no ordinary way to notice?"* If yes, it gets said.
- One lecture per commit when several are changing. Owner, October 11, 2026: *"How about when we need
  to make incremental changes to multiple articles, we do one article per commit so I can easily
  check?"* The deck, its mirror, its narration, and its lab travel together; a script, an agent, or a
  second lecture gets its own. To read an edit as paragraphs rather than lines:
  `python scripts/review_diff.py <file>`.
- A checker's finding is a candidate, not a verdict. Open the line, confirm the rule applies, and
  check the proposed fix too. Report what happened to each finding: fixed, refuted, held, or open.

---

## Folder Structure

```
Forecasting-Course/
├── CLAUDE.md                    # This file
├── .claude/                     # Rules, skills, agents, hooks (template framework; see Skills)
├── Bibliography_base.bib        # Centralized bibliography
├── Figures/                     # Figures and images
├── Preambles/header.tex         # LaTeX headers
├── Slides/                      # Beamer .tex files (LectureNN_Title.tex) -- the source of truth
├── Quarto/                      # RevealJS .qmd mirrors + theme
├── Labs/                        # In-class hands-on exercises (LectureNN_lab.qmd)
├── Homework/                    # Assignments (HWxx_*.qmd), copied to the student repo
├── Narration/                   # Recording scripts (LectureNN_script.md) + STYLE_GUIDE.md
├── book/  workbook/             # Generated from decks, labs and narration (prefaces hand-written)
├── data/                        # Course datasets
├── syllabi/                     # Syllabus source
├── guide/                       # The template's workflow guide (not published)
├── docs/                        # GitHub Pages (generated)
├── scripts/                     # Gate scripts, generators, figure code
├── quality_reports/             # Plans, session logs, decisions, review reports
├── explorations/                # Research sandbox (see rules)
├── templates/                   # Session log, quality report templates
└── master_supporting_docs/      # Papers and existing slides
```

---

## Commands

**Interpreter.** `python` below means the repo's Python 3.12 venv: run `source .venv/bin/activate`
first, or call `.venv/bin/python`. In a fresh shell the bare `python` is an older system
interpreter without the packages, and the gate scripts fail on it (the pre-commit hook included:
commit with the venv on `PATH`).

```bash
# LaTeX (3-pass, XeLaTeX only)
cd Slides && TEXINPUTS=../Preambles:$TEXINPUTS xelatex -interaction=nonstopmode file.tex
BIBINPUTS=..:$BIBINPUTS bibtex file
TEXINPUTS=../Preambles:$TEXINPUTS xelatex -interaction=nonstopmode file.tex
TEXINPUTS=../Preambles:$TEXINPUTS xelatex -interaction=nonstopmode file.tex

# The published course URL lives in ONE place: scripts/course_url.txt
python scripts/set_course_url.py                       # show it + where it appears
python scripts/set_course_url.py https://new.host/path/ # rewrite all of them, then re-render
# It spans BOTH repos: 5 documents here + 3 in the student repo (README, assignments/README,
# STUDENT_QUICKSTART). The student repo is found via $FORECASTING_ENV_REPO or a sibling
# Forecasting-Env directory; if neither exists the script says so loudly rather than skipping.

# Publish to GitHub Pages (docs/). Targets: all | slides | labs | homework | docs | books | LectureNN
# 'all' includes the book and workbook -- they are assembled from the decks, labs and
# narration, so any source edit leaves them stale until they are rebuilt.
./scripts/sync_to_docs.sh            # everything -- slow, labs fit real models
./scripts/sync_to_docs.sh slides     # RevealJS mirrors only (PDFs are not published)
./scripts/sync_to_docs.sh Lecture07  # one lecture

# The landing page is GENERATED, never hand-edited. Add a lecture, lab, assignment or
# document to scripts/site.yml; sync_to_docs.sh rebuilds docs/index.html from it and then
# refuses to finish if anything published under docs/ is not linked from the page.
python scripts/build_index.py                          # rebuild it now
python scripts/check-site-index.py                     # current? links resolve? nothing orphaned?

# The book and workbook are generated; their PREFACES are the only hand-written pages in
# them. Every claim a preface makes is bound to its source, so editing one means the claim
# and its source have to still agree.
python scripts/check-book-claims.py

# Assignments are authored in Homework/ and COPIED to the student repo; the setup guide,
# AI policy and quickstart are authored THERE and rendered here. Both directions of
# cross-repo drift are invisible to every other gate, which runs inside one repo.
python scripts/check-assignment-sync.py

# Student-visible external links (skips commented-out blocks)
python scripts/check_links.py

# Beamer <-> Quarto parity: every deck's frame count must equal its mirror's '## ' count
python scripts/check_mirror_parity.py                 # all decks
python scripts/check_mirror_parity.py LectureNN_Name  # + list that deck's frame titles

# Quality score
python scripts/quality_score.py Quarto/LectureNN_Title.qmd

# Render an in-class lab (must run end-to-end without interaction)
quarto render Labs/LectureNN_lab.qmd

# Environment: Python 3.12 venv at .venv (see requirements.txt)
python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt
# macOS also needs: brew install libomp   (for xgboost)
# PyMC needs pytensor 3.3.8 here (owner, December 22, 2026): 3.3.0 asks Apple's linker for -ld64,
# which the version 27 command-line tools removed. Under those tools Labs 11 Part 1, 11 Part 2,
# and 12 give slightly different draws from the published pages, which the decks and narration
# quote: do not republish those three pages without deciding on the numbers first.

# Narrated lecture video from a deck's PDF and its recording script (offline neural voice,
# its own venv; output to ~/Movies/ECON8310/, never the repo). Closed captions come with it:
# <Deck>.vtt and <Deck>.srt beside the .mp4, and the same captions as a track inside it.
# (.venv-video is not on this machine as of 2026-11-10; the first line creates it.)
python3.12 -m venv .venv-video && .venv-video/bin/pip install -r scripts/video_requirements.txt
.venv-video/bin/python scripts/make_lecture_video.py Lecture09_Part2    # --only 1 2 3 for a preview
```

---

## Quality Thresholds

| Score | Gate | Meaning |
|-------|------|---------|
| 80 | Commit | Good enough to save |
| 90 | PR | Ready for deployment |
| 95 | Excellence | Aspirational |

---

## Skills Quick Reference

The full workflow ships in `.claude/` (62 skills, 19 agents, 8 hooks, 37 rules), inherited
from the [claude-code-my-workflow](https://github.com/pedrohcgs/claude-code-my-workflow)
template at v2.5.1. The ones that matter most for this course:

**Used in this repo** (session record, 2026-09-10 to 2026-11-05): the skill `/commit`, and
the agents `house-style-checker`, `pedagogy-reviewer` and `proofreader`. Most work here is done
with the scripts under Commands, not with skills.

**The course's own skills** (added November 10, 2026): `/propagate-correction` carries one
correction through the deck, its mirror, narration, lab, the site, the student repo and the
instructor repo, in order, with the check for each step. `/narration` writes or revises a
recording script, checks it with `house-style-checker`, and builds its video where the builder
exists; its text is the source for the copy in `../research-method-course` and stays identical
to it, so change it here and copy.

**Came with the template and has not been used here.** Slides: `/compile-latex`, `/deploy`,
`/create-lecture`, `/translate-to-quarto`, `/qa-quarto`, `/extract-tikz`, `/new-diagram`,
`/slide-excellence`, `/visual-audit`, `/pedagogy-review`, `/proofread`, `/devils-advocate`,
`/validate-bib`. Teaching: `/syllabus`, `/scaffold-exercises`, `/teach-from-paper`. Analysis:
`/data-analysis`, `/capture-environment`, `/diagnose`. Session: `/checkpoint`, `/context-status`,
`/compress-session`, `/learn`, `/verify-claims`, `/deep-audit`. The paper, grant, R and Stata skills
have no use in a course repo. Three do not fit this repo as written:

- `/deploy` copies Beamer PDFs into `docs/`, and PDFs are deliberately not published. Use
  `./scripts/sync_to_docs.sh`.
- `/commit` ends with a pull request and a merge; `gh` is not installed, and the repo commits
  straight to `main`.
- `/review-r`: the repo has no R files.

Run `ls .claude/skills` for the complete list. Gate scripts live in `scripts/`
(`check-*.py`); `scripts/backtest.sh` runs them all, though several are
template-maintenance gates that this course repo does not satisfy.

---

## Sibling Repos

Their own instruction files do not load in a session started here, so the rules that bind are
stated here.

- **`../forecasting-instructor`** (**private**; this repo and the student repo are **public**).
  It holds the 12 solution keys, their recording scripts, the Canvas page generators, and
  `grade_check.py`.
  - **A solution key never enters this repo or the student repo.** The copies under
    `Homework/solutions/` and `Narration/HW*_solutions_script.md` in this working tree are ignored
    by git and are not the source: the instructor repo is. Never `git add -f` them, and never
    quote a key in a tracked file.
  - Its `canvas/` pages are generated: regenerate, do not edit, and ask first whether a page was
    edited in Canvas.
  - The weekly pages follow the instructional designer's template (owner, December 2026): one
    folder a week, `N.0 | Week N | Overview`, one `Read & Watch` page per video, the assignment's
    description, and `N.m | Week N | Summary`. Owner's calls: headings start at `<h2>`; the
    Overview keeps Materials and Readings and the To-Do List; the Module Outline leaves out the
    lab; assignment items use the homework's own title; the Summary keeps our Before You Move
    On; assignment pages use the designer's Green / Yellow / Red AI framework, and the owner
    redoes their Canvas links by hand. Each video is one teachable unit: sections are combined
    or split only where the content breaks that way (`canvas/readwatch.yml`), never just to make
    a video shorter.
  - Numbers in the keys move with the decks: a correction here is not finished until the key
    and its script are checked.
- **`../Forecasting-Env`** (public; the student homework environment). Assignments are authored
  here in `Homework/` and copied there; the setup guide, AI policy and quickstart are authored
  there and rendered here (`python scripts/check-assignment-sync.py`). Students' assistants
  read its `AGENTS.md`; do not add a `CLAUDE.md` there.

---

## Beamer Custom Environments

| Environment         | Effect                      | Use Case                              |
|---------------------|-----------------------------|---------------------------------------|
| `keybox`            | UNO-blue highlighted box    | Key formulas, forecast accuracy rules |
| `definitionbox[T]`  | Blue-bordered titled box    | Formal definitions (stationarity etc) |
| `warningbox`        | Red-accent warning box      | Common pitfalls, assumption violations|
| `examplebox[T]`     | Green-accent titled box     | Worked examples, business applications|

## Quarto CSS Classes

| Class              | Effect                    | Use Case                           |
|--------------------|---------------------------|------------------------------------|
| `.keybox`          | Gold-bordered box         | Key formulas, rules (mirrors Beamer keybox) |
| `.definitionbox`   | Blue left-rule + title    | Formal definitions (use `.definitionbox-title` inner div for title) |
| `.warningbox`      | Red left-rule box         | Common pitfalls, assumption violations |
| `.examplebox`      | Green left-rule + title   | Worked examples (use `.examplebox-title` inner div for title) |
| `.key-result`      | Bold UNO-blue accent      | Key takeaways per slide            |
| `.interpretation`  | Indented italic           | Model interpretation callouts      |
| `.smaller`         | 85% font size             | Dense content / long equations     |
| `.python-output`   | Monospace gray box        | Code output / model results        |
| `.hi`              | Bold blue accent text     | Key terms inline                   |
| `.neutral`         | Gray muted text           | Asides, caveats, footnotes         |
| `.positive`        | Green bold text           | Pros, recommended use cases        |
| `.negative`        | Red bold text             | Cons, contraindicated use cases    |

---

## Current Project State

**Beamer status:** All 15 decks written and compiling clean (0 errors, 0 overfull).
**Quarto status:** All 15 mirrors written and at frame parity — verify with
`python scripts/check_mirror_parity.py`.
**Figures roadmap:** [`quality_reports/plans/2026-10-13_visuals-and-geometry-audit.md`](quality_reports/plans/2026-10-13_visuals-and-geometry-audit.md)
ranks the figures and algebra-to-geometry swaps for every deck and tracks which decks are built
(every deck has its first figure and the shared geometry pictures as of 2026-10-13, and every non-Low candidate as of 2026-10-18); slide text is kept to about 90 words a frame (`python3 scripts/slide_word_counts.py`). Figure generators live in `scripts/figures/lectureNN_figures.py`.
**Site status:** `docs/` carries all 16 weeks (Week 15 is the synthesis, Week 16 the project presentations) — slides (HTML only -- PDFs are deliberately not published), 14 labs,
12 homework submissions, and the syllabus, datasets guide and project rubric as HTML.
**Term archive:** Fall 2026 is frozen at `docs/archive/2026fall/` (owner, December 22, 2026: archive
today's version, so it includes the Assignment 3 split, which its index page states): the book,
workbook, course documents, rendered labs, and the book's figures, from the commit tagged `2026fall`.
It is published like the rest of the site and not hidden from search engines, since the repo is
public anyway (owner, December 22, 2026). At each term's end:
`python scripts/archive_term.py <term> --tag <term> --as-of "<date>"`, then a `site.yml`
`unlinked:` entry for its index. An archive is never rewritten; the script refuses if the folder
exists.
**Owner decisions, 2026-12-03:** Lecture 12 stays as it is for now (the DAG frame keeps its place).
Lecture 13 carries the October exploration (`explorations/transformer-features/`): its scoreboard
keeps the labs' numbers, and a slide after it shows the networks retrained. The labs, Homework 5
and its key, Lecture 9 Part 1, and the book preface keep the labs' conclusions until decided.
**Owner decisions, 2026-12-24 (Spring 2027, fully online, starts January 11, 2027):** the approved
plan is [`quality_reports/plans/2026-12-24_spring-2027-online-plan.md`](quality_reports/plans/2026-12-24_spring-2027-online-plan.md),
with the week-by-week schedule. The tables below still describe Fall 2026 where the two differ.
- Weeks open Monday, and work is due Sunday at 11:59 p.m. Central. The owner records every video.
- 800 points: 12 assignments at 50, counting a new Getting Started assignment in Week 1 and dropping
  Assignment 7, plus a project of 200 (proposal 50, presentation 50, report 100; no points for forming
  a group). The proposal is due in Week 8 (March 7), and its criteria are 15 each for the business
  question and preliminary EDA, and 10 each for the dataset and planned methods. Up to 20 bonus points for an optional Week 0 module on regression and hypothesis testing.
- Labs are recorded, ungraded, and done before the assignment they lead into.
- The Bayesian part is Lecture 10 with the forecast interval, then Lecture 11 Part 2. Lecture 11 Part 1
  and Lecture 12 are not taught. Lecture 12's price scenario is dropped, because it does not hold up.
- ChatGPT, signed in with a UNO account, is required for homework and the final project, and is the
  only assistant allowed. The syllabus states the overall AI policy; each assignment states its own,
  which may differ from one assignment to the next, and the project has its own requirement (owner,
  December 24, 2026; the course designer agreed).
  The shared chat is the prompt log. A link from a current student opened for the owner on December 27, 2026,
  but it also opened without signing in, so it was probably a personal account; a link from a UNO account is
  not tested yet. If those fail, the written log stays.
  UNO accounts are not automatic, so the syllabus lets students use a free personal ChatGPT account until
  theirs arrives, in every homework (owner, December 27, 2026: in the syllabus). In homework, an answer written by AI, or AI use the log does not show, earns zero on
  Interpretation, Reasoning, and AI use (30 of 50). Going over the prompt budget can cost up to all
  five AI points. The penalties are in the syllabus and in every assignment.
- Each student gets one store and category where the assignment uses one series, and a program checks
  the numbers.
- The AI rules and opening prompt in a homework are written by `python scripts/build_ai_rules.py` from
  `Homework/_ai_rules.yml`, one entry per homework; never edit between the markers. All 14 have
  them. To change the wording everywhere, change that script and run it again.
- A homework on one series starts with `STORE, CATEGORY` and ends with a Key Numbers cell. Its default,
  CA_1 FOODS, is the lecture's series and is given to nobody. The key for all 30 series, the program that
  compares them, and the script that deals out series are in the instructor repo.
- The course website is rebuilt and published as pages change, without asking each time (owner, December 24,
  2026: "Too much trouble to hold things back"). This does not cover solution keys, which stay private, or
  the pages for Labs 11 Part 1, 11 Part 2, and 12 (see Commands). `sync_to_docs.sh labs` rebuilds all the labs,
  so render one lab and copy its page instead.
- A non-business dataset as a choice for Assignments 1 to 5 is wanted later, not for January.
- Every smoothing model names its start setting, `initialization_method="estimated"`, in labs, figures,
  and assignments. Without it `SimpleExpSmoothing` and `Holt` stop with an error on statsmodels 0.15.
- Students and the course materials may use different package versions, stated clearly: both sets are in
  `../Forecasting-Env/QUARTO_GUIDE.md`, under "The versions this course uses". Python 3.15 does not work,
  because pyGAM does not support it.
- The project's AI rule is a separate matter, not part of the syllabus draft.
- As each lab is revised, its plots are made to fit the page (the style rule in Lab 1's front matter) and
  its classroom lines are removed.
- Individual meetings continue, at 10 or 20 minutes each, on Zoom or in person, booked through a Calendly
  link.
- Homework must be in Python. The R edition of the textbook is for reading only.
**Note:** The pre-redesign lecture set (Lecture01_Intro through Lecture12_Capstone) was removed in the Fall 2026 cleanup; it remains recoverable from git history. Its QA reports were kept in `quality_reports/`. Its lab notebooks (`scripts/Lecture*.ipynb`) were **deleted 2026-08-31**: they had been kept as "the only worked Python outside Homework/", which stopped being true once the 14 executable labs landed, and their filenames collided with the current numbering (`Lecture10_NeuralNets.ipynb` beside a Lecture 10 that is Bayesian Foundations). They loaded `statsmodels` toy data, never the course datasets. Recoverable from git history.

| Lecture | Beamer | Quarto | Key Content |
|---------|--------|--------|-------------|
| 1: Intro, ETS & Forecast Evaluation | `Lecture01_ETS_Eval.tex` ✓ | `Lecture01_ETS_Eval.qmd` ✓ | SES, Holt, Holt-Winters, ETS framework, RMSE/MAE/MAPE/MASE. |
| 2: ARIMA, VAR & Multivariate Models | `Lecture02_ARIMA_VAR.tex` ✓ | `Lecture02_ARIMA_VAR.qmd` ✓ | Stationarity, ARIMA/SARIMA, auto-ARIMA, VAR, Granger causality, ARIMAX. |
| 3: Generalized Additive Models | `Lecture03_GAMs.tex` ✓ | `Lecture03_GAMs.qmd` ✓ | GAM structure, smoothing penalty, splines, Prophet, pyGAM, partial dependence plots. |
| 4: Decision Trees | `Lecture04_DecisionTrees.tex` ✓ | `Lecture04_DecisionTrees.qmd` ✓ | Bias-variance tradeoff, regression CART, cost-complexity pruning, sklearn, feature importance. |
| 5: Tree Ensembles — RF & Boosted Trees | `Lecture05_TreeEnsembles.tex` ✓ | `Lecture05_TreeEnsembles.qmd` ✓ | Bagging, bootstrap aggregation, feature subsampling, OOB error, MDI vs permutation importance, gradient boosting, XGBoost (Newton step, col subsampling). |
| 6: Regularization & Model Selection | `Lecture06_Regularization.tex` ✓ | `Lecture06_Regularization.qmd` ✓ | Subset selection vs shrinkage, Ridge, LASSO, Elastic Net, l1/l2 geometry, regularization paths, choosing λ by walk-forward CV. |
| 7: Introduction to Neural Networks | `Lecture07_NeuralNets.tex` ✓ | `Lecture07_NeuralNets.qmd` ✓ | Neurons, activations, FFN layers, MSE loss, backprop, Adam, dropout, PyTorch Dataset/DataLoader/training loop. |
| 8: CNN Architectures | `Lecture08_CNNs.tex` ✓ | `Lecture08_CNNs.qmd` ✓ | Convolution, pooling, LeNet→VGG→Inception→ResNet, residual connections, 1D CNN for time series. |
| 9 Part 1: RNNs & LSTMs (Wk 9) | `Lecture09_Part1_RNN_LSTM.tex` ✓ | `Lecture09_Part1_RNN_LSTM.qmd` ✓ | Recurrence, BPTT, vanishing gradients, LSTM gates, cell state as additive path. Measured: at a fixed 30-epoch budget the vanilla RNN beats the LSTM at all three windows (842 vs 987 at 26 weeks) — but the two tie by 100 epochs (830 vs 821), and 91% of the panel's variance is between-series. Two added frames (Checks 1 and 2) teach the budget dependence and the three data diagnostics. |
| 9 Part 2: Transformers (Wk 10) | `Lecture09_Part2_Transformers.tex` ✓ | `Lecture09_Part2_Transformers.qmd` ✓ | Scaled dot-product attention, multi-head, encoder block, positional encoding (measured: 990 with, 1,282 without — a 292 penalty). Ties the LSTM; loses to the vanilla RNN. |
| 10: Bayesian Statistics I — Foundations | `Lecture10_BayesianFoundations.tex` ✓ | `Lecture10_BayesianFoundations.qmd` ✓ | Frequentist vs Bayesian, Bayes' theorem, priors (Beta/Normal/Exponential), MCMC/NUTS, PyMC, prior predictive checks. |
| 11 Part 1: Bayesian TS (Wk 12) | `Lecture11_Part1_BayesianTS.tex` ✓ | `Lecture11_Part1_BayesianTS.qmd` ✓ | Structural decomposition, local level, Fourier seasonality. Measured: RMSE 1,589 vs naive 1,660; 94% interval 100% covered but ±30% wide. |
| 11 Part 2: Hierarchical (Wk 13) | `Lecture11_Part2_Hierarchical.tex` ✓ | `Lecture11_Part2_Hierarchical.qmd` ✓ | **Exchangeability first** (the ten FOODS series), then complete/no/partial pooling, non-centred parameterization. Measured (lab, seed 42): thin series shrink 8.1× more; held-out RMSE 0.126 → 0.048; centred fit 43 divergences → 0 non-centred, while R-hat (1.003) and ESS pass in both — only the divergences object. The count is seed-dependent (15–285 centred across 11 seeds); the earlier 127 → 1 / R-hat 1.044 is what the same code, seed, and package versions gave again on December 22, 2026, after an update to Apple's compiler tools: the draws depend on how the machine compiles the model. |
| 12: Bayesian Statistics III — Linear Regression | `Lecture12_BayesianRegression.tex` ✓ | `Lecture12_BayesianRegression.qmd` ✓ | Bayesian linear regression, posterior coefficient distributions, HDI, DAGs, scenario analysis, course method map. |
| 13: Synthesis *(Wk 15, no lab)* | `Lecture13_Synthesis.tex` ✓ | `Lecture13_Synthesis.qmd` ✓ | Course-wide scoreboard, the three lessons the measurements taught, method-choice guide, a two-part silent-failure catalogue (pipeline bugs vs. correct code / wrong answer), the Christmas-closure limit (0.25% of days, 4.6% of squared error), and the final-project frame. |

---

## Homework Assignments

**Dataset architecture:** see
[`quality_reports/decisions/ADR-0001-course-dataset-architecture.md`](quality_reports/decisions/ADR-0001-course-dataset-architecture.md).
**M5/Walmart** is the spine, supplemented by FRED (L02 VAR/Granger) and electricity demand
(L03 multiple seasonality). **Two datasets are project-only:** the **online store** (`onlinestore_weekly.csv`, 454 weeks
2018–2026, revenue indexed to Nov 2025 = 100, built by `forecasting-instructor/prep_ico_weekly.py`
from a gitignored dump; shipped in the student repo, documented as §5 of the datasets guide) and
**Favorita** as of 2026-08-31 — Week 15 does not use it. The Week 15 shock cameo is built on M5's own
Christmas closures (units = 0 on 25 Dec, five years; `is_event` fires on 158 days of which 5
are closures), which needs no second dataset. The migration off
Rossmann is **complete** — no Rossmann reference remains in `Homework/` or `Labs/`.

**Status:** All 12 submissions written and rendering. Each part's checklist states its own prompt
budget, and the folder stem is also the commit-message prefix and the key in the student repo's
`policy/homework_limits.json` (e.g. `hw06_part1`).
An assignment is released in the week of the last lecture it covers (`scripts/site.yml`, whose
`assignment:` entry also places its Canvas page). The exception is Assignment 5's first two parts.
Part 1 goes out in Week 7 and Part 2 in Week 9, so students see each one a week early and have two
weeks to finish it (owner, December 18, 2026). Assignment 3 is split in two, one part per lecture:
Part 1, Decision Trees (Lecture 4, with a cost-complexity pruning question; budget 5), and Part 2,
Random Forests (Lecture 5; budget 8), with a key, script, and walkthrough per part. That makes 12
submissions at 50 points, the 600 homework points (owner, December 18, 2026;
`quality_reports/plans/2026-12-18_split-assignment-3.md`).
**Data prep:** Run each once from the repo root:
`python scripts/prep_m5.py` → `data/processed/m5_weekly.csv`, `m5_daily.csv`
`python scripts/prep_fred.py` → `fred_monthly.csv` (L02 Granger; no API key)
`python scripts/prep_electricity.py` → `electricity_daily.csv`, `electricity_hourly.csv` (L03 GAMs)
`python scripts/prep_favorita.py` → `favorita_weekly.csv`, `favorita_daily.csv` (**final projects only**; needs a Kaggle account and a 4.6 GB download)
**Format:** Quarto `.qmd` (students render to HTML). Each assignment has its AI rules, an opening prompt for ChatGPT, and suggested prompts per question.
**Student repo:** https://github.com/DataHurdler/forecasting-env (assignments, labs, data, submission checker). Assignment `.qmd` files are authored in `Homework/` here and **copied** to that repo's `assignments/` — keep them in sync.

| HW | File | Lectures | Dataset | Prompt Budget | Key Tasks |
|----|------|----------|---------|---------------|-----------|
| Getting Started | `HW00_GettingStarted.qmd` ✓ | Setup | Weekly, the student's own series | 3 | Package check, first plot, five numbers, a short description checked by ChatGPT |
| Week 0 bonus | `HW00_Bonus_Basics.qmd` ✓ | `Labs/Week00_basics.qmd` | Weekly, the student's own series | 3 | Average and spread, correlation, a line, a test: do SNAP days go with sales? Up to 20 bonus points |
| 1a | `HW01_Part1_ETS.qmd` ✓ | L01 | Weekly, the student's own series | 4 | ETS (SES/Holt/HW), held-out RMSE/MAE |
| 1b | `HW01_Part2_ARIMA_VAR.qmd` ✓ | L02 | Weekly, CA_1 + CA_3 FOODS | 8 | ARIMA walk-forward CV, VAR, Granger causality, method comparison |
| 2 | `HW02_GAMs.qmd` ✓ | L03 | **M5 daily, CA_1 FOODS** | 10 | Prophet components + SNAP/event regressors, pyGAM cyclic spline, seasonal-naive benchmark |
| 3a | `HW03_Part1_Trees.qmd` ✓ | L04 | **M5 weekly, 30 series** | 5 | Tree visualization, depth trade-off, cost-complexity pruning chosen on time-ordered folds |
| 3b | `HW03_Part2_Forests.qmd` ✓ | L05 | **M5 weekly, 30 series** | 8 | RF + OOB, MDI vs permutation with planted noise controls, walk-forward CV |
| 4 | `HW04_XGBoost_Regularization.qmd` ✓ | L06 | **M5 weekly, 46 engineered features** | 12 | XGBoost tuning incl. `reg_lambda`, LASSO path, per-mix alpha tuning, cross-model CV |
| 5a | `HW05_Part1_FFN_CNN.qmd` ✓ | L07 + L08 | M5 weekly, window 26 | 9 | Windowing Dataset, FFN, 1D CNN, receptive-field experiment |
| 5b | `HW05_Part2_Sequence.qmd` ✓ | L09 | M5 weekly, window 52 | 10 | Vanilla RNN, LSTM, Transformer + positional-encoding ablation |
| 5c | `HW05_Part3_Comparison.qmd` ✓ | L07–L09 | M5 weekly | 3 | Five-architecture comparison, full-course table, reflection |
| 6a | `HW06_Part1_Foundations_TS.qmd` ✓ | L10 + L11 Pt 1 | M5 weekly, CA_1 FOODS | 10 | Beta-Binomial + prior predictive, structural TS, calibration vs usefulness |
| 6b | `HW06_Part2_Hierarchical.qmd` ✓ | L11 Pt 2 | M5 weekly, 10 FOODS series | 9 | Exchangeability check, pooled/unpooled/hierarchical, divergence reproduction, shrinkage, held-out validation |
| 7 | `HW07_Bayesian_Regression.qmd` ✓ | L12 | **M5 weekly, 30 series** | 16 | DAG, naive vs controlled OLS, Bayesian regression, ROPE, price-scenario simulation |
