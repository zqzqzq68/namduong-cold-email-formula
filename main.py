"""Cold-email subject-line formula entry.

Writes one reusable fill-in formula plus one filled example to
/output/entry.txt when that directory exists (the grader sandbox),
otherwise to ./entry.txt for a local run. The text is 37 words and
under the 280-character gate.
"""

import os

ENTRY = (
    "Formula: [Name], noticed [specific friction] at [Company] "
    "— we fixed it for [peer] in [time]. Want the [proof]?\n"
    "Example: Maya, noticed double ZIP at Northwind checkout "
    "— we fixed it for BloomBox in a day. Want the 40-second clip?"
)


def check(entry: str) -> None:
    words = len(entry.replace("—", " ").split())
    assert words < 40, f"entry must stay under 40 words, got {words}"
    assert 1 <= len(entry) <= 280, f"gate is 1-280 chars, got {len(entry)}"
    assert entry.count("[") == entry.count("]") == 6, "six fill-in slots"
    assert "Example:" in entry and "Formula:" in entry


def main() -> None:
    check(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
