# BlueStock Market Internship — Week 1

## Project: Data Ingestion and Quality Checks

This project uses the ten CSV datasets supplied for the internship assignment. The raw inputs are stored unchanged in `data/raw/`.

## Folder structure
```text
data/raw/          Original supplied CSVs and downloaded MFAPI NAV files
data/processed/    Generated inspection summaries
notebooks/         JupyterLab notebook(s)
sql/               SQL work for later tasks
dashboard/         Dashboard work for later tasks
reports/           Data quality reports
data_ingestion.py  Loads and inspects the ten CSVs; validates AMFI codes
live_nav_fetch.py  Fetches NAV history for the six assigned scheme codes
requirements.txt   Python dependencies
```

## Run in JupyterLab
1. Open this folder in JupyterLab.
2. In a notebook cell run `%pip install -r requirements.txt`.
3. Run `!python data_ingestion.py`.
4. When internet access is available, run `!python live_nav_fetch.py`.

The MFAPI script writes one CSV per scheme plus `mfapi_nav_all_six.csv` under `data/raw/`. It does not fabricate data if the API is unavailable; it reports the network/API error instead.

## AMFI code note
AMFI scheme codes are identifiers. This project validates membership across datasets; it does not infer fund house or category from the digits.

## Initial data quality notes
- 10 source datasets; 87,527 rows and 80 columns in total.
- No exact duplicate rows were observed in the supplied files.
- The first 12 months in `monthly_sip_inflows.csv` have missing `yoy_growth_pct`; this is retained as missing because a prior-year comparison may not be available.
- Every one of the 40 distinct codes in `fund_master.csv` appears in `nav_history.csv`; there are no extra NAV-history codes.
- Date columns are initially strings and should be parsed to dates for date-based analysis.

## Git
After reviewing the files, initialise Git and commit the work:
```bash
git init
git add .
git commit -m "Day 1: Data ingestion complete"
```
To publish to GitHub, create an empty repository on GitHub and add its URL as `origin`, then push the `main` branch. Do not put passwords or access tokens in this project.
