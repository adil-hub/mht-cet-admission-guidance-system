import streamlit as st
import pandas as pd
from database import save_student

st.set_page_config(
page_title="MHT CET College Predictor",
layout="wide"
)

st.title("🎓 MHT CET College Predictor")
df = pd.read_csv("predictor_colleges.csv")
col1, col2 = st.columns(2)

with col1:
    st.metric(
        "🏫 Total Colleges",
        len(df)
    )

with col2:
    st.metric(
        "📚 Total Branches",
        df["Branch"].nunique()
    )

    import sqlite3

conn = sqlite3.connect("predictor.db")

search_count = conn.execute(
    "SELECT COUNT(*) FROM students"
).fetchone()[0]

st.metric(
    "🔍 Total Searches",
    search_count
)
st.metric("Total Colleges", len(df))
name = st.text_input("Student Name")

percentile = st.number_input(
"Percentile",
min_value=0.0,
max_value=100.0,
value=90.0
)

category = st.selectbox(
"Category",
["OPEN", "OBC", "SC", "ST", "EWS"]
)

gender = st.selectbox(
"Gender",
["Male", "Female"]
)

df_branch = pd.read_csv("predictor_colleges.csv")

branches = sorted(df["Branch"].unique())

branch = st.selectbox(
    "Preferred Branch",
    branches
)

if st.button("Find Colleges"):

    save_student(
    name,
    percentile,
    category,
    gender,
    branch
)

df = pd.read_csv("category_cutoffs.csv")

filtered = df[
    (df["Branch"] == branch)
    &
    (df["Category"] == category)
]

safe = filtered[
    filtered["Cutoff"] <= percentile - 2
]

target = filtered[
    (filtered["Cutoff"] > percentile - 2)
    &
    (filtered["Cutoff"] <= percentile + 1)
]

dream = filtered[
    filtered["Cutoff"] > percentile + 1
]

st.subheader("✅ Safe Colleges")
st.dataframe(
    safe.sort_values(
        by="Cutoff",
        ascending=False
    )
)

st.subheader("🎯 Target Colleges")
st.dataframe(
    target.sort_values(
        by="Cutoff",
        ascending=False
    )
)

st.subheader("🚀 Dream Colleges")
st.dataframe(
    dream.sort_values(
        by="Cutoff",
        ascending=False
    )
)