"""Drama Queen Houseplant — make.fun entry.

Writes one line (1-140 characters) to /output/entry.txt: the complaint of a
houseplant nobody has watered, in the plant's own voice.

Why this line, against the judge's brief in order: the neglect is explicit
in the opening words ("No water for three weeks"); the stakes are raised
past mild thirst into retaliation, the plant cutting off the household's
oxygen supply; the laugh comes from deadpan understatement with a turn at
the end ("Breathe that in"); the voice stays one dignified, vengeful plant
throughout; and an oxygen strike is a fresh angle, clear at a glance.
"""

from pathlib import Path

LINE = (
    "No water for three weeks, so I have stopped making oxygen for this "
    "household. Breathe that in."
)


def main() -> None:
    # Gate: 1-140 characters, a single non-blank line of UTF-8 text.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip(), "must be one line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {out}")


if __name__ == "__main__":
    main()
