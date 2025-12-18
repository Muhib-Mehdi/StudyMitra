import logging
import os
from typing import List, Dict
try:
    from langchain_chroma import Chroma
except ImportError:
    from langchain.vectorstores import Chroma
try:
    from langchain_community.embeddings import SentenceTransformerEmbeddings
except ImportError:
    from langchain.embeddings import SentenceTransformerEmbeddings

# Configure logging
logger = logging.getLogger(__name__)

class RAGEngine:
    def __init__(self, db_dir: str = "data/chroma_db"):
        self.db_dir = db_dir
        self.embedding_function = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
        
        if os.path.exists(db_dir):
            self.vectordb = Chroma(
                persist_directory=db_dir, 
                embedding_function=self.embedding_function
            )
        else:
            logger.warning(f"Vector DB not found at {db_dir}. RAG will not work.")
            self.vectordb = None

    def search(self, query: str, k: int = 3) -> List[Dict]:
        """
        Search for documents relevant to the query.
        """
        if not self.vectordb:
            return []
            
        docs = self.vectordb.similarity_search(query, k=k)
        results = []
        for doc in docs:
            results.append({
                "content": doc.page_content,
                "metadata": doc.metadata
            })
        return results

    def generate_answer(self, query: str) -> str:
        """
        Retrieves context and generates an answer based on the knowledge base.
        """
        context_docs = self.search(query)
        if not context_docs:
            return "I couldn't find any relevant information in my database."
            
        context_text = "\n\n".join([d['content'] for d in context_docs])
        
        return f"Based on the knowledge base:\n{context_text}"

if __name__ == "__main__":
    engine = RAGEngine()
    print(engine.generate_answer("When is JEE Main?"))
