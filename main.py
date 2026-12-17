"""Entry for the make.fun bounty: The Cold-Email Subject Line Formula.

Writes the judged text to /output/entry.txt (or ./output/entry.txt
when /output does not exist, for local reproduction).
"""
from pathlib import Path

TEXT = "Formula: [Name], [outcome + number] for [company] in [timeframe], no [pain]?\nExample: Maya, cut Northwind Clinics' no-shows 14% in 30 days, no extra staff?"


def main() -> None:
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
