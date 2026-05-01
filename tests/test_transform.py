"""Validate transforms against a known fixture from the reference XLSX."""

import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "code"))

from transform import run_transforms

REFERENCE = Path(__file__).resolve().parent.parent / "reference" / "New Firm Formation.xlsx"


@pytest.fixture
def reference_df():
    import openpyxl
    wb = openpyxl.load_workbook(REFERENCE, data_only=True)
    ws = wb["Monthly"]
    rows = list(ws.iter_rows(min_row=2, values_only=True))
    df = pd.DataFrame(
        rows,
        columns=["date", "value", "ma_3m_ref", "ma_12m_ref", "yoy_3m_ref", "yoy_12m_ref"],
    )
    df["date"] = pd.to_datetime(df["date"])
    return df


def test_moving_averages_match(reference_df):
    df = run_transforms(reference_df[["date", "value"]].copy())
    merged = df.merge(
        reference_df[["date", "ma_3m_ref", "ma_12m_ref"]], on="date"
    )
    valid = merged.dropna(subset=["ma_3m", "ma_3m_ref"])
    assert len(valid) > 200
    assert (valid["ma_3m"] - valid["ma_3m_ref"]).abs().max() < 0.01

    valid12 = merged.dropna(subset=["ma_12m", "ma_12m_ref"])
    assert (valid12["ma_12m"] - valid12["ma_12m_ref"]).abs().max() < 0.01


def test_yoy_pct_change_match(reference_df):
    df = run_transforms(reference_df[["date", "value"]].copy())
    merged = df.merge(
        reference_df[["date", "yoy_3m_ref", "yoy_12m_ref"]], on="date"
    )
    valid = merged.dropna(subset=["yoy_3m", "yoy_3m_ref"])
    assert len(valid) > 200
    assert (valid["yoy_3m"] - valid["yoy_3m_ref"]).abs().max() < 1e-10

    valid12 = merged.dropna(subset=["yoy_12m", "yoy_12m_ref"])
    assert (valid12["yoy_12m"] - valid12["yoy_12m_ref"]).abs().max() < 1e-10


def test_baseline_populated(reference_df):
    df = run_transforms(reference_df[["date", "value"]].copy())
    baseline_rows = df.dropna(subset=["baseline_2017_2019"])
    assert len(baseline_rows) == len(df)
    assert baseline_rows["baseline_2017_2019"].min() > 0
