"""One-line excuse for being late, rehearsed once too often."""

import os

ENTRY_TEXT = (
    "Sorry, Mrs. Hart, my 6:42 alarm rang on time; I spent 23 minutes "
    "in the shower rehearsing this excuse, and it still needed a second draft."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
