"""Color palette and font registration for all charts."""

from pathlib import Path

import matplotlib.font_manager as fm
import matplotlib.pyplot as plt

TEAL_DEEP = "#2A5D67"
OCHRE_DUSTY = "#C4883A"
GRAY_WARM = "#7A7267"
GRAY_DARK = "#3D3934"
OFF_WHITE = "#F5F0E8"

FONT_DIR = Path(__file__).resolve().parent / "fonts"

_fonts_registered = False


def register_fonts():
    global _fonts_registered
    if _fonts_registered:
        return
    for ttf in FONT_DIR.glob("*.ttf"):
        fm.fontManager.addfont(str(ttf))
    _fonts_registered = True


def font_title() -> dict:
    return {"fontfamily": "Source Serif 4", "fontweight": "bold"}


def font_subtitle() -> dict:
    return {"fontfamily": "Source Serif 4", "fontweight": "normal"}


def font_body() -> dict:
    return {"fontfamily": "Inter"}


def apply_theme():
    register_fonts()
    plt.rcParams.update({
        "figure.facecolor": OFF_WHITE,
        "axes.facecolor": OFF_WHITE,
        "axes.edgecolor": GRAY_WARM,
        "axes.linewidth": 0.6,
        "axes.labelcolor": GRAY_DARK,
        "xtick.color": GRAY_DARK,
        "ytick.color": GRAY_DARK,
        "xtick.major.width": 0.5,
        "ytick.major.width": 0.5,
        "xtick.major.size": 3,
        "ytick.major.size": 3,
        "grid.color": GRAY_WARM,
        "grid.alpha": 0.2,
        "grid.linewidth": 0.4,
        "font.family": "Inter",
        "font.size": 12,
        "text.color": GRAY_DARK,
        "legend.frameon": False,
        "legend.fontsize": 11,
    })
