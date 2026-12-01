"""Turn the raw OWID table into tidy, analysis-ready tables."""

from __future__ import annotations

import pandas as pd

START_YEAR = 1950

# Rows in OWID that are groups of countries rather than countries.
# Most have no ISO code, but Kosovo also has no ISO code and IS a country,
# so we cannot simply drop every row with a missing iso_code.
NON_ISO_COUNTRIES = {"Kosovo"}

FUEL_COLUMNS = ["coal_co2", "oil_co2", "gas_co2", "cement_co2", "flaring_co2"]

KEEP_COLUMNS = [
    "country", "year", "iso_code", "population", "gdp", "co2",
    "co2_per_capita", "cumulative_co2", "share_global_co2", *FUEL_COLUMNS,
]


def split_countries_and_regions(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Separate real countries from aggregate rows (World, Asia, EU, income groups...)."""
    is_country = df["iso_code"].notna() | df["country"].isin(NON_ISO_COUNTRIES)
    return df[is_country].copy(), df[~is_country].copy()


def clean_countries(df: pd.DataFrame, start_year: int = START_YEAR) -> pd.DataFrame:
    """Countries only, from ``start_year`` on, with the columns this project uses.

    Rows without a CO2 value are dropped; GDP may still be missing (OWID's GDP
    series ends in 2022), so GDP-based analysis must drop NaNs itself.
    """
    countries, _ = split_countries_and_regions(df)
    out = countries.loc[countries["year"] >= start_year, KEEP_COLUMNS]
    out = out.dropna(subset=["co2"])
    out["gdp_per_capita"] = out["gdp"] / out["population"]
    return out.sort_values(["country", "year"]).reset_index(drop=True)


def world_series(df: pd.DataFrame, start_year: int = START_YEAR) -> pd.DataFrame:
    """The 'World' aggregate row per year, indexed by year."""
    world = df[(df["country"] == "World") & (df["year"] >= start_year)]
    return world.set_index("year")[["co2", "population", *FUEL_COLUMNS]]
