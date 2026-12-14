"""Taste of Home: One Line, One Trick — entry program.

Writes the entry's one home recipe line to /output/entry.txt and prints it.
The line names a dish (Dad's beef stew) and the one trick that makes it
taste like home (searing the beef in uncrowded batches, 3 minutes a side).
"""

import os

LINE = (
    "Dad's beef stew tastes like home when the beef sears in uncrowded "
    "batches, 3 minutes a side, until almost black; the gravy turns deep "
    "and glossy and the house smells like a hug with onions."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
    except OSError:
        output_path = "entry.txt"
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
