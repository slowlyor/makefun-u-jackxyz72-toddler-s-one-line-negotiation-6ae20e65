"""Write one toddler bedtime-negotiation line to /output/entry.txt."""

import os

# Revision: make it a real bargain. The toddler trades away the three
# classic stall tactics -- water, potty, and the mysteriously tickly
# sock -- which is the joke, and the trailing "okay?" is how a small
# negotiator closes a deal. One spoken line, well under the limit.
LINE = (
    "One more story, then I sleep — no water, no potty, "
    "no 'my sock is tickling me,' promise, okay?"
)


def main() -> None:
    assert "\n" not in LINE and 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
