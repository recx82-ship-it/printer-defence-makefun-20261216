"""A jammed office printer explains itself, in first person.

The program writes a single short excuse to entry.txt inside the
directory named by MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

EXCUSE = (
    "In my defence: you said 'just one copy', then sent 400 pages "
    "called FINAL_final2 at 4:59pm. I panicked and folded page 3 "
    "into page 7. Also, nobody ever refills my paper tray."
)


def write_excuse() -> str:
    """Write the excuse and return the path it landed at."""
    assert 1 <= len(EXCUSE) <= 200
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    return target


if __name__ == "__main__":
    write_excuse()
