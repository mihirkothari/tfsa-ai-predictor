import streamlit as st
import pandas as pd
import json

st.title("TFSA AI Predictor")
st.markdown("6+ month TFSA-eligible stock & ETF predictions")

with open("reports/latest_report.json") as f:
    data = json.load(f)

df = pd.DataFrame(data)
st.dataframe(df)
