"""
PDF Resume Parser using pypdf.
Extracts clean plain text with page count and error handling.
"""
import io
from typing import Tuple, Union
from pypdf import PdfReader


def extract_pdf_text(source: Union[str, bytes, io.BytesIO]) -> Tuple[str, str]:
    """
    Extracts text from a PDF file.
    Returns (extracted_text, error_message).
    """
    try:
        if isinstance(source, bytes):
            stream = io.BytesIO(source)
        elif isinstance(source, str):
            stream = open(source, "rb")
        else:
            stream = source

        reader = PdfReader(stream)
        if reader.is_encrypted:
            try:
                reader.decrypt("")
            except Exception:
                return "", "File is password-protected and cannot be parsed."

        pages_text = []
        for i, page in enumerate(reader.pages):
            txt = page.extract_text() or ""
            if txt.strip():
                pages_text.append(txt)

        full_text = "\n".join(pages_text).strip()
        if not full_text:
            return "", "PDF has no selectable text (may be an image or scanned document)."

        return full_text, ""
    except Exception as e:
        return "", f"Error reading PDF: {str(e)}"
    finally:
        if isinstance(source, str) and "stream" in locals() and hasattr(stream, "close"):
            stream.close()
