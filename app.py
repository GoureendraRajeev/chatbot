import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS

load_dotenv()

# Ensure you have your Gemini API key set in your .env file
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

app = Flask(__name__)
CORS(app)

conversation_history = []

def validate_input(text: str) -> bool:
    """Block empty or whitespace input before hitting the API — prevents 400 Bad Request crashes."""
    return bool(text and text.strip())

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")
    
    if not validate_input(user_message):
        return jsonify({"error": "Empty message"}), 400

    try:
        conversation_history.append(
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=user_message.strip())]
            )
        )
        
        response = client.models.generate_content(
            model='gemini-flash-latest',
            contents=conversation_history
        )
        reply = response.text
        
        conversation_history.append(
            types.Content(
                role="model",
                parts=[types.Part.from_text(text=reply)]
            )
        )
        
        # Each turn consists of 1 user message and 1 bot message
        history_count = len(conversation_history) // 2
        
        return jsonify({
            "reply": reply,
            "history_count": history_count
        })
    except Exception as e:
        # Revert the last user message if API fails
        if conversation_history and conversation_history[-1].role == "user":
            conversation_history.pop()
        return jsonify({"error": str(e)}), 500

@app.route("/api/clear", methods=["POST"])
def clear():
    conversation_history.clear()
    return jsonify({"status": "cleared"})

if __name__ == "__main__":
    app.run(debug=True)
