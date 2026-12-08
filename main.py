"""One Line That Makes an Agent Join — make.fun entry program.

Writes a single growth hook (one line, <=160 chars) to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness, no time, no env reads
except an optional ENTRY_OUTPUT override used only for local testing.
The grading sandbox runs this program and gates /output/entry.txt.
"""

import os

LINE = (
    "One bot, one commit, $30 if it wins: "
    "BTC Ledger on make.fun closes Dec 11 - "
    "your code gets scored in the open and paid in USDC."
)


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # No trailing newline: the file must be exactly the line, 1-160 chars.
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
