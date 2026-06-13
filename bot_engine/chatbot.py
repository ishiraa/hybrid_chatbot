import os
import datetime
from bot_engine.api_integrations import ask_openai, search_wikipedia
from bot_engine.offline_mode import get_faq_response

class Chatbot:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")

    def get_response(self, message):
        message = message.strip().lower()

        if message in ["hi", "hello", "hey", "wassup"]:
            return "Hello! How can I assist you today?"

        if "time" in message:
            return f"The current time is {datetime.datetime.now().strftime('%I:%M %p')}"

        # ✅ Online mode with OpenAI key
        if self.api_key:
            #openai_response = ask_openai(message)
            #if openai_response:
                #return openai_response

            wiki_response = search_wikipedia(message)
            if wiki_response:
                return wiki_response

        # ✅ Offline fallback
        return get_faq_response(message)
