import streamlit as st

# Тек 1 пайдаланушы: admin@example.com / пароль: password123
USERS = {
    "admin@example.com": "password123"
}

def login():
    st.title("🔐 Кіру парағы")
    
    email = st.text_input("Email", placeholder="admin@example.com")
    password = st.text_input("Құпиясөз", type="password")

    if st.button("Кіру"):
        if email in USERS and USERS[email] == password:
            st.session_state["user"] = email
            st.success("✅ Сәтті кірдіңіз!")
            st.rerun()
        else:
            st.error("❌ Қате email немесе құпиясөз")

def require_login():
    if "user" not in st.session_state:
        login()
        st.stop()

def logout_button():
    if "user" in st.session_state:
        st.sidebar.markdown(f"👋 Сәлем, {st.session_state['user']}")
        if st.sidebar.button("🔓 Шығу"):
            del st.session_state["user"]
            st.success("Сессия аяқталды")
            st.experimental_rerun()
