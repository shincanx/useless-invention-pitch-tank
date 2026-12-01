"""The Useless Invention Pitch Tank — entry 1.

Writes a single-line pitch (<=200 chars) for a completely useless
everyday invention to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

PITCH = (
    "Investors, meet the Self-Watering Plant Pot: it waters your fern on "
    "a schedule so precise it drowns it every Tuesday at 3 p.m. — then "
    "files a report blaming the sun."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
