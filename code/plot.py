"""Chart construction for new firm formation YoY analysis."""

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.ticker as mticker
import pandas as pd
from matplotlib.font_manager import FontProperties

from theme import (
    TEAL_DEEP, OCHRE_DUSTY, GRAY_WARM, GRAY_DARK,
    apply_theme, font_title, font_subtitle, font_body,
)

ANNOTATIONS = [
    {
        "date": "2008-09-01",
        "text": "Sep'08: Lehman\ncollapses",
        "offset": (30, 50),
        "sq_offset": (-70, -55),
    },
    {
        "date": "2020-03-01",
        "text": "Mar'20: WHO declares\nCovid-19 a global pandemic",
        "offset": (-80, -50),
        "sq_offset": (-110, -45),
    },
    {
        "date": "2021-05-01",
        "text": "May'21: CDC lifts masking\nguidance for fully vaccinated",
        "offset": (25, 35),
        "sq_offset": (30, 40),
    },
    {
        "date": "2025-11-01",
        "text": "Nov'25: Anthropic\nreleases Opus 4.5",
        "offset": (-100, 40),
        "sq_offset": (-110, 50),
        "bold": True,
    },
]

TOTAL_TITLE = "U.S. New Firm Formation: Year-over-Year Change"
TOTAL_SUBTITLE = (
    "New business applications show highest year-over-year growth ever "
    "outside of Covid-impacted years"
)
TOTAL_SOURCE = "Source: U.S. Census Bureau via FRED (BABATOTALNSAUS)"

HP_TITLE = "U.S. High-Propensity Business Applications: Year-over-Year Change"
HP_SUBTITLE = (
    "Applications with characteristics of becoming employer firms — "
    "the wedge vs. total isolates sole-prop LLC formations"
)
HP_SOURCE = "Source: U.S. Census Bureau via FRED (BAHBATOTALNSAUS)"

METHOD_NOTE = (
    "3-month and 12-month trailing averages of monthly NSA levels, "
    "then year-over-year percent change."
)
ATTRIBUTION = "Chart by Andrew Follett"


def _draw_lines(ax, plot_df, prefix=""):
    yoy_3m = f"yoy_3m{prefix}"
    yoy_12m = f"yoy_12m{prefix}"

    # Riso misregistration ghosts
    ax.plot(
        plot_df["date"], plot_df[yoy_12m] * 100,
        color=TEAL_DEEP, alpha=0.08, linewidth=2.8,
    )
    ax.plot(
        plot_df["date"], plot_df[yoy_3m] * 100,
        color=OCHRE_DUSTY, alpha=0.08, linewidth=2.0,
    )

    ax.plot(
        plot_df["date"], plot_df[yoy_12m] * 100,
        color=TEAL_DEEP, linewidth=2.2, label="12-month moving avg.",
    )
    ax.plot(
        plot_df["date"], plot_df[yoy_3m] * 100,
        color=OCHRE_DUSTY, linewidth=1.4, label="3-month moving avg.",
    )
    ax.axhline(0, color=GRAY_WARM, linewidth=0.5, alpha=0.5)


def _style_axes(ax, y_min=-20, y_max=100, y_step=20):
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right", **font_body())

    ax.set_ylim(y_min, y_max)
    ax.yaxis.set_major_locator(mticker.MultipleLocator(y_step))
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v:+.0f}%"))

    ax.grid(axis="y", linewidth=0.4, alpha=0.3)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def _add_annotations(ax, plot_df, prefix="", fontsize=8.5, square=False):
    yoy_3m = f"yoy_3m{prefix}"
    for ann in ANNOTATIONS:
        ann_date = pd.Timestamp(ann["date"])
        row = plot_df.loc[(plot_df["date"] - ann_date).abs().idxmin()]
        y_val = row[yoy_3m] * 100
        offset = ann.get("sq_offset", ann["offset"]) if square else ann["offset"]
        weight = "bold" if ann.get("bold") else "normal"
        ax.annotate(
            ann["text"],
            xy=(row["date"], y_val),
            xytext=offset,
            textcoords="offset points",
            fontsize=fontsize,
            fontweight=weight,
            color=GRAY_DARK,
            arrowprops=dict(
                arrowstyle="-", color=GRAY_WARM,
                linewidth=0.6, alpha=0.6,
            ),
            **font_body(),
        )


