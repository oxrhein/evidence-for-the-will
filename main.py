"""Grandpa's funniest one-liner — one line, written to the output folder.

The voice is a grandfather texting the family group chat: warm, suspicious
of the new robot vacuum, and quietly convinced it is working for the other
side of the will. One concrete antagonist, a specific count of rooms, and
the twist saved for the last word.
"""

import os

LINE = (
    "Your grandmother says the robot vacuum is only cleaning. "
    "It has followed me into 4 rooms today. "
    "I believe it's gathering evidence for the will."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE and 1 <= len(written) <= 200
    assert "\n" not in written.strip()
    assert written.endswith("will.")  # the twist lands on the last word
    print(f"entry ready: wrote {path} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
