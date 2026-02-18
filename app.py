import streamlit as st
import pandas as pd

st.set_page_config(page_title="Water Quality Inspector", page_icon="💧")

st.title("Water Quality Inspector")

df = pd.read_csv("water_data.csv")

# Sidebar filter for Location
locations = df['Location'].unique()
selected_location = st.sidebar.selectbox("Select Location", options=locations)

filtered_df = df[df["Location"] == selected_location]

# Metric cards (Average Temperature, Average Dissolved Oxygen, Average Flow)
col1, col2, col3 = st.columns(3)

with col1:
    avg_temp = filtered_df['Temp_C'].mean()
    st.metric(label="Average Temp (°C)", value=f"{avg_temp:.2f}" if not pd.isna(avg_temp) else "N/A")
with col2:
    avg_do = filtered_df['DO_mgL'].mean()
    st.metric(label="Average DO (mg/L)", value=f"{avg_do:.2f}" if not pd.isna(avg_do) else "N/A")
with col3:
    avg_flow = filtered_df['Flow_cfs'].mean()
    st.metric(label="Average Flow (cfs)", value=f"{avg_flow:.2f}" if not pd.isna(avg_flow) else "N/A")

st.dataframe(filtered_df, width="stretch")
