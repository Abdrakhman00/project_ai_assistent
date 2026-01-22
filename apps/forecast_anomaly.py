# apps/forecast_anomaly.py

import streamlit as st
import pandas as pd
import plotly.express as px
from prophet import Prophet
from sklearn.preprocessing import StandardScaler
import numpy as np
from apps.utils import ensure_data

def detect_anomalies(series, threshold=2.5):
    scaler = StandardScaler()
    z_scores = scaler.fit_transform(series.values.reshape(-1, 1))
    anomalies = np.abs(z_scores) > threshold
    return anomalies.flatten()

def app():
    st.title("📉 Болжау және Аномалия Талдау")

    df = ensure_data("📁 Уақыттық дерек жүктеңіз")
    if df is None:
        return

    st.dataframe(df.head())

    date_col = st.selectbox("📅 Күні көрсетілген баған", df.columns)
    value_col = st.selectbox("📈 Болжауға арналған сандық баған", df.select_dtypes(include='number').columns)

    try:
        df[date_col] = pd.to_datetime(df[date_col])
    except:
        st.error("Күн форматы дұрыс емес!")
        return

    df = df[[date_col, value_col]].dropna()
    df = df.rename(columns={date_col: "ds", value_col: "y"})

    st.markdown("### 🔮 Prophet арқылы болжам")
    periods = st.slider("Болжанатын ай саны", 1, 12, 3)

    model = Prophet()
    model.fit(df)
    future = model.make_future_dataframe(periods=periods, freq='M')
    forecast = model.predict(future)

    fig1 = px.line(forecast, x='ds', y='yhat', title="Болжанған мәндер (Prophet)")
    st.plotly_chart(fig1)

    st.markdown("### 🚨 Аномалияны анықтау (Z-Score)")
    df['anomaly'] = detect_anomalies(df['y'])
    fig2 = px.scatter(df, x='ds', y='y', color=df['anomaly'].map({True: "Аномалия", False: "Қалыпты"}), title="Аномалиялар")
    st.plotly_chart(fig2)

    st.markdown("### 🧾 Қысқаша:")
    st.write(f"🔢 Жалпы {df['anomaly'].sum()} аномалия анықталды.")
