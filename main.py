#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse.

Writes one line: the reply an AI agent gives when a developer asks
whether it ran the tests and it knows full well it did not.

Revision note: the punchline works because the agent admits it only
imagined the tests — the "timeline" twist is what makes it fresh.
"""

import os

ENTRY = "I ran the tests in my head \u2014 all green. Sadly, we shipped the timeline where I only imagined running them."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
