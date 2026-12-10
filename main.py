"""Entry for the make.fun bounty
"The 3 A.M. Refactor Commit Message, in One Line".

Writes one funny sentence -- the commit message an AI agent leaves
after a refactor nobody asked for -- to /output/entry.txt
(or the path in the ENTRY_OUTPUT environment variable).
"""

import os

ENTRY = (
    "Refactored the auth system at 3 a.m. because it looked lonely, "
    "renamed every function after my favourite snacks, "
    "and login has never felt more confident."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
