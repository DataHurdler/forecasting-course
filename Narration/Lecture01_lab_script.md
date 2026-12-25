# Lab 1 — Recording Script

**ECON 8310: Business Forecasting · Benchmarks and Exponential Smoothing**

Lab: `Labs/Lecture01_lab.qmd` (6 steps) · Runtime: **~17 minutes** of speech (2,415 words at 140 words a
minute), plus the time to run cells and pause (the lab page suggests 35, because students type)

---

## How to use this document

- **`▶ STEP n — Title`** marks a section of the lab. The headings match the `.qmd` exactly, so
  a student following along in their own file is never lost.
- *Italic parentheticals* are stage directions — screen actions, not speech.
- **[pause]** means stop for a beat. **[STOP — learner works]** is different: it is where you
  tell the viewer to pause the video and do something. Say it out loud; people do not pause
  unless told.
- Every number in this script is one the code printed. All but one row is on the rendered lab page.
  No seeds are involved, so every row should match your screen exactly, except Holt-Winters.
  Its optimizer lands on a parameter boundary, so its numbers depend on the platform: 885 / 814
  on the rendered page, 875 / 804 on Linux with the pinned library versions. If any *other*
  number disagrees with this page, something upstream changed and you should stop and find out
  what. One row is not on the page at all: the damped Holt refit in Step 5 (551 / 466, phi 0.995)
  sits in a commented-out cell, so the page never prints it. Uncommenting the cell reproduces it
  exactly (checked December 24, 2026, on statsmodels 0.14.6 and 0.15.0).
- Nothing here is sacred. If a sentence doesn't sound like you, change it.

---

# ▶ OPENING — before you open the file

*(Show the rendered lab page, at the top of the document.)*

This is Lab 1. It runs about thirty-five minutes if you type along, and you should type along.

In Lecture 1, the lecture this lab goes with, I made a claim that probably sounded like
housekeeping: always beat a benchmark first. You establish the dumb model, and then you earn your
way past it. It's the kind of thing that sounds like process rather than substance.

Today you're going to test that claim on a real Walmart series, and you'll find a model that beats
the benchmark easily. Then, in the last five minutes, you're going to watch the benchmark beat the
same model on a different series from the *same store*, and why that happens is the actual lesson.

The business question is concrete. You're forecasting weekly demand for household goods at store
TX_1, to set inventory a year out. That's fifty-two weeks. Which method do you ship?

**[pause]**

You'll need `pandas`, `numpy`, `matplotlib`, `statsmodels`, and the processed M5 file. If
`data/processed/m5_weekly.csv` isn't there, run `python scripts/prep_m5.py` from the repository
root first. It takes a minute or two, and you only ever do it once.

---

# ▶ SETUP — nothing to fill in

*(Run the setup cell, and let the output appear.)*

Run this one and move on. It imports the libraries, loads the data, and splits it.

The one piece worth pointing at is `data_path`. It walks up from wherever you are, looking for
`data/processed/`, so the lab renders whether you run it from the repository root or from inside
the `Labs` folder. That isn't clever, it's defensive. Path errors are the single most common reason
a submission doesn't render, and you'll meet them again in the homework.

The split is the part that matters:

```
277 weeks total — train 225, test 52
```

That's two hundred and seventy-seven weeks, a bit over five years. We hold out the last fifty-two,
one full year, and the model never sees them while it's being fitted. That's the whole discipline of
honest evaluation, and everything downstream depends on it.

**[pause]**

---

# ▶ STEP 1 — Look at it first

*(Run the plot cell.)*

Never fit anything before you've looked at the series. It takes ten seconds, and it'll save you an
hour.

*(Point at the plot as you talk.)*

There are two things to see. First, the level roughly doubles across five years, so this store's
household aisle is growing, and growing substantially. Second, and this is the one to hold on to,
the level is **still moving** at the end of the training window. It hasn't flattened out. Whatever
we fit has to say something about where the level goes next.

Everything that happens in the next twenty minutes is a consequence of the level moving.

**[pause]**

---

# ▶ STEP 2 — Establish the benchmark

*(Run the seasonal-naive cell.)*

Before any model, we need the thing to beat.

Seasonal naive says that each week will look like the same week one year earlier, and that's all it
says. It's one line, `y.shift(52)`, with no parameters, no fitting, and no estimation.

```
Seasonal naive  RMSE 973
```

That's nine seventy-three. Remember that number, because everything from here on is measured
against it. If a model can't beat nine seventy-three, it doesn't deserve to be in production, no
matter how sophisticated it is.

