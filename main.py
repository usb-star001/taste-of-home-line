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


def check_line(line: str) -> None:
    """Hold the line to the competition gate before writing it.

    The gate accepts UTF-8 text of 1 to 200 characters that is not only
    white space; this entry also keeps the line to a single line so the
    judge reads exactly one home recipe line.
    """
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, outside 1-200")
    if not line.strip():
        raise ValueError("line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line is not a single line")


def main() -> None:
    check_line(LINE)
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
    except OSError:
        output_path = "entry.txt"
    # Write via a sibling temp file and rename, so entry.txt is never
    # left truncated if the run is interrupted mid-write.
    temp_path = output_path + ".tmp"
    with open(temp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.replace(temp_path, output_path)
    print(LINE)


if __name__ == "__main__":
    main()
