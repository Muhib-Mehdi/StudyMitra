import os
import json
import logging
from typing import List
try:
    from langchain_text_splitters import RecursiveCharacterTextSplitter
except ImportError:
    from langchain.text_splitter import RecursiveCharacterTextSplitter
try:
    from langchain_core.documents import Document
except ImportError:
    from langchain.schema import Document

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class DataProcessor:
    def __init__(self, raw_dir: str = "data/raw", processed_dir: str = "data/processed"):
        self.raw_dir = raw_dir
        self.processed_dir = processed_dir
        if not os.path.exists(processed_dir):
            os.makedirs(processed_dir)
        
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len,
        )

    def process_exam_metadata(self):
        """
        Process exam JSONs from data/raw/exams
        """
        exam_dir = os.path.join(self.raw_dir, "exams")
        if not os.path.exists(exam_dir):
            logger.warning(f"No exam data directory found at {exam_dir}")
            return []

        documents = []
        for filename in os.listdir(exam_dir):
            if filename.endswith(".json"):
                path = os.path.join(exam_dir, filename)
                with open(path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                text = f"Exam: {data.get('name')}\nSummary: {data.get('summary')}\nSource: {data.get('source')}"
                
                # Create LangChain Documents
                metadatas = {"source": filename, "type": "exam_info", "exam": data.get("name")}
                docs = self.splitter.create_documents([text], metadatas=[metadatas])
                documents.extend(docs)
        
        return documents

    def save_documents(self, documents: List[Document]):
        """
        Save processed documents to a JSON file for the vector store builder to pick up.
        """
        output_path = os.path.join(self.processed_dir, "documents.json")
        serialized_docs = [{"page_content": d.page_content, "metadata": d.metadata} for d in documents]
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(serialized_docs, f, indent=4)
        logger.info(f"Saved {len(documents)} split documents to {output_path}")

def main():
    processor = DataProcessor()
    docs = processor.process_exam_metadata()
    processor.save_documents(docs)

if __name__ == "__main__":
    main()
