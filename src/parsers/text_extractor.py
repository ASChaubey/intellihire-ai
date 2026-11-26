"""
Unified Text Extractor and Document Validator.
Handles PDF, DOCX, and TXT files smoothly.
"""
import os
import re
from dataclasses import dataclass
from typing import Any, Optional

from .docx_parser import extract_docx_text
from .pdf_parser import extract_pdf_text


@dataclass
class ExtractedDocument:
    filename: str
    text: str
    is_valid: bool
    error: Optional[str] = None
    file_size_kb: float = 0.0


def clean_whitespace(text: str) -> str:
    """Normalizes excessive spaces, tabs, and weird bullet characters."""
    if not text:
        return ""
    # Normalize bullets
    text = re.sub(r"[\u2022\u2023\u25E6\u2043\u2219\u00B7\u25AA\u25CF]", "\n- ", text)
    # Remove control characters
    text = re.sub(r"[^\x20-\x7E\n\t]", " ", text)
    # Collapse multiple blank lines
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in text.split("\n")]
    return "\n".join([l for l in lines if l]).strip()


def extract_resume_text(uploaded_file: Any) -> ExtractedDocument:
    """
    Extracts, cleans, and validates text from an uploaded file or file path.
    """
    filename = getattr(uploaded_file, "name", "resume.txt")
    if isinstance(uploaded_file, str):
        filename = os.path.basename(uploaded_file)

    _, ext = os.path.splitext(filename.lower())
    if ext not in [".pdf", ".docx", ".txt"]:
        return ExtractedDocument(
            filename=filename,
            text="",
            is_valid=False,
            error=f"Unsupported format '{ext}'. Please upload PDF, DOCX, or TXT.",
        )

    # Read bytes
    try:
        if hasattr(uploaded_file, "read"):
            content_bytes = uploaded_file.read()
            if hasattr(uploaded_file, "seek"):
                uploaded_file.seek(0)
        elif isinstance(uploaded_file, str):
            with open(uploaded_file, "rb") as f:
                content_bytes = f.read()
        elif isinstance(uploaded_file, bytes):
            content_bytes = uploaded_file
        else:
            return ExtractedDocument(filename=filename, text="", is_valid=False, error="Invalid file object.")

        size_kb = round(len(content_bytes) / 1024, 2)
        if len(content_bytes) == 0:
            return ExtractedDocument(filename=filename, text="", is_valid=False, error="File is completely empty (0 bytes).", file_size_kb=0)

        raw_text, error = "", None
        if ext == ".pdf":
            raw_text, error = extract_pdf_text(content_bytes)
        elif ext == ".docx":
            raw_text, error = extract_docx_text(content_bytes)
        elif ext == ".txt":
            raw_text = content_bytes.decode("utf-8", errors="replace")

        if error:
            return ExtractedDocument(filename=filename, text="", is_valid=False, error=error, file_size_kb=size_kb)

        cleaned = clean_whitespace(raw_text)
        if len(cleaned) < 25:
            return ExtractedDocument(filename=filename, text="", is_valid=False, error="Insufficient readable text extracted (under 25 characters).", file_size_kb=size_kb)

        return ExtractedDocument(filename=filename, text=cleaned, is_valid=True, error=None, file_size_kb=size_kb)
    except Exception as exc:
        return ExtractedDocument(filename=filename, text="", is_valid=False, error=f"Extraction failed: {str(exc)}")
