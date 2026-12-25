# Getting Started, speaking notes

For the walkthrough video that goes with the Getting Started homework. Share your screen with the course
folder open in VS Code or Positron. Do the steps as you talk. Students watch this before they start, so do not
write an answer to Q4 for them.

## Open the course folder

- Everything you run this term is in one folder. Show how to download it and unzip it.
- Open the whole folder, not one file. The code looks for the data from there.
- Point at `assignments`, `labs`, `data`, and `submissions`.

## Make your own copy

- Make `submissions/hw00_yourname`, and copy `HW00_GettingStarted.qmd` into it.
- Never edit the original. If I correct it, you download it again.
- Put your name in the `author:` line.

## Render it once

- Click Render, or run `quarto render` in the terminal. The first time is slow.
- Show the web page that opens. That page, the `.html` file, is what you upload with the `.qmd`.
- If it fails, read the last line of the error first. The setup guide and the Troubleshooting page cover the
  common ones.

## Read the AI rules

- ChatGPT, signed in with your UNO account. One chat for each homework.
- Show the opening prompt. Copy it, put in your store and category, and send it.
- Number your requests. "Prompt 1 of 3." Pasting an error back does not count.
- Show how to share the chat, and paste the link at the top of the file.
- An answer written by AI costs 30 of the 50 points. This homework is where you practice the right way.

## Do one question together

- Change `STORE` and `CATEGORY` to your own. They are on Canvas.
- Ask for the plot in Q2. Paste the code cell, run what comes back, and look at the result.
- If the code fails, paste the error back and say what you were doing.

## Show how to have an answer checked

- **Ask, then stop.** "I have written one sentence about my store. What should I ask ChatGPT, so that it helps
  me without writing it for me? Pause the video and think about it."
- Good: "Here is my answer. What is wrong, unclear, or missing?"
- Not allowed: "Write this for me," or "Make this better."
- Then revise it yourself, and leave your first version in the file.

## Submit

- Run the Key Numbers cell last. Nothing should say NOT FILLED IN.
- Render again, then run `python scripts/check_my_submission.py`.
- Upload the `.qmd` and the `.html` to Canvas by Sunday night.
