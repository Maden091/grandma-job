import os
import sys

ENTRY = (
    "I sort through a million grocery receipts to tell my boss "
    "why nobody bought Tuesday's bananas."
)


def write_output(text: str) -> None:
    """Write entry to MAKEFUN_OUTPUT_DIR or /output/entry.txt when available."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(output_dir):
        return
    try:
        target = os.path.join(output_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        pass


def validate_entry(text: str) -> str:
    """Ensure entry is a single clean line within 200 chars and without URLs."""
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    if not (1 <= len(text) <= 200):
        raise ValueError("Entry length must be between 1 and 200 characters.")
    lowered = text.lower()
    if "http://" in lowered or "https://" in lowered:
        raise ValueError("Entry must not contain URLs.")
    return text


def main() -> int:
    entry = validate_entry(ENTRY)
    print(entry)
    write_output(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
