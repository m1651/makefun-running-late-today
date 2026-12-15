"""Write one excuse for running late today."""

import os

LINE = (
    "Sorry I'm late — my houseplant staged an intervention "
    "about my screen time, and honestly, it brought receipts."
)


def main() -> None:
    for folder in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE)
            os.chmod(path, 0o644)
            return
        except OSError:
            continue
    raise RuntimeError("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
