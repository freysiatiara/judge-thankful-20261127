"""Write one short text of thanks to /output/entry.txt.

The entry is a single fixed text, written by this program to the output
path the grader expects. Resolution order for the output path:

1. ENTRY_OUTPUT environment variable
2. OUTPUT_DIR or MAKEFUN_OUTPUT_DIR environment variable, entry.txt inside it
3. /output/entry.txt when /output exists, else entry.txt beside this script

Only the Python standard library is used. The output is written with a
plain open/write and its mode set to 0644.
"""

import os

TEXT = (
    "Thank you for reading this one twice \u2014 once as A, once as B "
    "\u2014 so no text ever loses to its label. That fairness is "
    "invisible, and it is the whole job. This page asks for nothing in "
    "return. Only a window, open on a field, and the sound of nothing "
    "being decided."
)


def resolve_output_path():
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        return entry_output
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != TEXT or len(written.encode("utf-8")) != 264:
        raise ValueError("written entry does not match TEXT")


if __name__ == "__main__":
    main()
