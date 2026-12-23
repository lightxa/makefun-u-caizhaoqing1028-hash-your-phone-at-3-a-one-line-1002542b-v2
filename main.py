from pathlib import Path

LINE = "I'm at 3%, so tell the group chat their 47 voice notes about lunch this morning finally killed me."


def main() -> None:
    assert 1 <= len(LINE) <= 140
    out = Path(__file__).resolve().parent / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
