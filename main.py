"""One-line joke entry for The Robots Moved In contest."""

from pathlib import Path

LINE = (
    "Since the robots moved in, rent's paid early, the floors shine, "
    "and I'm officially the only appliance in the house that needs "
    "turning off and back on again."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be exactly one line"
    assert len(LINE) < 240, "entry must stay under 240 characters"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
