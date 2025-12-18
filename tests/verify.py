import sys
import os

# Add project root to path
sys.path.append(os.getcwd())

def verify_system():
    print("Verifying StudyMitra Components...")
    
    # 1. Verify Schemas
    try:
        from src.backend.schemas import Question, QuestionType
        print("[OK] Schemas loaded.")
    except ImportError as e:
        print(f"[FAIL] Schemas import failed: {e}")

    # 2. Verify scripts import
    try:
        from scripts.gather_exam_data import ExamDataGatherer
        from scripts.process_data import DataProcessor
        print("[OK] Scripts loaded.")
    except ImportError as e:
        print(f"[FAIL] Scripts import failed: {e}")

    # 3. Verify Engines
    try:
        from src.backend.rag_engine import RAGEngine
        engine = RAGEngine(db_dir="data/chroma_db")
        print("[OK] RAG Engine initialized.")
    except ImportError as e:
        print(f"[FAIL] RAG Engine import failed: {e}")
    except Exception as e:
        print(f"[WARN] RAG Engine init warning (expected if no data): {e}")

    try:
        from src.backend.test_engine import TestEngine
        t_engine = TestEngine()
        print("[OK] Test Engine initialized.")
    except ImportError as e:
        print(f"[FAIL] Test Engine import failed: {e}")

    print("Verification Complete.")

if __name__ == "__main__":
    verify_system()
