# BlueStock Week 1 — Initial Data Quality Summary

## Scope
Inspection of the 10 CSV files supplied for the Week 1 assignment.

## Dataset inventory
| Dataset | Rows | Columns | Missing cells | Exact duplicate rows |
|---|---:|---:|---:|---:|
| aum_by_fund_house.csv | 90 | 5 | 0 | 0 |
| scheme_performance.csv | 40 | 19 | 0 | 0 |
| industry_folio_count.csv | 21 | 6 | 0 | 0 |
| category_inflows.csv | 144 | 3 | 0 | 0 |
| monthly_sip_inflows.csv | 48 | 6 | 12 | 0 |
| nav_history.csv | 46,000 | 3 | 0 | 0 |
| fund_master.csv | 40 | 15 | 0 | 0 |
| benchmark_indices.csv | 8,050 | 3 | 0 | 0 |
| portfolio_holdings.csv | 322 | 8 | 0 | 0 |
| investor_transactions.csv | 32,778 | 13 | 0 | 0 |
| **Total** | **87,527** | **80** | **12** | **0** |

## Fund master profile
- 40 schemes and 10 distinct fund houses.
- Categories: Equity, Debt.
- Sub-categories: ELSS, Flexi Cap, Gilt, Index, Index/ETF, Large & Mid Cap, Large Cap, Liquid, Mid Cap, Short Duration, Small Cap, Value.
- Risk grades: Low, Moderate, Moderately High, High, Very High.
- Plans: Direct and Regular.

## AMFI code validation
- Unique codes in fund_master.csv: 40.
- Unique codes in nav_history.csv: 40.
- Fund master codes absent from NAV history: 0.
- NAV history codes absent from fund master: 0.
- Duplicate AMFI codes in fund master: 0.
- Duplicate (AMFI code, date) pairs in NAV history: 0.
- All 40 NAV-history codes have 1,150 records each, with dates from 2022-01-03 to 2026-05-29.

## Observations and items to review
1. `monthly_sip_inflows.csv` has missing `yoy_growth_pct` for January–December 2022 (12 values). These may be unavailable because a prior-year comparison period is not included. Do not fill them without a documented rule.
2. All source date fields are stored as object/string in the initial Pandas read; parse them to datetime before time-series analysis.
3. Portfolio holding weights sum to approximately 100% per scheme, with small differences (about 99.98%–100.02%) consistent with displayed rounding.
4. The 10 datasets have no exact duplicate rows. Key-level duplicate checks also found no repeated fund master AMFI codes, NAV (code,date) pairs, category-month pairs, or holding (code,symbol,date) keys.
5. `nav_history.csv` covers 2022-01-03 through 2026-05-29; `investor_transactions.csv` covers 2024-01-01 through 2025-05-30; holdings are dated 2025-12-31. These source periods differ and should be considered when joining or comparing datasets.
6. AMFI scheme codes are treated as numeric identifiers. Their digits are not decoded into fund-house/category attributes.

## MFAPI status
The live API request could not be completed from this execution environment because outbound DNS/network access to `api.mfapi.in` was unavailable. The included `live_nav_fetch.py` script is ready to run from JupyterLab with internet access. It fetches codes 125497, 119551, 120503, 118632, 119092, and 120841 and saves per-scheme and combined raw CSV files. Live NAV results have not been fabricated or marked complete.
