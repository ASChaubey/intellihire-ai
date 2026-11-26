"""
DOCX Resume Parser using python-docx.
Extracts text from paragraphs, lists, and tables.
"""
import io
from typing import Tuple, Union
import docx


def extract_docx_text(source: Union[str, bytes, io.BytesIO]) -> Tuple[str, str]:
    """
    Extracts text from a Word DOCX document.
    Returns (extracted_text, error_message).
    """
    try:
        if isinstance(source, bytes):
            stream = io.BytesIO(source)
        else:
            stream = source

        doc = docx.Document(stream)
        text_lines = []

        # 1. Paragraphs
        for p in doc.paragraphs:
            val = p.text.strip()
            if val:
                text_lines.append(val)

        # 2. Tables (resumes often use tables for 2-column skills/education)
        for table in doc.tables:
            for row in table.rows:
                row_items = [c.text.strip() for c in row.cells if c.text.strip()]
                if row_items:
                    text_lines.append(" | ".join(dict.fromkeys(row_items)))

        full_text = "\n".join(text_lines).strip()
        if not full_text:
            return "", "DOCX file contains no readable text."

        return full_text, ""
    except Exception as e:
        return "", f"Error reading DOCX: {str(e)}"
