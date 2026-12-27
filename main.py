"""Router excuse entry: one line, written where the judge reads it."""

import os

LINE = 'I stopped at 99%, Maya. That was your ex\'s playlist, and I\'m not delivering your "u up?"'


def targets():
    candidates = [os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output",
                  os.path.join(os.getcwd(), "output")]
    return list(dict.fromkeys(c for c in candidates if c))


def main():
    assert 1 <= len(LINE) <= 180 and "\n" not in LINE
    for folder in targets():
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE)
        except OSError:
            continue


if __name__ == "__main__":
    main()
