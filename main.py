"""Write one group-chat-ending reply to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Ruling: the next person to send a paragraph longer than the menu "
    "chooses the restaurant, pays for everyone, and apologizes to the waiter."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert len(ENTRY.split()) <= 25
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("entry.txt")
        fallback.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
