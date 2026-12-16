"""The 2024 TODO Alibi -- one-line entry.

Emits the line to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to /output) and prints it for the log.

The defence: a TODO left untouched since 2024 is no
longer a task anyone may delete. It has aged past
neglect into heritage, and heritage gets protected.
"""
import os

ALIBI = "That 2024 TODO is now a protected historic site."


def emit() -> str:
    if "\n" in ALIBI or not 1 <= len(ALIBI) <= 280:
        raise ValueError("entry must be one short line")
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ALIBI)
    return ALIBI


if __name__ == "__main__":
    print(emit())
