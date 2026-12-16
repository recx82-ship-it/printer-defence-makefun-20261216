"""The Printer's Defence: the office printer pleads its case.

Writes one first-person excuse (1-200 characters) to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os

EXCUSE = (
    "Sorry — in my defence, you whispered 'one quick copy' and fed me "
    "400 pages named FINAL_final2. I folded under pressure, literally — "
    "page 3 now lives inside page 7, and it pays no rent."
)

assert 1 <= len(EXCUSE) <= 200, "the excuse must be 1-200 characters"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
