# Clinic Appointment No-Show Analyzer

<text>🚀 **Live Application:** [Open Clinic Appointment No-Show Analyzer](https://apptemplatekit--44110081-byumo6jgzeq4s3lfzq7pgd.streamlit.app/)</text>

**Assignment:** T.I.M.E. Generative AI Mini-Project AI-14  
**Technologies:** Python · Streamlit · Pandas · Plotly · Groq API  
**AI Model:** `llama-3.3-70b-versatile`

## Overview

A Generative AI-powered Streamlit application that helps clinic administrators analyze appointment no-show patterns and generate friendly appointment reminder messages.

## Features

- CSV upload, preview, and data validation.
- Appointment statistics and no-show rate calculations.
- Interactive weekday and time-slot heatmap.
- Filters for department, weekday, time slot, and SMS status.
- Detailed appointment pattern analysis.
- AI-generated insights and operational suggestions using Groq.
- Three SMS reminder drafts with character counts.

## Dataset

Includes **180 synthetic appointment records** with the following columns:

`appointment_id`, `department`, `weekday`, `time_slot`, `days_booked_ahead`, `sms_sent`, `no_show`.

Synthetic data is used for demonstration and testing. Do not upload real patient records or confidential information.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Web interface |
| Pandas | Data processing and analysis |
| Plotly | Data visualization |
| Groq API | Generative AI integration |
| Pytest | Automated testing |

## Setup and Execution

**Prerequisite:** Python 3.10 or later.

Install dependencies from the repository root:

```bash
python -m pip install -r requirements.txt
```

Configure your Groq API key in `4-mini project/.env`:

```env
GROQ_API_KEY=your_actual_groq_api_key
```

For Streamlit Cloud, add the key under App Settings → Secrets.

Run the application from the repository root:

```bash
python -m streamlit run "4-mini project/app.py"
```

## AI Workflow and Responsible AI

- Pandas validates the dataset and calculates appointment statistics.
- Only aggregate statistics are sent to the Groq API; individual appointment rows and IDs are not shared.
- AI generates summaries, operational suggestions, and general reminder drafts.
- AI responses are validated for structure and restricted content.
- The application does not provide medical advice or make patient-care decisions.

## Testing

Run automated tests from the repository root:

```bash
python -m pytest -q "4-mini project/tests"
```

See `4-mini project/test-log.md` for the test record.

## Limitations

- The dataset is synthetic and intended for demonstration.
- Observed patterns do not establish causation.
- AI-generated output depends on Groq API availability.
- This application is not intended for clinical decision-making.