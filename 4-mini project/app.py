import json
import os
import re
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st
from dotenv import load_dotenv
from groq import Groq
from analytics import BLOCKED_TERMS, WEEKDAY_ORDER, SLOT_ORDER, validate_and_clean_data, add_lead_time_group, rate_table, build_aggregates, safe_ai_text
load_dotenv()

st.set_page_config(
    page_title="Clinic No-Show Analyzer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
:root {
    color-scheme: light;
}
.stApp {
    background: #f6f8fc;
    color: #17233b;
}
[data-testid="stSidebar"] {
    background: #ffffff;
    border-right: 1px solid #e5eaf2;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}
.hero {
    background: linear-gradient(115deg, #173f73, #2864a5);
    color: white;
    padding: 1.6rem 1.8rem;
    border-radius: 18px;
    margin-bottom: 1.2rem;
}
.hero h1 {
    color: white;
    margin: 0;
    font-size: 2rem;
}
.hero p {
    color: #e6efff;
    margin: .45rem 0 0 0;
}
.metric-card {
    background: white;
    border: 1px solid #e4eaf3;
    border-radius: 14px;
    padding: 1rem 1.1rem;
}
.metric-label {
    color: #62718a;
    font-size: .9rem;
}
.metric-value {
    color: #183d70;
    font-size: 1.8rem;
    font-weight: 700;
}
.section-heading {
    color: #173f73;
    font-size: 1.25rem;
    font-weight: 700;
    margin: 1.2rem 0 .65rem 0;
}
div[data-testid="stDataFrame"] {
    border: 1px solid #e4eaf3;
    border-radius: 12px;
}
.stButton > button {
    background: #245b98;
    color: white;
    border: 0;
    border-radius: 9px;
    padding: .55rem 1rem;
}
.stButton > button:hover {
    background: #174477;
    color: white;
}
</style>
""", unsafe_allow_html=True)

def get_groq_client():
    api_key = st.secrets.get("GROQ_API_KEY", "") if hasattr(st, "secrets") else ""
    api_key = api_key or os.getenv("GROQ_API_KEY", "")
    if not api_key:
        return None
    return Groq(api_key=api_key)

def request_ai_report(data_summary):
    client = get_groq_client()
    if client is None:
        raise RuntimeError("Groq API key is missing. Add GROQ_API_KEY to .env or Streamlit Secrets.")
    prompt_path = Path(__file__).parent / "prompts" / "analysis_prompt.txt"
    system_prompt = prompt_path.read_text(encoding="utf-8")
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        temperature=0.3,
        max_tokens=900,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": json.dumps(data_summary, ensure_ascii=False)}
        ]
    )
    content = response.choices[0].message.content
    if not content:
        raise ValueError("The AI service returned an empty response.")
    try:
        parsed = json.loads(content)
    except json.JSONDecodeError as error:
        raise ValueError("The AI response was not valid JSON. Please try again.") from error

    required = {"summary", "operational_suggestions", "reminders"}
    if not isinstance(parsed, dict) or not required.issubset(parsed):
        raise ValueError("The AI response did not include all required sections.")
    if not isinstance(parsed["summary"], str) or not isinstance(parsed["operational_suggestions"], list):
        raise ValueError("The AI response used an unexpected format.")
    if not isinstance(parsed["reminders"], list) or len(parsed["reminders"]) != 3:
        raise ValueError("The AI response must contain exactly three reminder messages.")

    all_text = [parsed["summary"]] + parsed["operational_suggestions"] + parsed["reminders"]
    if not all(safe_ai_text(item) for item in all_text):
        raise ValueError("The AI response was blocked by the responsible-use safety check.")
    if not all(isinstance(item, str) for item in parsed["operational_suggestions"] + parsed["reminders"]):
        raise ValueError("The AI response contains a non-text item.")
    if not all(0 < len(message) < 160 for message in parsed["reminders"]):
        raise ValueError("At least one reminder was empty or exceeded the 160-character limit.")
    return parsed

def create_prompt_data(data, weekday, slot, lead, sms):
    no_show_total = int((data["no_show"] == "Yes").sum())
    total = int(len(data))
    return {
        "total_appointments": total,
        "total_no_shows": no_show_total,
        "overall_no_show_rate_percent": round(no_show_total / total * 100, 1) if total else 0,
        "weekday_rates": weekday.to_dict(orient="records"),
        "time_slot_rates": slot.to_dict(orient="records"),
        "booking_lead_time_rates": lead.to_dict(orient="records"),
        "sms_status_rates": sms.to_dict(orient="records")
    }

def show_metric(label, value):
    st.markdown(
        f'<div class="metric-card"><div class="metric-label">{label}</div><div class="metric-value">{value}</div></div>',
        unsafe_allow_html=True
    )

st.markdown("""
<div class="hero">
    <h1>Clinic Appointment No-Show Analyzer</h1>
    <p>Understand appointment attendance patterns and create friendly reminders using aggregated data.</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.header("Data workspace")
    uploaded_file = st.file_uploader("Upload appointments CSV", type=["csv"])
    st.caption("Use synthetic, non-identifying appointment data only.")
    use_sample = st.checkbox("Use the included sample dataset", value=uploaded_file is None)
    st.divider()
    st.caption("Analysis is calculated locally with Pandas. Only aggregated figures are sent to Groq.")

data_path = Path(__file__).parent / "data" / "appointments.csv"
try:
    if uploaded_file is not None and not use_sample:
        raw_data = pd.read_csv(uploaded_file)
        source_label = uploaded_file.name
    else:
        raw_data = pd.read_csv(data_path)
        source_label = "Included synthetic sample"
    clean_data = validate_and_clean_data(raw_data)
except (ValueError, pd.errors.EmptyDataError, pd.errors.ParserError) as error:
    st.error(str(error))
    st.stop()
except FileNotFoundError:
    st.error("The sample CSV could not be found. Upload a valid appointments CSV.")
    st.stop()

if len(clean_data) < 150 and source_label == "Included synthetic sample":
    st.warning("The sample dataset should contain at least 150 rows.")
elif len(clean_data) < 1:
    st.error("No usable appointment rows were found.")
    st.stop()

st.caption(f"Data source: {source_label} · {len(clean_data):,} appointment records")

with st.expander("Preview uploaded data", expanded=False):
    st.dataframe(clean_data.head(20), use_container_width=True, hide_index=True)

st.markdown('<div class="section-heading">Explore appointment patterns</div>', unsafe_allow_html=True)
with st.sidebar:
    departments = sorted(clean_data["department"].unique().tolist())
    selected_departments = st.multiselect("Department", departments, default=departments)
    selected_weekdays = st.multiselect("Weekday", WEEKDAY_ORDER, default=WEEKDAY_ORDER)
    selected_slots = st.multiselect("Time slot", SLOT_ORDER, default=SLOT_ORDER)
    sms_options = ["Yes", "No"]
    selected_sms = st.multiselect("SMS sent", sms_options, default=sms_options)

filtered = clean_data[
    clean_data["department"].isin(selected_departments)
    & clean_data["weekday"].isin(selected_weekdays)
    & clean_data["time_slot"].isin(selected_slots)
    & clean_data["sms_sent"].isin(selected_sms)
].copy()

if filtered.empty:
    st.warning("No appointments match the selected filters. Update the filters to view the analysis.")
    st.stop()

grouped, weekday_rates, slot_rates, lead_rates, sms_rates, heatmap_data = build_aggregates(filtered)
total_count = len(filtered)
no_show_count = int((filtered["no_show"] == "Yes").sum())
overall_rate = no_show_count / total_count * 100

metric_columns = st.columns(4)
with metric_columns[0]:
    show_metric("Appointments", f"{total_count:,}")
with metric_columns[1]:
    show_metric("No-shows", f"{no_show_count:,}")
with metric_columns[2]:
    show_metric("No-show rate", f"{overall_rate:.1f}%")
with metric_columns[3]:
    show_metric("Attendance rate", f"{100 - overall_rate:.1f}%")

left, right = st.columns([1.2, 1])
with left:
    st.markdown('<div class="section-heading">No-show heatmap · weekday × time slot</div>', unsafe_allow_html=True)
    heatmap_long = heatmap_data.reset_index().melt(
        id_vars="weekday", var_name="time_slot", value_name="no_show_rate"
    )
    heatmap_long = heatmap_long.dropna()
    if heatmap_long.empty:
        st.info("There are no appointment groups available for this heatmap.")
    else:
        figure = px.imshow(
            heatmap_data,
            labels={"x": "Time slot", "y": "Weekday", "color": "No-show rate (%)"},
            x=SLOT_ORDER,
            y=WEEKDAY_ORDER,
            text_auto=".1f",
            aspect="auto",
            color_continuous_scale="Blues"
        )
        figure.update_layout(
            paper_bgcolor="white",
            plot_bgcolor="white",
            font_color="#243752",
            margin=dict(l=10, r=10, t=20, b=10),
            coloraxis_colorbar=dict(title="Rate (%)")
        )
        st.plotly_chart(figure, use_container_width=True)
with right:
    st.markdown('<div class="section-heading">No-show rate by weekday</div>', unsafe_allow_html=True)
    weekday_chart = weekday_rates.copy()
    weekday_chart["weekday"] = pd.Categorical(weekday_chart["weekday"], WEEKDAY_ORDER, ordered=True)
    weekday_chart = weekday_chart.sort_values("weekday")
    fig = px.bar(weekday_chart, x="weekday", y="No-show rate", text="No-show rate")
    fig.update_traces(marker_color="#3978b9", texttemplate="%{text:.1f}%")
    fig.update_layout(
        paper_bgcolor="white", plot_bgcolor="white", font_color="#243752",
        yaxis_title="No-show rate (%)", xaxis_title="", margin=dict(l=10, r=10, t=20, b=10)
    )
    st.plotly_chart(fig, use_container_width=True)

st.markdown('<div class="section-heading">Detailed breakdown</div>', unsafe_allow_html=True)
tabs = st.tabs(["Weekday", "Time slot", "Booking lead time", "SMS status"])
for tab, table in zip(tabs, [weekday_rates, slot_rates, lead_rates, sms_rates]):
    with tab:
        if table.empty:
            st.info("No data is available for this group.")
        else:
            st.dataframe(table, use_container_width=True, hide_index=True)

st.markdown('<div class="section-heading">AI insights and reminder drafts</div>', unsafe_allow_html=True)
st.write("The AI receives only grouped appointment counts and rates. It does not receive appointment IDs or individual rows.")
if "ai_report" not in st.session_state:
    st.session_state.ai_report = None

if st.button("Generate AI insights", type="primary"):
    summary_payload = create_prompt_data(filtered, weekday_rates, slot_rates, lead_rates, sms_rates)
    try:
        with st.spinner("Preparing insights from aggregated appointment figures..."):
            st.session_state.ai_report = request_ai_report(summary_payload)
    except Exception as error:
        st.session_state.ai_report = None
        st.error(f"Could not generate AI insights: {error}")

report = st.session_state.ai_report
if report:
    st.subheader("Pattern summary")
    st.write(report["summary"])
    st.subheader("Operational suggestions")
    for suggestion in report["operational_suggestions"]:
        st.markdown(f"- {suggestion}")
    st.subheader("Friendly reminder templates")
    reminder_columns = st.columns(3)
    for index, message in enumerate(report["reminders"]):
        with reminder_columns[index]:
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.write(message)
            st.caption(f"{len(message)} / 159 characters")
            st.markdown('</div>', unsafe_allow_html=True)
else:
    st.info("Add your Groq API key and select Generate AI insights to create the summary and reminder drafts.")

st.caption("This tool is for appointment operations analysis only. It does not provide medical advice.")
