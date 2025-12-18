import requests
from bs4 import BeautifulSoup
import json
import os
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class ExamDataGatherer:
    def __init__(self, output_dir="data/raw/exams"):
        self.output_dir = output_dir
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

    def fetch_exam_info(self, exam_name: str):
        """
        Fetches basic exam info from Wikipedia as a reliable starting point.
        """
        logger.info(f"Fetching info for {exam_name}...")
        try:
            # Using Wikipedia API for stability
            url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{exam_name}"
            headers = {
                "User-Agent": "StudyMitra/1.0 (Educational LLM Project)"
            }
            response = requests.get(url, headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                exam_info = {
                    "name": exam_name,
                    "summary": data.get("extract"),
                    "url": data.get("content_urls", {}).get("desktop", {}).get("page"),
                    "source": "Wikipedia"
                }
                self.save_data(exam_name, exam_info)
            else:
                logger.warning(f"Could not fetch data for {exam_name}")
                
        except Exception as e:
            logger.error(f"Error fetching {exam_name}: {e}")

    def save_data(self, exam_name, data):
        filename = os.path.join(self.output_dir, f"{exam_name}.json")
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        logger.info(f"Saved data to {filename}")

def main():
    gatherer = ExamDataGatherer()
    exams = [
        # Engineering
        "Joint_Entrance_Examination", # JEE Main
        "JEE_Advanced",
        "Birla_Institute_of_Technology_and_Science_Admission_Test", # BITSAT
        "Vellore_Institute_of_Technology_Engineering_Entrance_Examination", # VITEEE
        "SRM_Joint_Engineering_Entrance_Examination", # SRMJEEE
        "Consortium_of_Medical,_Engineering_and_Dental_Colleges_of_Karnataka", # COMEDK
        "IISER_Aptitude_Test", # IAT
        "Common_University_Entrance_Test", # CUET
        
        # Medical
        "National_Eligibility_cum_Entrance_Test", # NEET
        
        # Science / Research
        "Kishore_Vaigyanik_Protsahan_Yojana", # KVPY
        "Indian_Statistical_Institute_Admission_Test", # ISI
        "Chennai_Mathematical_Institute", # CMI
        
        # Law / Commerce / Humanities
        "Common_Law_Admission_Test", # CLAT
        "All_India_Law_Entrance_Test", # AILET
        "Integrated_Program_in_Management_Aptitude_Test", # IPMAT
        
        # Government / Defence
        "Civil_Services_Examination_(India)", # UPSC CSE
        "National_Defence_Academy_(India)", # NDA
        "Combined_Defence_Services_Examination", # CDS
        "Air_Force_Common_Admission_Test", # AFCAT
        "Institute_of_Banking_Personnel_Selection", # IBPS
        "Staff_Selection_Commission", # SSC CGL/CHSL
        
        # National Boards
        "Central_Board_of_Secondary_Education", # CBSE
        "Council_for_the_Indian_School_Certificate_Examinations", # ICSE / ISC
        "National_Institute_of_Open_Schooling", # NIOS
        
        # State Boards (Selected Major)
        "Maharashtra_State_Board_of_Secondary_and_Higher_Secondary_Education",
        "Uttar_Pradesh_Madhyamik_Shiksha_Parishad", # UP Board
        "Bihar_School_Examination_Board",
        "West_Bengal_Council_of_Higher_Secondary_Education",
        "Tamil_Nadu_State_Board_School_Examinations",
        "Karnataka_Secondary_Education_Examination_Board",
        "Gujarat_Secondary_and_Higher_Secondary_Education_Board",
        "Rajasthan_Board_of_Secondary_Education",
        "Kerala_State_Education_Board",
        "Board_of_Intermediate_Education,_Andhra_Pradesh",
        "Telangana_State_Board_of_Intermediate_Education"
    ]
    
    for exam in exams:
        gatherer.fetch_exam_info(exam)

if __name__ == "__main__":
    main()
