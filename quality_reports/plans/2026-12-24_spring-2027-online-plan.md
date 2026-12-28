# Spring 2027 online: prioritized plan, in recording order

Status: APPROVED by the owner, December 24, 2026.
This repository is public, so the owner's Fall feedback, solution keys, and anything about students
stay out of this file.

Six reviewers read the materials at `e1cd4cf`. Each item below was opened in the file or run before
it was listed. Items marked "not checked" were not.

## Decided

- Weeks open Monday; work is due Sunday at 11:59 p.m. Central.
- 800 points: 12 assignments at 50, project 200 (proposal 50, presentation 50, report 100). Up to 20
  bonus points for the optional module.
- Labs are recorded, ungraded, and done before the assignment they lead into.
- An AI-written answer, or AI use that the shared chat does not show, earns zero on Interpretation,
  Reasoning, and AI use (30 of 50), from the first assignment. AI may check an answer when the chat
  shows the student's own version first.
- Bayesian part in two weeks: Lecture 10 with the forecast interval, then Lecture 11 Part 2.

| Week | Opens | Content | Due that Sunday |
|---|---|---|---|
| 0, optional | Jan 11 | Simple regression and hypothesis testing | bonus problems, date to set |
| 1 | Jan 11 | Lecture 1 | Getting Started, Jan 17 |
| 2 | Jan 18 | Lecture 2, with walk-forward added | Assignment 1 Part 1, Jan 24 |
| 3 | Jan 25 | Lecture 3 | Assignment 1 Part 2, Jan 31 |
| 4 | Feb 1 | Lecture 4 | Assignment 2, Feb 7 |
| 5 | Feb 8 | Lecture 5 | Assignment 3 Part 1, Feb 14 |
| 6 | Feb 15 | Lecture 6 | Assignment 3 Part 2, Feb 21 |
| 7 | Feb 22 | Lecture 7 | Assignment 4, Feb 28 |
| 8 | Mar 1 | Lecture 8 | project proposal, Mar 7 |
| 9 | Mar 8 | Lecture 9 Part 1 | Assignment 5 Part 1, Mar 14 |
| 10 | Mar 22 | Lecture 9 Part 2 | none |
| 11 | Mar 29 | Catch-up | Assignment 5 Part 2, Apr 4 |
| 12 | Apr 5 | Lecture 10 and the interval | Assignment 5 Part 3, Apr 11 |
| 13 | Apr 12 | Lecture 11 Part 2 | Assignment 6 Part 1, Apr 18 |
| 14 | Apr 19 | Project work | Assignment 6 Part 2, Apr 25 |
| 15 | Apr 26 | Lecture 13 | none |
| 16 | May 3 | Presentations | finals end Friday, May 7 |

The kept lecture scripts are 73,109 words, about 8.1 hours at 150 words a minute, and the 12 kept lab
scripts are 35,747 words, about 4.0 hours. Assignment walkthroughs are extra.

## Stage 1: ready by Monday, January 11

State on December 24, 2026: items 1, 2, 7, and 8 are done. Speaking notes for the
trial video are in `Narration/Lecture01_Part3_notes.md`. Item 4 is
drafted in `syllabi/ECON8310_2027Spring.md` and waits for the owner's review. Items 3, 5, 6, and 9 are
written and published, and item 10's pages are ready to paste into Canvas; a link from a UNO account is not tested yet. The project
rubric and proposal guidelines pages wait until the owner asks for them.

Decided by the owner on December 24, 2026:

- The smoothing models name their start setting, `initialization_method="estimated"`, in Lab 1, Lecture
  1's figures, and Lecture 2's figure code. Without it `SimpleExpSmoothing` and `Holt` stop with an error on
  statsmodels 0.15.0. It also changed Lab 1's result: Holt beats seasonal naive (775 against 973), and
  damping no longer makes it the best model (551 against 426 for SES).
- Students and the course materials may use different package versions, as long as that is stated clearly.
  Both sets are listed in the student repository's `QUARTO_GUIDE.md`, under "The versions this course
  uses". Update the second column there if the list changes before January 11.
- The project's AI rule is a separate matter, to be settled on its own and not with the syllabus.
- Individual meetings continue, at 10 or 20 minutes each, on Zoom or in person. The owner will send a
  Calendly link.
