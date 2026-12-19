"""If Your Code Could Talk Back — make.fun entry.

Writes one G-rated sentence, in the voice of a codebase finally
speaking up to its developer, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
"""

import os

ENTRY = (
    "I am not fragile — I run your checkout on a TODO from 2018, a "
    "function named doNotTouch2, and pure spite, while you call me "
    "'legacy' in meetings."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
