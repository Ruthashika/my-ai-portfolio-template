# AI Coding – AI Invoice Extractor

## 1. Project Overview

The AI Invoice Extractor is a Python application that uses Generative AI to extract important information from invoice text.

It extracts:
- Invoice issuer or business name.
- Client name.
- Payment amount.

## 2. Technologies Used

- Python
- Streamlit
- Groq API
- JSON
- Pytest

## 3. Project Structure

```text
2-ai-coding/
│
├── 2-ai-coding.png
├── file_extraction.py
├── invoice_parser.py
├── test_invoice_parser.py
├── log.md
├── requirements.txt
├── bug-fix-report.md
└── README.md
```

## 4. Features

- Accepts invoice text through a Streamlit interface.
- Uses a Generative AI model to extract invoice information.
- Parses the AI response into structured JSON.
- Displays the extracted business name, client name, and payment amount.
- Saves extracted information in `log.md`.
- Handles invalid or empty AI responses.

## 5. Sample Input

```text
INVOICE

Invoice Number: INV-001
Date: 17 December 2026

From: ABC Technologies
Bill To: Rahul Sharma

Description: Website Development
Total Amount: Rs. 15,000
Payment Status: Paid
```

## 6. Expected Output

| Field | Extracted Value |
|---|---|
| Name | ABC Technologies |
| Client Name | Rahul Sharma |
| Payment | Rs. 15,000 |

## 7. Bug Identification and Correction

During debugging, I identified a JSON parsing issue in the application.

The original implementation attempted to parse the AI response directly using `json.loads()`. This could fail when the AI returned JSON wrapped in Markdown code fences.

I created a reusable `invoice_parser.py` module to clean and validate the response before parsing it.

The corrected parser was integrated into `file_extraction.py`.

The detailed explanation is available in `bug-fix-report.md`.

## 8. Automated Testing

The parser was tested using Pytest.

Five test cases were executed:

1. Normal JSON response.
2. JSON wrapped in Markdown code fences.
3. Empty response.
4. Invalid JSON.
5. JSON array instead of a JSON object.

**Test result: 5 passed, 0 failed.**

Run the tests using:

```bash
python -m pytest -v
```

## 9. Running the Application

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Create a `.env` file in this folder and add your Groq API key:

```env
GROQ_API_KEY=your_actual_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Run the application:

```bash
python -m streamlit run file_extraction.py
```

## 10. Conclusion

This project demonstrates how Generative AI can be integrated into a Python application to automate invoice information extraction.

It also demonstrates practical debugging, reusable code, JSON validation, and automated testing.
