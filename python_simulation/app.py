import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="Smart Waste Dashboard", layout="wide")
st.title("🗑️ Smart Waste Management Dashboard")

log_file = "../data/waste_logs.csv"

if os.path.exists(log_file):
    # FIX: Add header names manually if the CSV doesn't have them
    df = pd.read_csv(log_file, names=["Timestamp", "FillLevel", "Status"], header=None)
    
    st.write("### Live Bin Level Data")
    st.dataframe(df)
    
    # Visualization now works because 'Timestamp' and 'FillLevel' exist as headers
    fig = px.line(df, x="Timestamp", y="FillLevel", title="Bin Fill Level Trend")
    st.plotly_chart(fig, use_container_width=True)
else:
    st.error(f"Data file not found at {log_file}. Run 'python simulate_bin.py' first.")