---
name: narration
description: Writes or revises the script a lecture or lab is spoken from, checks it against the course's narration style guide with the house-style-checker agent, and builds its PDF or video where the repo has a builder. Looks up the file naming, the style guide and the build scripts in the repo it runs in. Use when the owner asks for a recording or speaking script, when a deck or lab changed and its script must follow, or when a script is to be checked or turned into a video.
argument-hint: "[deck or lab name] [write | revise | check | build]"
allowed-tools: ["Read", "Grep", "Glob", "Write", "Edit", "Bash", "Agent", "Task"]
---

# Narration Script

This text is the same in every course repo that carries it. Nothing about a course is written
here: look it up, in Step 1, in the repo you are in.

## Where the owner's explicit go is required

Replacing an existing script wholesale, rather than editing it. Reading a style guide from a
sibling repo because this one has none. Any build: a video or a PDF is written outside this repo.
Every push.

## Step 1. Look up, and say what you found

| What | Where to look |
|---|---|
| Script folder, file naming, the name the course uses for a script | `CLAUDE.md`, Folder Structure; then the newest script in that folder |
| The narration style guide | `STYLE_GUIDE.md` in the script folder; else a path named under Writing in `CLAUDE.md` |
| The house writing rules | `CLAUDE.md`, Writing |
| The checker | `.claude/agents/house-style-checker.md` |
| A video builder | `scripts/make_lecture_video.py`; read its docstring for the command and its own environment |
| A PDF builder | a `build_narration_pdfs.py` here or in a sibling repo named under Sibling Repos in `CLAUDE.md`; read its docstring for which files it covers |
| The deck's compiled PDF and its page count | `Slides/<Deck>.pdf`; `grep -a 'Output written' Slides/<Deck>.log` prints the pages |

If the style guide is missing, stop: say so, and ask whether to read a sibling course's copy.
If the checker is missing, write the script, and report that the style check did not run.
Do not replace either with rules from memory.

## Step 2. Read before writing

The style guide, in full. The Writing section of `CLAUDE.md`. The deck's `.tex` (or the lab's
`.qmd`), and the numbers its figure generator recorded (`Figures/<Deck>/measured.json`, where it
exists). The newest finished script, for the header block and the layout, and the script the
style guide names as its model of the voice, if it names one.

## Step 3. Write or revise

1. Compile the deck first if its PDF is older than its `.tex`. A script has one section per PDF
   page.
2. Copy the header block's form from the newest script: the title line, the course line, the
   `Deck:` or `Lab:` line with the path and the page or step count, then "How to use this document".
3. One section per page: `# ▶ SLIDE n — Exact Frame Title`, where n is the PDF page. For a lab:
   `# ▶ STEP n — Title`, matching the lab's own headings. A `---` line between sections.
4. Content. Every number, claim and caveat matches the current slide and the code behind it. Add
   no number and no claim the deck does not have. If the slide and an older script disagree, the
   slide wins; if a number looks wrong, flag it and do not guess. The script carries the detail
   the slide no longer shows, so do not shorten for its own sake.
5. Voice. Apply every rule of the style guide as written there.
6. Revising: change only the spoken text. Keep every header, cue and timing table. When frames
   were added or removed, renumber the headers and every "slide n" reference in the text.

## Step 4. Check the structure

```bash
grep -c '^# ▶ SLIDE' <script>                      # must equal the PDF's page count
grep -a 'Output written' Slides/<Deck>.log         # the page count of the last compile
grep -n '^# ▶ SLIDE' <script>                      # read the titles against the PDF's pages
```

A lab script is checked the same way against the lab's step headings. If the repo has a video
builder, it refuses a script whose section count differs from the PDF's page count.

## Step 5. Check the style

1. Dispatch the `house-style-checker` agent on the one script: an `Agent` call in a fresh context,
   told the file's path and that it is narration.
2. Each finding is a candidate, not a verdict. Open the line, confirm the rule applies there,
   and check the proposed fix before using it.
3. Report every finding as fixed, refuted, held or open. After a large set of fixes, run the
   checker once more on the edited file.

## Step 6. Build, where a builder exists

Say what will be built and where it will be written, then wait for the owner's go.

- **Video.** Follow the builder's docstring exactly, including its separate environment. Build a
  preview of a few slides first, let the owner hear it, then build the whole deck. The output
  goes where the builder puts it, outside the repo; a video is never committed.
- **PDF.** Run a PDF builder only on the files its docstring says it covers.
- **No builder in this repo:** say so and stop. Do not write one unless asked.

## Step 7. Commit

A script travels with its deck: when a slide changed, its narration changes in the same commit,
one lecture per commit. Stage files by name. No push until the owner says "push".

## Report

The script's path and its section count against the PDF's pages. The checker's findings, each
with its outcome, or the plain statement that the check did not run. What was built and where,
or that nothing was. Anything on a slide that looked wrong while writing, as a question for the
owner.

## Not verified

- No script in either course repo compares header titles with frame titles; Step 4's third line
  is a read, not a gate.
- `Slides/<Deck>.log` is an untracked compile by-product. If it is absent, compile the deck.
