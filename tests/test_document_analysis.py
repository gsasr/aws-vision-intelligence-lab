import pytest
from vision_lab.document_analysis import extract_document_text


def test_empty_document_rejected():
    with pytest.raises(ValueError):
        extract_document_text(b"", "arquivo.pdf")


def test_unsupported_format_rejected():
    with pytest.raises(ValueError):
        extract_document_text(b"abc", "arquivo.docx")
