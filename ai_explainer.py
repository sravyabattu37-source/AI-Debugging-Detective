
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

def get_gemini_client():
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return None

    return genai.Client(api_key=api_key)


def explain_error(code, errors, analysis, traceback=""):

    client = get_gemini_client()

    if client is None:
        return "Gemini API key not found. Check your .env file."

    prompt = f"""
    You are an expert Python debugging assistant.

    Analyze this Python code:

    {code}

    Detected errors:
    {errors}

    Code analysis:
    {analysis}

    Error message:
    {traceback}

    Explain:
    1. What is the error?
    2. Why did it occur?
    3. Which line is responsible?
    4. How can it be corrected?

    Explain in simple English for beginners.
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text or "No explanation generated."

    except Exception as error:
        return f"AI Analysis Failed: {error}"
