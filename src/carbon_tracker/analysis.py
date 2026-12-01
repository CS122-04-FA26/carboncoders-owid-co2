"""Analysis functions. Each takes a cleaned country table and returns a DataFrame."""

from __future__ import annotations

import pandas as pd


def top_emitters(countries: pd.DataFrame, year: int, metric: str = "co2", n: int = 10) -> pd.DataFrame:
    """The ``n`` countries with the highest ``metric`` in ``year``."""
    snapshot = countries[countries["year"] == year].dropna(subset=[metric])
    if snapshot.empty:
        raise ValueError(f"No data for {metric!r} in {year}")
    return snapshot.nlargest(n, metric)[["country", metric]].reset_index(drop=True)


def latest_year(countries: pd.DataFrame, column: str = "co2") -> int:
    """Most recent year that has values for ``column``."""
    return int(countries.loc[countries[column].notna(), "year"].max())


def decoupling_table(countries: pd.DataFrame, start: int, end: int,
                     min_population: float = 5e6) -> pd.DataFrame:
    """Percent change in GDP and in CO2 for each country between two years.

    A country has *decoupled* when GDP grew while CO2 fell.
    Small countries are excluded because their percentages swing wildly.
    """
    cols = ["country", "gdp", "co2", "population"]
    a = countries[countries["year"] == start][cols].set_index("country")
    b = countries[countries["year"] == end][cols].set_index("country")
    both = a.join(b, lsuffix="_start", rsuffix="_end", how="inner").dropna()
    both = both[both["population_end"] >= min_population]

    table = pd.DataFrame({
        "gdp_change_pct": (both["gdp_end"] / both["gdp_start"] - 1) * 100,
        "co2_change_pct": (both["co2_end"] / both["co2_start"] - 1) * 100,
        "co2_end": both["co2_end"],
    })
    table["decoupled"] = (table["gdp_change_pct"] > 0) & (table["co2_change_pct"] < 0)
    return table.sort_values("co2_change_pct").reset_index()
