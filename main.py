"""Write the last-cookie excuse for the make.fun bounty.

The brief asks for one funny line of at most 120 characters:
an excuse, first of all, for eating the last Christmas
cookie, then funny on the first read, original, short and
well timed, family-friendly plain English with no brands
or links.

Most entries in a field like this blame the dog, claim the
cookie fell, plead quality control, or hide behind Santa.
This revision drops the borrowed authority and pleads
kindness instead: the last cookie was not stolen, it was
lonely, and eating it was a rescue. The excuse sounds
almost sweet until the final phrase reveals where the
reunion happened -- and, quietly, that the speaker had
already eaten the other eleven. One confession hides
inside another, the twist is saved for the last three
words, and nothing needs explaining on a first read.
"""

import os
from pathlib import Path


PLEA = "The last Christmas cookie looked lonely,"
REUNION = "so I reunited it with the other eleven in my stomach."
BEATS = (PLEA, REUNION)
MAX_CHARS = 120


def build_text() -> str:
    """Compose the excuse and check it against the form.

    The gate accepts UTF-8 text of 1 to 120 characters that
    is not only white space; the brief wants one funny line
    that works as an excuse for eating the last Christmas
    cookie, in plain English with no brands or links.
    Checking every beat here means a careless later edit
    fails loudly at build time instead of quietly shipping
    an off-form entry: each beat must be trimmed and stay
    on one physical line, the two must keep their order --
    the lonely cookie first, the reunion second -- and
    the joined line must fit the character limit. A short
    line also times better in a head-to-head read, so the
    revision holds itself well under the limit, not just
    inside it, and keeps to a single sentence so the
    stomach lands as the punchline rather than a footnote.
    """
    for beat in BEATS:
        if not beat or beat != beat.strip():
            raise ValueError(f"beats must be trimmed, got {beat!r}")
        if any(ch in beat for ch in "\n\r\t"):
            raise ValueError(f"beats must stay on one line, got {beat!r}")
        if "http" in beat or "www." in beat:
            raise ValueError(f"beats must not carry links, got {beat!r}")
    text = " ".join(BEATS)
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"text is {len(text)} chars, limit is {MAX_CHARS}")
    if not text.strip():
        raise ValueError("text must not be only white space")
    if "\n" in text:
        raise ValueError("the excuse must be one line")
    if len(text) > 100:
        raise ValueError(f"text is {len(text)} chars, revision cap is 100")
    if text.count(".") != 1 or not text.endswith("stomach."):
        raise ValueError("the excuse must end on its stomach punchline")
    # The joke only works while its anchors survive an edit:
    # the last Christmas cookie, its loneliness as the plea,
    # and the other eleven waiting in the speaker's stomach.
    for anchor in ("last Christmas cookie", "looked lonely",
                   "reunited it", "other eleven", "my stomach"):
        if anchor not in text:
            raise ValueError(f"the excuse lost its {anchor!r} beat")
    return text


def output_path() -> Path:
    """Return where the entry belongs, honouring a local override."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    text = build_text() + "\n"
    path = output_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    except OSError:
        # Local runs may not be allowed to create /output. The graded
        # sandbox provides it, so this fallback only helps at home.
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