def _add_footer(fig, plot_df, source):
    last_date = plot_df["date"].max().strftime("%B %Y")
    fig.text(
        0.08, 0.02, f"{source}\n{METHOD_NOTE}",
        ha="left", va="bottom", fontsize=8, color=GRAY_DARK, **font_body(),
    )
    fig.text(
        0.92, 0.02, f"{ATTRIBUTION}\nData through {last_date}",
        ha="right", va="bottom", fontsize=8, color=GRAY_DARK, **font_body(),
    )


def _build_landscape(df, prefix, title, subtitle, source, y_max=100):
    apply_theme()
    plot_df = df.dropna(
        subset=[f"yoy_3m{prefix}", f"yoy_12m{prefix}"]
    ).copy()

    fig, ax = plt.subplots(figsize=(14, 7))
    _draw_lines(ax, plot_df, prefix=prefix)
    _style_axes(ax, y_max=y_max)
    _add_annotations(ax, plot_df, prefix=prefix)

    ax.legend(
        loc="upper center", bbox_to_anchor=(0.5, -0.0675), ncol=2,
        prop=FontProperties(family="Inter", size=11),
    )

    fig.text(0.5, 0.96, title, ha="center", va="top", fontsize=20, **font_title())
    fig.text(
        0.5, 0.92, subtitle,
        ha="center", va="top", fontsize=13, color=GRAY_DARK, **font_subtitle(),
    )
    _add_footer(fig, plot_df, source)
    fig.subplots_adjust(top=0.88, bottom=0.18, left=0.08, right=0.95)
    return fig


def _build_square(df, prefix, title, subtitle, source, y_max=100):
    apply_theme()
    plot_df = df.dropna(
        subset=[f"yoy_3m{prefix}", f"yoy_12m{prefix}"]
    ).copy()

    fig, ax = plt.subplots(figsize=(10, 10))
    _draw_lines(ax, plot_df, prefix=prefix)
    _style_axes(ax, y_max=y_max)
    _add_annotations(ax, plot_df, prefix=prefix, fontsize=8, square=True)

    ax.xaxis.set_major_locator(mdates.YearLocator(2))

    ax.legend(
        loc="upper center", bbox_to_anchor=(0.5, -0.055), ncol=2,
        prop=FontProperties(family="Inter", size=11),
    )

    fig.text(0.5, 0.96, title, ha="center", va="top", fontsize=19, **font_title())
    fig.text(
        0.5, 0.935, subtitle,
        ha="center", va="top", fontsize=12, color=GRAY_DARK, **font_subtitle(),
    )
    _add_footer(fig, plot_df, source)
    fig.subplots_adjust(top=0.90, bottom=0.14, left=0.10, right=0.95)
    return fig


def build_figure(df: pd.DataFrame) -> plt.Figure:
    return _build_landscape(df, "", TOTAL_TITLE, TOTAL_SUBTITLE, TOTAL_SOURCE)


def build_square_figure(df: pd.DataFrame) -> plt.Figure:
    return _build_square(df, "", TOTAL_TITLE, TOTAL_SUBTITLE, TOTAL_SOURCE)


def build_hp_figure(df: pd.DataFrame) -> plt.Figure:
    return _build_landscape(df, "_hp", HP_TITLE, HP_SUBTITLE, HP_SOURCE)


def build_hp_square_figure(df: pd.DataFrame) -> plt.Figure:
    return _build_square(df, "_hp", HP_TITLE, HP_SUBTITLE, HP_SOURCE)
