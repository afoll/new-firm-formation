"""Smoke test: chart builds without error."""

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "code"))

from transform import run_transforms
from plot import build_figure, build_square_figure


@pytest.fixture
def sample_df():
    import openpyxl
    wb = openpyxl.load_workbook(
        Path(__file__).resolve().parent.parent / "reference" / "New Firm Formation.xlsx",
        data_only=True,
    )
    ws = wb["Monthly"]
    rows = list(ws.iter_rows(min_row=2, values_only=True))
    df = pd.DataFrame(rows, columns=["date", "value", "a", "b", "c", "d"])
    df["date"] = pd.to_datetime(df["date"])
    return run_transforms(df[["date", "value"]])


def test_build_figure_returns_figure(sample_df):
    import matplotlib.pyplot as plt
    fig = build_figure(sample_df)
    assert fig is not None
    assert len(fig.axes) >= 1
    plt.close(fig)


def test_build_square_figure_returns_figure(sample_df):
    import matplotlib.pyplot as plt
    fig = build_square_figure(sample_df)
    assert fig is not None
    assert len(fig.axes) >= 1
    plt.close(fig)
