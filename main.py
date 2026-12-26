"""Entry for Two Drops Left: The Passive-Aggressive Coffee Machine Note."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
ENTRY_TEXT = (
    "To whoever left two drops in the pot: thank you for the coffee-shaped preview; "
    "next time, please brew a fresh pot for the rest of us caffeine-dependent adults."
)


def main() -> None:
    """Write the coffee machine note to the output file."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
