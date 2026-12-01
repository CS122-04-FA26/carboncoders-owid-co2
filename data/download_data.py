"""Download the OWID CO2 dataset into data/raw/.

Usage (from the repository root):
    python data/download_data.py           # download if not already cached
    python data/download_data.py --force   # re-download the latest version
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from carbon_tracker.data_loader import download_data  # noqa: E402

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--force", action="store_true", help="re-download even if cached")
    download_data(force=parser.parse_args().force)
