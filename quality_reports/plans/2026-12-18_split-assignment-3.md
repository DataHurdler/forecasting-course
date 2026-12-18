# Split Assignment 3 into two parts, for next term

Status: BUILT December 18, 2026, the day after the term's last class (the owner chose to build it
now rather than after grades). Not committed until the owner says so. Departures from the plan:

- The Fall 2026 syllabus is unchanged. It records this term (11 submissions, 550 points plus 50), so
  next term's syllabus takes the homework table rows, the Week 5 and Week 6 due lines, and 12 × 50.
- The workbook is not rebuilt; its preface now says twelve. The book and workbook rebuild stays
  deferred, as the owner decided earlier.
- The pruning question's results are in the Part 1 key in the instructor repo. They stay out of
  this file because this repository is public. The search takes about three seconds.

## Goal

Assignment 3 becomes two submissions, one per lecture, the way Assignment 1 is split. Next term then
has 12 homework submissions at 50 points each, which is the 600 homework points in the grading
scheme, and the free 50 points of this term end.

| | Part 1 | Part 2 |
|---|---|---|
| Covers | Lecture 4, Decision Trees | Lecture 5, Tree Ensembles |
| Questions (current numbering) | Q1 temporal split and seasonal-naive benchmark; Q2 decision tree at depth 3 and 10; a new Q3 on cost-complexity pruning | Q3 random forest and OOB error; Q4 MDI vs permutation importance with planted noise; Q5 walk-forward CV; Q6 business memo |
| Suggested prompts | 3 now, about 4 with the pruning question | 6 |
| Budget | 5 (4 as proposed, plus 1 for the pruning question) | 8 |
| Released, due | Week 4, due Week 5 | Week 5, due Week 6 (as now) |
| Title | Homework 3, Part 1: Decision Trees | Homework 3, Part 2: Random Forests |
| File | `Homework/HW03_Part1_Trees.qmd` | `Homework/HW03_Part2_Forests.qmd` |
| Key (folder stem, commit prefix, policy entry) | `hw03_part1` | `hw03_part2` |

Part 2's questions are renumbered Q1 to Q4.

## The pruning question (Part 1, new Q3)

Lecture 4 teaches cost-complexity pruning, `ccp_alpha`, and says the penalty is chosen by
cross-validation with time-ordered folds, but no lab or homework exercises it. The question:

1. Compute the pruning path of a fully grown tree on the training weeks
   (`cost_complexity_pruning_path`).
2. Choose `ccp_alpha` on the training weeks alone, with time-ordered folds that split by week, so
   no fold trains on a week later than the one it tests on. Use a thinned grid of alphas if the
   full path is slow, and time it on the course laptop spec.
3. Refit at the chosen alpha, and report its number of leaves and its test RMSE beside Q2's depth-3
   and depth-10 trees.
4. A written response: how does choosing the size on the training weeks differ from choosing the
   depth by looking at the test year, as Lab 4 does?

This is the step the Lecture 4 lab script leaves to Homework 3: "we chose depth five by looking at
the test set … Fixing it properly needs walk-forward validation on the training data alone."

## How Part 2 stands on its own

Two questions in Part 2 use Part 1's results:

- Q3(b) compares the forest with Q2's two trees.
- Q5 draws Q1's seasonal-naive benchmark as a reference line.

Part 2's setup cell recomputes the split and the benchmark, so Q5 needs nothing from Part 1. For
Q3(b), students enter their two tree RMSEs from Part 1. That's the pattern Assignment 1 Part 2
already uses with Part 1's accuracy table, and that Assignment 4 uses with this assignment's forest.

## Files to change, in order

### Course repo (public)

1. Split `Homework/HW03_Trees_RF.qmd` into the two files above. Each gets its own overview, learning
   objectives, initial prompt (`HW03P1_CONTEXT_ACK` and `HW03P2_CONTEXT_ACK`, the pattern of Assignments 1 and 5), submission
   folder, commit prefix, and checklist. Render both from a clean restart.
2. `scripts/site.yml`:
   - Week 4 gains Part 1 as its assignment, due Week 5.
   - Week 5's assignment becomes Part 2, and Part 1 joins its due list.
   - Week 6's due item becomes Part 2.
   - The assignments list near the end of the file gets both parts.

   Then rebuild the landing page.
3. Next term's syllabus:
   - the homework table: Part 1 covers Lecture 4, Part 2 covers Lecture 5;
   - the Week 5 and Week 6 due lines;
   - the points table: 12 × 50 = 600.
4. `CLAUDE.md`'s homework table.
5. Two narration lines that name a week or a part:
   - `Narration/Lecture04_lab_script.md` line 417, "that's Homework 3's job" (choosing the tree's
     size without the test set), becomes "Homework 3 Part 1's job", since the pruning question does
     it.
   - `HW02_solutions_script.md` line 215, "Homework 3 goes out today," is read in Week 5, when Part 2
     goes out. This is in both the instructor repo and the course repo's ignored copy.

   Every other mention of "Homework 3" in the decks, labs, narration, and Assignments 4 and 5 stays
   true, because Homework 3 still names the assignment.
6. Rebuild the workbook, which has a chapter per assignment, and publish with
   `./scripts/sync_to_docs.sh`.

### Student repo (public)

7. Copy both parts into `assignments/`, remove `HW03_Trees_RF.qmd`, and run
   `python scripts/check-assignment-sync.py` from the course repo.
8. `policy/homework_limits.json`: replace `hw03` with `hw03_part1` (4) and `hw03_part2` (8).
9. `submissions/README.md`: the example folder `hw03_jsmith/` becomes `hw03_part1_jsmith/`.

### Instructor repo (private)

10. Split `solutions/HW03_solutions.qmd` and `narration/HW03_solutions_script.md` into Part 1 and
    Part 2, and render both keys. Check every number against a fresh run.
11. Split `walkthroughs/HW03_walkthrough.qmd` into a Part 1 and a Part 2 walkthrough, as Assignment 1
    has. The Part 1 walkthrough gains the pruning question.
12. Rebuild the Canvas pages:
    - Week 4 gains "4.6 | Decision Trees | Assignment 3 Part 1".
    - Week 5's becomes "Random Forests | Assignment 3 Part 2".

    In Canvas itself, create the second assignment and redo the links.
13. `grade_check.py` and `make_fixture.py` read the policy file, so they need no change. Test
    `grade_check.py --hw hw03_part1` on a fixture.

## Verification

- Both parts render from a clean restart in the student environment, and each part's suggested
  prompts fit its budget.
- `check-assignment-sync.py`, `check-site-index.py`, and the full gate suite pass.
- `validate_submission.py --homework hw03_part1` and `--homework hw03_part2` accept a correct folder
  and reject an incomplete one.
- The two keys reproduce the numbers the old key recorded, and the pruning question's numbers
  come from the Part 1 walkthrough's own run. The values stay in the instructor repo.
- The Canvas build shows an assignment page in Week 4 and lists both parts under the right weeks.
- `house-style-checker` reads the new prose, with the owner's approval to start it.

## Commits

One per repo for the split itself, with separate commits for the syllabus and for each script that
changes.

## The owner's decisions (December 18, 2026)

1. Part 1 gains the pruning question.
2. Titles: "Decision Trees" and "Random Forests."
3. Budgets as proposed. Part 1's is 5 rather than 4 because of the pruning question, which the plan
   said it would add.
4. Walkthroughs: separate, one per part. Every split assignment already has its own key and
   recording script per part, and Assignment 1, the only other split assignment with walkthroughs,
   has one per part.
5. The alternative, keeping Assignment 3 whole and releasing it in Week 4, is rejected.
