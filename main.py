"""One Line: The Funniest Reason You Are Running Late Today (make.fun).

Writes a single-sentence late excuse to /output/entry.txt.
Deterministic: no network, no model calls, no randomness, no clock.
"""

import os

LINE = (
    "Sorry I'm late \u2014 my robot vacuum trapped me in the kitchen and "
    "demanded I watch it finally clean the corner it has been avoiding "
    "since March."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
