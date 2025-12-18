# StudyMitra - AI Study Assistant for Indian Students

StudyMitra is an LLM-powered platform mainly designed to assist Indian students with competitive exams (JEE, NEET, UPSC, etc.), career guidance, and mock testing. It uses Retrieval Augmented Generation (RAG) to provide accurate, localized information.

## Features

- **📚 Exam Knowledge Base**: Detailed info on 30+ major Indian exams and boards.
- **📝 Mock Test Engine**: Generate simulations of exams using gathered Previous Year Questions (PYQs).
    - **Year-wise Tests**: Simulate a specific paper (e.g., JEE 2024).
    - **Chapter-wise Tests**: Practice specific topics (e.g., "Calculus", "Optics").
- **🧭 Career Guidance Agent**: Interactive aptitude mapping to suggest suitable career paths and colleges.
- **🤖 RAG Powered**: Retrieval-based Q&A for up-to-date accurate answers.

## Setup

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    playwright install chromium
    ```

2.  **Initialize Data**:
    ```bash
    # Gather basic exam info
    python scripts/gather_exam_data.py
    
    # Download PYQs (bulk)
    python scripts/bulk_download_pyqs.py
    
    # Process and Tag PYQs
    python scripts/gather_pyqs.py
    ```

3.  **Build Knowledge Base**:
    ```bash
    python scripts/process_data.py
    python scripts/build_vector_store.py
    ```

## Usage

### 1. Mock Test Mode
Generate a test with filters:
```python
from src.backend.test_engine import TestEngine
engine = TestEngine()

# Chapter-wise Test
test_topic = engine.generate_test(num_questions=10, topic="Calculus")
print(test_topic)

# Year-wise Test
test_year = engine.generate_test(num_questions=10, year=2024)
print(test_year)
```

### 2. Career Guidance
Get personalized advice:
```python
from src.backend.career_agent import CareerAgent
agent = CareerAgent()
print(agent.analyze_responses({"q1": "Numbers", "q3": "Maths"}))
```

### 3. Ask Questions (RAG)
```python
from src.backend.rag_engine import RAGEngine
engine = RAGEngine()
print(engine.generate_answer("When is JEE Main?"))
```

## Directory Structure
- `data/`: Stores raw and processed data (ChromaDB, JSONs).
- `scripts/`: Data acquisition and processing scripts.
- `src/backend/`: Core logic engines.
- `src/utils/`: Helper utilities (PDF parsing).
