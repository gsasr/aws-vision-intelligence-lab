import io
from PIL import Image
import pytest
from vision_lab.image_analysis import analyze_image


def sample_png():
    image = Image.new("RGB", (32, 16), (220, 40, 30))
    stream = io.BytesIO()
    image.save(stream, format="PNG")
    return stream.getvalue()


def test_image_metadata_and_hash():
    result = analyze_image(sample_png())
    assert result["width"] == 32
    assert result["height"] == 16
    assert result["format"] == "PNG"
    assert len(result["filename_sha256"]) == 64
    assert result["analysis_type"].startswith("estatísticas locais")


def test_empty_image_rejected():
    with pytest.raises(ValueError):
        analyze_image(b"")


def test_invalid_image_rejected():
    with pytest.raises(ValueError):
        analyze_image(b"not an image")
