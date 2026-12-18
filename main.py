"""One Line: The Fridge at Midnight - a make.fun entry.

The whole program exists to deliver one sentence. It writes that
sentence to /output/entry.txt as UTF-8 (the gate accepts 1 to 280
characters), and if /output is not writable it falls back to an
output folder beside this file so a local run still works.
"""

from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
TARGETS = (Path("/output"), HERE / "output")

# The joke: a midnight fridge raid that turns into a silent standoff
# between the snacker and the leftovers he came for.
SENTENCE = (
    "I open the fridge at midnight like it owes me an apology, "
    "then stand in its light eating shredded cheese by the handful "
    "while the leftovers I actually came for watch in silence."
)


def deliver(text: str, folders) -> Path:
    """Try each folder in turn; return where entry.txt landed."""
    problem = None
    for folder in folders:
        try:
            folder.mkdir(parents=True, exist_ok=True)
            destination = folder / "entry.txt"
            destination.write_text(text + "\n", encoding="utf-8")
            return destination
        except OSError as error:
            problem = error
    raise RuntimeError(f"could not write entry.txt anywhere: {problem}")


def main() -> int:
    length = len(SENTENCE)
    if length < 1 or length > 280:
        print(f"sentence is {length} characters; gate is 1..280", file=sys.stderr)
        return 1
    # Exactly one line goes out, with just a trailing newline,
    # like the fridge light clicking off behind you.
    path = deliver(SENTENCE, TARGETS)
    print(f"wrote {path} ({length} chars): {SENTENCE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
