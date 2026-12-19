
import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

# Page Configuration
st.set_page_config(
    page_title="AI Debugging Detective",
    page_icon="🕵️",
    layout="wide"
)

# Load CSS
with open("style.css", "r") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# Load Environment Variables
load_dotenv()

# Gemini API Setup
API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY) if API_KEY else None


# Application Heading
st.title("🕵️ AI Debugging Detective")
st.subheader("Your Intelligent Python Debugging Assistant")

st.write(
    "Detect Python errors, understand their causes "
    "and get AI-powered solutions."
)

st.divider()


# Sidebar
st.sidebar.title("🔍 Detective Panel")

st.sidebar.info(
    "Enter your Python code and click Investigate "
    "to identify programming errors."
)

st.sidebar.markdown("### Features")

st.sidebar.write("✅ Syntax Error Detection")
st.sidebar.write("✅ Error Classification")
st.sidebar.write("✅ Root Cause Analysis")
st.sidebar.write("✅ AI Code Suggestions")


# Code Input
st.subheader("💻 Enter Your Python Code")

code = st.text_area(
    "Python Code",
    height=250,
    placeholder='a = 10\nb = 0\nprint(a / b)'
)


# Error Detection Function
def detect_error(code):

    try:
        compile(code, "<string>", "exec")

        return {
            "status": "Success",
            "type": "No Syntax Error",
            "message": "Your code has valid Python syntax."
        }

    except SyntaxError as e:

        return {
            "status": "Error",
            "type": "Syntax Error",
            "message": f"{e.msg} at line {e.lineno}"
        }


# Gemini AI Function
def analyze_with_ai(code, error):

    if client is None:
        return "Gemini API key is missing. Configure it in your .env file."

    prompt = f"""
    You are an expert Python debugging detective.

    Analyze the following Python code.

    CODE:
    {code}

    DETECTED RESULT:
    {error}

    Explain:
    1. Error type
    2. Root cause
    3. Why the error occurred
    4. Corrected code
    5. Step-by-step solution

    Explain in simple language.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text


# Investigate Button
if st.button("🔍 Investigate Code", type="primary"):

    if not code.strip():

        st.warning("Please enter Python code first.")

    else:

        with st.spinner("Detective is investigating..."):

            result = detect_error(code)

            st.divider()
            st.subheader("📋 Error Detection Result")

            if result["status"] == "Success":

                st.success(result["message"])

            else:

                st.error(result["type"])
                st.write(result["message"])

            st.divider()
            st.subheader("🤖 AI Investigation")

            try:

                ai_result = analyze_with_ai(
                    code,
                    result
                )

                st.markdown(ai_result)

            except Exception as e:

                st.error(f"AI Analysis Failed: {e}")


# Footer
st.divider()

st.caption(
    "AI Debugging Detective | Python 3.11.9 | Streamlit"
)
