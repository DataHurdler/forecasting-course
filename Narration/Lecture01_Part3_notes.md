# Lecture 1, Part 3: Forecast Evaluation, speaking notes

For the trial video: slides 14 to 17, about nine minutes. Talk from this page with the slides on
screen. The full wording is in `Lecture01_script.md` if you want to check a point before you record.

## Slide 14, section title

- A forecast has to be checked against what happened. Otherwise it is a story.

## Slide 15, how we measure accuracy

- We have 52 misses, one for each week of the test year, and we want one number.
- MAE is the average size of a miss. RMSE squares each miss first, so big misses count for more.
- Both are in units of food a week, so a manager can understand them.
- Point at the squares. The dashed side is MAE, and the filled square's side is RMSE.

| CA_1 FOODS, test year | SES | Seasonal naive |
|---|---:|---:|
| MAE | 1,377 | 1,365 |
| RMSE | 1,756 | 1,660 |

- On MAE they tie. On RMSE seasonal naive wins, because five weeks carry 40% of SES's squared error.
- SES's worst week is Christmas 2015, about 4,650 units below its forecast.
- Use RMSE when a big miss is especially costly, such as a stockout. Use MAE when cost grows evenly
  with the size of the miss.

## Slide 16, comparing across series

- RMSE has units, so it cannot compare a store that sells 40 a week with one that sells 40,000.
- MAPE uses percentages. It breaks down when sales are near zero.
- MASE divides MAE by seasonal naive's average miss in the training years. Below 1 is better than that.
- **Ask, then stop.** "On this store, seasonal naive scores 0.59. MASE compares a forecast with
  seasonal naive, and this forecast is seasonal naive. So why isn't the score 1? Pause the video and
  think about it."
- Answer: the top is measured on the test year and the bottom on the training years. In 2012 the
  store's food sales jumped 29%, so the year before was a poor guess that year,
  and the yardstick is generous.
- So a MASE below 1 does not prove you beat seasonal naive on this test year. SES also scores 0.59.

## Slide 17, the golden rule

- Never score a model on the data it was fitted to. That measures memory, not forecasting.
- Point at the diagram: training first, then the forecast origin, then the test set.
- One split gives one score, and one score can be lucky. Cross-validation repeats the split and
  averages the scores.
- For time series, use `TimeSeriesSplit`, never `KFold`. `KFold` trains on later weeks, shuffled or not.
- This is data leakage. It raises no error, and it makes the scores look better.
- Close: this will come back in every remaining lecture.