- The proposal is due in Week 8, on March 7. Its 50 points are 15 each for the business question and
  preliminary EDA, and 10 each for the dataset and planned methods. Ratings on 15 points are 15, 12, 10, 7,
  0, as in the homework rubric, and on 10 points 10, 8, 7, 5, 0, as before.
- Homework must be in Python. The R edition of the textbook is for reading only.

Still open: online office hours, the Calendly link, and the other dates the draft syllabus proposes
(group names February 7, bonus problems January 31, recorded presentation May 4, questions May 6, report
May 7).

Everything here is in Week 1, or students need it in Week 1.

1. **Lab files students can open.** Labs are published as web pages only. Put each lab's `.qmd` in the
   student repo, with a data path that works there. Every lab depends on this.
2. **Python setup.** The student repo allows Python 3.10, `pymc>=5.16`, and `arviz>=0.19`. The course
   runs on Python 3.12, PyMC 6.3.1, and ArviZ 1.3.0. Raise the student requirements now, because
   students install once.
3. **AI rules** (text below, under Homework): the overall policy in the syllabus, each assignment's own
   rules in the assignment, a separate requirement for the project, and matching changes in
   `AI_POLICY.md`, the rubric, `policy/homework_limits.json`, and the submission checker. The syllabus and the policy now say going over budget "costs you nothing", and
   seven opening prompts tell the assistant to refuse past the budget. Both change. This replaces held
   item 8.
4. **Spring syllabus** as a new file: schedule, points, Sunday deadlines, AI rule, online office hours.
5. **Getting Started assignment**: setup, load the Walmart data, one plot, a short interpretation, an
   AI check, and the shared chat link, so every student's link is tried in Week 1.
6. **Assignment 1 Part 1**: held items 1 and 7 (name the Holt-Winters trend; fix the lag list).
7. **Lecture 1 edits before recording** (also: the roadmap no longer lists the two lectures that are not
   taught): name the red numbers as RMSE; explain the conditional
   expectation in plain words; say what cross-validation is before `TimeSeriesSplit`; remove "before
   the next class". Two stop-and-think questions (slides 9 and 16).
8. **Lab 1 edits**: show the fitted alpha, which Assignment 1 asks about; replace the classroom lines.
9. **Week 0 module**: three short videos (mean, spread, and correlation; one regression line; one test
   with a p-value), a practice page, and the bonus problems.
10. **Canvas, Week 0 and Week 1**: setup before the lab in the To-Do list; Sunday deadline; the group
    formation points moved into the proposal, on the project rubric and proposal guidelines pages. Point
    `build_syllabus_page.py` at the Spring syllabus. The site's week list (`scripts/site.yml`) has the Spring
    weeks, and `build_canvas_pages.py` reads it. Weeks 11 and 14 have no lecture, so each needs a page written for
    it. The Canvas text for Lectures 10 to 12 now follows the Spring week numbers.

Record, in this order: the Lecture 1 trial video from short notes; the rest of Lecture 1; Lab 1; the
Getting Started walkthrough; the Week 0 videos.

If time runs short, the Week 0 videos can open by January 18, because Lecture 2 is the first to use
regression.

## Stage 2: Week 2, by January 18

- Lecture 2: add a walk-forward frame after "SARIMA in Practice" and one defining AR(1) and MA(1)
  before the ACF. Explain the ADF and KPSS null hypotheses. Cut the prediction-interval passage that
  has no slide and the history asides to make room.
- Lab 2: `range(104, …)` gives 172 forecasts and the assignment gets 173; use 103. Add a VAR fit, which
  the assignment asks for and no slide or lab shows. Try more than one lag setting for the test.
- Assignment 1 Part 2: held items 2 and 3.
- The Part 1 solution script talks about CA_1 FOODS as every student's series and about Fall's class. Rewrite
  it before recording: each student now has a different series, and the winner differs. Plan, approved by the owner on December 24: teach students to read their own
  result, with the four series no student has as the examples, CA_1 FOODS as the main one, a general reading
  of alpha, and damping kept short. Ready by January 18, released after the January 24 deadline.

## Stage 3: Weeks 3 to 6, each a week ahead

- Week 3: Lab 3 needs regressors, `changepoint_prior_scale`, and the forecast plot, which Assignment 2
  asks for. Fix the slide's `s()` call to use the cyclic basis. Held item 6.
