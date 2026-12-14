"""Extração de texto local de PDF e imagens, sem envio para a nuvem."""
from __future__ import annotations

import io
from pathlib import Path
from typing import Any

from pypdf import PdfReader
from PIL import Image


def extract_document_text(data: bytes, filename: str) -> dict[str, Any]:
    if not data:
        raise ValueError("O documento está vazio.")

    suffix = Path(filename).suffix.lower()
    if suffix == ".pdf":
        try:
            reader = PdfReader(io.BytesIO(data))
            pages = []
            for number, page in enumerate(reader.pages, start=1):
                pages.append({"page": number, "text": (page.extract_text() or "").strip()})
            text = "\n\n".join(p["text"] for p in pages if p["text"])
            return {
                "filename": filename,
                "format": "PDF",
                "pages": len(reader.pages),
                "text": text,
                "characters": len(text),
                "method": "extração de camada textual com pypdf",
                "ocr_needed": not bool(text.strip()),
            }
        except Exception as exc:
            raise ValueError("Não foi possível ler o PDF. Verifique se o arquivo não está corrompido ou protegido.") from exc

    if suffix in {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp"}:
        try:
            image = Image.open(io.BytesIO(data))
        except Exception as exc:
            raise ValueError("Não foi possível abrir a imagem do documento.") from exc
        try:
            import pytesseract  # type: ignore
            text = pytesseract.image_to_string(image, lang="por+eng")
            method = "OCR local com Tesseract"
            ocr_available = True
        except ImportError:
            text = ""
            method = "OCR não executado: instale requirements-ocr.txt e o binário Tesseract"
            ocr_available = False
        except Exception as exc:
            text = ""
            method = f"OCR local indisponível: {exc}"
            ocr_available = False
        return {
            "filename": filename,
            "format": image.format or suffix.lstrip("."),
            "pages": 1,
            "text": text.strip(),
            "characters": len(text.strip()),
            "method": method,
            "ocr_available": ocr_available,
            "ocr_needed": not bool(text.strip()),
        }

    raise ValueError("Formato não suportado. Use PDF, PNG, JPG, TIFF ou BMP.")
