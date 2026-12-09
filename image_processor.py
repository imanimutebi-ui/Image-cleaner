from __future__ import annotations

from io import BytesIO

from PIL import Image, ImageEnhance, ImageOps
from rembg import remove


CANVAS_PRESETS: dict[str, tuple[int, int]] = {
    "Portrait · 4:5": (1200, 1500),
    "Portrait · 3:4": (1200, 1600),
    "Square · 1:1": (1200, 1200),
}


def clean_image(
    source: Image.Image,
    *,
    preset: str = "Portrait · 4:5",
    brightness: float = 1.12,
    contrast: float = 1.04,
    subject_scale: float = 0.86,
    vertical_position: float = 0.48,
) -> Image.Image:
    """Remove the original background and compose an enhanced subject on white."""
    if preset not in CANVAS_PRESETS:
        raise ValueError(f"Unknown canvas preset: {preset}")

    image = ImageOps.exif_transpose(source).convert("RGB")
    image.thumbnail((2400, 2400), Image.Resampling.LANCZOS)
    cutout = remove(image).convert("RGBA")

    alpha = cutout.getchannel("A")
    bounds = alpha.getbbox()
    if bounds is None:
        raise ValueError("No subject could be detected. Try a clearer image.")

    cutout = cutout.crop(bounds)
    rgb = Image.new("RGB", cutout.size, "white")
    rgb.paste(cutout, mask=cutout.getchannel("A"))
    rgb = ImageEnhance.Brightness(rgb).enhance(brightness)
    rgb = ImageEnhance.Contrast(rgb).enhance(contrast)
    cutout = rgb.convert("RGBA")

    canvas_size = CANVAS_PRESETS[preset]
    margin = max(0.1, min(subject_scale, 1.0))
    available = (int(canvas_size[0] * margin), int(canvas_size[1] * margin))
    cutout.thumbnail(available, Image.Resampling.LANCZOS)

    canvas = Image.new("RGB", canvas_size, "white")
    x = (canvas.width - cutout.width) // 2
    y = int((canvas.height - cutout.height) * max(0.0, min(vertical_position, 1.0)))
    canvas.paste(cutout, (x, y), cutout.getchannel("A"))
    return canvas


def image_to_jpeg(image: Image.Image, quality: int = 94) -> bytes:
    output = BytesIO()
    image.convert("RGB").save(output, format="JPEG", quality=quality, optimize=True)
    return output.getvalue()
