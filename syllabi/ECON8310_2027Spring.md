ECON 8310 Business Forecasting
=========================================

Spring 2027 (January 11 - May 7, 2027)

## How This Course Works
This course is fully online. There are no class meetings, and you work at your own pace within each week.

- Each week opens on Monday, and its work is due on Sunday at **11:59 p.m. Central Time**.
- Start with the recorded lecture on Canvas. It is split into short videos, and some of them ask you a question and tell you to pause.
- Next, work through the lab along with its recording. The lab is not graded, and you do not submit it. It builds the code that the homework starts from, so do it first.
- Then do the homework.

Everything for a week is in that week's Canvas module.

## Instructor Contact Information
- Zijun Luo, PhD
- Mammel Hall 228V
- [zluo@unomaha.edu](mailto:zluo@unomaha.edu)

## Office Hours
- Online office hours on Zoom: **[day, time, and Zoom link to come]**
- Outside those hours: Email me for appointments

For questions about homework, please post to the Canvas discussion board so that all students benefit from the answer. Describe the problem or paste the error, but do not post your answers.
For personal or grade-related matters, email me directly.
Under normal circumstances, you should expect a reply from me within 24 hours.

## Course Description
**From [Academic Catalog](https://catalog.unomaha.edu/undergraduate/coursesaz/econ/)**: The course will cover forecasting tools and applications applied to business settings. The first half of the course will cover traditional Econometric forecasting methods and the second half of the course will focus on predictive analytics models and machine learning. Time in the computer lab will be focused on teaching students how to implement the models discussed in lectures.

**From Claude**: This course develops practical forecasting skills for graduate students in business, economics, and data science. Students learn to apply a broad suite of methods — from classical time series models to machine learning and Bayesian inference — to real business forecasting problems. Emphasis is on implementation in Python, interpretation of model outputs for business decision-making, and critical comparison of methods across different forecasting contexts.

**A Word about AI**: This course is designed to fully integrate modern AI tools, in both teaching and learning. I use AI a lot. When I have used AI in this course, I would let you know I did. And you should do the same. If you have not given much thought to AI as a student and a business professional, I found the commencement speech given by Dr. Angela Duckworth inspiring. You can watch it [here](https://youtu.be/DeXBEDXJMaQ). A more formal delineation of this course's AI policy will be given later in this syllabus as well as in assignments throughout the semester as needed.

## Who Am I?
I began my academic career with full-time faculty positions at various universities, including UNO.
In the summer of 2022, I left academia and worked as a senior data scientist at an AdTech start-up named Zeenk, a statistical analyst at the Nebraska Department of Health and Human Services, and most recently, a quantitative analyst at Farm Credit Services of America.
I returned to the University of Nebraska at Omaha as an assistant professor of economics in Fall 2025.
You can learn more about my teaching, research, and hobbies on my personal website: [https://www.luozijun.com/](https://www.luozijun.com/).

## One-on-One Meeting
Every student meets with me once, for 10 to 20 minutes, in the first two weeks of the term. We can meet on Zoom or in person in my office, whichever you prefer.
1. Pick a time at this link: **[Calendly link to come]**
2. Add the time to your calendar
3. When you book, include a short introduction of yourself, your goal for this semester, or anything you would like to let me know ahead of our meeting

## Course Learning Outcomes
(These were drafted with help from Claude.)<br>
With your cooperation and dedication, by the end of the semester, you will be able to

1. Apply exponential smoothing, ARIMA, and VAR models to univariate and multivariate business time series, and evaluate their forecast accuracy using walk-forward cross-validation.
2. Build Generalized Additive Models (GAMs) and use Prophet to decompose trend, seasonality, and external regressors.
3. Engineer features from time series data and apply decision trees, random forests, and gradient boosting to tabular forecasting problems.
4. Design, train, and evaluate feedforward networks, CNNs, LSTMs, and Transformer encoders for sequence forecasting using PyTorch.
5. Apply Bayesian inference to specify priors, compute posteriors, and generate calibrated probabilistic forecasts using PyMC.
6. Communicate model results and business recommendations to both technical and non-technical audiences.

## Prerequisites
Graduate standing.
Familiarity with basic statistics (regression, hypothesis testing) and introductory programming is assumed.
No prior knowledge of machine learning or time series analysis is required.

If you have not taken a regression course, or it was a long time ago, work through the **Week 0 module** on Canvas. It covers simple regression and hypothesis testing, and Lecture 2 is the first lecture that needs them. The module is optional. It comes with a set of bonus problems, open to everyone, worth up to 20 points.

## Textbook
There is nothing to buy. Every book below is free online, and the readings for each week are in the weekly schedule at the end of this syllabus.

*Forecasting: Principles and Practice* (**FPP**) is the main textbook. It has a Python edition and an R edition:
- *Forecasting: Principles and Practice, the Pythonic Way* (**FPP-Py**), at [https://otexts.com/fpppy/](https://otexts.com/fpppy/)
- *Forecasting: Principles and Practice (3rd ed)* (**FPP3**, the R edition), at [https://otexts.com/fpp3/](https://otexts.com/fpp3/)

The lectures, labs, and homework all use Python, and your homework must too. If you already know R, you may read FPP3 for the first six weeks. Chapters 1 through 13 carry the same numbers and titles in both editions, with two differences:
- In FPP-Py, §12.4 is *Bootstrapping and bagging*. In FPP3, §12.4 is *Neural network models*, and bootstrapping and bagging is §12.5. When I assign a section from Chapter 12, I give both numbers.
- Chapters 14 (*Neural networks*) and 15 (*Foundation forecasting models*) exist only in the Python edition. We read them in Weeks 7 through 10.

FPP does not cover tree-based methods or regularization. For Lectures 4 through 6 we use *An Introduction to Statistical Learning with Applications in Python* (**ISLP**), a free PDF at [https://www.statlearning.com/](https://www.statlearning.com/). Chapter 8 covers decision trees, bagging, random forests, and boosting, and Chapter 6 covers regularization.

FPP and ISLP do not cover the Bayesian methods we use. For Lectures 10 and 11 we use *Bayesian Modeling and Computation in Python* (**BMCP**), by Martin, Kumar, and Lao, at [https://bayesiancomputationbook.com/](https://bayesiancomputationbook.com/). Its examples use PyMC and ArviZ, the same packages we use. BMCP is mathematically heavier than FPP in places, and **you are not responsible for the derivations**. Read the assigned sections for the ideas and the code.

Two more free resources are useful for Lectures 3 through 5:
- XGBoost, "Introduction to Boosted Trees," at [https://xgboost.readthedocs.io/en/stable/tutorials/model.html](https://xgboost.readthedocs.io/en/stable/tutorials/model.html). It derives the split-gain formula we cover in Lecture 5.
- Molnar, *Interpretable Machine Learning*, at [https://christophm.github.io/interpretable-ml-book/](https://christophm.github.io/interpretable-ml-book/). See Ch. 9 (decision trees), Ch. 19 (partial dependence), and Ch. 23 (permutation feature importance).

## Software
You need Python **3.12, 3.13, or 3.14** and these packages. Python 3.15 does not work yet.

```
jupyter, pandas, numpy, matplotlib, statsmodels, prophet, pygam,
scikit-learn, xgboost, torch, pymc, arviz
```

The Getting Started assignment, due at the end of Week 1, takes you through the setup. Follow the [setup guide](https://www.luozijun.com/forecasting-course/files/setup-guide.html). It covers Python, Quarto, and an editor (VS Code or Positron, both fine), and explains what a `.qmd` file is. If something will not install, render, or run, go to [Troubleshooting](https://www.luozijun.com/forecasting-course/files/troubleshooting.html) before emailing me.

- `jupyter` is not optional. Quarto runs your Python through it, so `quarto render` fails without it.
- On a Mac, run `brew install libomp` once before Week 5. Without it `import xgboost` fails.
- A Mac with an Intel chip cannot run current versions of PyTorch, which we use in Weeks 7 through 10. If you have one, tell me before Week 7 and we will find you another way to run it.
- Google Colab will not work for this course, because it cannot open `.qmd` files.

The package versions on your computer will be newer than the ones the course materials were made with, and some of your numbers will differ from the lectures and labs, most of all in the neural network and Bayesian weeks. The setup guide lists both sets of versions.

## Course Materials
Course website: <https://www.luozijun.com/forecasting-course/>

The slides, labs, and homework are on the course website, organized by week. The recordings, due dates, and submissions are on Canvas. The lecture numbers match the website, so you will see two lectures there, Lecture 11 Part 1 and Lecture 12, that are not part of this term.

Slides are published as interactive HTML, not PDF, because HTML works better with assistive technology. If you want a printable copy, use your browser's Print to PDF.

The files you run, including the labs, the homework, and the data, are in the course's working folder, the [forecasting-env repository](https://github.com/DataHurdler/forecasting-env). Clone it or download the ZIP in Week 1.

The course runs on one main dataset, weekly and daily Walmart sales, with others introduced where that one cannot demonstrate something. The [datasets guide](https://www.luozijun.com/forecasting-course/files/datasets.html) explains each one. Read it before Homework 1.

## How to Be Successful in this Course
- Read this syllabus
- Watch every lecture, and stop to answer the questions in it
- Do the lab before you start the homework
- Complete all the assignments
- Ask questions
- *DON'T* wait until Sunday to start the homework

## Academic Integrity and Behavior
All students are required to adhere to the highest standards of academic integrity and behavior and must satisfy the [**UNO Academic Integrity Policy**](https://www.unomaha.edu/campus-policies/academic-integrity.php) and [**Student Code of Conduct**](http://www.unomaha.edu/student-life/student-conduct-and-community-standards/policies/code-of-conduct.php).
It is the student's responsibility to read, understand and abide by these policies.

Beyond the AI tools described in the next section:
- Do not share code or written responses with other students.
- Do not submit another student's work as your own.
- Citations are required for any external sources used in written sections.

## AI Use Policy
This is the policy for the whole course. Each homework also states its own AI rules, which may differ from one homework to the next. If a homework's rules differ from this page, follow the homework. The final project has its own AI requirement, which I will post with the project guidelines.

### The Assistant You Use
Use **ChatGPT, signed in with your UNO account**. It is required, and it is the only AI assistant allowed. It cannot see the files on your computer, so you will run its code yourself and paste back the output or the error.

UNO accounts for ChatGPT are not automatic. Until you have yours, use a free personal ChatGPT account. This applies to every homework, even where the homework's own rules mention only the UNO account.

### What It May Do, and What You Must Do
ChatGPT may write code, explain output, and explain errors. It may also check an answer you wrote, as long as you paste your own version into the chat first.

You must write every interpretation, recommendation, and reflection yourself, in your own words. These answers are half of every homework grade. You are also responsible for the code: what is graded is your understanding of the output on your own computer.

### Your Chat Is Your Prompt Log
Keep one chat for each homework, and begin it with the opening prompt the homework gives you. Put the chat's share link at the top of your `.qmd`. Share the chat when you finish. If you add to it later, update the link. Do not delete the chat before the term's grades are final.

### Prompt Budget
Each homework has a prompt budget, so that you decide what is worth asking. Start each new request with its number, such as "Prompt 3 of 4." The opening prompt does not count, and neither does pasting back output or an error. The opening prompt asks ChatGPT to tell you when you have one prompt left, but it can miscount, so keep your own count.

### Penalties
- An answer written by AI, or AI use that your chat does not show, earns zero on Interpretation of Results, Reasoning & Diagnosis, and Appropriate Use of AI & Submission. That is 30 of the 50 points for that homework. This applies from the first homework.
- If you go over the prompt budget, I may deduct up to all five of the points for Appropriate Use of AI & Submission.

## Course Evaluation
A tentative weekly schedule is at the end of this syllabus.

### Points and Letter Grades
| Component | Points | Share |
|---|---|---|
| Homework (12 assignments, 50 points each) | 600 | 75% |
| Final project | 200 | 25% |
| **Total** | **800** | |

The Week 0 bonus problems can add up to 20 points on top of these.

Your letter grade will be assigned as follows:
- A: 720 points or higher
- B: 640-719 points
- C: 560-639 points
- D: 480-559 points
- F: 479 points or less

### Deadlines
All work is submitted on Canvas and is due at 11:59 p.m. Central Time on the date shown. The Canvas timestamp is the submission time.
Exceptions for any assignment should be communicated at least 24 hours ahead of the due time, unless it is an emergency situation.
No late homework is otherwise accepted.

### Homework
| Homework | Covers | Due |
|---|---|---|
| Getting Started | Setup, first plot, and the AI rules | January 17 |
| Homework 1, Part 1 | Lecture 1 | January 24 |
| Homework 1, Part 2 | Lecture 2 | January 31 |
| Homework 2 | Lecture 3 | February 7 |
| Homework 3, Part 1 | Lecture 4 | February 14 |
| Homework 3, Part 2 | Lecture 5 | February 21 |
| Homework 4 | Lecture 6 | February 28 |
| Homework 5, Part 1 | Lectures 7 and 8 | March 14 |
| Homework 5, Part 2 | Lecture 9, Parts 1 and 2 | April 4 |
| Homework 5, Part 3 | Lectures 7 through 9 | April 11 |
| Homework 6, Part 1 | Lecture 10 | April 18 |
| Homework 6, Part 2 | Lecture 11, Part 2 | April 25 |

Where a homework uses a single sales series, I will assign you your own store and product category. Your numbers will not match a classmate's.

### How to Submit Homework
Work in the forecasting-env folder, with one folder for each homework, named as the homework tells you. Run `git pull` when I announce a correction. You cannot push to the repository, because it is mine. If you keep your work in a GitHub repository of your own, make it private.

Upload these files to the Canvas assignment, one by one or as a single `.zip`:

| File | What it is |
|---|---|
| `HWxx.qmd` | The homework document, with your code, your written answers, and the link to your chat at the top |
| `HWxx.html` | The rendered output, which holds all of your code, output, and figures in one file |
| `REPORT.md` | A short business recommendation, only where the homework asks for one |

Before you upload, restart and render the whole document. If it does not render from a clean restart, it is not a complete submission. Then run `python scripts/check_my_submission.py`, which tells you if anything is missing.

### Final Project
The final project is completed in **groups of no more than 3 students** and is worth 200 points.

| Deliverable | Due | Points |
|---|---|---|
| Project proposal, 1 to 2 pages: business question, dataset, planned methods, and preliminary EDA | Sunday, March 7 | 50 |
| Recorded presentation, 10 to 12 minutes | Tuesday, May 4 | 50 |
| Final report | Friday, May 7 | 100 |

Tell me who is in your group by Sunday, February 7. There are no points for this. If you do not have a group by then, I will help you find one.

Every member speaks in the recorded presentation. After the recordings are posted, questions and answers continue in writing on the Canvas discussion board through Thursday, May 6.

You have three options for the dataset, and all of them are fully acceptable:

1. Bring your own. It must be a time series or convertible to one, have at least 100 time periods, and support a clear, specific business forecasting question, such as "forecast weekly demand for SKU X to support inventory decisions," not "predict a number."
2. Use the online store: 454 weeks of sales from a small online retailer that is still trading. The file is already in the forecasting-env repository.
3. Use Favorita: daily sales for a large Ecuadorian grocery chain, 2013 to 2017. It needs a Kaggle account and a 4.6 GB download.

The [datasets guide](https://www.luozijun.com/forecasting-course/files/datasets.html) describes the online store and Favorita. You may not use the Walmart panel exactly as the homework uses it.

The final report must:
1. Fit at least **three forecasting methods**, drawn from at least **two** of the four parts of this course, plus a **benchmark**. The four parts are:

   | Part | Lectures | Examples |
   |---|---|---|
   | Classical time series | 1-3 | ETS, ARIMA, VAR, Prophet, pyGAM |
   | Trees and regularization | 4-6 | Random forest, XGBoost, LASSO, Elastic Net |
   | Deep learning | 7-9 | FFN, 1D CNN, RNN, LSTM, Transformer |
   | Bayesian | 10-11 | Bayesian forecast with an interval, hierarchical model |

   The benchmark does not count toward the three, and it is not optional. Use seasonal naive, or another one-line rule that suits your series, and report it alongside every model. Three methods from one part, such as XGBoost, random forest, and LASSO, do not satisfy this requirement.
2. Use **walk-forward cross-validation** for all model comparisons
3. Include a **business recommendation section** written for a non-technical decision-maker: actionable, jargon-free, and grounded in your results
4. Include a **methods reflection** explaining which model performed best and connecting that result to characteristics of your specific dataset

Submit the report on Canvas as a rendered Quarto file (`.qmd` and `.html`) with all code, output, and written analysis in one document.
There is no page limit, but conciseness is valued: a well-organized 15 to 20 page report is better than a disorganized 40-page one.
The grading rubric is on Canvas. Read it before writing the proposal.

## A Note on Difficulty and Pacing
This course covers a wide range of methods, from classical statistics to deep learning to Bayesian inference.
Some weeks will be more familiar to you than others depending on your background.
Work with each other so you can complement each other.

The methods build on each other. Falling behind in one week makes the next harder.
Week 11 has no new lecture, so you can catch up after the neural network weeks.
Use office hours early and often.

## Important Dates
See the [UNO Academic Calendar](https://www.unomaha.edu/registrar/academic-calendar.php) for all important dates.

## Accessibility Services Center Statement
Reasonable accommodations are provided for students who are registered with Accessibility Services Center (ASC) and make their requests sufficiently in advance.
For more information, please contact ASC (Location: HK 104, Phone: 402.554.2872, Email: [unoaccessibility@unomaha.edu](mailto:unoaccessibility@unomaha.edu))

## Book Nook
I love to read. Here are two books I have enjoyed reading:
- _When: The Scientific Secrets of Perfect Timing_ by Daniel Pink
- _Range: Why Generalists Triumph in a Specialized World_ by David Epstein

## Disclaimer
While this document is designed to be as accurate as possible, learning is a dynamic process and I reserve the right to change some details.
For example, if the class has trouble understanding a specific topic, I might take some extra time and go into more detail about it, which may result in cutting down time from other topics.

## Weekly Schedule

Each week opens on the Monday shown. Work is due at 11:59 p.m. Central Time on the date shown. "FPP" means either edition.

**Week 0 (optional) · opens January 11** · Simple Regression and Hypothesis Testing  
*Due:* bonus problems, Sunday, January 31

**Week 1 · January 11** · Lecture 1: Introduction, Exponential Smoothing & Forecast Evaluation  
*Reading:* FPP Ch. 1, Ch. 2, §5.1–5.10, Ch. 8  
*Due:* Getting Started, Sunday, January 17

**Week 2 · January 18** · Lecture 2: ARIMA, VAR & Multivariate Models  
*Reading:* FPP Ch. 9, §10.1–10.3, §10.6, §12.3  
*Due:* Homework 1 Part 1, Sunday, January 24

**Week 3 · January 25** · Lecture 3: Generalized Additive Models  
*Reading:* FPP §7.4, §7.7, §12.1–12.2  
*Due:* Homework 1 Part 2, Sunday, January 31

**Week 4 · February 1** · Lecture 4: Decision Trees  
*Reading:* ISLP §8.1  
*Due:* Homework 2, and the names in your project group, Sunday, February 7

**Week 5 · February 8** · Lecture 5: Tree Ensembles (Random Forests & Boosted Trees)  
*Reading:* ISLP §8.2; XGBoost "Introduction to Boosted Trees"; FPP-Py §12.4 or FPP3 §12.5 for the idea of bagging  
*Due:* Homework 3 Part 1, Sunday, February 14

**Week 6 · February 15** · Lecture 6: Regularization & Model Selection  
*Reading:* ISLP Ch. 6; FPP §7.5  
*Due:* Homework 3 Part 2, Sunday, February 21

**Week 7 · February 22** · Lecture 7: Introduction to Neural Networks  
*Reading:* FPP-Py §14.1–14.2, §14.4–14.5, §14.7  
*Due:* Homework 4, Sunday, February 28

**Week 8 · March 1** · Lecture 8: CNN Architectures  
*Reading:* FPP-Py §14.3  
*Due:* final project proposal, Sunday, March 7

**Week 9 · March 8** · Lecture 9 Part 1: RNNs and LSTMs  
*Reading:* FPP-Py §14.3, §14.6  
*Due:* Homework 5 Part 1, Sunday, March 14

**Spring Break · March 14 to 21** · no new material

**Week 10 · March 22** · Lecture 9 Part 2: Transformers  
*Reading:* FPP-Py Ch. 15  
*Due:* nothing

**Week 11 · March 29** · Catch-up week, no new lecture  
*Due:* Homework 5 Part 2, Sunday, April 4

**Week 12 · April 5** · Lecture 10: Bayesian Statistics I, Foundations  
*Reading:* BMCP Ch. 1 (inference, priors, prior predictive checks) and Ch. 2 (MCMC diagnostics); FPP §5.5, §5.9  
*Due:* Homework 5 Part 3, Sunday, April 11

**Week 13 · April 12** · Lecture 11 Part 2: Bayesian Statistics II, Hierarchical Models  
*Reading:* BMCP §4.5–4.6 (pooling, multilevel and hierarchical models). FPP Ch. 11 is also called *hierarchical*, but it covers a different topic: making the forecasts of the parts add up to the total.  
*Due:* Homework 6 Part 1, Sunday, April 18

**Week 14 · April 19** · Project work week, no new lecture  
*Due:* Homework 6 Part 2, Sunday, April 25

**Week 15 · April 26** · Lecture 13: Synthesis  
*Reading:* FPP Ch. 13  
*Due:* nothing, so use the week to finish your project

**Week 16 · May 3** · Final Exam Week: project presentations and reports  
*Due:* recorded presentation, Tuesday, May 4; questions and answers, Thursday, May 6; final report, Friday, May 7
