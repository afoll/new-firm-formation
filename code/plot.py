"""Chart construction for new firm formation YoY analysis."""

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.ticker as mticker
import pandas as pd
from matplotlib.font_manager import FontProperties

from theme import (
    TEAL_DEEP, OCHRE_DUSTY, GRAY_WARM,
    apply_theme, font_title, font_subtitle, font_body,
)

ANNOTATIONS = [
    {
        "date": "2008-09-01",
        "text": "Sep’08: Lehman Brothers\ncollapses",
        "offset": (30, 50),
    },
    {
        "date": "2010-06-01",
        "text": "Jun’10: ACA signed;\npost-GFC trough",
        "offset": (-60, -60),
    },
    {
        "date": "2017-01-01",
        "text": "Jan’17: TCJA anticipation\nbegins",
        "offset": (30, 50),
    },
    {
        "date": "2020-07-01",
        "text": "Jul’20: Pandemic\nbusiness surge",
        "offset": (-80, 40),
    },
    {
        "date": "2021-03-01",
        "text": "Mar’21: ARPA stimulus\n+ peak formation",
        "offset": (20, 30),
    },
    {
        "date": "2023-06-01",
        "text": "Jun’23: Post-surge\nnormalization",
        "offset": (30, -50),
    },
    {
        "date": "2025-11-01",
        "text": "Nov’25: Anthropic releases\nOpus 4.5",
        "offset": (-100, 40),
    },
]

TITLE = "New Firm Formation: Year-over-Year Change"
SUBTITLE = "Business Applications for All NAICS, moving-average smoothed"
SOURCE = "Source: U.S. Census Bureau via FRED (BABATOTALNSAUS)"
METHOD_NOTE = (
    "3-month and 12-month trailing averages of monthly NSA levels, "
    "then year-over-year percent change."
)
ATTRIBUTION = "Chart by Andrew Follett"


def _draw_lines(ax, plot_df):
    ax.plot(
        plot_df["date"], plot_df["yoy_12m"] * 100,
        color=TEAL_DEEP, alpha=0.08, linewidth=2.8,
    )
    ax.plot(
        plot_df["date"], plot_df["yoy_3m"] * 100,
        color=OCHRE_DUSTY, alpha=0.08, linewidth=2.0,
    )
    ax.plot(
        plot_df["date"], plot_df["yoy_12m"] * 100,
        color=TEAL_DEEP, linewidth=2.2, label="12-month moving avg.",
    )
    ax.plot(
        plot_df["date"], plot_df["yoy_3m"] * 100,
        color=OCHRE_DUSTY, linewidth=1.4, label="3-month moving avg.",
    )
    ax.axhline(0, color=GRAY_WARM, linewidth=0.5, alpha=0.5)


def _style_axes(ax, plot_df):
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right", **font_body())

    y_min = (plot_df["yoy_3m"].min() * 100) - 10
    y_max = (plot_df["yoy_3m"].max() * 100) + 10
    y_min = 20 * (y_min // 20)
    y_max = 20 * ((y_max // 20) + 1)
    ax.set_ylim(y_min, y_max)
    ax.yaxis.set_major_locator(mticker.MultipleLocator(20))
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v:+.0f}%"))

    ax.grid(axis="y", linewidth=0.4, alpha=0.3)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def _add_annotations(ax, plot_df, fontsize=7.5):
    for ann in ANNOTATIONS:
        ann_date = pd.Timestamp(ann["date"])
        row = plot_df.loc[(plot_df["date"] - ann_date).abs().idxmin()]
        y_val = row["yoy_3m"] * 100
        ax.annotate(
            ann["text"],
            xy=(row["date"], y_val),
            xytext=ann["offset"],
            textcoords="offset points",
            fontsize=fontsize,
            color=GRAY_WARM,
            arrowprops=dict(
                arrowstyle="-", color=GRAY_WARM,
                linewidth=0.6, alpha=0.6,
            ),
            **font_body(),
        )


def build_figure(df: pd.DataFrame) -> plt.Figure:
    apply_theme()
    plot_df = df.dropna(subset=["yoy_3m", "yoy_12m"]).copy()

    fig, ax = plt.subplots(figsize=(14, 7))
    _draw_lines(ax, plot_df)
    _style_axes(ax, plot_df)
    _add_annotations(ax, plot_df)

    ax.legend(
        loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=2,
        prop=FontProperties(family="Inter", size=9),
    )

    fig.text(0.5, 0.96, TITLE, ha="center", va="top", fontsize=18, **font_title())
    fig.text(
        0.5, 0.925, SUBTITLE,
        ha="center", va="top", fontsize=11, color=GRAY_WARM, **font_subtitle(),
    )
    fig.text(
        0.08, 0.02, f"{SOURCE}\n{METHOD_NOTE}",
        ha="left", va="bottom", fontsize=7, color=GRAY_WARM, **font_body(),
    )
    last_date = plot_df["date"].max().strftime("%B %Y")
    fig.text(
        0.92, 0.02, f"{ATTRIBUTION}\nData through {last_date}",
        ha="right", va="bottom", fontsize=7, color=GRAY_WARM, **font_body(),
    )

    fig.subplots_adjust(top=0.88, bottom=0.18, left=0.08, right=0.95)
    return fig


def build_square_figure(df: pd.DataFrame) -> plt.Figure:
    """Square layout for mobile feeds — taller margins, stacked footer."""
    apply_theme()
    plot_df = df.dropna(subset=["yoy_3m", "yoy_12m"]).copy()

    fig, ax = plt.subplots(figsize=(10, 10))
    _draw_lines(ax, plot_df)
    _style_axes(ax, plot_df)
    _add_annotations(ax, plot_df, fontsize=7)

    ax.xaxis.set_major_locator(mdates.YearLocator(2))

    ax.legend(
        loc="upper center", bbox_to_anchor=(0.5, -0.10), ncol=2,
        prop=FontProperties(family="Inter", size=9),
    )

    fig.text(0.5, 0.96, TITLE, ha="center", va="top", fontsize=17, **font_title())
    fig.text(
        0.5, 0.935, SUBTITLE,
        ha="center", va="top", fontsize=10, color=GRAY_WARM, **font_subtitle(),
    )

    last_date = plot_df["date"].max().strftime("%B %Y")
    footer = f"{SOURCE}\n{METHOD_NOTE}\n{ATTRIBUTION}  ·  Data through {last_date}"
    fig.text(
        0.5, 0.02, footer,
        ha="center", va="bottom", fontsize=6.5, color=GRAY_WARM, **font_body(),
    )

    fig.subplots_adjust(top=0.90, bottom=0.14, left=0.10, right=0.95)
    return fig
