import streamlit as st
import sqlite3
import pandas as pd

st.title("Admin Dashboard")

conn = sqlite3.connect("predictor.db")

df = pd.read_sql_query(
"SELECT * FROM students",
conn
)

st.subheader("Student Searches")
st.dataframe(df)

st.subheader("Branch Wise Searches")
st.bar_chart(df["branch"].value_counts())

st.subheader("Category Wise Searches")
st.bar_chart(df["category"].value_counts())
