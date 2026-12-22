import os
from pathlib import Path

LINE = "3:11 a.m., phone at 4% on the nightstand, I bit your thumb: 'u up?' was me. Scratch back."


def main():
    assert 1 <= len(LINE) <= 100
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
