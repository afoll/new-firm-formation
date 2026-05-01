"""Procedural paper grain overlay. No external texture files needed."""

import io

import numpy as np
from PIL import Image


def apply_grain(fig, strength: float = 0.03, seed: int = 42) -> Image.Image:
    """Render a matplotlib figure to PIL Image with paper-grain overlay."""
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=200, bbox_inches="tight", pad_inches=0.4)
    buf.seek(0)
    img = Image.open(buf).convert("RGBA")

    rng = np.random.default_rng(seed)
    noise = rng.normal(loc=128, scale=128 * strength, size=(img.height, img.width))
    noise = np.clip(noise, 0, 255).astype(np.uint8)

    grain = Image.fromarray(noise, mode="L").convert("RGBA")
    grain.putalpha(Image.fromarray(np.full((img.height, img.width), 25, dtype=np.uint8)))

    return Image.alpha_composite(img, grain)
