"""Transforms for BABATOTALNSAUS: moving averages, YoY % change, baseline."""

import pandas as pd


def add_moving_averages(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df = df.sort_values("date").reset_index(drop=True)
    df["ma_3m"] = df["value"].rolling(3).mean()
    df["ma_12m"] = df["value"].rolling(12).mean()
    return df


def add_yoy_pct_change(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["yoy_3m"] = df["ma_3m"].pct_change(12)
    df["yoy_12m"] = df["ma_12m"].pct_change(12)
    return df


def add_baseline_2017_2019(df: pd.DataFrame) -> pd.DataFrame:
    """Same-calendar-month average of 2017-2019 values."""
    df = df.copy()
    mask = df["date"].dt.year.between(2017, 2019)
    baseline = df.loc[mask].groupby(df.loc[mask, "date"].dt.month)["value"].mean()
    df["baseline_2017_2019"] = df["date"].dt.month.map(baseline)
    return df


def run_transforms(df: pd.DataFrame) -> pd.DataFrame:
    df = add_moving_averages(df)
    df = add_yoy_pct_change(df)
    df = add_baseline_2017_2019(df)
    return df
