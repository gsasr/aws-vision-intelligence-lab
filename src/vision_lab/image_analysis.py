"""Inspeção local de imagens. Não chama serviços de IA na nuvem."""
from __future__ import annotations

import hashlib
import io
from collections import Counter
from typing import Any

from PIL import Image, ExifTags, ImageStat


def analyze_image(data: bytes) -> dict[str, Any]:
    """Retorna metadados e estatísticas visuais calculadas localmente."""
    if not data:
        raise ValueError("O arquivo de imagem está vazio.")

    try:
        image = Image.open(io.BytesIO(data))
        image.verify()
        image = Image.open(io.BytesIO(data))
    except Exception as exc:
        raise ValueError("Arquivo inválido ou formato de imagem não suportado.") from exc

    original_format = image.format or "desconhecido"
    width, height = image.size
    rgb = image.convert("RGB")
    thumbnail = rgb.copy()
    thumbnail.thumbnail((256, 256))
    quantized = thumbnail.quantize(colors=5)
    palette = quantized.getpalette() or []
    color_counts = quantized.getcolors() or []
    dominant = []
    for count, index in sorted(color_counts, reverse=True)[:5]:
        offset = index * 3
        if offset + 2 < len(palette):
            dominant.append({
                "hex": "#{:02X}{:02X}{:02X}".format(*palette[offset:offset + 3]),
                "pixels": count,
            })

    stats = ImageStat.Stat(rgb.resize((64, 64)))
    brightness = round(sum(stats.mean) / 3, 2)
    exif_data = {}
    try:
        raw_exif = image.getexif()
        for key, value in raw_exif.items():
            name = ExifTags.TAGS.get(key, str(key))
            if isinstance(value, (str, int, float)):
                exif_data[name] = value
    except Exception:
        pass

    return {
        "filename_sha256": hashlib.sha256(data).hexdigest(),
        "format": original_format,
        "mode": image.mode,
        "width": width,
        "height": height,
        "aspect_ratio": round(width / height, 3) if height else None,
        "megapixels": round((width * height) / 1_000_000, 3),
        "file_size_bytes": len(data),
        "brightness_mean_0_255": brightness,
        "dominant_colors": dominant,
        "exif": exif_data,
        "analysis_type": "estatísticas locais determinísticas (não é reconhecimento semântico por IA)",
    }
