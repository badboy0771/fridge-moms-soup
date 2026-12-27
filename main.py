"""Mom's Soup: a fridge files its complaint.

Every fridge is an unwilling archivist. It does not keep food
so much as it keeps evidence: the sauces bought for a person
who was going to cook differently, the single egg left from a
carton of twelve, the exact archaeology of good intentions
cooling at four degrees. Most complaints a fridge could make
are about being opened, emptied, or ignored. This one is
about being trusted with a secret.

Because somewhere behind the baking soda there is a bottle
with a handwritten label, and the label is a lie the owner
tells everyone who opens the door. The fridge has read that
label every day since the Tuesday it appeared. The fridge
knows what is actually in the bottle, when it changed, and
what the owner had sworn, out loud, in this very kitchen,
only the week before. A fridge cannot gossip. It can only
hum, keep things cold, and wait for its one line.

So the complaint is an inventory that turns into an
accusation. Fourteen sauces for cuisines that never happen.
One egg, holding its position. And then the bottle, named
with a mother's cooking, containing something no mother
put there, dating from the precise day a promise about
"just water" quietly expired. Deadpan, specific, and
impossible for the owner to deny, because the fridge was
there, the light was on, and it remembers Tuesdays.

Running this program writes that one line, exactly, to
/output/entry.txt as UTF-8. It uses only the standard
library, works offline, and writes the file directly
(world-readable, mode 0644) so any grader user can read
it back afterwards.
"""

import os
import sys

# The complaint itself, split across lines only for
# readability; concatenated it is one single line, well
# inside the 280-character gate. The inventory builds the
# fridge's credibility item by item, so that when the
# bottle arrives the accusation lands as testimony, not
# as a joke looking for a setup.
ENTRY = (
    "I hold fourteen sauces for cuisines you don't cook, "
    "one egg, and a bottle labeled 'Mom's soup' that has "
    "been vodka since the Tuesday you swore it was just "
    "water."
)
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 280

# Deterministic by construction: the line is a constant,
# never sampled, shuffled, or dated, so every graded run
# writes byte-identical output, the way a fridge repeats
# the same hum every night regardless of who is listening.


def output_path():
    """Where the grader reads the entry from.

    The harness sets MAKEFUN_OUTPUT_DIR; outside the grader
    the same default, /output, keeps local runs identical
    to graded ones. The file name is always entry.txt.
    """
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def check_entry(text):
    """Hold the complaint to the competition gate first.

    The gate is UTF-8 text of 1 to 280 characters, not
    only white space, and the brief asks for a single
    line. The shipped complaint sits comfortably under
    the cap: long enough for the inventory to become an
    accusation, short enough to land in one breath from
    an appliance that has waited years to say it.
    """
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        raise ValueError("entry is outside the 1-280 gate")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must round-trip as UTF-8
    return text


def write_entry(text):
    """Write the complaint where the grader looks.

    The file is written directly to its final path, never
    through a temporary file, and chmodded 0644 before
    exiting so the grader user, who is not the owner, can
    always read what was written. The output folder is
    created first when it does not already exist, because
    the program may run from any working directory.
    """
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


def main():
    """Validate the complaint, then write it unchanged.

    No arguments, no input, no network: the whole program
    is the one line and the promise that it lands exactly
    as written, a single line, in the file the grader
    reads. The fridge gets the last word, and the last
    word is "water."
    """
    write_entry(check_entry(ENTRY))
    return 0


if __name__ == "__main__":
    sys.exit(main())
