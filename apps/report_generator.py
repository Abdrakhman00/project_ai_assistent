# apps/report_generator.py

import streamlit as st
from apps.utils import ensure_data
from docx import Document
from docx.shared import Inches
import plotly.express as px
import pandas as pd
import tempfile
import os
import openai  # стандартты импорт

def generate_ai_summary(api_key, df):
    try:
        openai.api_key = api_key

        prompt = f"""
        Келесі кестеге талдау жаса. Қысқаша қорытынды шығар. 
        Кесте сипаттамасы:\n{df.describe(include='all').to_string()}
        """

        response = openai.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "Сіз есеп беретін дерек аналитигісіз."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content

    except Exception as e:
        return f"GPT қатесі: {e}"

def create_report(df, summary_text, chart_path):
    doc = Document()
    doc.add_heading("📄 AI-Талдау Есебі", level=1)

    doc.add_heading("🔍 Жалпы сипаттама", level=2)
    doc.add_paragraph(summary_text)

    doc.add_heading("📊 График", level=2)
    doc.add_picture(chart_path, width=Inches(5.5))

    doc.add_heading("📋 Кесте мысалы", level=2)
    table = doc.add_table(rows=1, cols=len(df.columns))
    table.style = 'Light List'
    hdr_cells = table.rows[0].cells
    for i, col in enumerate(df.columns):
        hdr_cells[i].text = str(col)

    for idx, row in df.head(5).iterrows():
        row_cells = table.add_row().cells
        for i, col in enumerate(df.columns):
            row_cells[i].text = str(row[col])

    with tempfile.NamedTemporaryFile(delete=False, suffix=".docx") as tmp:
        doc.save(tmp.name)
        return tmp.name

def app():
    st.title("📝 AI-Есеп Генерациясы")

    api_key = st.session_state.get("OPENAI_API_KEY", "")
    if not api_key:
        st.warning("Алдымен OpenAI API кілтін енгізіңіз (Басты бетте)")
        return

    df = ensure_data("📁 Дерек жүктеңіз")
    if df is None:
        return

    st.dataframe(df.head())

    generate = st.button("📄 Есепті құру")
    if generate:
        with st.spinner("🧠 GPT өңдеуде..."):
            summary = generate_ai_summary(api_key, df)

        st.success("🧠 Қорытынды дайын:")
        st.write(summary)

        with st.spinner("📊 График құру..."):
            numeric_cols = df.select_dtypes(include=['float', 'int']).columns.tolist()
            if not numeric_cols:
                st.error("Сандық баған жоқ!")
                return

            fig = px.histogram(df, x=numeric_cols[0])
            tmp_chart = tempfile.NamedTemporaryFile(delete=False, suffix=".png")
            fig.write_image(tmp_chart.name)

        with st.spinner("📁 Есеп файл құру..."):
            report_path = create_report(df, summary, tmp_chart.name)
            with open(report_path, "rb") as f:
                st.download_button("⬇️ Есепті жүктеу (DOCX)", f, file_name="ai_report.docx", mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document")

        os.unlink(tmp_chart.name)
