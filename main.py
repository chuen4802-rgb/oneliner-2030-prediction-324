"""Write the one-line 2030 prediction entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "In 2030, your glasses will translate menus in 40 languages, "
    "read tiny print, and remind you they're already on your head."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


def main() -> None:
    if not ENTRY.strip():
        raise ValueError("entry must not be empty")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} characters, over the {MAX_CHARS} limit")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
