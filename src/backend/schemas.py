from pydantic import BaseModel, Field
from typing import List, Optional, Union
from enum import Enum
from datetime import datetime

class QuestionType(str, Enum):
    MCQ = "MCQ"  # Multiple Choice Question
    NUMERICAL = "NUMERICAL"  # Numerical Value Type
    MATCHING = "MATCHING"  # Match the following
    assertion_reason = "ASSERTION_REASON"

class Subject(str, Enum):
    PHYSICS = "Physics"
    CHEMISTRY = "Chemistry"
    MATHS = "Mathematics"
    BIOLOGY = "Biology"
    APTITUDE = "Aptitude"
    LOGICAL_REASONING = "Logical Reasoning"
    ENGLISH = "English"
    OTHER = "Other"

class Difficulty(str, Enum):
    EASY = "Easy"
    MEDIUM = "Medium"
    HARD = "Hard"

class Option(BaseModel):
    id: str  # A, B, C, D
    text: str
    is_image: bool = False
    image_url: Optional[str] = None

class Question(BaseModel):
    id: str
    text: str
    is_image: bool = False
    image_url: Optional[str] = None
    options: List[Option]
    correct_option_ids: List[str]  # List for multiple correct answers
    answer_text: Optional[str] = None  # For numerical questions
    
    # Metadata
    exam: str  # e.g., "JEE Advanced"
    year: int
    subject: Subject
    topic: Optional[str] = None
    subtopic: Optional[str] = None
    difficulty: Optional[Difficulty] = None
    question_type: QuestionType
    
    # RAG/Search helpers
    tags: List[str] = []
    
    # Solution
    solution_text: Optional[str] = None
    solution_image_url: Optional[str] = None

class ExamPaper(BaseModel):
    id: str
    exam_name: str
    year: int
    shift: Optional[str] = None
    questions: List[Question]
    total_marks: int
    duration_minutes: int

class UserAttempt(BaseModel):
    user_id: str
    question_id: str
    selected_option_ids: List[str]
    time_taken_seconds: int
    is_correct: bool
    timestamp: datetime = Field(default_factory=datetime.now)
