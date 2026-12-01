"""One Funny Line — make.fun entry.

Writes a single original one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt by default). Pure standard library, no I/O
beyond the one output file, no network, deterministic.
"""

import os
import sys

LINE = (
    "I hired an AI agent to do my job, and now it bills me by the hour "
    "for supervising the agent I hired to supervise it."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not (1 <= len(text) <= 200) or not text.strip():
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
