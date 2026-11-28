import streamlit as st

from typing import Optional, List
from pydantic import BaseModel, Field

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from dotenv import load_dotenv

load_dotenv()

# -------------------- PAGE CONFIG --------------------

st.set_page_config(
    page_title="Information Extractor",
    page_icon="📜",
    layout="centered"
)

# -------------------- VINTAGE CSS --------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Special+Elite&display=swap');

/* ---------- Animated Parchment Background ---------- */

.stApp {
    background: linear-gradient(
        -45deg,
        #f3e8d2,
        #ead9bb,
        #f5ead5,
        #e8d5b5,
        #f0e2c7
    );

    background-size: 400% 400%;
    animation: parchmentGlow 20s ease infinite;

    color: #3b2b1f;
}

/* ---------- Floating Vintage Dust ---------- */

.stApp::before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 0;

    background-image:
        radial-gradient(2px 2px at 20% 30%,
        rgba(120, 83, 45, 0.35) 50%, transparent 100%),

        radial-gradient(3px 3px at 70% 60%,
        rgba(120, 83, 45, 0.25) 50%, transparent 100%),

        radial-gradient(2px 2px at 40% 80%,
        rgba(120, 83, 45, 0.20) 50%, transparent 100%),

        radial-gradient(2px 2px at 85% 20%,
        rgba(120, 83, 45, 0.30) 50%, transparent 100%),

        radial-gradient(3px 3px at 10% 70%,
        rgba(120, 83, 45, 0.15) 50%, transparent 100%);

    background-size: 350px 350px;

    animation: floatingDust 30s linear infinite;
}

/* ---------- Second Dust Layer ---------- */

.stApp::after {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 0;

    background-image:
        radial-gradient(1px 1px at 25% 45%,
        rgba(92, 62, 35, 0.25) 50%, transparent 100%),

        radial-gradient(2px 2px at 60% 15%,
        rgba(92, 62, 35, 0.20) 50%, transparent 100%),

        radial-gradient(2px 2px at 90% 75%,
        rgba(92, 62, 35, 0.20) 50%, transparent 100%);

    background-size: 500px 500px;

    animation: floatingDust2 40s linear infinite;
}

/* ---------- Background Animations ---------- */

@keyframes parchmentGlow {
    0% {
        background-position: 0% 50%;
    }

    50% {
        background-position: 100% 50%;
    }

    100% {
        background-position: 0% 50%;
    }
}

@keyframes floatingDust {
    0% {
        transform: translateY(0px);
    }

    50% {
        transform: translateY(-25px);
    }

    100% {
        transform: translateY(0px);
    }
}

@keyframes floatingDust2 {
    0% {
        transform: translateY(0px) translateX(0px);
    }

    50% {
        transform: translateY(20px) translateX(10px);
    }

    100% {
        transform: translateY(0px) translateX(0px);
    }
}

/* ---------- Vintage Pen Cursor ---------- */

.stApp,
.stApp * {
    cursor: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='32' height='32' viewBox='0 0 32 32'%3E%3Cg transform='rotate(35 16 16)'%3E%3Cpath d='M12 4 L20 4 L20 22 L16 29 L12 22 Z' fill='%236b4c32' stroke='%233b2b1f' stroke-width='1.2'/%3E%3Cpath d='M12 4 L20 4 L18 8 L14 8 Z' fill='%23d4a373'/%3E%3Cpath d='M12 22 L20 22 L16 29 Z' fill='%23c5a16b'/%3E%3Cpath d='M16 29 L16 31' stroke='%233b2b1f' stroke-width='1.5'/%3E%3C/g%3E%3C/svg%3E") 16 28, auto;
}

/* ---------- Main Content Position ---------- */

.stMainBlockContainer {
    position: relative;
    z-index: 1;
    max-width: 850px;
}

/* ---------- Headings ---------- */

h1, h2, h3 {
    font-family: 'Cormorant Garamond', serif !important;
    color: #4b3323 !important;
}

.main-title {
    text-align: center;
    font-family: 'Cormorant Garamond', serif;
    font-size: 60px;
    font-weight: 700;
    color: #4b3323;
    margin-bottom: 0px;
    text-shadow: 1px 1px 2px rgba(90, 60, 30, 0.15);
}

