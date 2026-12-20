
from pathlib import Path
import pandas as pd
import json

BASE_DIR = Path(__file__).resolve().parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

DATASETS = [
    "aum_by_fund_house.csv",
    "scheme_performance.csv",
    "industry_folio_count.csv",
    "category_inflows.csv",
    "monthly_sip_inflows.csv",
    "nav_history.csv",
    "fund_master.csv",
    "benchmark_indices.csv",
    "portfolio_holdings.csv",
    "investor_transactions.csv"
]


def main():

    loaded = {}
    summaries = []

    for filename in DATASETS:

        path = RAW_DIR / filename

        if not path.exists():
            raise FileNotFoundError(
                f"Required dataset not found: {path}"
            )

        df = pd.read_csv(path)

        loaded[filename] = df

        print("\n" + "=" * 80)
        print("DATASET:", filename)

        print("Shape:")
        print(df.shape)

        print("\nData types:")
        print(df.dtypes)

        print("\nFirst five rows:")
        print(df.head())

        print("\nMissing values:")
        print(df.isna().sum())

        print("\nExact duplicate rows:")
        print(df.duplicated().sum())

        summaries.append({
            "dataset": filename,
            "rows": int(df.shape[0]),
            "columns": int(df.shape[1]),
            "missing_cells": int(df.isna().sum().sum()),
            "duplicate_rows": int(df.duplicated().sum())
        })

    master = loaded["fund_master.csv"]

    print("\n" + "=" * 80)
    print("FUND MASTER EXPLORATION")

    print("\nFUND HOUSES:")
    print(sorted(master["fund_house"].dropna().unique()))

    print("\nCATEGORIES:")
    print(sorted(master["category"].dropna().unique()))

    print("\nSUB-CATEGORIES:")
    print(sorted(master["sub_category"].dropna().unique()))

    print("\nRISK GRADES:")
    print(sorted(master["risk_category"].dropna().unique()))

    nav = loaded["nav_history.csv"]

    master_codes = set(
        master["amfi_code"].dropna().astype(int)
    )

    nav_codes = set(
        nav["amfi_code"].dropna().astype(int)
    )

    missing_in_nav = sorted(master_codes - nav_codes)
    extra_in_nav = sorted(nav_codes - master_codes)

    validation = {
        "fund_master_unique_codes": len(master_codes),
        "nav_history_unique_codes": len(nav_codes),
        "missing_in_nav_history": missing_in_nav,
        "extra_in_nav_history": extra_in_nav,
        "duplicate_amfi_codes_in_fund_master":
            int(master["amfi_code"].duplicated().sum()),
        "duplicate_amfi_code_date_pairs_in_nav_history":
            int(nav.duplicated(["amfi_code", "date"]).sum())
    }

    print("\nAMFI CODE VALIDATION:")
    print(json.dumps(validation, indent=4))

    sip = loaded["monthly_sip_inflows.csv"]

    sip_missing = (
        sip.loc[
            sip["yoy_growth_pct"].isna(),
            "month"
        ].astype(str).tolist()
    )

    quality = {
        "dataset_summary": summaries,

        "amfi_validation": validation,

        "fund_master": {
            "unique_fund_houses":
                int(master["fund_house"].nunique()),

            "categories":
                sorted(master["category"].dropna().unique().tolist()),

            "sub_categories":
                sorted(master["sub_category"].dropna().unique().tolist()),

            "risk_grades":
                sorted(master["risk_category"].dropna().unique().tolist())
        },

        "monthly_sip_missing_yoy_months": sip_missing
    }

    report_path = REPORT_DIR / "data_quality_summary.json"

    report_path.write_text(
        json.dumps(quality, indent=4),
        encoding="utf-8"
    )

    summary_df = pd.DataFrame(summaries)

    summary_path = (
        PROCESSED_DIR / "dataset_inspection_summary.csv"
    )

    summary_df.to_csv(
        summary_path,
        index=False
    )

    print("\n" + "=" * 80)
    print("DATA INSPECTION COMPLETED SUCCESSFULLY!")

    print("\nSaved files:")
    print(report_path)
    print(summary_path)

    if missing_in_nav or extra_in_nav:
        raise ValueError(
            "AMFI code validation failed. "
            "Please review the data quality report."
        )

    print("\nAMFI VALIDATION PASSED!")


if __name__ == "__main__":
    main()
