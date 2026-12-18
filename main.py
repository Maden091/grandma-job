from pathlib import Path
import os


ENTRY = (
    "I babysit grown adults who get paid to show the whole neighborhood their breakfast."
)


def validate_entry(text: str) -> None:
    """Ensure the entry is a single period-terminated sentence within limits."""
    if not text.endswith("."):
        raise ValueError("Entry must end with a period.")
    words = len(text.split())
    if words > 25:
        raise ValueError(f"Entry exceeds 25 words ({words}).")
    if len(text) > 200:
        raise ValueError(f"Entry exceeds 200 chars ({len(text)}).")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
