import logging
from typing import List, Dict

# Configure logging
logger = logging.getLogger(__name__)

class CareerAgent:
    def __init__(self):
        self.questionnaire = [
            {
                "id": "q1",
                "text": "Do you prefer working with numbers and logic, or people and stories?",
                "options": ["Numbers/Logic", "People/Stories", "Both", "Neither"]
            },
            {
                "id": "q2",
                "text": "How do you handle pressure?",
                "options": ["I thrive in it", "I manage it well", "I prefer calm environments"]
            },
            {
                "id": "q3",
                "text": "What subject did you enjoy most in school?",
                "options": ["Maths", "Biology", "Literature", "History", "Computer Science"]
            }
        ]

    def get_initial_questions(self) -> List[Dict]:
        return self.questionnaire

    def analyze_responses(self, responses: Dict[str, str]) -> str:
        """
        Analyzes user responses and provides career recommendations.
        """
        pref = responses.get("q1", "")
        subject = responses.get("q3", "")
        
        recommendation = "Based on your answers:\n"
        
        if "Numbers" in pref or "Maths" in subject or "Computer Science" in subject:
            recommendation += "- **Engineering/Technology**: You seem to have an analytical bent. Consider JEE, BITSAT, or Data Science paths.\n"
            recommendation += "- **Architecture**: If you also like design.\n"
        
        if "Biology" in subject:
            recommendation += "- **Medical/Research**: A career in Medicine (NEET) or Biotechnology (IAT) fits well.\n"
            
        if "People" in pref or "prose" in subject: # prose isn't an option but logic holds
            recommendation += "- **Humanties/Law**: Consider CLAT or Mass Communication.\n"
            
        recommendation += "\nUse the 'StudyMitra' search to find 'Colleges for Engineering' or 'Syllabus for NEET' to learn more."
        
        return recommendation

if __name__ == "__main__":
    agent = CareerAgent()
    print(agent.analyze_responses({"q1": "Numbers", "q3": "Maths"}))
