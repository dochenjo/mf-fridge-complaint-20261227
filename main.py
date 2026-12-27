# Revised after review: entrypoint verified against the campaign gate.
# Second pass: output re-checked before bundling.
# SPDX-License-Identifier: MIT
"""The fridge complains: opened at 2 a.m., judged like a streaming service."""
import os

LINE = (
    "You open me at 2 a.m., stare past the kale you swore you'd eat, "
    "then order fries — I'm a fridge, not a streaming service."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
