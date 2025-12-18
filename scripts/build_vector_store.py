import os
import json
import logging
from typing import List, Dict
try:
    from langchain_chroma import Chroma
except ImportError:
    from langchain.vectorstores import Chroma

try:
    from langchain_community.embeddings import SentenceTransformerEmbeddings
except ImportError:
    from langchain.embeddings import SentenceTransformerEmbeddings

try:
    from langchain_core.documents import Document
except ImportError:
    from langchain.schema import Document

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class VectorStoreBuilder:
    def __init__(self, processed_file: str = "data/processed/documents.json", db_dir: str = "data/chroma_db"):
        self.processed_file = processed_file
        self.db_dir = db_dir
        
        # Use a local model for embeddings
        self.embedding_function = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")

    def load_documents(self) -> List[Document]:
        if not os.path.exists(self.processed_file):
            logger.error(f"Processed data file not found: {self.processed_file}")
            return []
            
        with open(self.processed_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        documents = []
        for item in data:
            doc = Document(page_content=item["page_content"], metadata=item["metadata"])
            documents.append(doc)
        
        return documents

    def build_db(self):
        documents = self.load_documents()
        if not documents:
            logger.warning("No documents to ingest.")
            return

        logger.info(f"Ingesting {len(documents)} documents into ChromaDB at {self.db_dir}...")
        
        # Create or update the vector store
        vectordb = Chroma.from_documents(
            documents=documents,
            embedding=self.embedding_function,
            persist_directory=self.db_dir
        )
        
        logger.info("Vector store built successfully.")

def main():
    builder = VectorStoreBuilder()
    builder.build_db()

if __name__ == "__main__":
    main()
