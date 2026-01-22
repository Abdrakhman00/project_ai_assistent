    # apps/hr_dashboard.py

import streamlit as st
import pandas as pd
import plotly.express as px
from apps.utils import ensure_data

def app():
    st.title("👥 HR Аналитика: Қызметкерлер жұмысы")

    df = ensure_data("📁 HR дерек жүктеңіз")
    if df is None:
        return

    st.dataframe(df.head())

    # Кесте бағандарын анықтау
    required_columns = ['Қызметкер', 'Ай', 'Жұмыс күндері', 'Жұмыс сағаты', 'Атқарылған тапсырма']
    if not all(col in df.columns for col in required_columns):
        st.error("Кестеде келесі бағандар болуы керек: " + ", ".join(required_columns))
        return

    # KPI есептеу
    df['KPI (%)'] = (df['Атқарылған тапсырма'] / df['Жұмыс күндері']) * 100

    st.markdown("### 📊 Қызметкерлер бойынша KPI")
    fig = px.bar(df, x='Қызметкер', y='KPI (%)', color='Ай', barmode='group', title="KPI салыстыру")
    st.plotly_chart(fig)

    st.markdown("### ⏱ Жұмыс сағаты бойынша талдау")
    fig2 = px.line(df, x='Ай', y='Жұмыс сағаты', color='Қызметкер', markers=True)
    st.plotly_chart(fig2)

    st.markdown("### 📅 Жұмыс күндері мен тапсырмалар")
    st.dataframe(df[['Қызметкер', 'Ай', 'Жұмыс күндері', 'Атқарылған тапсырма', 'KPI (%)']])