- Week 4: explain a slope in one line before "Limits of Linear Models". Add a pruning step to Lab 4.
  Assignment 3 Part 1: say how to count leaves, and check the row order the folds assume.
- Week 5: rename the variance symbol, which means noise in Lecture 4 and one tree's variance here.
  Assignment 3 Part 2, Q3: the last validation window overlaps the test year (7 of its 13 weeks), the
  benchmark line comes from a different period, and the forest's settings differ from Q1. Q1 should ask
  why the out-of-bag error is not a forecast error.
- Week 6: the slide, script, Assignment 4, and Canvas say `make_pipeline(StandardScaler(),
  ElasticNetCV(...))` rescales inside each fold. It does not: the scaler is fitted once, on all the
  training rows. Lab 6 does it correctly. Assignment 4's folds validate on other series, not later weeks
  (held item 4). Use folds cut by date, not only a sort by week: with the sort, the first folds have
  too little history and the LASSO picks too large a penalty. Fix both, and update the key. Held item 5.

## Stage 4: Weeks 7 to 11, the neural networks

- Week 7: `nn.Module` and `Dataset` classes are asked for in Assignment 5 but not taught before Lecture
  9. Add a worked class to Lab 7. Add a worked example of one training step with numbers (weight 2, input 3,
  target 10: the forecast moves from 6 to 6.72). Separately, Canvas pages 7.0, 7.4, and 7.6 say never to
  shuffle the loader. The lecture is right: shuffling finished training windows leaks nothing, and
  shuffling the weeks before the split does. Change Canvas to "split by time first".
- Week 8: show how the shapes change through the network. Use the flatten head in the slide's code,
  since the assignment does. Give the assignment's CNN class a `window` argument: its last layer is a
  different size at 13, 26, and 52 weeks. Make the older image architectures an optional video.
- Week 9: Lab 9 and its script say the library accepts data in the wrong order. It raises an error for
  this data. Work one gate update with numbers.
- Week 10: say what a week looks like inside the model before Q, K, and V. Move the heat map after
  heads are defined. Mark the frequency formula and the history optional.
- Week 11: no new lecture. A page of worked fixes for common errors, one worked class and training loop,
  a one-page map of the five networks, and a list of videos to rewatch.
- Assignment 5 Part 1: five architectures, not four.

## Stage 5: Weeks 12 to 14, the Bayesian part

- Lecture 10: add a Beta frame with the Beta(1,1) and Beta(50,50) question before the update picture,
  and a frame for a Normal model that forecasts next week and answers the stock-out question. Two
  plotting functions on the slides, and one in Assignment 6 Part 1, no longer exist in ArviZ.
- The interval: one new bridge frame, then "The Interval Is the Product" without the random-walk
  formula. Say "no sign of overconfidence in this one forecast", not "calibrated".
- Lecture 11 Part 2: explain why the effect's prior has unknowns of its own; show the model in words
  before the code; give the range for the store-to-store spread, 1 to 16 points, beside the 7.
- Price: dropped from Week 13 and from Assignment 6 Part 2. The result does not hold up
  (see "Checked on December 24"). In its place, ask the hierarchical model a direct question that
  needs no new model: how likely is it that a store's SNAP lift is above 5%?
- Assignment 6 Part 1: replace the structural model with a small forecast-interval question. Part 2: a
  few divergences are common in the recommended model, so set `target_accept=0.99`, which had none in
  eight seeds and takes about five seconds. The slide's "0-11" across seeds also needs widening.
- Week 14: a project page with a checklist, a place for questions, and how to share work when apart.
- Decide the Bayesian labs' numbers (see CLAUDE.md, Commands) before recording them.

## Stage 6: Weeks 15 and 16

- Lecture 13: remove references to the dropped material. Correct four claims: the LSTM and RNN tie only
  at a fixed 100 epochs (813 against 779 when epochs are chosen on validation); the CNN's loss is not
  explained by its short window, because a 52-week window did worse; "no model could learn" Christmas;
  and "every model in this course" on a board of seven.
- Lecture 13's "tuning bought nothing measurable" also changes: with date-based folds, tuning XGBoost
  lowers the test error by about 30 (three seeds each).
- Lecture 12 leaves the site, or is corrected first: it says a 5% price rise is certain to raise revenue.
- Presentations: rewrite the guidelines for recorded talks and written questions.

## Homework

Approved with the plan, December 24, 2026.

