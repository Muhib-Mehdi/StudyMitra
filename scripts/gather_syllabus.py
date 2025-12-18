import os
import logging
from src.utils.pdf_parser import PDFParser

logger = logging.getLogger(__name__)

class SyllabusGatherer:
    def __init__(self, raw_dir: str = "data/raw/syllabus"):
        self.raw_dir = raw_dir
        if not os.path.exists(raw_dir):
            os.makedirs(raw_dir)

    def ingest_local_syllabus(self, filename: str, exam_name: str):
        path = os.path.join(self.raw_dir, filename)
        if not os.path.exists(path):
            logger.error(f"File not found: {path}")
            return
        
        text = PDFParser.extract_text(path)
        if text:
            logger.info(f"Successfully extracted syllabus for {exam_name}")
            # Save processed text/json logic here
        else:
            logger.error(f"Failed to parse {filename}")

def main():
    gatherer = SyllabusGatherer()
    # gatherer.ingest_local_syllabus("jee_syllabus_2025.pdf", "JEE Main")
    logger.info("Syllabus Gatherer ready.")

if __name__ == "__main__":
    main()
