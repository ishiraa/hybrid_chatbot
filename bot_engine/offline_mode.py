import json
import os
from fuzzywuzzy import fuzz

FAQ_PATH = os.path.join(os.path.dirname(__file__), "..", "faq_data.json")

with open(FAQ_PATH, "r", encoding="utf-8") as f:
    faq_data = json.load(f)

def get_faq_response(user_input):
    best_score = 0
    best_answer = "Sorry, I couldn’t find anything related to that."

    for question, answer in faq_data.items():
        score = fuzz.token_set_ratio(user_input.lower(), question.lower())
        if score > best_score and score >= 60:
            best_score = score
            best_answer = answer

    return best_answer