- Keep 12 assignments at 50 points. Fix each one in the stage above, a week before it opens.
- Each student gets one store and category. The data has 30 such series.
  Assignment 1 Part 1's models ran on all 30 in about two seconds; Holt-Winters did not fully converge
  on two of them, so avoid assigning those two or allow a wider tolerance. Assignments built on SNAP
  need the food category, which has ten series, so there some students share one. Pooled assignments (3 to 5) use all 30
  series and stay as they are.
- A program checks the numbers, not the owner. Each assignment ends with a cell that prints its key
  numbers in a fixed format. A script in the private instructor repo reads them from the Canvas
  download, compares them with the key for that student's series, and lists what does not match. The key
  is computed for every series by the same script. The network and Bayesian assignments vary by machine,
  so there it checks row counts, dates, and a wide range.
- Students get their own check cells, for structure only: row counts, dates, and no test week in the
  training data. No key value goes in a public file.
- The owner grades the written answers (25 of 50 points). How the chats are reviewed is kept out of this
  public file.
- DECIDED by the owner, December 24: ChatGPT is required for homework, because every student has it
  through UNO. No other assistant is supported, so there is one opening prompt and no version for
  coding assistants. It covers the final project too, under a requirement of its own.
- CORRECTION, December 27: students do not get ChatGPT from UNO automatically (owner). UNO's faculty page says a
  faculty member can request up to 50 enterprise licenses for students in their classes, one semester at a time, and
  the University of Nebraska message of November 5, 2026, says that faculty may request the enterprise version for
  students. UNO's page of August 27, 2025, says users finish a short cybersecurity training first and that students
  are removed at the end of each semester, so read the chats before then. The syllabus lets students
  use a free personal account until they have a UNO one (owner, December 27). OPEN, for the owner: request the
  licenses.
- DECIDED by the owner, December 24, with the course designer's agreement: the syllabus gives the
  overall AI policy, and each assignment gives its own, which may differ. Both state the penalties.
- The rules an assignment starts from. The script below keeps one entry per assignment, so any of them
  can be changed for one assignment alone:

  > 1. Use ChatGPT, signed in with your UNO account, for code and to explain output. It is the only AI
  >    assistant allowed on homework. Write every written answer yourself.
  > 2. Keep one chat for each assignment, and put its link at the top of your `.qmd`. The chat is your
  >    prompt log. Do not delete it before the term's grades are final.
  > 3. You may ask ChatGPT to check an answer you wrote. Paste your own version into the chat first.
  > 4. An answer written by AI, or AI use that your chat does not show, earns zero on Interpretation,
  >    Reasoning, and AI use: 30 of the 50 points.
  > 5. Your budget is N prompts. Start each new request with its number, such as "Prompt 3 of 4". The
  >    opening prompt does not count, and neither does pasting back output or an error. I may deduct up to
  >    all five AI points if you go over.

- Pasting back output does not count, because ChatGPT cannot see a student's screen and the budgets, as
  small as 3 prompts, leave no room for it.
- The opening prompt gives the data, the models, "do not write my interpretations", "ask for my own
  version before checking", and:

  > You cannot see my files. Give me code to run on my own computer, one question at a time, and I will
  > paste back the output or the error. Do not ask me to upload the data, and do not state results I have
  > not shown you.
  >
  > My budget is N prompts. I will number each new request, such as "Prompt 3 of 4". Output or errors I
  > paste back do not count. When I have one prompt left, say "You have 1 prompt left." If I go over, say
  > so and keep helping.

- One script writes the rules and the prompt into all 12 assignments from those entries.
- The present prompts are 318 to 360 words, and 169 to 174 of those are rules about folders, log files,
  and Git commits, which ChatGPT cannot follow. They go. Seven of the 12 also tell the assistant to
  refuse work past the budget.
- Also change: "any tool is fine" in the syllabus and `AI_POLICY.md`, "any assistant works" in the
  assignments, and the per-prompt commit lines. `AGENTS.md` in the student repo loses its reader.
- The shared chat replaces `PROMPT_LOG.md` and `INITIAL_PROMPT.md`, since the opening prompt is its first
  message. Students then submit the `.qmd`, the `.html`, and `REPORT.md` where it is asked for. The
  rubric, the checklists, `check_my_submission.py`, `validate_submission.py`,
  `policy/homework_limits.json`, and `grade_check.py` all change to match.
