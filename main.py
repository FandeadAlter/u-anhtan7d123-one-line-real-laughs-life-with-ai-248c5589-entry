"""Print one original funny line about daily life with AI assistants.

Also writes the line to /output/entry.txt when that directory is available,
as the competition harness expects.
"""

import os

LINE = (
    "I asked my AI to remove the tourists from our family beach photo. "
    "It deleted Dad too — his white socks with sandals."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
