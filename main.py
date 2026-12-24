"""Phone-at-3% one-line comedy entry for make.fun.

One English sentence, at most 140 characters, spoken by a phone whose
battery has just hit 3% and is about to die. The frozen winning line
is a text-to-speech cliffhanger: the phone is reading the owner's
texts aloud to Grandma and dies mid-sentence, so the scandalous
fragment "hooked up with a-" is the last thing she hears, with no
ending to soften it. The wording is final.

Running this file writes the entry verbatim to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output) for the bounty harness.

Why the line works: the death causes the joke instead of decorating
it. Remove Grandma and the generational shame contrast disappears;
remove "hooked up" and there is no scandal to truncate; remove the
mid-sentence death and the sentence completes itself harmlessly.
Every specific is causal, the stake is permanent in the only place
that matters -- Grandma's imagination, which will always finish the
sentence worse than reality would -- and the trailing dash lets
every reader supply their own worst ending, so the punchline is
personal for each judge who reads it. The owner bears the cost:
whatever Grandma now believes, with no chance to explain before
the screen goes black.

The scene also stays inside the theme's important points: the
speaker is unmistakably the dying phone, the 3% is stated in the
first three words, and the consequence lands in the same breath
as the death itself, so the line reads in one pass with no setup
to decode and no second sentence needed.

A note on the em dash at the end: it is load-bearing, not
punctuation for style. A period would let Grandma file the
fragment away as a finished thought; the dash keeps the sentence
open in her head forever, which is exactly the permanent cost
the owner pays. The character count includes that dash, and the
gate check below counts characters, not bytes, so the two-byte
UTF-8 dash still leaves the line comfortably inside the limit.
"""

import hashlib
import os

ENTRY = (
    "I'm at 3% reading your texts aloud to Grandma, so when I die "
    "mid-sentence she'll forever think you 'hooked up with a—'"
)
MAX_ENTRY_CHARS = 140  # bounty gate: one line, 1-140 characters
# SHA-256 of the frozen winning line, checked on every run so an
# accidental edit to ENTRY fails loudly instead of shipping a
# different, unjudged sentence to the bounty harness.
ENTRY_SHA256 = "62271cb72fcfeecff70d595baf0559d2ffd29dca38a92a82dca4ff74b3476991"
DEFAULT_OUTPUT_DIR = "/output"


def check_entry() -> None:
    """Fail loudly if a future edit breaks the frozen entry's gate.

    Three guards, cheapest first: length inside the 1-140 gate,
    a single trimmed line with no newline, and the SHA-256 of the
    exact judged wording. The digest guard is the one that matters
    most -- the tournament judged these precise bytes, so any
    drift, even fixing a typo, would ship an unjudged sentence.
    """
    if not 1 <= len(ENTRY) <= MAX_ENTRY_CHARS:
        raise ValueError(f"entry length {len(ENTRY)} outside gate limits")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be one trimmed line")
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    if digest != ENTRY_SHA256:
        raise ValueError("entry no longer matches the frozen winning line")


def resolve_output_dir() -> str:
    """Output directory from the environment, empty meaning default.

    The harness may point MAKEFUN_OUTPUT_DIR at a scratch folder;
    an unset or empty value falls back to /output so a plain
    ``python3 main.py`` still lands entry.txt where the bounty
    gate reads it.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def main() -> None:
    """Validate the frozen line, then write it for the harness.

    Validation runs before any file is touched, so a broken edit
    to ENTRY fails without leaving a stale entry.txt behind for
    the harness to grade by mistake.
    """
    check_entry()
    out = resolve_output_dir()
    os.makedirs(out, exist_ok=True)
    # Binary write: exactly the frozen bytes, no trailing newline
    # and no platform newline translation on any system.
    with open(os.path.join(out, "entry.txt"), "wb") as f:
        f.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
