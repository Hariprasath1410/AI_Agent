import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def chat_with_gemini(prompt):
    model = genai.GenerativeModel('models/gemini-pro-latest')
    response = model.generate_content(prompt)
    return response.text
