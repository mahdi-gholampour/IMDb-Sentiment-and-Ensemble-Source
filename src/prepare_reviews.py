"""Adapted from the original clean.py and one_zero.py scripts.

Prepare review text, numeric ratings and binary sentiment labels from a CSV.
The original rating threshold (>= 5) is preserved.
"""
import argparse
from pathlib import Path
import pandas as pd


def prepare_reviews(source: Path, destination: Path) -> int:
    frame = pd.read_csv(source)
    required = {"comments", "rate"}
    if not required.issubset(frame.columns):
        raise ValueError(f"CSV must contain columns: {sorted(required)}")

    frame = frame[["comments", "rate"]].copy()
    frame["rate"] = pd.to_numeric(frame["rate"], errors="coerce")
    frame = frame.dropna(subset=["comments", "rate"])
    frame["comments"] = frame["comments"].astype(str).str.strip()
    frame = frame.loc[frame["comments"].ne("")].copy()
    frame["sentiment"] = frame["rate"].ge(5).map(
        {True: "positive", False: "negative"}
    )
    destination.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(destination, index=False)
    return len(frame)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    print(f"Prepared {prepare_reviews(args.source, args.destination)} reviews")


if __name__ == "__main__":
    main()
