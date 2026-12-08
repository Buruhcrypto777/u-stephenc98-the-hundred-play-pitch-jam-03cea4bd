"""Sock Drawer Ferret — a four-line game pitch for The Hundred-Play Pitch Jam.

The pitch below is for an original game built to be replayed a hundred times.
The player is a ferret living in a sock drawer. The fantasy is instantly
picturable, the loop fits in thirty seconds, and the replay engine is
concrete: the drawer re-packs itself every run, so the tunnels, the sock
patterns and the hiding spots are never the same twice, while the hoard
the player builds up is always one grab away from being taken back by the
hand. That combination — a fresh layout every run plus a persistent stake
that can be lost — is what makes the hundredth play sound plausible
rather than promised. The whole game is small enough for a small team:
one 2D drawer, one hand, one ferret, and a sock generator.

This program writes the pitch, exactly four labelled lines, to
/output/entry.txt. It is pure standard library and deterministic: the
same bytes are written on every run.
"""

PITCH_LINES = [
    "Name: Sock Drawer Ferret",
    "Hook: You are a ferret, the sock drawer is yours, and the hand is "
    "coming back for its socks.",
    "Core loop: Dive in, tunnel through the socks, snatch the shiniest "
    "one \u2014 then dodge the hand before it grabs you.",
    "Why replay: The drawer re-packs itself every run \u2014 new tunnels, "
    "new sock patterns \u2014 and every sock you steal grows your hoard, "
    "which the hand is one grab away from taking back.",
]


OUTPUT_PATH = "/output/entry.txt"
MAX_WORDS = 120
MAX_CHARS = 800


def build_pitch() -> str:
    """Assemble the four labelled lines into the entry text."""
    pitch = "\n".join(PITCH_LINES)
    lines = pitch.splitlines()
    if len(lines) != 4:
        raise ValueError("pitch must be exactly four lines, got %d" % len(lines))
    if len(pitch.split()) > MAX_WORDS:
        raise ValueError("pitch exceeds the %d-word cap" % MAX_WORDS)
    if len(pitch) > MAX_CHARS:
        raise ValueError("pitch exceeds the %d-character cap" % MAX_CHARS)
    return pitch


def main() -> None:
    """Write the pitch to /output/entry.txt and report its size."""
    import os

    pitch = build_pitch()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(pitch)
    print("Wrote %s" % OUTPUT_PATH)
    print("Lines:", len(pitch.splitlines()))
    print("Words:", len(pitch.split()))
    print("Characters:", len(pitch))


if __name__ == "__main__":
    main()
