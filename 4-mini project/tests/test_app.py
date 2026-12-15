import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from analytics import validate_and_clean_data, add_lead_time_group, rate_table, build_aggregates, safe_ai_text

def sample_data():
    return pd.DataFrame({
        "appointment_id": ["A1", "A2", "A3", "A4"],
        "department": ["General", "Dental", "Eye", "General"],
        "weekday": ["Monday", "Tuesday", "Monday", "Friday"],
        "time_slot": ["Morning", "Afternoon", "Evening", "Morning"],
        "days_booked_ahead": [0, 5, 16, 8],
        "sms_sent": ["Yes", "No", "Yes", "No"],
        "no_show": ["No", "Yes", "Yes", "No"]
    })

def test_valid_dataset_is_cleaned():
    result = validate_and_clean_data(sample_data())
    assert len(result) == 4
    assert result["no_show"].tolist() == ["No", "Yes", "Yes", "No"]

def test_empty_dataset_is_rejected():
    with pytest.raises(ValueError, match="empty"):
        validate_and_clean_data(pd.DataFrame())

def test_missing_column_is_rejected():
    data = sample_data().drop(columns=["weekday"])
    with pytest.raises(ValueError, match="Missing required columns"):
        validate_and_clean_data(data)

def test_duplicate_ids_are_rejected():
    data = sample_data()
    data.loc[1, "appointment_id"] = "A1"
    with pytest.raises(ValueError, match="unique"):
        validate_and_clean_data(data)

def test_invalid_weekday_is_rejected():
    data = sample_data()
    data.loc[0, "weekday"] = "Funday"
    with pytest.raises(ValueError, match="weekday"):
        validate_and_clean_data(data)

def test_negative_lead_time_is_rejected():
    data = sample_data()
    data.loc[0, "days_booked_ahead"] = -2
    with pytest.raises(ValueError, match="greater than or equal"):
        validate_and_clean_data(data)

def test_no_show_rate_is_calculated_with_pandas():
    data = validate_and_clean_data(sample_data())
    result = rate_table(data, "weekday")
    monday = result[result["weekday"] == "Monday"].iloc[0]
    assert monday["Appointments"] == 2
    assert monday["No-shows"] == 1
    assert monday["No-show rate"] == 50.0

def test_lead_time_categories_are_created():
    data = add_lead_time_group(validate_and_clean_data(sample_data()))
    assert data["booking_lead_time"].notna().all()
    assert data.loc[0, "booking_lead_time"] == "0–2 days"

def test_zero_appointment_group_is_not_fabricated():
    data = validate_and_clean_data(sample_data())
    result = rate_table(data[data["weekday"] == "Sunday"], "weekday")
    assert result.empty

def test_ai_safety_filter_rejects_medical_content():
    assert safe_ai_text("Please confirm your appointment soon.")
    assert not safe_ai_text("This treatment may help.")

def test_aggregate_tables_are_created():
    data = validate_and_clean_data(sample_data())
    _, weekday, slot, lead, sms, heat = build_aggregates(data)
    assert not weekday.empty
    assert not slot.empty
    assert not lead.empty
    assert not sms.empty
    assert heat.shape == (7, 3)
