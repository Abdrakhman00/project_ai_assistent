# apps/chatlog_analysis.py

import streamlit as st
import pandas as pd
import openai
from apps.utils import handle_upload

def app():
    st.title("🤖 Чат-лог Анализі (GPT)")

    api_key = st.session_state.get("OPENAI_API_KEY", "")
    if not api_key:
        st.warning("Алдымен API кілтін енгізіңіз (Басты бетте)")
        return

    st.markdown("### 📁 Диалог логын (CSV) жүктеңіз")
    df = handle_upload("Чат-логты жүктеңіз (2 баған: role, message)")
    if df is None:
        return

    if not {"role", "message"}.issubset(df.columns):
        st.error("❌ 'role' және 'message' бағандары қажет")
        return

    st.dataframe(df.head(10))

    st.markdown("### 🧠 GPT арқылы талдау жасау")
    question = st.text_input("Мысалы: 'Клиент қандай сұрақтар қойды?', 'Қай жерде бот қиналды?'")

    if question:
        openai.api_key = api_key
        with st.spinner("GPT жауап дайындап жатыр..."):
            try:
                chat_log = "\n".join([f"{row['role']}: {row['message']}" for _, row in df.iterrows()])
                prompt = f"Міне клиент пен бот арасындағы чат лог:\n{chat_log}\n\nСұрақ: {question}\nЖауапты аналитик ретінде беріңіз."

                response = openai.chat.completions.create(
                    model="gpt-4",
                    messages=[
                        {"role": "system", "content": "Сіз чат-логты анализдейтін сарапшысыз."},
                        {"role": "user", "content": prompt}
                    ]
                )
                st.success("GPT Жауап:")
                st.write(response.choices[0].message.content)
            except Exception as e:
                st.error(f"GPT қатесі: {e}")
