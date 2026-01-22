
#home.py
import streamlit as st

def app():
    st.title("🏠 Интеллектуалды BI Платформа")

    st.markdown("""
    Қош келдіңіз! Бұл платформада сіз:
    - 🤖 OpenAI ЖИ арқылы дерекке сұрақ қоя аласыз
    - 📊 Өз дашбордыңызды құра аласыз
    - 📈 Деректермен интерактивті жұмыс істей аласыз
    """)

    st.markdown("---")
    st.subheader("🔐 OpenAI API кілтіңізді енгізіңіз")

    # Сессияда бар ма, көрсет
    current_key = st.session_state.get("OPENAI_API_KEY", "")
    new_key = st.text_input("OpenAI API кілті", value=current_key, type="password")

    if new_key != current_key:
        st.session_state["OPENAI_API_KEY"] = new_key
        st.success("✅ API кілт сәтті жаңартылды!")

    st.markdown("---")
    st.markdown("🧠 [OpenAI туралы толығырақ білу](https://platform.openai.com/)")  # Қосымша ақпарат сілтемесі
