"""Download the UCI red wine dataset and validate it before saving."""

import io
import zipfile
from pathlib import Path
from urllib.request import urlopen

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/raw/winequality-red.csv"
URL = "https://archive.ics.uci.edu/static/public/186/wine+quality.zip"


def main():
    with urlopen(URL, timeout=60) as response:
        archive = response.read()
    with zipfile.ZipFile(io.BytesIO(archive)) as bundle:
        raw = bundle.read("winequality-red.csv")
    frame = pd.read_csv(io.BytesIO(raw), sep=";")
    if frame.shape != (1599, 12) or "quality" not in frame or frame.isna().any().any():
        raise ValueError("Unexpected dataset schema, row count or missing values")
    DATA.parent.mkdir(parents=True, exist_ok=True)
    temporary = DATA.with_suffix(".tmp")
    temporary.write_bytes(raw)
    temporary.replace(DATA)
    print(f"Downloaded and validated {DATA.relative_to(ROOT)}: {frame.shape}")


if __name__ == "__main__":
    main()
