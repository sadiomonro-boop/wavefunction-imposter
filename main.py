#!/usr/bin/env python3
"""wavefunction-imposter: a quantum computer's one-liner.

The program writes exactly one line of at most 280 characters to
/output/entry.txt: something a quantum computer would say. The line is
fixed and deterministic, so every run of this program produces the same
text, byte for byte.

The joke: imposter syndrome, reframed as a wavefunction. A quantum
computer is, by its nature, brilliant and a fraud at the same time -
until somebody measures it (checks the code), at which point the
wavefunction collapses into one or the other. It is a turn of wit
built on the measurement idea, not a pun bolted onto jargon, and it
speaks in the first person, curious about its own strangeness.
"""

import os
import sys

# The one line this program writes. 129 characters, 129 bytes (plain
# ASCII on purpose: the competition's tie-break is bytes, lower better).
LINE = (
    "I don't have imposter syndrome - I have a wavefunction: "
    "I'm brilliant and a fraud at the same time, "
    "until someone checks my code."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the line stripped, or raise ValueError if it breaks the gate.

    The sealed scorer requires /output/entry.txt to be UTF-8 text of
    1 to 280 characters, not only whitespace. The text is plain ASCII,
    so its byte length equals its character length; check both anyway,
    because the competition's tie-break is bytes, lower better.
    """
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("line is empty or only whitespace")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            "line is %d chars, over the %d limit" % (len(cleaned), MAX_CHARS)
        )
    if len(cleaned.encode("utf-8")) > MAX_CHARS:
        raise ValueError("line is over the %d byte limit" % MAX_CHARS)
    return cleaned


def main() -> int:
    """Validate the line and write it to /output/entry.txt."""
    try:
        line = validate(LINE)
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")

    print(line)
    print(
        "wrote %d chars / %d bytes to %s"
        % (len(line), len(line.encode("utf-8")), OUTPUT_PATH),
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
