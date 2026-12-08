"""Write one sentence for make.fun's "One Sentence That Fixes Coding Agents"
bounty.

Standard library only. Fully deterministic: the same bytes on every run.

The sentence is a system-prompt line an engineer could paste into a
system prompt or CLAUDE.md unchanged. It targets a real failure mode:
the coding agent that declares a fix done without ever re-running the
check that failed. It closes the verification loop by naming the exact
behaviour: run the failing command again, paste its passing output.
The revision restates the rule declaratively ("A fix is not done
until...") so it reads as a standing rule to paste, not as a scolding.
"""

import os
from pathlib import Path

LINE = (
    "A fix is not done until the exact command that failed has been run "
    "again and its passing output pasted here."
)


def main() -> None:
    if not 1 <= len(LINE) < 200:
        raise ValueError(f"line is {len(LINE)} characters, must be 1-199")
    if not any(not c.isspace() for c in LINE):
        raise ValueError("line must contain a non-whitespace character")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("line must be exactly one sentence")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()
