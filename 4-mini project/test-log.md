# Test Log

## Automated Test Execution

**Project:** Clinic Appointment No-Show Analyzer

**Operating System:** Windows 11

**Python Version:** 3.14.10

**Testing Framework:** pytest 9.2.0

**Command:** `python -m pytest -v`

**Execution Time:** 0.56 seconds

### Test Results

```text
================= test session starts =================
platform win32 -- Python 3.14.10
collected 11 items

tests/test_app.py::test_valid_dataset_is_cleaned PASSED
tests/test_app.py::test_empty_dataset_is_rejected PASSED
tests/test_app.py::test_missing_column_is_rejected PASSED
tests/test_app.py::test_duplicate_ids_are_rejected PASSED
tests/test_app.py::test_invalid_weekday_is_rejected PASSED
tests/test_app.py::test_negative_lead_time_is_rejected PASSED
tests/test_app.py::test_no_show_rate_is_calculated_with_pandas PASSED
tests/test_app.py::test_lead_time_categories_are_created PASSED
tests/test_app.py::test_zero_appointment_group_is_not_fabricated PASSED
tests/test_app.py::test_ai_safety_filter_rejects_medical_content PASSED
tests/test_app.py::test_aggregate_tables_are_created PASSED

================= 11 passed in 0.56s ==================
```

## Test Coverage

1. Valid CSV data is cleaned successfully.
2. Empty datasets are rejected.
3. Missing required columns are detected.
4. Duplicate appointment IDs are rejected.
5. Invalid weekday values are rejected.
6. Negative booking lead times are rejected.
7. No-show rates are calculated correctly using Pandas.
8. Booking lead-time categories are generated.
9. Groups with no appointments return empty results instead of fabricated rates.
10. Medical wording is rejected by the AI safety filter.
11. Aggregate analysis tables are generated with the expected heatmap dimensions.

## AI Prompt and Safety Validation

The AI prompt instructs the model to describe SMS relationships as associations rather than causal effects. It also instructs the model to identify groups with no appointments as having insufficient data.

The local automated tests validate the safety filter and data-processing functions. The successful live Groq integration confirms that the application can generate AI insights and reminder drafts. However, this does not establish that every possible AI response will be accurate or safe.

## Manual Verification Checklist

- [ ] Upload a valid CSV containing at least 150 synthetic appointment records.
- [ ] Upload an empty CSV and verify the error message.
- [ ] Upload a CSV with missing required columns.
- [ ] Filter to a group with no appointments and verify that no rate is fabricated.
- [ ] Generate AI reminders and verify that each is below 160 characters.
- [ ] Verify that unsafe AI output is rejected.
- [x] Confirm that the application works with the included sample CSV.
- [x] Confirm that Groq AI insights and reminder drafts are generated.
- [ ] Deploy to Streamlit Community Cloud and add the deployment URL to the README.

## Overall Result

**Automated tests passed: 11/11**

**Failed tests: 0**

The local automated test suite completed successfully. Additional manual verification and deployment checks remain before final submission.