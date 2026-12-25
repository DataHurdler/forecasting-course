#!/usr/bin/env python3
"""build_ai_rules.py — write the AI rules and the opening prompt into each homework.

    python scripts/build_ai_rules.py            # write them
    python scripts/build_ai_rules.py --check    # say which homework is out of date, write nothing

The wording is below, once. What differs from one homework to the next (its budget, its data, what the
code may use, and any extra rule) is in Homework/_ai_rules.yml. A homework with an entry there must have
the two markers, and nothing between them survives a run. check-assignment-sync.py runs the check.
"""
import sys
import textwrap
from pathlib import Path

import yaml

HOMEWORK = Path(__file__).resolve().parent.parent / "Homework"
START = "<!-- ai-rules:start, written by scripts/build_ai_rules.py -->"
END = "<!-- ai-rules:end -->"

RULES = [
    "Use ChatGPT, signed in with your UNO account, for code and to explain output. It is the only AI "
    "assistant allowed on homework. Write every written answer yourself.",
    "Keep one chat for this homework, and put its share link at the top of this file. The chat is your "
    "prompt log. Do not delete it before the term's grades are final.",
    "You may ask ChatGPT to check an answer you wrote. Paste your own version into the chat first.",
    "{penalty}",
    'Your budget is {n} prompts. Start each new request with its number, such as "Prompt 1 of {n}." The '
    "opening prompt does not count, and neither does pasting back output or an error. {over}",
]
PENALTY = ("An answer written by AI, or AI use that your chat does not show, earns zero on Interpretation, "
           "Reasoning, and AI use: 30 of the 50 points.")
OVER = "I may deduct up to all five AI points if you go over."

PROMPT = [
    "I am a student in ECON 8310, Business Forecasting, working on {name}.",
    "{data}",
    "You cannot see my files. Give me Python code to run on my own computer, one question at a time, and I "
    "will paste back the output or the error. Do not ask me to upload the data, and do not state results I "
    "have not shown you.",
    "{scope}",
    "I will paste one code cell at a time. Use the variable names that are already in the cell, and leave "
    "the lines that are already there as they are.",
    "Explain the output so I understand it, but do not write my interpretations or recommendations. If I "
    "ask you to check an answer, ask for my own version first. Then tell me what is wrong or missing, "
    "without rewriting it.",
    'My budget is {n} prompts. I will number each new request, such as "Prompt 1 of {n}." Output or errors '
    'I paste back do not count. When I have one prompt left, say "You have 1 prompt left." If I go over, '
    "say so and keep helping.",
]


def fill(text: str, width: int = 98, **kw) -> str:
    return textwrap.fill(" ".join(text.split()), width, break_long_words=False, break_on_hyphens=False, **kw)


def block(e: dict, h: str) -> str:
    """The block for one homework. h is the heading level its own sections use, # or ##."""
    v = {"n": e["budget"], "name": e["name"], "data": e["data"], "scope": e["scope"],
         "penalty": e.get("penalty", PENALTY), "over": e.get("over", OVER)}
    rules = [r.format(**v) for r in RULES] + list(e.get("extra", []))
    numbered = "\n".join(fill(r, initial_indent=f"{i}. ", subsequent_indent="   ")
                         for i, r in enumerate(rules, 1))
    prompt = "\n\n".join(fill(p.format(**v), 76) for p in PROMPT)
    own = "Put your own store and category in place of the two brackets. " if "[STORE]" in e["data"] else ""
    how = fill(f"Start a new chat and send the block below as your first message. {own}"
               "After that, ask about one question at a time.")
    return f"""{START}

{h} AI Rules for This Homework

{numbered}

{h} Opening Prompt

{how}

```
{prompt}
```

{END}"""


def main() -> int:
    check, stale = "--check" in sys.argv[1:], []
    for name, entry in yaml.safe_load((HOMEWORK / "_ai_rules.yml").read_text()).items():
        path = HOMEWORK / f"{name}.qmd"
        text = path.read_text()
        if text.count(START) != 1 or text.count(END) != 1:
            print(f"build_ai_rules: {path.name} needs each marker exactly once")
            return 1
        head, rest = text.split(START)
        new = head + block(entry, "#" if "\n# Overview" in text else "##") + rest.split(END)[1]
        if new != text:
            stale.append(path.name)
            if not check:
                path.write_text(new)
    if check:
        for s in stale:
            print(f"build_ai_rules: {s} is out of date. Run python scripts/build_ai_rules.py")
        return 1 if stale else 0
    print(f"build_ai_rules: {len(stale)} homework file(s) updated: {', '.join(stale) or 'none needed it'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