**[STOP — learner works]**

Pause the video here. Before you run anything else, write down a number, an actual number, on
paper or in a comment. What RMSE do you think a proper exponential smoothing model will get on this
series?

I'm asking you to commit, because in Step 4 you're going to check it, and the gap between what you
expected and what happened is worth more to you than the result itself. Guessing privately and then
quietly adjusting isn't the same exercise.

Write it down, and then come back.

---

# ▶ STEP 3 — Fit the three models

*(Run the three-model cell. It takes a few seconds, because Holt-Winters is estimating fifty-two
seasonal indices.)*

Here are three models in three lines, all straight from Lecture 1.

The first is SES, which tracks the level only, with no trend and no seasonality. It's the simplest
thing that could work.

The second is Holt, which adds a trend to the level. It's undamped for now, and we come back to that
in Step 5.

The third is Holt-Winters, with level, trend, and seasonality, all additive, and a period of
fifty-two.

*(Highlight the first callout box.)*

There's one constraint worth respecting here. Holt-Winters estimates a seasonal index for every one
of the fifty-two weeks, and it needs two full cycles, a hundred and four observations, just to
initialize. You have two hundred twenty-five training weeks, so you're fine. You won't always be
fine. If a product has only a year and a half of weekly data, Holt-Winters won't fit, and this is
why.

*(Highlight the second callout box.)*

You'll also see the same argument in all three calls: the initialization method, set to estimated.
A smoothing model works by updating last week's level, so in the very first week it needs a level to
start from, and Holt needs a starting slope as well. This setting picks those starting values the
same way it picks alpha, by looking for whatever makes the one-week-ahead errors smallest over the
training years.

The alternative is to take the start from the first two weeks alone, and here's what that would do.
Between week one and week two, this series happened to go up by a hundred and forty-eight units. So
Holt would begin with a slope of a hundred and forty-eight units a week, on a series that grew by
about fifteen a week over the training years. Write the argument every time. In the newer versions of
statsmodels, SES and Holt stop with an error without it.

*(Run the cell that prints alpha.)*

```
SES    alpha 0.62, level at the end of training 6,687
Holt   alpha 0.61, level at the end of training 6,693, slope 16 units a week
```

Look at the alpha for SES, which is zero point six two. Every week, the level closes sixty-two
percent of the gap between what it was and what the store just sold. So this model has a short
memory, and last week counts for more than all the earlier weeks put together. Assignment 1 asks you
to explain this number to a demand planner, so try it out loud, in your own words.

**[STOP — learner works]**

Before you scroll to Step 4, pause and predict the ordering. Which of these three wins, and which
comes last? Write it down next to your number from Step 2.

Most people rank them by sophistication, with Holt-Winters first because it models the most. See
whether you did.

---

# ▶ STEP 4 — Compare honestly

*(Run the table cell.)*

```
                RMSE  MAE
SES              426  351
Holt             775  670
Holt-Winters     885  814
Seasonal naive   973  848
```

**[pause]**

