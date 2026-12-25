"""Slide & document text extraction (PDF / PPTX)."""

from pathlib import Path


def extract_text_from_pdf(file_path: Path) -> str:
    """Extract slide titles and text from a PDF file using PyMuPDF."""
    # TODO: Implement PDF parsing with fitz (pymupdf)
    raise NotImplementedError("PDF parsing not implemented yet.")


def extract_text_from_pptx(file_path: Path) -> str:
    """Extract slide titles, bullets, and notes from a PPTX file."""
    # TODO: Implement PPTX parsing with python-pptx
    raise NotImplementedError("PPTX parsing not implemented yet.")


def extract_document_text(file_path: Path) -> str:
    """Dispatch document extraction based on file suffix."""
    suffix = file_path.suffix.lower()
    if suffix == ".pdf":
        return extract_text_from_pdf(file_path)
    if suffix == ".pptx":
        return extract_text_from_pptx(file_path)
    raise ValueError(f"Unsupported document format: {suffix}")
