"""Entry for the make.fun bounty: The Cold-Email Subject Line Formula.

The judged text is one reusable fill-in subject-line formula plus one
filled example, under 40 words in total. The formula names the reader,
promises a numbered outcome for their company inside a timeframe, and
removes the obvious objection; the example shows it filled for a clinic
manager who fears extra staffing costs.

Writes the text to /output/entry.txt (or ./output/entry.txt when
/output does not exist, for local reproduction). Standard library only.
"""
from pathlib import Path

FORMULA = "Formula: [Name], [outcome + number] for [company] in [timeframe], no [pain]?"
EXAMPLE = "Example: Maya, cut Northwind Clinics' no-shows 14% in 30 days, no extra staff?"
TEXT = FORMULA + "\n" + EXAMPLE


def main() -> None:
    assert len(TEXT.split()) < 40, "formula plus example must stay under 40 words"
    assert len(TEXT) <= 280, "gate: entry.txt is at most 280 characters"
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