- The link needs a UNO sign-in, so a script cannot read the chat. If a saved PDF of the chat is readable,
  students submit that too, so a copy remains if a student deletes the link.
- NOT settled. On December 27, 2026, the owner opened a link shared by a current UNO student, but it also opened
  without signing in, which a UNO workspace link should not do. The student was probably in a personal account. OpenAI's help page (article 7925741, read December 27) says a workspace link opens
  only for members of that workspace and can include messages added after sharing. A personal account's link opens
  for anyone and is a snapshot until the student updates it. Both begin with https://chatgpt.com/share/, which is what
  the checkers look for, and deleting a chat removes its link.

## All term

- Labs' closing questions: ask them on video, but do not answer the ones the assignment grades. This
  affects Labs 8, 10, and 11 Part 2, and the Transformer lab, whose code is Assignment 5 Part 2's answer.
- Use the Canvas discussion board, already in the syllabus, wherever a lab says "discuss".
- As each lab is revised, make its plots fit the page (owner, December 24, 2026: yes). They are wider than
  the column, so the right side is hidden until a reader scrolls. Lab 1's front matter has the style rule.
- As each lab is revised, remove its classroom lines, including "Solutions posted to Canvas after class":
  there are no lab solutions.
- Refer to lectures by name, not "last week", in every recording.
- After each correction: deck, mirror, narration, lab, site, student repo, key, and key script.

## Not adopted

- Assignment 3 Part 2's out-of-bag conversion "in no lab": Lab 5 already reports both numbers.
- Assignment 5 Part 2's dataset class "never defined": its first line says to bring it from Part 1.
- Assignment 2's "where is the band widest": the question works for the model the assignment fits.

## Checked on December 24, after the first draft

- Divergences: the recommended model on eight seeds. At the course's setting (0.9), four seeds had some,
  one of them 43. At 0.95, three seeds had one or two. At 0.99, none did. The estimates barely moved.
- Price: it does not hold on the ten food series. The controlled elasticity is +5.9, so the model says
  raising prices raises sales. It is -1.1 for hobbies and -6.4 for household goods. The course's -0.49
  averages three results that disagree, and allowing for repeated weeks within a series, its 94% range is
  -1.46 to 0.47, so "certain to raise revenue" is not supported. A likely reason is that `avg_price` is
  an average over whichever items are on the shelf. That reason is not tested.
- Assignment 4 with folds cut by date: the ranking in Lectures 7 to 13 stands.

- Versions, read from the environments on December 24, 2026. The course environment is Python 3.12.14
  with exactly the pins in `requirements.txt`, plus PyTensor 3.3.8, which that file does not list. The
  student list gives minimums, so a new install gets newer packages. pyGAM 0.12.0 needs Python below 3.15
  and SciPy below 1.17, which keeps PyMC at 6.3.2 although 6.5.1 is out. Python 3.15.3 is the newest
  Python, and the student list does not install on it. The course's exact versions, PyTensor included,
  do install on Windows, Linux, and Apple-chip Macs with Python 3.12 to 3.14.
- What a new install gets today (statsmodels 0.15.0, scikit-learn 1.10.0, PyTorch 2.16.0, PyMC
  6.3.2, and others), run on Python 3.12.14 only: all 12 kept labs run. Lab 1 failed
  until its start setting was named. All 12 assignments run too, but their answer cells are empty, so that
  tests only the setup code. Labs 1 to 6 print the same numbers on both sets. Labs 7, 8, 9, and 11 Part 2 move as networks and samplers do.
  In Lab 8 the 52-week window goes from 1,103 to 1,466 with a spread of 315 across seeds, so do not
  quote that row as settled when recording Week 8. In Lab 9 Part 2 the Transformer goes from 990 to 897
  (without positions, 1,282 to 1,342), so "ties the LSTM" at 987 depends on the version: check it before
  recording Week 10.
- Package list: it installs on Windows, Linux, and Apple-chip Macs with Python 3.12 to 3.14. PyTorch has
  no version for Intel Macs, which would have stopped the whole install, so the list now skips it there.

## Not checked

- Whether a link from a student signed in to the UNO workspace opens for the owner.
- Whether a saved PDF of a chat is readable. Nothing depends on it.
- How a real Canvas download of submissions is named (`grade_check.py` follows Canvas's documented pattern).
