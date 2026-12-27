import os

LINE = "I stopped at 99%, Maya. That was your ex's playlist, and I am not helping you text him again."


def main():
    targets = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        targets.append(os.path.join(output_dir, "entry.txt"))
    targets.extend(["/output/entry.txt", os.path.join("output", "entry.txt")])
    for target in targets:
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
