from pathlib import Path
import time
import requests
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)
SCHEMES = {
    125497: "HDFC Top 100 Direct",
    119551: "SBI Bluechip",
    120503: "ICICI Bluechip",
    118632: "Nippon Large Cap",
    119092: "Axis Bluechip",
    120841: "Kotak Bluechip",
}
BASE_URL = "https://api.mfapi.in/mf/{}"

def fetch_scheme(session, code, name):
    url = BASE_URL.format(code)
    response = session.get(url, timeout=30)
    response.raise_for_status()
    payload = response.json()
    if payload.get("status") != "SUCCESS" or not isinstance(payload.get("data"), list):
        raise ValueError(f"Unexpected API response for {code}: {payload}")
    meta = payload.get("meta", {})
    rows = []
    for item in payload["data"]:
        rows.append({"amfi_code": int(code), "scheme_name": meta.get("scheme_name", name),
                     "fund_house": meta.get("fund_house"),
                     "date": pd.to_datetime(item["date"], dayfirst=True, errors="coerce"),
                     "nav": pd.to_numeric(item["nav"], errors="coerce")})
    df = pd.DataFrame(rows)
    if df.empty:
        raise ValueError(f"No NAV records returned for scheme {code}")
    if df["date"].isna().any() or df["nav"].isna().any():
        raise ValueError(f"Invalid date or NAV values returned for scheme {code}")
    out = RAW_DIR / f"mfapi_nav_{code}.csv"
    df.to_csv(out, index=False, date_format="%Y-%m-%d")
    print(f"Saved {len(df):,} rows for {code} ({name}) -> {out}")
    return df

def main():
    frames = []
    with requests.Session() as session:
        session.headers.update({"User-Agent": "BlueStock-Week1-DataIngestion/1.0"})
        for i, (code, name) in enumerate(SCHEMES.items()):
            try:
                frames.append(fetch_scheme(session, code, name))
            except requests.RequestException as exc:
                raise RuntimeError(f"Network/API request failed for scheme {code}. Check internet access and rerun.") from exc
            if i < len(SCHEMES) - 1:
                time.sleep(1)  # Be considerate to the public API.
    combined = pd.concat(frames, ignore_index=True)
    combined.to_csv(RAW_DIR / "mfapi_nav_all_six.csv", index=False, date_format="%Y-%m-%d")
    print(f"Combined file saved: {len(combined):,} rows")

if __name__ == "__main__":
    main()
