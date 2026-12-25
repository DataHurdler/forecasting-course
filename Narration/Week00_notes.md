# Week 0, speaking notes

For three short videos, one for each part of the Week 0 page. Share your screen with `Labs/Week00_basics.qmd` open,
and run the cells as you talk. These students are nervous about statistics, so go slowly and use the store's numbers,
not formulas.

## Video 1: average, spread, and correlation

- This is optional. The four questions at the top tell you whether you need it.
- One store, weekly food sales. The average is about 20,400 units a week.
- The standard deviation is about 1,700. That is how far a typical week is from the average.
- The variance is that number squared. You will see it in formulas. Nobody can picture it.
- The question for all three videos: do food sales go up in weeks with more SNAP days?
- Say what SNAP is. In California the benefits are paid on the first ten days of the month.
- The store grew for five years, so compare each week with the week before it. Lecture 2 calls this differencing.
- Point at the plot. Each dot is a week. To the right, more SNAP days. Up, more sales.
- The correlation is 0.72. It runs from minus one to one.
- **Ask, then stop.** "What would this picture look like if the correlation were minus 0.72? Pause the video and
  sketch it."
- Answer: just as tight, but falling.

## Video 2: one line

- A correlation says how tight. A line says how much.
- The slope is 331. One more SNAP day goes with about 331 more units.
- Point at the black line. That is a residual: Christmas week of 2012, about 4,000 units below the line.
- Least squares means the line with the smallest total of squared misses.
- R-squared is 0.52. The line accounts for about half of the ups and downs. The rest is everything else.
- To forecast: three more SNAP days than this week, so 22 plus 331 times 3, or about 1,015 more units.
- **Ask, then stop.** "I keep saying 'goes with.' Why don't I say 'causes'? Pause and think about it."
- Answer: SNAP days are always early in the month, and so are many paychecks. The line cannot tell them apart.

## Video 3: one test

- Could 331 be luck? Shuffle the SNAP column and find out.
- Run the cell. 2,000 shuffles, and luck never gets more than about 135 away from zero.
- The dull explanation is called the null hypothesis: the slope is really zero.
- The p-value is how often the dull explanation does this well. Here, never.
- Below 0.05, we reject the null. Above it, we do not have the evidence. That is not proof of no effect.
- Run the random columns. About 5% look significant, with nothing there. That is what the 5% means.
- **Ask, then stop.** "A colleague gets a p-value of 0.40 and says, 'This proves that rain has no effect.' What is
  wrong with that? Pause and answer."
- Answer: no evidence of an effect is not evidence of no effect.
- Close: in Lecture 2 there are two tests with opposite nulls. Always read the null first.
