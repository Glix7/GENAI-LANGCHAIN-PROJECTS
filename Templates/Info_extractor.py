from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
import streamlit as st

load_dotenv()

from langchain_groq import ChatGroq

# Initialize model
model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=1,
)

# Prompt template
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are an intelligent information extraction assistant.

Your task is to analyze the text provided by the user
and extract all useful information.

Extract the following information whenever available:

1. Personal Information
   - Name
   - Age
   - Location

2. Education
   - Degree
   - Field of Study
   - Institution

3. Experience
   - Total Experience
   - Internship Details
   - Company Name
   - Job Role
   - Duration
   - Responsibilities

4. Projects
   - Project Name
   - Project Description
   - Technologies Used

5. Skills
   - Technical Skills
   - Soft Skills

6. Career Information
   - Target Job Role
   - Career Objective

7. Salary Information
   - Expected Salary
   - Currency
   - Salary Period

8. Generate a short and professional summary
   of the entire text.

RULES:
- Extract only information present in the text.
- Never invent or assume information.
- If information is missing, mention "Not provided".
- Keep the extracted information clear and concise.
- Organize the output using headings and bullet points.
- The summary should be short but informative.
        """
    ),
    (
        "human",
        """
Extract useful information from the following text:

{text}
        """
    )
])


# ---------------- STREAMLIT UI ----------------

st.set_page_config(
    page_title="Information Extractor",
    page_icon="🔍",
    layout="centered"
)

st.title("🔍 Information Extractor")
st.write("Extract useful information and generate a quick summary from any paragraph.")

st.markdown("---")

# Text input
text = st.text_area(
    "Enter your paragraph",
    height=250,
    placeholder="Paste your text here..."
)

# Button
if st.button("Extract Information", use_container_width=True):

    if not text.strip():
        st.warning("Please enter some text first.")

    else:
        with st.spinner("Extracting useful information..."):

            final_prompt = prompt.invoke({"text": text})

            response = model.invoke(final_prompt)

        st.markdown("### 📋 Extracted Information")

        st.markdown(response.content)