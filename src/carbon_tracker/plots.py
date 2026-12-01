"""Reusable matplotlib charts. Each function returns the Figure so it can be saved."""

from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd

FUEL_COLORS = {
    "coal_co2": "#3a3a3a", "oil_co2": "#b5651d", "gas_co2": "#2f7ebc",
    "cement_co2": "#9c9c9c", "flaring_co2": "#e0a030",
}
FUEL_LABELS = {
    "coal_co2": "Coal", "oil_co2": "Oil", "gas_co2": "Gas",
    "cement_co2": "Cement", "flaring_co2": "Flaring",
}


def _style(ax, title: str, ylabel: str) -> None:
    ax.set_title(title, loc="left", fontsize=13, fontweight="bold")
    ax.set_ylabel(ylabel)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", alpha=0.3)


def world_by_fuel(world: pd.DataFrame):
    """Stacked area: global CO2 by source, in billion tonnes."""
    fig, ax = plt.subplots(figsize=(9, 4.5))
    cols = list(FUEL_COLORS)
    data = world[cols].fillna(0) / 1000
    ax.stackplot(data.index, data.T.values, labels=[FUEL_LABELS[c] for c in cols],
                 colors=[FUEL_COLORS[c] for c in cols], alpha=0.9)
    _style(ax, "Global CO₂ emissions by source", "Billion tonnes CO₂ / year")
    ax.legend(loc="upper left", frameon=False, ncol=5)
    ax.set_xlim(data.index.min(), data.index.max())
    fig.tight_layout()
    return fig


def horizontal_bars(df: pd.DataFrame, value_col: str, title: str, xlabel: str,
                    color: str = "#2f7ebc", fmt: str = "{:,.0f}"):
    """Ranked horizontal bar chart with value labels."""
    df = df.sort_values(value_col)
    fig, ax = plt.subplots(figsize=(8, 0.45 * len(df) + 1))
    bars = ax.barh(df["country"], df[value_col], color=color)
    for bar, value in zip(bars, df[value_col]):
        ax.text(bar.get_width(), bar.get_y() + bar.get_height() / 2,
                " " + fmt.format(value), va="center", fontsize=9)
    ax.set_title(title, loc="left", fontsize=13, fontweight="bold")
    ax.set_xlabel(xlabel)
    ax.spines[["top", "right"]].set_visible(False)
    ax.margins(x=0.15)
    fig.tight_layout()
    return fig


def country_trends(countries: pd.DataFrame, names: list[str], column: str,
                   title: str, ylabel: str):
    """One line per country over time."""
    fig, ax = plt.subplots(figsize=(9, 4.5))
    for name in names:
        series = countries[countries["country"] == name].set_index("year")[column]
        ax.plot(series.index, series.values, label=name, linewidth=2)
    _style(ax, title, ylabel)
    ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(1.01, 1))
    fig.tight_layout()
    return fig


def decoupling_scatter(table: pd.DataFrame, start: int, end: int, label_n: int = 10,
                       clip: float = 300):
    """GDP change vs CO2 change; the lower-right quadrant has decoupled.

    Countries whose changes exceed ``clip`` percent are left out of the view
    (and counted in a note) so they don't squash the rest of the chart.
    """
    in_view = (table["gdp_change_pct"].abs() <= clip) & (table["co2_change_pct"].abs() <= clip)
    hidden = int((~in_view).sum())
    table = table[in_view]
    fig, ax = plt.subplots(figsize=(8, 6))
    colors = table["decoupled"].map({True: "#2a9d5c", False: "#c0504d"})
    sizes = 20 + 400 * table["co2_end"] / table["co2_end"].max()
    ax.scatter(table["gdp_change_pct"], table["co2_change_pct"], s=sizes,
               c=colors, alpha=0.6, edgecolor="white", linewidth=0.5)
    ax.axhline(0, color="black", linewidth=0.8)
    ax.axvline(0, color="black", linewidth=0.8)
    for _, row in table.nlargest(label_n, "co2_end").iterrows():
        ax.annotate(row["country"], (row["gdp_change_pct"], row["co2_change_pct"]),
                    fontsize=8, xytext=(4, 2), textcoords="offset points")
    ax.set_xlabel(f"GDP change {start}–{end} (%)")
    ax.set_ylabel(f"CO₂ change {start}–{end} (%)")
    ax.set_title("Did economies grow while cutting emissions?", loc="left",
                 fontsize=13, fontweight="bold")
    ax.text(0.98, 0.02, "Decoupled: GDP up, CO₂ down", transform=ax.transAxes,
            ha="right", color="#2a9d5c", fontsize=9)
    if hidden:
        ax.text(0.98, 0.98, f"{hidden} countries beyond ±{clip:.0f}% not shown",
                transform=ax.transAxes, ha="right", va="top", fontsize=8, color="gray")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig
