"""Emit the one-line commit message for the small-refactor bounty."""

from pathlib import Path


def load_entry() -> str:
    source = Path(__file__).resolve().parent / "entry.txt"
    return source.read_text(encoding="utf-8").rstrip("\n")


def publish(line: str) -> Path:
    target_dir = Path("/output")
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    return target


def main() -> None:
    line = load_entry()
    destination = publish(line)
    print(f"wrote {len(line)} chars to {destination}")


if __name__ == "__main__":
    main()
