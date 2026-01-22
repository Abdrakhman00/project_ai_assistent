# apps/sql_dashboard.py

import streamlit as st
import pandas as pd
import sqlalchemy
import openai

def app():
    st.title("🗃 SQL дашборд + GPT талдау")

    api_key = st.session_state.get("OPENAI_API_KEY", "")
    if not api_key:
        st.warning("Алдымен OpenAI API кілтін енгізіңіз (Басты бетте)")
        return

    db_path = st.text_input("📁 SQLite файл жолын көрсетіңіз", value="data/user_data.db")
    query = st.text_area("📝 SQL сұранысты енгізіңіз", value="SELECT * FROM user_tables LIMIT 10")

    if st.button("📤 Сұраныс орындау"):
        try:
            engine = sqlalchemy.create_engine(f"sqlite:///{db_path}")
            with engine.connect() as conn:
                df = pd.read_sql(query, conn)

            st.success("✅ Сұраныс орындалды")
            st.dataframe(df)

            if not df.empty:
                st.markdown("### 🤖 GPT арқылы түсіндіру")
                question = st.text_input("GPT-ке сұрақ (мысалы: 'Бұл таблица нені білдіреді?')")
                if question:
                    openai.api_key = api_key
                    with st.spinner("GPT жауап дайындап жатыр..."):
                        prompt = f"""
                        Міне SQL арқылы алынған дерек:\n{df.head(10).to_string()}\n
                        Сұрақ: {question}
                        """
                        response = openai.chat.completions.create(
                            model="gpt-4",
                            messages=[
                                {"role": "system", "content": "Сіз дерек аналитигісіз."},
                                {"role": "user", "content": prompt}
                            ]
                        )
                        st.success("GPT Жауап:")
                        st.write(response.choices[0].message.content)

        except Exception as e:
            st.error(f"❌ Қате: {e}")
