import streamlit as st
from groq import Groq
import os

st.set_page_config(page_title="GenAI Test Execution Assistant", layout="wide")

# Initialize Groq Client (FREE)
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.title("🔥 GenAI Test Execution Assistant (FREE Version)")
st.write("Upload logs and let AI analyze failures, find root cause & generate bug reports!")

uploaded_file = st.file_uploader("Upload Test Log File", type=["txt", "log"])

prompt_template = """
You are a QA automation failure analysis expert.

Given the test log:

------------------------------------
{logs}
------------------------------------

Perform:

1. Summarize the failure
2. Identify probable root cause
3. Classify issue type (Locator/Network/Data/Script/Environment)
4. Suggest fix steps
5. Generate a JIRA-ready bug report with:
   - Title
   - Steps to reproduce
   - Expected result
   - Actual result
   - Suggested severity

Give the answer in clean markdown format.
"""

if uploaded_file:
    logs = uploaded_file.read().decode("utf-8")

    with st.spinner("Analyzing logs with FREE Groq AI..."):
        # Groq ChatCompletion
        chat_completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are an expert QA automation engineer."},
                {"role": "user", "content": prompt_template.format(logs=logs)}
            ]
        )

    # ✅ Use dot notation instead of subscript
    output_text = chat_completion.choices[0].message.content

    st.subheader("📌 AI Analysis Output")
    st.markdown(output_text)
else:
    st.info("Upload a log file to start.")
