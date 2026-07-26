import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def generate_response(prompt):
    response = model.generate_content(prompt)

    text = response.text

    # Remove Markdown formatting
    replacements = ["**", "__", "*", "#", "`", "•"]

    for item in replacements:
        text = text.replace(item, "")

    return text.strip()