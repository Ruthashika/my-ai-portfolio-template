```python
import streamlit as st
import os
from groq import Groq
from dotenv import load_dotenv
from invoice_parser import parse_invoice_response

load_dotenv()

st.set_page_config(
    page_title="AI Invoice Extractor",
    page_icon="📄",
    layout="centered"
)

st.title("AI Invoice Extractor")
st.write("Extract invoice details using Generative AI.")

api_key = os.getenv("GROQ_API_KEY")
model = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

if not api_key or api_key == "your_groq_api_key_here":
    st.error("Please add your actual Groq API key to the .env file.")
    st.stop()

client = Groq(api_key=api_key)

invoice = st.text_area(
    "Paste your invoice",
    height=250,
    placeholder="Paste invoice text here..."
)

if st.button("Extract Invoice Details"):

    if not invoice.strip():
        st.warning("Please paste an invoice first.")

    else:
        prompt = f"""
        Extract these details from the invoice:

        1. Name (invoice issuer/business name)
        2. Client Name
        3. Payment Amount

        Return only valid JSON:

        {{
            "name": "value or null",
            "client_name": "value or null",
            "payment": "value or null"
        }}

        Do not guess missing information.

        Invoice:
        {invoice}
        """

        try:
            with st.spinner("Analyzing invoice..."):

                response = client.chat.completions.create(
                    model=model,
                    messages=[
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0
                )

                result = parse_invoice_response(
                    response.choices[0].message.content
                )

            name = result.get("name")
            client_name = result.get("client_name")
            payment = result.get("payment")

            st.subheader("Extracted Information")

            st.write("**Name:**", name)
            st.write("**Client Name:**", client_name)
            st.write("**Payment:**", payment)

            log_path = os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "log.md"
            )

            with open(log_path, "a", encoding="utf-8") as file:
                file.write(
                    f"\n| {name} | {client_name} | {payment} |"
                )

            st.success("Invoice details saved successfully!")

        except (ValueError, TypeError):
            st.error(
                "Could not process the AI response. "
                "Please try again."
            )

        except Exception as e:
            st.error(f"Error: {e}")
```
