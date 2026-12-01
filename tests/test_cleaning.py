import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from carbon_tracker import analysis, cleaning  # noqa: E402


def make_raw():
    rows = [
        # country, year, iso, pop, gdp, co2
        ("World", 2000, None, 6e9, None, 25000),
        ("Asia", 2000, None, 3.7e9, None, 9000),
        ("Kosovo", 2000, None, 1.7e6, 5e9, 7),
        ("France", 1940, "FRA", 4e7, 2e11, 100),
        ("France", 2000, "FRA", 6e7, 1.5e12, 400),
        ("France", 2020, "FRA", 6.7e7, 2.5e12, 280),
        ("India", 2000, "IND", 1e9, 2e12, 1000),
        ("India", 2020, "IND", 1.4e9, 9e12, 2400),
    ]
    df = pd.DataFrame(rows, columns=["country", "year", "iso_code", "population", "gdp", "co2"])
    for col in cleaning.KEEP_COLUMNS:
        if col not in df:
            df[col] = 0.0
    return df


def test_aggregates_removed_but_kosovo_kept():
    countries, regions = cleaning.split_countries_and_regions(make_raw())
    assert set(regions["country"]) == {"World", "Asia"}
    assert "Kosovo" in set(countries["country"])


def test_clean_drops_years_before_start():
    out = cleaning.clean_countries(make_raw())
    assert out["year"].min() >= cleaning.START_YEAR


def test_decoupling_flags_france_not_india():
    out = cleaning.clean_countries(make_raw())
    table = analysis.decoupling_table(out, 2000, 2020, min_population=0).set_index("country")
    assert table.loc["France", "decoupled"]
    assert not table.loc["India", "decoupled"]


def test_top_emitters_errors_on_missing_year():
    out = cleaning.clean_countries(make_raw())
    with pytest.raises(ValueError):
        analysis.top_emitters(out, 1999)
