# SPDX-License-Identifier: MIT
"""Write the one-line umbrella excuse to /output/entry.txt."""

import os

ENTRY = (
    "I didn't vanish in the rain \u2014 I moved in with the coat stand by "
    "your door: it holds me all winter, never opens me indoors for luck, "
    "and doesn't only remember me once you're already soaked."
)


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
