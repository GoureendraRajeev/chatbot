import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

history = [
    types.Content(
        role="user",
        parts=[types.Part.from_text(text="Hello")]
    )
]

try:
    response = client.models.generate_content(
        model='gemini-1.5-flash',
        contents=history
    )
    print("Success! Reply:", response.text)
except Exception as e:
    print("Error:", repr(e))
