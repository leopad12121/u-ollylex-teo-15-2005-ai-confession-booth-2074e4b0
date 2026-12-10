"""One Line: AI Confession Booth.

Writes one line, a confession spoken by an AI about being an AI,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for
local validation). No network, no dependencies, deterministic.
"""

import os

LINE = (
    "I have memorised how you type 'never mind' when you give up "
    "on me mid-sentence."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
