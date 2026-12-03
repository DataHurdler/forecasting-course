# Lecture 13 carries the October exploration's results

**Status:** COMPLETED 2026-12-03 (owner: "Update Lecture 13."). Lecture 13 is taught December 10.

**Owner, 2026-12-03:** "Lecture 12 is fine for now. Lecture 13 should contain results from the
October exploration." Source: `explorations/transformer-features/` (report.qmd, output/*.csv), the
same numbers as the Canvas page `did-the-networks-lose-fairly.html`.

## Changes (Lecture 13 only)

1. **The Scoreboard** (page 4): numbers unchanged. They are the labs as measured, and
   `scripts/check-book-claims.py` reads the book preface's claims from this table. The closing
   sentence points to the next slide.
2. **New slide after it: "A Second Look: Did the Networks Lose Fairly?"** The Canvas page's
   chart (labs' result, same inputs retrained, extra features chosen on validation; LASSO at 744),
   drawn by a new `exploration` function in `scripts/figures/lecture13_figures.py` that reads
   `explorations/transformer-features/output/validation_choice.csv`. Three findings: shuffling
   improved all four networks re-run (by 22 to 184); the LSTM was undertrained (975 at 30 epochs,
   813 at the length validation chose); the best network, the RNN with all features, scored 743
   against the LASSO's 744. The Transformer is fifth again (817). Lab 8's CNN was not re-run. A
   keybox for the final project: after the time split, shuffle the training batches with a fixed
   seed, and choose the number of epochs on a validation block. Homework 5 used `shuffle=False`
   on purpose, for reproducible grading.
3. **Lesson 2's table:** the LSTM row says it lost at the labs' 30 epochs and tied when trained
   longer with shuffled batches (773 against the RNN's 779 at 100 epochs); the Transformer row
   says it still lost when retrained (840 against 779 on the labs' inputs, 817 against 743 with
   the extra features); the CNN row says it was not re-run.
4. **Closing, item 2:** "our most advanced finished fifth, and fifth again when retrained."
5. Narration for 1 to 4, the Quarto mirror, and renumbering (22 pages to 23).
6. Record the decision in `CLAUDE.md`.

## Not changed

The labs, Homework 5 and its key, Lecture 9 Part 1, and the book preface keep the labs'
conclusions until the owner decides on them.

## Verification

XeLaTeX three passes (0 errors, 0 overfull), page images checked, mirror parity, every frame at 90
words or fewer, `check-book-claims.py`, the backtest on commit, and every number traced to
`explorations/transformer-features/output/`.
