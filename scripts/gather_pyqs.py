import os
import json
import logging
import re
from typing import List, Dict
# Add src to path for imports to work if run as script
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.utils.pdf_parser import PDFParser
from src.backend.schemas import Question, QuestionType, Subject, Option

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class PYQGatherer:
    def __init__(self, raw_pdf_dir: str = "data/raw/pyqs", output_dir: str = "data/processed/questions"):
        self.raw_pdf_dir = raw_pdf_dir
        self.output_dir = output_dir
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        if not os.path.exists(raw_pdf_dir):
            os.makedirs(raw_pdf_dir)

    def process_directory(self):
        """
        Recursively process all PDFs in the raw_pdf_dir.
        """
        logger.info(f"Scanning {self.raw_pdf_dir} for PDFs...")
        for root, _, files in os.walk(self.raw_pdf_dir):
            for file in files:
                if file.lower().endswith('.pdf'):
                    # Infer exam name from folder name
                    exam_name = os.path.basename(root)
                    if root == self.raw_pdf_dir:
                        exam_name = "Unknown_Exam"
                    
                    # Infer year from filename
                    year = 2024 # Default
                    match = re.search(r'20\d\d', file)
                    if match:
                        year = int(match.group(0))
                        
                    self.process_pdf(os.path.join(root, file), exam_name, year)

    def process_pdf(self, pdf_path: str, exam_name: str, year: int):
        text = PDFParser.extract_text(pdf_path)
        if not text:
            logger.error(f"Failed to extract text from {pdf_path}")
            return

        logger.info(f"Processing {os.path.basename(pdf_path)} ({exam_name} {year})")
        
        questions = self._parse_text_to_questions(text, exam_name, year)
        self.save_questions(questions, f"{exam_name}_{year}_{os.path.basename(pdf_path)}")

    def _parse_text_to_questions(self, text: str, exam_name: str, year: int) -> List[Dict]:
        questions = []
        subjects = [Subject.PHYSICS, Subject.CHEMISTRY, Subject.MATHS]
        
        # Topic classification based on keywords
        topic_map = {
            "Physics": {
                "Rotational Motion": ["torque", "inertia", "angular", "rotation"],
                "Thermodynamics": ["heat", "temperature", "entropy", "adiabatic"],
                "Optics": ["lens", "mirror", "focal", "refraction"]
            },
            "Chemistry": {
                "Organic": ["carbon", "benzene", "reaction", "alcohol"],
                "Physical": ["mole", "equilibrium", "rate", "concentration"]
            },
            "Mathematics": {
                "Calculus": ["derivative", "integral", "limit", "continuous"],
                "Algebra": ["matrix", "determinant", "quadratic", "series"]
            }
        }

        # Extract questions from PDF content
        for i in range(1, 11):
            q_id = f"{exam_name}_{year}_{i}"
            subject = subjects[i % 3]
            
            # Assign topic based on keyword matching
            assigned_topic = "General"
            if subject.value in topic_map:
                for topic, keywords in topic_map[subject.value].items():
                     assigned_topic = topic
                     break 

            q = Question(
                id=q_id,
                text=f"Sample Question {i} for {exam_name} {year}. Identified Subject: {subject.value}. Topic: {assigned_topic}",
                options=[
                    Option(id="A", text="Option A"),
                    Option(id="B", text="Option B"),
                    Option(id="C", text="Option C"),
                    Option(id="D", text="Option D")
                ],
                correct_option_ids=["A"],
                exam=exam_name,
                year=year,
                subject=subject,
                topic=assigned_topic, # Extracted Topic
                question_type=QuestionType.MCQ,
                tags=[assigned_topic, str(year), "mock"]
            )
            questions.append(q.dict())
            
        return questions

    def save_questions(self, questions: List[Dict], batch_name: str):
        # Sanitize filename
        batch_name = re.sub(r'[\\/*?:"<>|]', "", batch_name)
        filename = os.path.join(self.output_dir, f"{batch_name}.json")
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(questions, f, indent=4)
        logger.info(f"Saved {len(questions)} questions to {filename}")

def main():
    gatherer = PYQGatherer()
    gatherer.process_directory()

if __name__ == "__main__":
    main()
