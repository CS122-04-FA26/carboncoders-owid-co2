# Data

The dataset is **not stored in this repository** (the CSV is ~14 MB and updated yearly). Download it with the steps below.

## Dataset

- **Name:** Our World in Data — CO₂ and Greenhouse Gas Emissions
- **Source:** https://github.com/owid/co2-data
- **Direct CSV:** https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv
- **Codebook (column definitions):** https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-codebook.csv
- **License:** Creative Commons BY 4.0 (free to use with attribution)
- **Size:** ~50,000 rows × 79 columns; one row per country (or region) per year, 1750–2024

## How to download

**Option 1 — script (recommended).** From the repository root:

```bash
python data/download_data.py
```

This saves `owid-co2-data.csv` and `owid-co2-codebook.csv` into `data/raw/`. The notebook also calls the same code automatically if the file is missing.

**Option 2 — manually.** Download the two files from the links above and place them in `data/raw/`.

`data/raw/` is listed in `.gitignore`, so the files will never be committed by accident.

## Notes on the data

- CO₂ values are in **million tonnes**; per-capita values are in **tonnes per person**.
- The file mixes countries with aggregate rows (World, continents, EU, income groups). Aggregates have no `iso_code`, except that Kosovo is a country without one; see `src/carbon_tracker/cleaning.py`.
- The `gdp` column ends in **2022**, while emissions go to 2024.
