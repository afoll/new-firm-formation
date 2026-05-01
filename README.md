# New Firm Formation Monitor

Publication-quality charts tracking U.S. business applications (BABATOTALNSAUS) from FRED. Part of an ongoing series of macro/labor/AI-economics analyses.

## Quick start

```bash
pip install -e ".[dev]"
cd code
python run.py
```

Outputs land in `outputs/renders/` (PNGs) and `outputs/data/` (parquet snapshots). Raw FRED pulls are saved to `raw-data/`.

No API key needed — pulls directly from FRED's public CSV endpoint.

## What it does

1. **Pulls** the full BABATOTALNSAUS series from FRED
2. **Transforms**: 3-month and 12-month trailing averages, year-over-year percent change, 2017–2019 calendar-month baseline
3. **Plots** an annotated time-series chart with editorial styling
4. **Renders** sized PNGs for Substack (1600×900) and Twitter/X (landscape + square)
5. **Generates** tweet and blog-blurb captions from the latest data point

## Automation

GitHub Actions runs on the 5th of each month (or manual dispatch), regenerates everything, and commits back to `main`.

## Structure

```
code/           Python modules (pull, transform, plot, theme, etc.)
code/fonts/     Bundled Source Serif 4 + Inter
reference/      FRED Graph XLSX for validation
raw-data/       Unvarnished series from FRED (git-ignored)
outputs/        Parquet snapshots + PNG renders (git-ignored)
tests/          Transform validation + plot smoke tests
```
