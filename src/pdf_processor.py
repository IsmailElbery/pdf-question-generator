"""
PDF processing module.
Handles extracting text and metadata from PDF files.
"""

from typing import Dict, Optional
import pdfplumber
from pypdf import PdfReader
import io


class PDFProcessor:
    """
    Processes PDF files to extract text and metadata.

    This class provides methods to extract text content and metadata
    from PDF files using multiple libraries for robustness.
    """

    @staticmethod
    def extract_text(pdf_bytes: bytes) -> str:
        """
        Extract text content from PDF bytes.

        Args:
            pdf_bytes: PDF file content as bytes

        Returns:
            Extracted text as a string

        Raises:
            ValueError: If PDF cannot be read or is empty
        """
        try:
            # Try pdfplumber first (better text extraction)
            with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
                text_parts = []
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text_parts.append(page_text)

                text = "\n\n".join(text_parts)

                if not text.strip():
                    raise ValueError("No text could be extracted from the PDF")

                return text

        except Exception as e:
            raise ValueError(f"Failed to extract text from PDF: {str(e)}")

    @staticmethod
    def extract_metadata(pdf_bytes: bytes) -> Dict[str, any]:
        """
        Extract metadata from PDF file.

        Args:
            pdf_bytes: PDF file content as bytes

        Returns:
            Dictionary containing PDF metadata

        Example return:
            {
                'title': 'Biology Textbook',
                'author': 'John Doe',
                'num_pages': 250,
                'subject': 'Biology'
            }
        """
        try:
            reader = PdfReader(io.BytesIO(pdf_bytes))
            metadata = reader.metadata

            return {
                "title": metadata.get("/Title") if metadata else None,
                "author": metadata.get("/Author") if metadata else None,
                "subject": metadata.get("/Subject") if metadata else None,
                "num_pages": len(reader.pages),
            }

        except Exception as e:
            # Return basic info even if metadata extraction fails
            return {"title": None, "author": None, "subject": None, "num_pages": 0}

    @staticmethod
    def validate_pdf(pdf_bytes: bytes) -> bool:
        """
        Validate if the file is a valid PDF.

        Args:
            pdf_bytes: File content as bytes

        Returns:
            True if valid PDF, False otherwise
        """
        try:
            reader = PdfReader(io.BytesIO(pdf_bytes))
            # Check if we can read at least one page
            return len(reader.pages) > 0
        except Exception:
            return False
