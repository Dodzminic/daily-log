"""Appends one entry to journal/YYYY-MM.md with a rotating coding tip."""
import os
from datetime import datetime, timezone, timedelta

PH = timezone(timedelta(hours=8))  # Philippine time
now = datetime.now(PH)

TIPS = [
    "Write the test first; it clarifies what 'done' means.",
    "Name things for what they do, not how they do it.",
    "Commit small and often; big commits hide bugs.",
    "Read error messages from the top. They usually tell you the answer.",
    "A function should do one thing well.",
    "Use git status before every commit.",
    "Delete dead code; version control remembers it.",
    "Make it work, make it right, then make it fast.",
    "Comments explain why, code explains what.",
    "Rubber-duck debugging works. Explain the bug out loud.",
    "Avoid premature optimization; measure first.",
    "Keep functions short enough to fit on one screen.",
    "Learn your editor's shortcuts; they compound.",
    "Prefer composition over inheritance.",
    "Handle the error case first, then the happy path.",
    "Use meaningful commit messages: say what and why.",
    "Pin your dependency versions.",
    "Never trust user input. Validate everything.",
    "Practice one small algorithm problem a day.",
    "Read other people's code. It's the fastest way to level up.",
    "Use .gitignore early so secrets never get committed.",
    "Automate anything you do more than three times.",
    "Prefer clear code over clever code.",
    "Logs are your time machine; log useful things.",
    "Refactor in small steps, running tests each time.",
    "Learn SQL; it outlives most frameworks.",
    "Write a README as if you'll forget everything in a month.",
    "Take breaks. Bugs often solve themselves after a walk.",
    "Use type hints or TypeScript; future you says thanks.",
    "Review your own pull request before asking others.",
    "Learn the command line; it's a superpower.",
]

os.makedirs("journal", exist_ok=True)
path = f"journal/{now:%Y-%m}.md"

if not os.path.exists(path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"# Log for {now:%B %Y}\n\n")

# Count existing entries to number them and rotate tips
with open(path, "r", encoding="utf-8") as f:
    count = sum(1 for line in f if line.startswith("- "))

tip = TIPS[(now.timetuple().tm_yday + count) % len(TIPS)]

with open(path, "a", encoding="utf-8") as f:
    f.write(f"- **{now:%Y-%m-%d %H:%M}** (#{count + 1}): {tip}\n")

print(f"Added entry #{count + 1} to {path}")
