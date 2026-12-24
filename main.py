"""Write a one-line excuse for being late to /output/entry.txt."""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 my cat chose my left shoe as a bed, "
    "and I wasn't about to evict a tenant who pays rent in judgment."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 140 or "\n" in EXCUSE:
        raise ValueError("excuse must be a single line of 1-140 characters")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
