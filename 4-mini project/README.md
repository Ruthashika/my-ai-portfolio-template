# Clinic Appointment No-Show Analyzer

**Assignment:** T.I.M.E. Generative AI Mini-Project AI-14  
**Application:** Streamlit · Groq API · Pandas  
**Model:** `llama-3.3-70b-versatile`

## Problem

Clinic administrators need a simple way to understand appointment no-show patterns and prepare friendly reminder messages. This application analyzes appointment operations data and highlights patterns by weekday, time slot, booking lead time, and SMS status.

The app is not a medical tool and does not make decisions about patient care.

## Dataset

The included `data/appointments.csv` contains 180 synthetic appointment records. It uses the required columns:

- `appointment_id`
- `department`
- `weekday`
- `time_slot`
- `days_booked_ahead`
- `sms_sent`
- `no_show`

The sample data is generated for demonstration and testing. Do not upload real patient records, personal information, or confidential data.

## Features

- CSV upload and data preview
- Required-column, empty-file, value, and duplicate-ID validation
- Department, weekday, time-slot, and SMS filters
- Pandas calculations for counts and no-show rates
- Weekday-by-time-slot heatmap
- Breakdown tables for weekday, time slot, booking lead time, and SMS status
- Groq-generated plain-language summary and operational suggestions
- Three general SMS reminder drafts with character counts
- Light Streamlit theme

## Setup

Use Python 3.10 or later.

1. Extract the project folder.
2. Open a terminal in the project folder.
3. Create and activate a virtual environment.
4. Install dependencies:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
source .venv/bin/activate
```

Install packages:

```bash
python -m pip install -r requirements.txt
```

## Configure the Groq API key

Copy `.env.example` to `.env` and replace the placeholder with your own key:

```env
GROQ_API_KEY=your_actual_groq_api_key
```

Never commit `.env` or share your API key. The application reads the key from the environment or Streamlit Secrets.

For Streamlit Community Cloud, add `GROQ_API_KEY` in the app's Secrets settings:

```toml
GROQ_API_KEY = "your_actual_groq_api_key"
```

## Run locally

```bash
python -m streamlit run app.py
```

The app opens in your browser. It starts with the included synthetic sample data. To analyze another file, upload a CSV and turn off the sample-data checkbox.

## AI workflow and prompts

1. Pandas validates and cleans the uploaded dataset.
2. Pandas calculates all totals, averages, group counts, and no-show rates.
3. The app creates a small aggregate-only payload containing totals and grouped rates.
4. Only this aggregate payload is sent to Groq. Appointment IDs and individual rows are not sent.
5. The system prompt in `prompts/analysis_prompt.txt` asks for a JSON summary, operational suggestions, and exactly three general reminders.
6. The app validates the response structure, checks for restricted medical language, and rejects reminders that are empty or 160 characters or longer.

The separate `prompts/reminder_prompt.txt` contains the reminder-only prompt specification.

## Responsible AI checks

- No medical advice, diagnoses, treatments, prescriptions, or health-condition references are allowed.
- Only aggregate appointment counts and rates are sent to the model.
- The model is instructed not to infer causation from SMS associations.
- Invalid JSON, missing response sections, empty output, and unsafe content are rejected with a UI message.
- Use synthetic data only. Do not upload real patient records or confidential data.

## Testing

Run:

```bash
python -m pytest -q
```

The test suite checks data validation, missing columns, duplicate IDs, invalid categories, negative lead times, Pandas rate calculations, empty groups, lead-time buckets, AI safety filtering, and aggregate output shape.

See `test-log.md` for the test record and prompt-change note.

## Deployment to Streamlit Community Cloud

1. Push this project to a GitHub repository.
2. Open Streamlit Community Cloud and create a new app.
3. Select the repository, branch, and `app.py`.
4. Add `GROQ_API_KEY` under the app's Secrets settings.
5. Deploy and test the live app with the included sample CSV.

**Live app link:** Add your deployed Streamlit URL here after deployment.

## Suggested Git workflow

```bash
git init
git add .
git commit -m "Build clinic appointment no-show analyzer"
git add tests prompts data README.md
git commit -m "Add synthetic data, prompts, and validation tests"
git add .
git commit -m "Complete dashboard and responsible AI checks"
```

## Limitations

- The synthetic dataset is illustrative and should not be treated as a real clinic forecast.
- Patterns are associations, not proof of cause.
- AI output depends on Groq availability and the configured model.
- The application does not provide medical advice or patient-level predictions.