*(Let this sit on screen. Don't talk over it.)*

Let's read it from the bottom up.

Seasonal naive is last, at nine seventy-three. So all three smoothing models beat the benchmark on
this series.

Holt-Winters is next. It's eight eighty-five here, but you may see eight seventy-five, because
this one fit depends on the optimizer and the platform. Either way it beats the benchmark by only
about ten percent. This is the most sophisticated thing on the table, and it finishes third.

Holt is at seven seventy-five, which is about twenty percent better than the benchmark.

And SES wins by a wide margin. It's four twenty-six against a benchmark of nine seventy-three,
which is less than half the error. The simplest model on the list, the one that only tracks the
level, beat everything.

**[pause]**

Now read the same table from the top down. The first row has a level. The second row adds a trend.
The third row adds a season on top of that. On this series, every piece we added made the forecast
worse.

Compare that with what you wrote down. If you predicted Holt-Winters would win because it models the
most structure, you're in good company, and you've just learned the most useful thing in this lab:
more structure is **not** more accuracy. Every parameter Holt-Winters estimates is a parameter that
can be estimated badly, and fifty-two seasonal indices from two hundred twenty-five observations is
a lot of estimating.

**[STOP — learner works]**

Pause the video, and do two things. First, score yourself in writing. Scroll back to the RMSE you
wrote down in Step 2 and the ordering from Step 3, and write two lines in a comment. In the first
line, put your guess, the actual number, and how far off you were. In the second, say whether your
ordering was right, and if it wasn't, which model you misplaced first.

Then write down one guess. This series grew through the training years, and Holt is SES with a slope
added. So why did the slope make the forecast worse? Write your answer before you go on, because the
next step gives it away, and your guess is worth more than the answer.

---

# ▶ STEP 5 — Follow the trend for a year

*(Run the forecast plot.)*

Let's look at where Holt's forecast goes.

*(Trace the Holt line with the cursor, from left to right, all the way up.)*

That's a straight line, and it doesn't stop. Holt estimated a slope of sixteen units a week from the
training data, and that was a fair reading, because the series *was* growing. Then it added sixteen
units every week, for fifty-two weeks in a row. By the end of the year, the forecast has climbed
eight hundred and thirty-seven units.

The store didn't. Sales in the test year stayed close to the level where training ended. So SES,
the dashed flat line, which just says "about here," turned out to be the better guess.

*(Point at the last two numbers in the output.)*

Now look at the last two numbers printed above the plot, because they tell you why nobody could have
seen this coming from the training data. One week ahead, in the training years, SES misses by about
three hundred and seventy units, and Holt misses by about three hundred and sixty-nine. At that
distance they're equally good, because one week of slope is sixteen units, and that's tiny next to a
typical miss. It takes a year for the slope to add up. The training errors couldn't tell you which
model to trust, and holding out a year did.

Lecture 1 warned, on the slide about Holt's method, that straight lines stop being realistic after
about six periods. You're forecasting fifty-two.

**[STOP — learner works]**

Now it's your turn, and it really is one keyword argument. Uncomment the block and fill in the
blank:

```python
holt_damped = Holt(train, damped_trend=True, initialization_method="estimated").fit()
```

Add it to the table, print the result, and print the estimated phi. Then answer the two questions
under the cell: which edge of the range did phi land on, and how much of the gap between Holt and SES
did damping close? Pause the video here and do it.

*(After the pause, run it.)*

```
                RMSE  MAE
SES              426  351
Holt (damped)    551  466
Holt             775  670
Holt-Winters     885  814
Seasonal naive   973  848
estimated phi: 0.995
```

Phi comes out at **zero point nine nine five**.

**[pause]**

There are three things to see here.

First, damping helped. Holt went from seven seventy-five down to five fifty-one, and that closes
about two thirds of the gap to SES. But it didn't catch SES, which is still at four twenty-six.

Second, look hard at that phi before you interpret it. Statsmodels only searches for phi between
zero point eight and zero point nine nine five, and zero point nine nine five is the top of that
range. The optimizer wanted even less damping than that, and it wasn't allowed to go further. So
"phi is zero point nine nine five" is a fact about the software's bounds, not about this store. An
estimate sitting exactly on the edge of its allowed range is the first thing to distrust in any
fitted model.

Third, ask why it wanted so little damping. Phi is chosen the way alpha is chosen, to make
one-week-ahead errors small in the training years, and in those years the series was growing.
Nothing in the training data said that the growth was about to pause. So damping at a long horizon
is partly your judgment. You bring it because you know straight lines don't last, and the fit
won't always hand it to you.

So here's the summary. On this series, the flat forecast beat both versions of the trend. The trend
was real in the training years, and it didn't continue into the test year.

---

# ▶ STEP 6 — Same store. Different aisle. Opposite answer.

*(Run the FOODS cell.)*

Now change one word: `HOUSEHOLD` becomes `FOODS`. It's the same store, the same code, the same
horizon, and the same fifty-two weeks held out.

```
TX_1 FOODS   seasonal naive RMSE 1,308
TX_1 FOODS   SES            RMSE 1,474
```

**[pause]**

The ranking flips.

On the household aisle, SES cut the benchmark's error by more than half. On the food aisle of the
same store, the benchmark beats SES, and SES is about thirteen percent worse. Nothing changed except
which shelf we're looking at.

So what's different? It isn't the store. It isn't the method either, because these are the same two
methods, run the same way.

*(Point at the two percentages in the lab text.)*

The difference shows up in one number. For household goods, the test year sits about **fifteen
percent above** the year before it. The level moved, so seasonal naive carried a stale level forward
and lost badly, and a method that tracks the level won.

For foods, the level barely moved. It went about one and a half percent down. When the level
doesn't move, last year is an excellent guess, and there's nothing for a level-tracking model to
add.

So it isn't the store, and it isn't the method. It's whether the level **moved**.

**[pause]**

That's the sentence to leave with. And notice what it does to the claim we opened with. "Always
beat a benchmark first" isn't process hygiene. It's the only thing that told us the answer was
different on these two series. If you'd fit SES on household goods, seen it win, and rolled it out
across the store, you'd have shipped a model that's thirteen percent worse than doing nothing on
the food aisle, and nothing in your workflow would have told you.

---

# ▶ Start Assignment 1 from this code

*(Scroll to the section on Assignment 1.)*

Keep your copy of this lab, because Assignment 1, Part 1 asks for these same steps on another
series. You can carry over the two error functions and the seasonal naive line from Step 2, the three
model calls from Step 3, with the initialization method in each one, and the comparison table from
Step 4.

What changes is the series. So expect different numbers, and don't expect the same winner. You just
saw one aisle of one store disagree with the next.

---

# ▶ One last question

*(Show the closing question.)*

**[STOP — learner works]**

You now have two series where the same comparison comes out differently. You're responsible for all
thirty series in this dataset, and you have to pick **one** approach to run in production every month.

What do you actually do, and what would you need to measure to decide? Pause the video, and write
your answer at the bottom of the lab, in two or three sentences.

**[pause]**

Here's how I think about it. "Fit everything and pick the winner per series" is a legitimate answer,
but it has a cost. It means thirty model selections a month, and each one is a chance to overfit the
held-out year. It means a pipeline that can silently switch methods between runs. And it leaves you
with no single story to tell the person who asks why the forecast changed.

There isn't one right answer here. What I'd want to see is how you'd measure it, and we pick that up
in Lecture 2, on ARIMA and VAR, when the methods get more complicated and the temptation gets worse.

See you in Lecture 2.

---

# Appendix — expected output

For checking against your screen. The damped Holt rows print only once you uncomment that cell.
These are deterministic, with one exception: the Holt-Winters fit sits on a parameter boundary, so
its row depends on the optimizer and the platform. For every other row, if yours differ, the data
changed.

| Quantity | Value |
|---|---|
| Series length | 277 weeks (train 225, test 52) |
| Seasonal naive RMSE | 973 |
| SES RMSE / MAE | 426 / 351 |
| Holt (undamped) RMSE / MAE | 775 / 670 |
| Holt-Winters RMSE / MAE | 885 / 814 on the rendered page; 875 / 804 on Linux with the pinned versions (optimizer-dependent) |
| Holt (damped) RMSE / MAE | 551 / 466 |
| Estimated phi | 0.995 (statsmodels' upper bound) |
| Holt slope at the end of training; climb over 52 weeks | 16 units a week; 837 units |
| One-week-ahead RMSE in training, SES / Holt | 370 / 369 |
| SES estimated alpha | 0.618 |
| TX_1 FOODS seasonal naive RMSE | 1308 |
| TX_1 FOODS SES RMSE | 1474 (12.7% worse) |
| HOUSEHOLD test year vs prior year | +14.5% |
| FOODS test year vs prior year | −1.5% |

**Note for the instructor.** Holt-Winters may emit a `ConvergenceWarning` on this series,
depending on the platform: on Linux with the pinned versions it converges without one, to
875 / 804. The fit lands on a parameter boundary (trend and seasonal smoothing both 0), so the
optimum shifts slightly from machine to machine. The lab suppresses warnings globally in Setup,
so students will not see a warning either way. None of this changes the conclusion (Holt-Winters
loses to SES either way), but it is a second, quieter piece of evidence for the same point: that
model is being asked to estimate more than this sample supports.

**Three things to know before recording.**

*The contrast between Step 4 and Step 6 is the whole lab, and it is easy to under-sell.* TX_1
HOUSEHOLD sells about 15% more in the test year than in the year before, so seasonal naive carries a
stale level and loses. TX_1 FOODS barely moves, and there seasonal naive beats SES. Same code,
opposite conclusion. Say explicitly that the difference is the series, not the method, or students
will generalize whichever one they saw first. Assignment 1 gives them another series, and either
result can come up.

*Do not let the benchmark's loss in Step 4 undo Lecture 1's lesson.* A student who watches seasonal
naive lose in Step 4 and win in Step 6 should conclude "compute it every time", not
"benchmarks are weak". Land that in the closing.

*The blanks are commented and must stay commented.* Every `___` in this lab sits inside a comment
block, including the dependent lines, because the lab has to render with its blanks unfilled. If
you edit the exercise on camera, keep the comment markers.
