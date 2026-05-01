"""End-to-end pipeline: pull -> transform -> plot -> render -> caption."""

import sys
from datetime import date
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

from pull import pull_and_save
from transform import run_transforms
from plot import build_figure, build_square_figure
from render import render_all
from caption import tweet, blog_blurb

SERIES_ID = "BABATOTALNSAUS"
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "outputs"


def main():
    print(f"Pulling {SERIES_ID} from FRED...")
    df, raw_path = pull_and_save(SERIES_ID)
    print(f"  Raw data: {raw_path} ({len(df)} observations)")

    print("Running transforms...")
    df = run_transforms(df)

    data_dir = OUTPUT_DIR / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    parquet_path = data_dir / f"{date.today()}.parquet"
    df.to_parquet(parquet_path, index=False)
    print(f"  Snapshot: {parquet_path}")

    print("Building charts...")
    fig_landscape = build_figure(df)
    fig_square = build_square_figure(df)

    print("Rendering PNGs...")
    paths = render_all(fig_landscape, fig_square)
    for name, path in paths.items():
        print(f"  {name}: {path}")

    print("\n--- Tweet ---")
    print(tweet(df))
    print("\n--- Blog blurb ---")
    print(blog_blurb(df))

    import matplotlib.pyplot as plt
    plt.close(fig_landscape)
    plt.close(fig_square)
    print("\nDone.")


if __name__ == "__main__":
    main()
