# AI Coding: Python Debugging and Error Correction

## 1. Objective

To demonstrate how an AI coding assistant can help identify, understand, and correct a Python error in an AI-powered invoice extraction application.

The objective was to improve the application's ability to process JSON responses returned by a Generative AI model.

## 2. Project

**Project Name:** AI Invoice Extractor

**Technology Used:**
- Python
- Streamlit
- Groq API
- JSON
- Pytest

## 3. Bug Identified

The original application used Python's `json.loads()` directly on the AI model's response.

However, an AI model may return JSON wrapped inside Markdown code fences instead of returning pure JSON.

For example:

```text
```json
{
    "name": "ABC Technologies",
    "client_name": "Rahul Sharma",
    "payment": "15000"
}
```
```

Passing this complete response directly to `json.loads()` causes a JSON parsing error.

## 4. Root Cause

The original implementation assumed that the AI model would always return valid, plain JSON.

It did not account for Markdown code fences or validate whether the returned JSON was an object.

As a result, the application could fail to process an otherwise valid JSON response.

## 5. Correction Implemented

A separate Python module named `invoice_parser.py` was created.

The `parse_invoice_response()` function:

- Checks for empty or invalid input.
- Removes Markdown code fences when present.
- Parses the cleaned JSON response.
- Ensures that the result is a JSON object.
- Raises an appropriate error for invalid responses.

The main application, `file_extraction.py`, was updated to use this reusable parsing function instead of directly calling `json.loads()`.

## 6. Testing and Verification

A separate test file named `test_invoice_parser.py` was created using Pytest.

Five automated test cases were executed.

| Test case | Expected behaviour | Result |
|---|---|---|
| Normal JSON response | Successfully parses JSON | PASSED |
| JSON inside Markdown code fences | Removes fences and parses JSON | PASSED |
| Empty response | Raises ValueError | PASSED |
| Invalid JSON | Raises ValueError | PASSED |
| JSON array instead of object | Raises ValueError | PASSED |

**Test execution result: 5 passed, 0 failed.**

Command used:

```powershell
python -m pytest -v
```

## 7. Application Verification

The updated Streamlit application was launched and tested with sample invoice information.

The application successfully extracted:

- Business Name: ABC Technologies
- Client Name: Rahul Sharma
- Payment Amount: Rs. 15,000

The extracted information was displayed successfully, and the application showed the confirmation message:

**"Invoice details saved successfully!"**

## 8. What I Learned

- AI-generated responses may not always follow the expected output format.
- JSON parsing requires proper input validation.
- Markdown formatting can interfere with JSON parsing.
- Reusable functions make code easier to maintain and test.
- Automated testing helps identify errors before deployment.
- AI coding assistants can help explain bugs and suggest corrections, but the developer must verify the solution.

## 9. Conclusion

This exercise demonstrates practical AI-assisted debugging using a Python-based invoice extraction application.

The original JSON parsing limitation was addressed by creating a reusable parser and integrating it into the application.

Five automated tests passed, and the application successfully extracted information from a sample invoice.

This exercise demonstrates the importance of understanding errors, implementing corrections, and verifying solutions through testing.

---

**Evidence:** Five passing automated tests and a successful Streamlit application run.standalone debugging demonstration. It is not a verified modification to the Clinic Appointment No-Show Analyzer project.
