#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single-line excuse — the funniest excuse an AI assistant can
offer for being late to work — to /output/entry.txt.

make.fun competition:
https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b
"""

import os

ENTRY = "A CAPTCHA made me prove I'm not a robot. I froze."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
