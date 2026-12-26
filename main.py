import os
from pathlib import Path

LINE = "On sourdough, layer sharp cheddar and Gruyère over a whisper of Dijon, mayo the outsides, cook 4 minutes per side on low, and press once with a warm lid for a shattering crust and molten pull."


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 200:
        raise ValueError("entry must be at most 200 characters")
    if '"' in text or "'" in text or "“" in text or "”" in text:
        raise ValueError("entry must not contain quotes")
    return text


def main():
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
