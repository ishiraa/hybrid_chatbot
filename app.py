
# app.py placeholder
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from bot_engine.chatbot import Chatbot

load_dotenv()
app = Flask(__name__)
chatbot = Chatbot()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "")
    bot_response = chatbot.get_response(user_message)
    return jsonify({"response": bot_response})

if __name__ == "__main__":
    app.run(debug=True)
