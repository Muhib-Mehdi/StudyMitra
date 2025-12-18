import pdfplumber
import logging
from typing import Optional

logger = logging.getLogger(__name__)

class PDFParser:
    @staticmethod
    def extract_text(pdf_path: str) -> Optional[str]:
        """
        Extracts text from a PDF file.
        """
        text = ""
        try:
            with pdfplumber.open(pdf_path) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() or ""
            return text
        except Exception as e:
            logger.error(f"Error parsing PDF {pdf_path}: {e}")
            return None
