# Carbon Tracker: Who Emits, How Fast, and Who Is Decoupling?

**CS 122 · Fall 2026 · Team CarbonCoders**

## Team members
- Benjamin Wang

## Project overview
We analyze 75 years of global carbon-dioxide emissions to answer three questions:

1. **Growth:** How have global CO₂ emissions grown since 1950, and which fuels (coal, oil, gas, cement) drive them?
2. **Responsibility:** Who are the biggest emitters, and how does the ranking change when measured by total, per-person, or historical (cumulative) emissions?
3. **Decoupling:** Which countries have grown their economy (GDP) while cutting emissions, and does that still hold when emissions from imported goods are counted?

The focus is clean Python design: data loading, cleaning, analysis, and plotting live in a small package (`src/carbon_tracker/`), notebooks only call it, and the cleaning rules are unit-tested.

## Dataset
**Our World in Data — CO₂ and Greenhouse Gas Emissions** ([github.com/owid/co2-data](https://github.com/owid/co2-data)), licensed CC BY 4.0.

- ~50,000 rows × 79 columns; one row per country (or region) per year, 1750–2024
- Includes total, per-capita, per-GDP, cumulative and consumption-based CO₂; emissions by fuel; population and GDP
- Compiled by Our World in Data from the Global Carbon Project, the Energy Institute, the Maddison Project (GDP) and UN population data

The data is **not** stored in this repo. See [`data/README.md`](data/README.md) for download instructions, or run:

```bash
python data/download_data.py
```

## Repository structure
```
carboncoders-owid-co2/
├── data/
│   ├── README.md             # where the data comes from and how to download it
│   └── download_data.py      # downloads the CSV into data/raw/ (git-ignored)
├── notebooks/
│   └── Project_Assignment_02.ipynb   # loading, cleaning, first visualizations
├── src/carbon_tracker/
│   ├── data_loader.py        # download, cache, load and validate the CSV
│   ├── cleaning.py           # separate countries from regions, filter, derive columns
│   ├── analysis.py           # rankings and the decoupling table
│   └── plots.py              # reusable matplotlib charts
├── tests/
│   └── test_cleaning.py      # unit tests for cleaning and analysis
├── figures/                  # charts exported from the notebook
├── requirements.txt
└── .gitignore
```

# carboncoders-owid-co2
# carboncoders-owid-co2
# carboncoders-owid-co2
# carboncoders-owid-co2
# carboncoders-owid-co2
# carboncoders-owid-co2
