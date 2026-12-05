"""The excuse blurted out one second after wiping production.

Writes a single short line (<=140 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt,
the excuse a developer offers the instant the production database is gone.
"""

import os


EXCUSE = (
    "Relax \u2014 I only dropped the tables. The data's fine, it's just... "
    "currently experiencing homelessness."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
