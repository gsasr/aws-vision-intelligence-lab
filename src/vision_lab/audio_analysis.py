"""Transcrição opcional de áudio usando modelo local (faster-whisper)."""
from __future__ import annotations
from pathlib import Path
from typing import Any
import tempfile

SUPPORTED_AUDIO = {".wav", ".mp3", ".m4a", ".mp4", ".mpeg", ".mpga", ".webm", ".ogg", ".flac"}


def transcribe_audio(data: bytes, filename: str, model_size: str = "tiny", language: str | None = "pt") -> dict[str, Any]:
    if not data:
        raise ValueError("O arquivo de áudio está vazio.")
    suffix = Path(filename).suffix.lower()
    if suffix not in SUPPORTED_AUDIO:
        raise ValueError("Formato de áudio não suportado.")
    try:
        from faster_whisper import WhisperModel  # type: ignore
    except ImportError as exc:
        raise RuntimeError("Transcrição local opcional não instalada. Execute: pip install -r requirements-audio.txt") from exc

    # O arquivo temporário é removido automaticamente ao sair do bloco.
    with tempfile.NamedTemporaryFile(suffix=suffix) as temp:
        temp.write(data)
        temp.flush()
        model = WhisperModel(model_size, device="cpu", compute_type="int8")
        segments, info = model.transcribe(temp.name, language=language, vad_filter=True)
        parts = [{"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip()} for s in segments]
    return {
        "filename": filename,
        "language": info.language,
        "language_probability": round(info.language_probability, 3),
        "duration_seconds": round(info.duration, 2),
        "text": " ".join(p["text"] for p in parts),
        "segments": parts,
        "model": f"faster-whisper/{model_size} (CPU local)",
    }
