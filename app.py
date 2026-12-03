import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="EvidenceIQ | Crime Data Explorer", page_icon="🔎", layout="wide")

APP_DIR = Path(__file__).parent
SAMPLE_PATH = APP_DIR / "data" / "sample_crime_data.csv"

REQUIRED_COLUMNS = ["date", "city", "area", "crime_type", "reported_count"]

st.title("🔎 EvidenceIQ")
st.caption("Crime Data Analysis & Exploration Platform")
st.info(
    "This dashboard is an analytical demonstration tool. The included sample dataset is synthetic "
    "and must not be interpreted as real crime statistics or used to make claims about real people or communities."
)

@st.cache_data
def load_sample():
    return pd.read_csv(SAMPLE_PATH)

def prepare_data(df):
    df = df.copy()
    df.columns = [str(c).strip().lower().replace(" ", "_") for c in df.columns]

    # Friendly aliases for common column names
    aliases = {
        "reported_date": "date",
        "incident_date": "date",
        "crime": "crime_type",
        "category": "crime_type",
        "count": "reported_count",
        "cases": "reported_count",
        "district": "area",
        "region": "city",
    }
    df = df.rename(columns={k: v for k, v in aliases.items() if k in df.columns and v not in df.columns})

    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(missing))

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["reported_count"] = pd.to_numeric(df["reported_count"], errors="coerce")
    df["city"] = df["city"].astype("string").str.strip()
    df["area"] = df["area"].astype("string").str.strip()
    df["crime_type"] = df["crime_type"].astype("string").str.strip()

    df = df.dropna(subset=["date", "reported_count", "city", "area", "crime_type"])
    df = df[df["reported_count"] >= 0]
    df["reported_count"] = df["reported_count"].round().astype("int64")
    df["month"] = df["date"].dt.to_period("M").astype(str)
    df["year"] = df["date"].dt.year
    return df

with st.sidebar:
    st.header("Data source")
    uploaded = st.file_uploader("Upload a CSV file", type=["csv"])
    st.caption("Required fields: date, city, area, crime_type, reported_count")
    st.divider()
    st.caption("Tip: use aggregate, anonymized data. Do not upload personal or identifying information.")

try:
    raw = pd.read_csv(uploaded) if uploaded else load_sample()
    df = prepare_data(raw)
except Exception as exc:
    st.error(f"Could not load or prepare the data: {exc}")
    st.stop()

if df.empty:
    st.warning("No valid rows remain after cleaning. Check your date and count columns.")
    st.stop()

with st.sidebar:
    st.header("Filters")
    date_min, date_max = df["date"].min().date(), df["date"].max().date()
    date_range = st.date_input("Date range", value=(date_min, date_max), min_value=date_min, max_value=date_max)
    cities = sorted(df["city"].dropna().unique().tolist())
    selected_cities = st.multiselect("City", cities, default=cities)
    types = sorted(df["crime_type"].dropna().unique().tolist())
    selected_types = st.multiselect("Crime type", types, default=types)

filtered = df.copy()
if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start, end = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1]) + pd.Timedelta(days=1)
    filtered = filtered[(filtered["date"] >= start) & (filtered["date"] < end)]
if selected_cities:
    filtered = filtered[filtered["city"].isin(selected_cities)]
else:
    filtered = filtered.iloc[0:0]
if selected_types:
    filtered = filtered[filtered["crime_type"].isin(selected_types)]
else:
    filtered = filtered.iloc[0:0]

if filtered.empty:
    st.warning("No records match these filters. Adjust the filters in the sidebar.")
    st.stop()

total = int(filtered["reported_count"].sum())
n_records = int(len(filtered))
n_areas = int(filtered["area"].nunique())
n_types = int(filtered["crime_type"].nunique())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Reported incidents (sum)", f"{total:,}")
c2.metric("Data rows", f"{n_records:,}")
c3.metric("Areas represented", f"{n_areas:,}")
c4.metric("Crime categories", f"{n_types:,}")

st.divider()
left, right = st.columns(2)

with left:
    by_type = filtered.groupby("crime_type", as_index=False)["reported_count"].sum().sort_values("reported_count", ascending=False)
    fig = px.bar(by_type, x="crime_type", y="reported_count", title="Reported counts by crime category",
                 labels={"crime_type": "Crime category", "reported_count": "Reported count"})
    fig.update_layout(xaxis_tickangle=-25)
    st.plotly_chart(fig, use_container_width=True)

with right:
    monthly = filtered.groupby("month", as_index=False)["reported_count"].sum().sort_values("month")
    fig = px.line(monthly, x="month", y="reported_count", markers=True, title="Monthly trend",
                  labels={"month": "Month", "reported_count": "Reported count"})
    st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    by_area = filtered.groupby("area", as_index=False)["reported_count"].sum().sort_values("reported_count", ascending=False).head(15)
    fig = px.bar(by_area, x="reported_count", y="area", orientation="h", title="Top 15 areas by reported count",
                 labels={"area": "Area", "reported_count": "Reported count"})
    fig.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig, use_container_width=True)

with right:
    pivot = filtered.pivot_table(index="month", columns="crime_type", values="reported_count", aggfunc="sum", fill_value=0)
    fig = px.area(pivot, title="Category composition over time", labels={"value": "Reported count", "month": "Month"})
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Exploratory summary")
summary = filtered["reported_count"].describe().rename("Reported count").to_frame()
st.dataframe(summary, use_container_width=True)

st.subheader("Filtered records")
st.dataframe(filtered.drop(columns=["month", "year"], errors="ignore"), use_container_width=True, hide_index=True)

csv_bytes = filtered.drop(columns=["month", "year"], errors="ignore").to_csv(index=False).encode("utf-8")
st.download_button("Download filtered data as CSV", data=csv_bytes, file_name="evidenceiq_filtered_data.csv", mime="text/csv")

with st.expander("Data quality notes"):
    st.write(f"Rows loaded: {len(raw):,}")
    st.write(f"Rows retained after cleaning: {len(df):,}")
    st.write("Invalid dates, missing required fields, non-numeric counts, and negative counts are excluded.")
    st.write("Counts are aggregated totals; they are not population-adjusted rates.")
