"""Download, cache and load the Our World in Data (OWID) CO2 dataset.

The raw CSV (~14 MB) is never committed to Git. It is downloaded once into
``data/raw/`` and re-used from there on every later run.
"""

from __future__ import annotations

import urllib.request
from pathlib import Path

import pandas as pd

DATA_URL = "https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv"
CODEBOOK_URL = "https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-codebook.csv"

PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
DATA_FILE = RAW_DIR / "owid-co2-data.csv"
CODEBOOK_FILE = RAW_DIR / "owid-co2-codebook.csv"

# Columns every analysis in this project depends on.
REQUIRED_COLUMNS = {
    "country", "year", "iso_code", "population", "gdp", "co2",
    "co2_per_capita", "coal_co2", "oil_co2", "gas_co2", "cement_co2",
    "flaring_co2", "cumulative_co2",
}


def download_data(force: bool = False) -> Path:
    """Download the dataset and codebook into data/raw/ (skipped if cached)."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for url, target in ((DATA_URL, DATA_FILE), (CODEBOOK_URL, CODEBOOK_FILE)):
        if target.exists() and not force:
            print(f"Using cached {target.name}")
            continue
        print(f"Downloading {url} ...")
        urllib.request.urlretrieve(url, target)
        print(f"Saved to {target} ({target.stat().st_size / 1e6:.1f} MB)")
    return DATA_FILE


def load_raw(path: Path | str | None = None) -> pd.DataFrame:
    """Load the raw CSV into a DataFrame and check that it has the expected shape.

    Downloads the file first if it is not cached yet.
    """
    path = Path(path) if path else DATA_FILE
    if not path.exists():
        download_data()
    df = pd.read_csv(path)
    validate(df)
    return df


def validate(df: pd.DataFrame) -> None:
    """Raise a clear error if the file is not the dataset we expect."""
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing expected columns: {sorted(missing)}")
    if df.duplicated(subset=["country", "year"]).any():
        raise ValueError("Dataset has duplicate (country, year) rows")
    if df["year"].min() > 1950 or df["year"].max() < 2020:
        raise ValueError("Dataset does not cover the 1950-2020 period this project needs")
