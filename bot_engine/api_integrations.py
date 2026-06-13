import os
import requests
import urllib.parse

# ===============================
# 🔒 OpenAI setup (currently disabled)
# ===============================
# To enable OpenAI later:
# 1. Set the OPENAI_API_KEY environment variable in your system
# 2. Uncomment the function below
# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def ask_openai(prompt):
    """
    # Example: OpenAI smart response function (GPT)
    try:
        headers = {
            "Authorization": f"Bearer {OPENAI_API_KEY}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "gpt-3.5-turbo",
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.7
        }
        response = requests.post("https://api.openai.com/v1/chat/completions",
                                 headers=headers, json=payload)
        if response.ok:
            return response.json()['choices'][0]['message']['content'].strip()
    except Exception as e:
        print("OpenAI error:", e)
    """
    return None  # Currently using offline fallback

# ✅ Wikipedia integration
def search_wikipedia(query):
    try:
        url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{urllib.parse.quote(query)}"
        response = requests.get(url)
        if response.ok:
            return response.json().get("extract")
    except Exception as e:
        print("Wikipedia error:", e)
    return None