.subtitle {
    text-align: center;
    font-family: 'Special Elite', cursive;
    font-size: 17px;
    color: #8b6b47;
    margin-bottom: 30px;
}

/* ---------- Antique Divider ---------- */

.divider {
    border-top: 2px solid #9c805c;
    border-bottom: 1px solid #c8ae88;
    margin: 25px 0;
}

/* ---------- Text Area ---------- */

.stTextArea textarea {
    background-color: #fbf5e9 !important;
    color: #3b2b1f !important;

    border: 2px solid #a88a63 !important;
    border-radius: 5px !important;

    font-family: 'Special Elite', cursive !important;
    font-size: 16px !important;

    box-shadow: inset 0 0 15px rgba(120, 83, 45, 0.08);
}

.stTextArea label {
    font-family: 'Cormorant Garamond', serif !important;
    font-size: 24px !important;
    font-weight: 600 !important;
    color: #4b3323 !important;
}

/* ---------- Vintage Button ---------- */

.stButton button {
    background-color: #6b4c32 !important;
    color: #f3e8d2 !important;

    border: 2px solid #3b2b1f !important;
    border-radius: 5px !important;

    font-family: 'Special Elite', cursive !important;
    font-size: 18px !important;

    padding: 12px 28px !important;

    transition: all 0.3s ease;
}

.stButton button:hover {
    background-color: #8b6b47 !important;
    color: #fff8eb !important;

    transform: translateY(-2px);

    box-shadow: 0 5px 12px rgba(59, 43, 31, 0.25);
}

/* ---------- Output Styling ---------- */

.stJson {
    background-color: #e8d8bd !important;
    border: 1px solid #a88a63 !important;
    border-radius: 5px !important;
}

/* ---------- Footer ---------- */

.footer {
    text-align: center;
    font-family: 'Special Elite', cursive;
    color: #8b6b47;
    font-size: 13px;
    margin-top: 40px;
}

/* ---------- Spinner ---------- */

.stSpinner > div {
    border-top-color: #6b4c32 !important;
}

/* ---------- Selection ---------- */

::selection {
    background: #c5a16b;
    color: #3b2b1f;
}

</style>
""", unsafe_allow_html=True)


# -------------------- HEADER --------------------

st.markdown(
    '<div class="main-title">Information Extractor</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">An Intelligent Archive of Information</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="divider"></div>',
    unsafe_allow_html=True
)

st.markdown("### 📜 The Document")

st.caption(
    "Paste your text below and let the AI carefully extract the details."
)


# -------------------- PYDANTIC SCHEMA --------------------

class Info(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    location: Optional[str] = None
    education: Optional[str] = None
    skills: List[str] = Field(default_factory=list)
    salary: Optional[int] = None


# -------------------- OUTPUT PARSER --------------------

parser = PydanticOutputParser(pydantic_object=Info)


# -------------------- MODEL --------------------

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)


# -------------------- PROMPT --------------------

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are an intelligent information extraction assistant.

Extract useful information from the user's text.

Extract:
- Name
- Age
- Location
- Education
- Skills
- Expected salary

Extract only information available in the text.
Do not invent information.

{format_instructions}
"""
    ),
    (
        "human",
        "{text}"
    )
])


# -------------------- INPUT --------------------

text = st.text_area(
    "Enter your text:",
    height=250,
    placeholder="Paste your paragraph or document here..."
)


# -------------------- BUTTON --------------------

if st.button("✦ Extract Information ✦"):

    if text:

        # Create Final Prompt
        final_prompt = prompt.invoke({
            "text": text,
            "format_instructions": parser.get_format_instructions()
        })

        # Get Model Response
        with st.spinner("Carefully examining your document..."):
            response = model.invoke(final_prompt)

        # Parse Response
        final_result = parser.parse(response.content)

        # Display Output
        st.markdown(
            '<div class="divider"></div>',
            unsafe_allow_html=True
        )

        st.markdown("## 📖 Extracted Information")

        st.write(final_result)

        st.markdown("## 📦 JSON Output")

        st.json(final_result.model_dump())

    else:
        st.warning("Please enter some text.")


# -------------------- FOOTER --------------------

st.markdown(
    '<div class="divider"></div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="footer">Filed with care • Powered by Intelligence</div>',
    unsafe_allow_html=True
)