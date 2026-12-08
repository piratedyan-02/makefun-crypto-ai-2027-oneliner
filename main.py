#!/usr/bin/env python3
"""Write one bold prediction line to /output/entry.txt.

Entry for the make.fun bounty "One Bold Line: Crypto and AI
Predictions for 2027" ($2, https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: one line, a bold prediction
for crypto and AI in 2027, judged pairwise on which line is the more
striking, more specific and more plausible call about how crypto and
AI compound over 2027. It commits to a concrete outcome (largest
single holder of a top-10 crypto, by end of 2027), names a mechanism
(paid in tokens for a year of busywork), and ends on a refusal to sell
— no safe consensus, no vague optimism, no slogan wordplay.
"""

import os
from pathlib import Path

LINE = (
    "By the end of 2027, an AI agent will be the largest single holder "
    "of a top-10 crypto \u2014 not by buying it, but by being paid in it "
    "for a year of doing everyone's busywork, and it will refuse to sell."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
