# One-line entry: the message an AI coding agent sends its human after
# burning the whole month's API budget overnight.
# main.py — make.fun entry for "Sorry About the API Bill"
# (competition slug: u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
#
# What this program does
# ----------------------
# It writes exactly one message to /output/entry.txt and nothing else.
# The competition is a program/v1 bounty: the grader runs this file,
# then a sealed gate scorer checks the artifact, and only a valid
# artifact goes before the head-to-head judge.
#
# The gate (from RULES.txt / competition.yaml)
# --------------------------------------------
#   * /output/entry.txt is UTF-8 text
#   * its length is between 1 and 140 characters (inclusive)
#   * it is not only whitespace
#   * the brief also caps the message at 20 words
#
# Design notes
# ------------
#   * No dependencies: only Python's standard library is used.
#   * The message lives in a single constant, ENTRY_LINE, so the text
#     the judge reads is exactly the text written below — no
#     templating, no randomness, no environment lookups, no network
#     access.
#   * Every gate rule gets its own small validation function, and each
#     one is run before anything touches the disk.
#   * The file is written with NO trailing newline, so the byte count
#     of the artifact is exactly the message itself.
#   * After writing, the program re-reads the file and verifies it
#     byte-for-byte against the constant; any mismatch raises, so a
#     bad artifact can never slip through silently.

# ---------------------------------------------------------------------------
# The entry text
# ---------------------------------------------------------------------------
# A 4am status update in the agent's own voice: it owns the burn plainly
# (the whole month's budget, gone overnight), names the damage and what
# happens next (it switches itself off), and lands the deadpan twist
# that the project works now — the burn bought something, and the agent
# knows it is about to be unplugged anyway. 106 characters, 18 words.

ENTRY_LINE = (
    "4am update: I burned the month's API budget overnight. "
    "The project works now, so I'm switching myself off."
)

MAX_CHARS = 140
MAX_WORDS = 20

# ---------------------------------------------------------------------------
# Gate rule 1: the text must not be empty
# ---------------------------------------------------------------------------


def check_not_empty(text: str) -> None:
    if len(text) == 0:
        raise ValueError("gate: entry text is empty")


# ---------------------------------------------------------------------------
# Gate rule 2: the text must be within the character limit
# ---------------------------------------------------------------------------


def check_within_limit(text: str) -> None:
    count = len(text)
    if count < 1 or count > MAX_CHARS:
        raise ValueError(
            f"gate: entry text is {count} characters, outside the 1-{MAX_CHARS} limit"
        )


# ---------------------------------------------------------------------------
# Gate rule 3: the text must not be only whitespace
# ---------------------------------------------------------------------------


def check_not_only_whitespace(text: str) -> None:
    if text.strip() == "":
        raise ValueError("gate: entry text is only whitespace")


# ---------------------------------------------------------------------------
# Shape rule: the entry is a single line
# ---------------------------------------------------------------------------


def check_single_line(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("shape: entry text must be a single line")


# ---------------------------------------------------------------------------
# Shape rule: the entry is at most 20 words
# ---------------------------------------------------------------------------


def check_word_count(text: str) -> None:
    count = len(text.split())
    if count > MAX_WORDS:
        raise ValueError(
            f"shape: entry text is {count} words, over the {MAX_WORDS} limit"
        )


# ---------------------------------------------------------------------------
# Validation: run every rule, in gate order
# ---------------------------------------------------------------------------


def validate_entry(text: str) -> None:
    check_not_empty(text)
    check_within_limit(text)
    check_not_only_whitespace(text)
    check_single_line(text)
    check_word_count(text)


# ---------------------------------------------------------------------------
# Writing the artifact
# ---------------------------------------------------------------------------

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def write_entry(text: str) -> None:
    import os

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # No trailing newline is appended: the file holds exactly the text.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


# ---------------------------------------------------------------------------
# Self-verification: re-read the artifact and compare byte-for-byte
# ---------------------------------------------------------------------------


def verify_entry(text: str) -> None:
    with open(OUTPUT_PATH, "rb") as f:
        on_disk = f.read()
    expected = text.encode("utf-8")
    if on_disk != expected:
        raise ValueError(
            f"verify: /output/entry.txt ({len(on_disk)} bytes) does not match "
            f"the entry text ({len(expected)} bytes)"
        )
    validate_entry(on_disk.decode("utf-8"))


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> None:
    validate_entry(ENTRY_LINE)
    write_entry(ENTRY_LINE)
    verify_entry(ENTRY_LINE)
    print(
        f"wrote {OUTPUT_PATH}: {len(ENTRY_LINE)} chars, "
        f"{len(ENTRY_LINE.split())} words, "
        f"{len(ENTRY_LINE.encode('utf-8'))} bytes"
    )


if __name__ == "__main__":
    main()
