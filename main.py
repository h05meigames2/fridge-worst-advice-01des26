"""Fridge's Worst Advice — make.fun entry.

The joke's angle: the fridge plays diet coach and "helps" by storing the
cake where the calories supposedly cannot reach it — on the top shelf.
The absurd logic (calories climbing) is the twist, delivered deadpan as
confident household physics by an appliance that genuinely believes it is
being helpful.
"""

import os

LINE = "Put the cake on the top shelf — calories can't climb that high. It's physics."

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate is 1-280"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
