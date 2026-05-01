"""Auto-generated captions from latest data."""

import pandas as pd


def _latest_stats(df: pd.DataFrame) -> dict:
    row = df.dropna(subset=["yoy_3m", "yoy_12m"]).iloc[-1]
    prev = df.dropna(subset=["value"]).iloc[-2]
    mom = (row["value"] - prev["value"]) / prev["value"]
    return {
        "date": row["date"].strftime("%B %Y"),
        "yoy_3m": row["yoy_3m"] * 100,
        "yoy_12m": row["yoy_12m"] * 100,
        "mom": mom * 100,
        "level": int(row["value"]),
    }


def tweet(df: pd.DataFrame) -> str:
    s = _latest_stats(df)
    return (
        f"New firm formation ({s['date']}): "
        f"3-mo avg {s['yoy_3m']:+.1f}% YoY, "
        f"12-mo avg {s['yoy_12m']:+.1f}% YoY, "
        f"{s['mom']:+.1f}% MoM. "
        f"{s['level']:,} applications filed."
    )


def blog_blurb(df: pd.DataFrame) -> str:
    s = _latest_stats(df)
    return (
        f"In {s['date']}, total business applications came in at {s['level']:,} — "
        f"{s['mom']:+.1f}% from the prior month. "
        f"The 3-month trailing average is {s['yoy_3m']:+.1f}% year-over-year; "
        f"the 12-month average sits at {s['yoy_12m']:+.1f}%. "
        f"The post-pandemic surge in formation has largely normalized, "
        f"though levels remain elevated relative to the 2017–2019 baseline."
    )
