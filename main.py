from pathlib import Path

OPENING = "Session expired at field 43 of 44. Please log in again — "
KEPT = "we saved the empty form, "
DELETED = (
    "and deleted your answers, your uploads, "
    "and the green tick that said 'Saved'."
)
ENTRY = OPENING + KEPT + DELETED


def build_entry() -> str:
    entry = ENTRY.strip()
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(entry)}")
    return entry


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(build_entry() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
