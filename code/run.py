"""End-to-end pipeline: pull -> transform -> plot -> render -> caption."""

from datetime import date
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

from pull import pull_and_save
from transform import run_transforms
from plot import (
    build_figure, build_square_figure,
    build_hp_figure, build_hp_square_figure,
)
from render import render_set
from caption import tweet, blog_blurb

SERIES_TOTAL = "BABATOTALNSAUS"
SERIES_HP = "BAHBATOTALNSAUS"
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "outputs"


def _pull_and_transform(series_id: str):
    print(f"Pulling {series_id} from FRED...")
    df, raw_path = pull_and_save(series_id)
    print(f"  Raw data: {raw_path} ({len(df)} observations)")
    return run_transforms(df)


def main():
    df_total = _pull_and_transform(SERIES_TOTAL)
    df_hp = _pull_and_transform(SERIES_HP)

    df = df_total.merge(df_hp, on="date", suffixes=("", "_hp"))

    data_dir = OUTPUT_DIR / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    parquet_path = data_dir / f"{date.today()}.parquet"
    df.to_parquet(parquet_path, index=False)
    print(f"  Snapshot: {parquet_path}")

    print("Building charts...")
    fig_total_l = build_figure(df)
    fig_total_sq = build_square_figure(df)
    fig_hp_l = build_hp_figure(df)
    fig_hp_sq = build_hp_square_figure(df)

    print("Rendering PNGs...")
    paths = {}
    paths.update(render_set(fig_total_l, fig_total_sq, "total"))
    paths.update(render_set(fig_hp_l, fig_hp_sq, "high_propensity"))
    for name, path in paths.items():
        print(f"  {name}: {path}")

    print("\n--- Tweet ---")
    print(tweet(df))
    print("\n--- Blog blurb ---")
    print(blog_blurb(df))

    import matplotlib.pyplot as plt
    for fig in [fig_total_l, fig_total_sq, fig_hp_l, fig_hp_sq]:
        plt.close(fig)
    print("\nDone.")


if __name__ == "__main__":
    main()
