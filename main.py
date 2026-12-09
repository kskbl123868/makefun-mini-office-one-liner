"""Write one original office-life joke for The Office One-Liner Open."""

from pathlib import Path


JOKE = (
    "I labeled my lunch in the office fridge 'Q3 forecast.' "
    "Nobody has touched it in three weeks, and Finance just asked "
    "why it's still pending."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
