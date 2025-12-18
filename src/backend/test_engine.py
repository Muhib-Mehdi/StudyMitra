import json
import os
import random
import logging
from typing import List, Dict, Optional
from src.backend.schemas import Question, QuestionType, Subject

# Configure logging
logger = logging.getLogger(__name__)

class TestEngine:
    def __init__(self, question_bank_dir: str = "data/processed/questions"):
        self.question_bank_dir = question_bank_dir
        self.questions: List[Dict] = []
        self.load_questions()

    def load_questions(self):
        """
        Load all questions from JSON files in the bank directory.
        """
        if not os.path.exists(self.question_bank_dir):
            logger.warning(f"Question bank dir {self.question_bank_dir} not found.")
            return

        for filename in os.listdir(self.question_bank_dir):
            if filename.endswith(".json"):
                path = os.path.join(self.question_bank_dir, filename)
                try:
                    with open(path, 'r', encoding='utf-8') as f:
                        qs = json.load(f)
                        self.questions.extend(qs)
                except Exception as e:
                    logger.error(f"Error loading {filename}: {e}")
        logger.info(f"Loaded {len(self.questions)} questions into memory.")

    def generate_test(self, num_questions: int = 10, subjects: Optional[List[str]] = None, 
                      topic: Optional[str] = None, year: Optional[int] = None) -> Dict:
        """
        Generates a test layout with optional filters for Topic (Chapter-wise) or Year (Year-wise).
        """
        available_questions = self.questions
        
        # Filter by Subject
        if subjects:
            available_questions = [q for q in available_questions if q.get("subject") in subjects]

        # Filter by Year (Year-wise Test)
        if year:
            available_questions = [q for q in available_questions if q.get("year") == year]

        # Filter by Topic (Chapter-wise Test)
        if topic:
            available_questions = [q for q in available_questions if q.get("topic") == topic]

        if not available_questions:
            return {
                "error": "No questions available for specified criteria", 
                "criteria": {"subjects": subjects, "year": year, "topic": topic}
            }

        selected_questions = random.sample(available_questions, min(num_questions, len(available_questions)))
        
        test_id = f"TEST_{random.randint(1000, 9999)}"
        return {
            "test_id": test_id,
            "questions": selected_questions,
            "total_questions": len(selected_questions),
            "filters_applied": {
                "subjects": subjects or "Any",
                "year": year or "Any",
                "topic": topic or "Mixed"
            }
        }

    def evaluate_test(self, test_id: str, user_answers: Dict[str, str]) -> Dict:
        """
        Evaluates a submitted test.
        user_answers: {question_id: selected_option_id}
        """
        
        score = 0
        results = []
        
        for q_id, selected_opt in user_answers.items():
            # Find question
            question = next((q for q in self.questions if q["id"] == q_id), None)
            if not question:
                continue
            
            correct_opts = question.get("correct_option_ids", [])
            is_correct = selected_opt in correct_opts
            if is_correct:
                score += 4 # Standard JEE marking
            else:
                score -= 1 # Negative marking
                
            results.append({
                "question_id": q_id,
                "is_correct": is_correct,
                "selected": selected_opt,
                "correct": correct_opts
            })
            
        return {
            "test_id": test_id,
            "score": score,
            "details": results
        }

if __name__ == "__main__":
    engine = TestEngine()
    test = engine.generate_test(num_questions=3)
    print(json.dumps(test, indent=2))
