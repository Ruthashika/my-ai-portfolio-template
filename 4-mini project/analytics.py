import pandas as pd

REQUIRED_COLUMNS = [
    "appointment_id",
    "department",
    "weekday",
    "time_slot",
    "days_booked_ahead",
    "sms_sent",
    "no_show"
]

WEEKDAY_ORDER = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
SLOT_ORDER = ["Morning", "Afternoon", "Evening"]
BLOCKED_TERMS = [
    "diagnos", "treatment", "prescription", "medication", "medicine",
    "symptom", "disease", "illness", "patient condition", "therapy",
    "cure", "clinical advice", "medical advice"
]

def normalize_yes_no(series):
    values = series.astype(str).str.strip().str.lower()
    mapping = {"yes": "Yes", "no": "No", "true": "Yes", "false": "No", "1": "Yes", "0": "No"}
    return values.map(mapping)

def validate_and_clean_data(data):
    if data is None or data.empty:
        raise ValueError("The uploaded CSV is empty. Please choose a file with appointment rows.")

    missing = [column for column in REQUIRED_COLUMNS if column not in data.columns]
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(missing))

    clean = data[REQUIRED_COLUMNS].copy()
    clean["appointment_id"] = clean["appointment_id"].astype(str).str.strip()
    clean["department"] = clean["department"].astype(str).str.strip()
    clean["weekday"] = clean["weekday"].astype(str).str.strip().str.title()
    clean["time_slot"] = clean["time_slot"].astype(str).str.strip().str.title()
    clean["days_booked_ahead"] = pd.to_numeric(clean["days_booked_ahead"], errors="coerce")
    clean["sms_sent"] = normalize_yes_no(clean["sms_sent"])
    clean["no_show"] = normalize_yes_no(clean["no_show"])

    if clean["appointment_id"].eq("").any() or clean["appointment_id"].isna().any():
        raise ValueError("Every appointment must have a non-empty appointment_id.")
    if clean["appointment_id"].duplicated().any():
        raise ValueError("appointment_id values must be unique.")
    if clean["department"].eq("").any() or clean["department"].isna().any():
        raise ValueError("Department values cannot be empty.")
    if not clean["weekday"].isin(WEEKDAY_ORDER).all():
        raise ValueError("weekday must contain full weekday names, such as Monday.")
    if not clean["time_slot"].isin(SLOT_ORDER).all():
        raise ValueError("time_slot must be Morning, Afternoon or Evening.")
    if clean["days_booked_ahead"].isna().any() or (clean["days_booked_ahead"] < 0).any():
        raise ValueError("days_booked_ahead must contain valid numbers greater than or equal to zero.")
    if clean["sms_sent"].isna().any() or clean["no_show"].isna().any():
        raise ValueError("sms_sent and no_show must contain Yes or No values.")

    clean["days_booked_ahead"] = clean["days_booked_ahead"].astype(int)
    return clean

def add_lead_time_group(data):
    result = data.copy()
    result["booking_lead_time"] = pd.cut(
        result["days_booked_ahead"],
        bins=[-1, 2, 7, 14, float("inf")],
        labels=["0–2 days", "3–7 days", "8–14 days", "15+ days"]
    )
    return result

def rate_table(data, group_column):
    if data.empty:
        return pd.DataFrame(columns=[group_column, "Appointments", "No-shows", "No-show rate"])
    result = data.groupby(group_column, observed=False).agg(
        Appointments=("no_show", "size"),
        **{"No-shows": ("no_show", lambda values: (values == "Yes").sum())}
    ).reset_index()
    result["No-show rate"] = (result["No-shows"] / result["Appointments"] * 100).round(1)
    return result

def build_aggregates(data):
    grouped = add_lead_time_group(data)
    weekday = rate_table(grouped, "weekday")
    slot = rate_table(grouped, "time_slot")
    lead = rate_table(grouped, "booking_lead_time")
    sms = rate_table(grouped, "sms_sent")
    heat = pd.pivot_table(
        grouped,
        index="weekday",
        columns="time_slot",
        values="no_show",
        aggfunc=lambda values: (values == "Yes").mean() * 100,
        observed=False
    )
    heat = heat.reindex(index=WEEKDAY_ORDER, columns=SLOT_ORDER)
    heat = heat.round(1)
    return grouped, weekday, slot, lead, sms, heat

def safe_ai_text(value):
    if not isinstance(value, str) or not value.strip():
        return False
    lowered = value.lower()
    return not any(term in lowered for term in BLOCKED_TERMS)


