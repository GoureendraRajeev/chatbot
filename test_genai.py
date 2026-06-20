import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

history = [
    {'role': 'user', 'parts': [{'text': 'Hello'}]}
]

try:
    response = client.models.generate_content(
        model='gemini-1.5-flash',
        contents=history
    )
    print("Success! Reply:", response.text)
except Exception as e:
    print("Error:", repr(e))
