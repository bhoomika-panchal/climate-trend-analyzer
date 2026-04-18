import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px

from src.data_loader import load_data
from src.preprocessing import clean_data
from src.analysis import add_features
from src.forecasting import forecast
from src.insights import generate_insights

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Climate Dashboard", layout="wide")

st.title("🌍 Climate Trend Dashboard")

# ---------------- LOAD DATA ----------------
df = load_data()
df = clean_data(df)
df = add_features(df)

# Simulated rainfall
np.random.seed(42)
df["Rainfall"] = np.random.uniform(50, 300, len(df))

forecast_values, conf_int = forecast(df)
insights = generate_insights(df)

# ---------------- SIDEBAR FILTER ----------------
st.sidebar.header("📊 Filters")

start_date = st.sidebar.date_input("Start Date", df['Date'].min())
end_date = st.sidebar.date_input("End Date", df['Date'].max())

df = df[(df['Date'] >= pd.to_datetime(start_date)) &
        (df['Date'] <= pd.to_datetime(end_date))]

# ---------------- KPI SECTION ----------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("🌡 Avg Temp", f"{df['Temperature'].mean():.2f} °C")
col2.metric("🔥 Max Temp", f"{df['Temperature'].max():.2f} °C")
col3.metric("❄ Min Temp", f"{df['Temperature'].min():.2f} °C")
col4.metric("🚨 Anomalies", df['Anomaly'].sum())

st.markdown("---")

# ================= ROW 1 =================
col1, col2 = st.columns(2)

with col1:
    st.subheader("🌡 Temperature Analysis")
    fig_temp = px.line(df, x="Date", y="Temperature",
                       color_discrete_sequence=["#FF5733"])
    st.plotly_chart(fig_temp, use_container_width=True)

with col2:
    st.subheader("🌧 Rainfall Analysis")
    fig_rain = px.bar(df, x="Date", y="Rainfall",
                      color="Rainfall",
                      color_continuous_scale="Blues")
    st.plotly_chart(fig_rain, use_container_width=True)

# ================= ROW 2 =================
col3, col4 = st.columns(2)

with col3:
    st.subheader("📊 Temperature Distribution")

    df['Temp_Category'] = pd.cut(
        df['Temperature'],
        bins=3,
        labels=["Low", "Medium", "High"]
    )

    dist = df['Temp_Category'].value_counts().reset_index()
    dist.columns = ["Category", "Count"]

    fig_dist = px.pie(
        dist,
        values="Count",
        names="Category",
        hole=0.5,
        color_discrete_sequence=["#3498db", "#f1c40f", "#e74c3c"]
    )

    st.plotly_chart(fig_dist, use_container_width=True)

with col4:
    st.subheader("📅 Monthly Heatmap")

    df['Month'] = df['Date'].dt.month
    df['Year'] = df['Date'].dt.year

    pivot = df.pivot_table(
        values="Temperature",
        index="Month",
        columns="Year"
    )

    fig_heat = px.imshow(
        pivot,
        color_continuous_scale="RdYlBu_r",
        aspect="auto"
    )

    st.plotly_chart(fig_heat, use_container_width=True)

# ================= ROW 3 =================
col5, col6 = st.columns(2)

with col5:
    st.subheader("📈 Trend & Forecast")

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df['Date'], y=df['Temperature'], name='Temperature'
    ))

    fig.add_trace(go.Scatter(
        x=df['Date'], y=df['Rolling'], name='Trend'
    ))

    future_dates = pd.date_range(
        start=df['Date'].iloc[-1],
        periods=len(forecast_values),
        freq='ME'
    )

    fig.add_trace(go.Scatter(
        x=future_dates,
        y=forecast_values,
        name='Forecast',
        line=dict(dash='dash')
    ))

    fig.add_trace(go.Scatter(
        x=future_dates,
        y=conf_int.iloc[:, 0],
        line=dict(width=0),
        showlegend=False
    ))

    fig.add_trace(go.Scatter(
        x=future_dates,
        y=conf_int.iloc[:, 1],
        fill='tonexty',
        name='Confidence Interval',
        line=dict(width=0),
        fillcolor='rgba(0,200,0,0.2)'
    ))

    st.plotly_chart(fig, use_container_width=True)

with col6:
    st.subheader("🚨 Anomaly Detection")

    anomalies = df[df['Anomaly'] == True]

    fig_anomaly = px.scatter(
        anomalies,
        x="Date",
        y="Temperature",
        color_discrete_sequence=["red"]
    )

    st.plotly_chart(fig_anomaly, use_container_width=True)
    st.dataframe(anomalies)

# ================= ROW 4 =================
col7, col8 = st.columns(2)

with col7:
    st.subheader("🧠 Insights")
    for insight in insights:
        st.success(insight)

with col8:
    st.subheader("🛰 Earth View")

    st.image(
        "https://upload.wikimedia.org/wikipedia/commons/thumb/6/6f/Earth_Eastern_Hemisphere.jpg/1280px-Earth_Eastern_Hemisphere.jpg",
        caption="🌍 Earth Satellite View"
    )

st.markdown("---")
st.caption("Built using Python • Streamlit • Plotly • ARIMA Forecasting")