"""Pull raw series from FRED's public CSV endpoint."""

import io
from datetime import date
from pathlib import Path

import pandas as pd
import requests

FRED_CSV = "https://fred.stlouisfed.org/graph/fredgraph.csv"
RAW_DIR = Path(__file__).resolve().parent.parent / "raw-data"


def fetch_series(series_id: str) -> pd.DataFrame:
    resp = requests.get(
        FRED_CSV,
        params={"id": series_id},
        headers={"User-Agent": "follett-econ/0.1"},
        timeout=30,
    )
    resp.raise_for_status()
    df = pd.read_csv(io.StringIO(resp.text), parse_dates=["observation_date"])
    df = df.rename(columns={"observation_date": "date", series_id: "value"})
    df["value"] = pd.to_numeric(df["value"], errors="coerce")
    df = df.dropna(subset=["value"])
    return df


def save_raw(df: pd.DataFrame, series_id: str) -> Path:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    path = RAW_DIR / f"{series_id}_{date.today()}.parquet"
    df.to_parquet(path, index=False)
    return path


def pull_and_save(series_id: str) -> tuple[pd.DataFrame, Path]:
    df = fetch_series(series_id)
    path = save_raw(df, series_id)
    return df, path
