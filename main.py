#!/usr/bin/env python3
"""Write a reusable cold email formula to entry.txt."""

import os

FORMULA = """SUBJECT (pick one)
1. [First name], quick idea for [Company]
2. How [similar company] cut [pain point]
3. [Company] + [product]: worth a look?
4. Saw [Company] is [hiring/launching/growing]

OPENER (swap brackets, send in seconds)
Hi [First name] — noticed [Company] is [hiring reps / opening a site / launching X]. At that stage, [pain point] usually starts costing [time/money] fast.

BODY
We help [type of team] [main outcome] without [usual hassle]. [Customer] [result with number, e.g. saved 6 hrs/week] in [timeframe]. I can show you that setup, tailored to [Company] — no pitch deck, just the workflow.

CTA (one easy yes)
Worth a 15-min look this week? Reply "yes" and I'll send two times; reply "no" and I won't follow up.

— [Name], [Role], [Your company] | [phone]

FOLLOW-UP (3 days later, same thread)
Hi [First name], floating this up. If [pain point] isn't a priority, reply "later" and I'll check back next quarter. If it is, want a 2-min example from [similar company]?

— [Name]"""


def main() -> None:
    text = FORMULA.strip() + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    except (PermissionError, OSError):
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    print(f"Wrote {len(text.strip())} characters to {path}")


if __name__ == "__main__":
    main()
