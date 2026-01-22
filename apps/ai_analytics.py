# apps/ai_analytics.py

import streamlit as st
from pandasai import SmartDataframe
from pandasai.llm import OpenAI
import openai
from apps.utils import ensure_data

def app():
    st.title("🧠 Интеллектуалды ЖИ Аналитика (2-в-1)")

    api_key = st.session_state.get("OPENAI_API_KEY", "")
    if not api_key:
        st.warning("Алдымен OpenAI API кілтін енгізіңіз (Басты бетте)")
        return

    df = ensure_data("📁 Дерек жүктеңіз")
    if df is None:
        return

    st.write("🔍 Алғашқы жолдар:")
    st.dataframe(df.head())

    mode = st.radio("Қолдану режимі:", ["📝 Жалпы GPT жауап (summary-based)", "📊 PandasAI нақты есеп"])

    question = st.text_input("🧠 Сұрақ қойыңыз (мысалы, 'Қай айда сатылым көп болды?')")

    if not question:
        return

    if mode == "📝 Жалпы GPT жауап (summary-based)":
        with st.spinner("🧠 GPT талдап жатыр..."):
            try:
                summary = df.describe(include="all").to_string()
                prompt = f"Кесте сипаттамасы:\n{summary}\n\nСұрақ: {question}"
                openai.api_key = api_key
                response = openai.ChatCompletion.create(
                    model="gpt-4",
                    messages=[
                        {"role": "system", "content": "Сіз аналитикалық ассистентсіз."},
                        {"role": "user", "content": prompt}
                    ]
                )
                answer = response.choices[0].message.content
                st.success("🧠 GPT Жауап:")
                st.write(answer)
            except Exception as e:
                st.error(f"❌ GPT қатесі: {e}")

    elif mode == "📊 PandasAI нақты есеп":
        with st.spinner("📊 PandasAI жұмыс істеп жатыр..."):
            try:
                llm = OpenAI(api_token=api_key)
                smart_df = SmartDataframe(df, config={"llm": llm})
                answer = smart_df.chat(question)
                st.success("✅ Есеп нәтижесі:")
                st.write(answer)
            except Exception as e:
                st.error(f"❌ PandasAI қатесі: {e}")
