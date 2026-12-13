
import streamlit as st
from groq import Groq
from dotenv import load_dotenv
from pathlib import Path
import os

env_path = Path(__file__).parent / "GroqCodeGenerator" / ".env"

load_dotenv(dotenv_path=env_path, override=True)

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error(f"API key not found. Expected .env at: {env_path}")
    st.stop()

c = Groq(api_key=api_key)
ask = lambda p: c.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role": "user", "content": p}]
).choices[0].message.content

q = st.text_input(
    "code request",
    "write python codes using pandas df.auto_fix_errors()"
)

if st.button("General Code"):

    a = ask(q)

    v = ask("Explain the following code in detail:\n\n" + a)

    st.write(a)
    st.info(v)

    if v.lstrip("*").upper().startswith("HALLUCINATION WARNING"):

        with open("hallucination.md", "a", encoding="utf-8") as f:
            f.write(
                f"## {q}\n\n"
                f"{a}\n\n"
                f"### Check the effect\n"
                f"{v}\n\n"
            )

        st.success(
            "Hallucination warning detected. "
            "The code and explanation have been logged to hallucination.md"
        )
