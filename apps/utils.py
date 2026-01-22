#utils.py

# utils.py
import streamlit as st
import pandas as pd
import openai  # GPT үшін қажет

def load_data(file):
    """
    Жүктелген файлды оқу (CSV немесе Excel).
    """
    if file.name.endswith(".csv"):
        return pd.read_csv(file)
    else:
        return pd.read_excel(file)

def handle_upload(label="📁 Дерек жүктеу"):
    """
    Streamlit арқылы дерек жүктеу виджеті.
    Егер файл жүктелсе — оны оқып, session_state["uploaded_df"]-ке сақтайды.
    """
    uploaded_file = st.file_uploader(label, type=["csv", "xlsx"])
    if uploaded_file:
        try:
            df = load_data(uploaded_file)
            st.session_state["uploaded_df"] = df
            st.success("✅ Дерек сәтті жүктелді!")
            return df
        except Exception as e:
            st.error(f"❌ Файлды оқу кезінде қате: {e}")
    return None

def get_uploaded_df():
    """
    Сессияда сақталған деректі қайтару.
    Егер дерек болмаса — None.
    """
    return st.session_state.get("uploaded_df", None)

def ensure_data(label="📁 Дерек жүктеу"):
    """
    Барлық беттерде қолдануға болатын әмбебап функция.
    Егер дерек сессияда болса — қайтарып береді.
    Болмаса — жүктеу интерфейсін көрсетіп, оқиды.
    """
    df = get_uploaded_df()
    if df is not None:
        return df
    return handle_upload(label=label)

# ✅ ЖАҢА ФУНКЦИЯ: GPT арқылы деректерді аналитика жасау
def ask_gpt_analysis(query, df, api_key):
    """
    GPT арқылы аналитикалық сұрақтарға жауап алу.
    """
    openai.api_key = api_key
    prompt = f"Кесте:\n{df.head().to_markdown(index=False)}\n\nСұрақ: {query}"
    
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    
    return response["choices"][0]["message"]["content"]
