"""Export matplotlib figures to sized PNG renders with grain overlay."""

from pathlib import Path

import matplotlib.pyplot as plt
from PIL import Image

from texture import apply_grain

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "outputs" / "renders"


def _save(fig: plt.Figure, name: str, width: int, height: int) -> Path:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    img = apply_grain(fig)
    resized = img.resize((width, height), Image.LANCZOS)
    path = OUTPUT_DIR / f"{name}.png"
    resized.save(path, "PNG")
    return path


def render_set(landscape_fig, square_fig, prefix: str) -> dict[str, Path]:
    """Render the three social/blog sizes for one figure pair."""
    return {
        f"{prefix}_blog_1600x900": _save(landscape_fig, f"{prefix}_blog_1600x900", 1600, 900),
        f"{prefix}_twitter_landscape_1600x900": _save(landscape_fig, f"{prefix}_twitter_landscape_1600x900", 1600, 900),
        f"{prefix}_twitter_square_1200x1200": _save(square_fig, f"{prefix}_twitter_square_1200x1200", 1200, 1200),
    }
