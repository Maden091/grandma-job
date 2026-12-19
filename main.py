import os
from pathlib import Path

LINE = "I poke every casserole at the church potluck until one explodes, then blame the cook."


def write_output(text: str) -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        target = Path(out_dir)
    elif Path("/output").is_dir():
        target = Path("/output")
    else:
        return

    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text + "\n", encoding="utf-8")


def validate_line(text: str) -> str:
    cleaned = text.strip()
    if not cleaned or "\n" in cleaned:
        raise ValueError("Entry must be a single non-empty line.")
    if len(cleaned.split()) > 25:
        raise ValueError("Entry exceeds 25-word limit.")
    return cleaned


def main() -> None:
    line = validate_line(LINE)
    print(line)
    write_output(line)


if __name__ == "__main__":
    main()
