import sys
import os
import json
sys.path.append(os.getcwd())

from src.backend.test_engine import TestEngine

def test_filters():
    engine = TestEngine()
    
    print("\n--- Testing Year Filter (2024) ---")
    test_year = engine.generate_test(num_questions=2, year=2024)
    print(json.dumps(test_year, indent=2))
    
    print("\n--- Testing Topic Filter (Thermodynamics) ---")
    topics = ["Thermodynamics", "Optics", "Calculus", "Organic", "Rotational Motion"]
    for t in topics:
        test_topic = engine.generate_test(num_questions=2, topic=t)
        if "error" not in test_topic:
            print(f"Success for Topic: {t}")
            print(json.dumps(test_topic, indent=2))
            break
    else:
        print("Could not find any questions for tested topics.")

if __name__ == "__main__":
    test_filters()
