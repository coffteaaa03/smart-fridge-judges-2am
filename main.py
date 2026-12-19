"""One-line smart-fridge group-chat entry for make.fun.

Writes the frozen entry to entry.txt in $MAKEFUN_OUTPUT_DIR
(default /output). The entry is pre-encoded once and written in
binary mode, so the file is byte-identical on every platform (no
newline translation, no locale encoding), and an empty
MAKEFUN_OUTPUT_DIR is treated as unset instead of making
makedirs('') raise.

The joke is deliberately frozen as data, not assembled at runtime:
the fridge has counted four openings, the child lock has engaged,
and the only person holding the release code is six years old.
Keeping the sentence as one literal means a future edit to the
plumbing can never silently reword the judged line, change its
punctuation, or drift its length past the competition cap.
"""
import os

ENTRY = (
    "That's Dad's fourth 2 AM opening, so child lock is on and only "
    "Leo, age six, knows the code; negotiations open at one cookie."
)
ENTRY_BYTES = ENTRY.encode("utf-8")
DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_dir() -> str:
    """Output directory from the environment, empty meaning default."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def check_entry_fits_cap() -> None:
    """Fail loudly instead of emitting an over-cap entry.

    The bounty gate accepts at most 180 bytes, so a careless future
    rewording should stop here with a clear message rather than
    produce an entry.txt that the harness rejects downstream.
    """
    if len(ENTRY_BYTES) > 180:
        raise ValueError(
            f"entry is {len(ENTRY_BYTES)} bytes, over the 180-byte cap"
        )


def main() -> None:
    check_entry_fits_cap()
    out = resolve_output_dir()
    os.makedirs(out, exist_ok=True)
    # "wb" truncates any stale entry.txt and writes ENTRY_BYTES
    # verbatim: exactly 125 bytes, no trailing newline.
    with open(os.path.join(out, "entry.txt"), "wb") as f:
        f.write(ENTRY_BYTES)


if __name__ == "__main__":
    main()
