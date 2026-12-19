
from modules.ai_explainer import get_gemini_client


def suggest_fix(code, errors, traceback=""):

    client = get_gemini_client()

    if client is None:
        return "Gemini API key not found. Check your .env file."

    prompt = f"""
    You are an expert Python code correction assistant.

    Original code:
    {code}

    Detected errors:
    {errors}

    Error message:
    {traceback}

    Correct the code.

    Requirements:
    1. Preserve the original program functionality.
    2. Fix programming errors.
    3. Return the complete corrected Python code.
    4. Do not include explanations.

    Return only Python code.
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text or "No corrected code generated."

    except Exception as error:
        return f"AI Fix Failed: {error}"
