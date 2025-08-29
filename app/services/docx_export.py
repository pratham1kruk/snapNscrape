# app/services/docx_export.py
"""
Service to generate DOCX files from extracted OCR text.
"""

from docx import Document
import io

def generate_docx(text: str) -> bytes:
    """Generate a DOCX file from OCR text and return as bytes."""
    doc = Document()
    doc.add_heading("SnapNScrape OCR Result", 0)
    doc.add_paragraph(text)

    buffer = io.BytesIO()
    doc.save(buffer)
    return buffer.getvalue()
