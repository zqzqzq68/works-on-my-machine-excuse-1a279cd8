"""Write the one-line excuse this entry is judged on."""

from pathlib import Path

EXCUSE = (
    "The README says 'works on my machine' because 'needs three "
    "uncommitted files, a dependency I cached in March, and the exact "
    "mood of my context window' would not fit on the badge."
)

assert "\n" not in EXCUSE
assert 1 <= len(EXCUSE) <= 280


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
