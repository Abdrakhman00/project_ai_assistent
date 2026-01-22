#templates.py
import streamlit as st
import pandas as pd
import plotly.express as px
from apps.utils import ensure_data
from data.database import save_user_table, load_user_table

def app():
    st.title("📈 Дашборд Шаблондар Галереясы")

    email = st.session_state.get("user", "guest")

    df = ensure_data()
    if df is not None:
        st.dataframe(df.head())

        st.markdown("### 💾 Деректі сақтау")
        table_name = st.text_input("Сақтау аты", value="templates_data")

        if st.button("📥 Сақтау"):
            save_user_table(email, table_name, df)
            st.success("✅ Сақталды")

        if st.button("📤 Қайта жүктеу"):
            loaded = load_user_table(email, table_name)
            if loaded is not None:
                st.session_state["uploaded_df"] = loaded
                st.success("📋 Жүктелді")
                st.dataframe(loaded)
                df = loaded
            else:
                st.error("❌ Дерек табылмады")

        numeric_cols = df.select_dtypes(include=['float', 'int']).columns.tolist()
        cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()

        st.markdown("## 🧩 Шаблонды таңдаңыз")

        template = st.selectbox("📊 Шаблон түрі", [
            "Сатылым сомасы бойынша өңірлер",
            "Клиент жынысына қарай орташа чек",
            "Ай сайынғы табыс динамикасы"
        ])

        if template == "Сатылым сомасы бойынша өңірлер":
            region = st.selectbox("🌍 Өңір бағанын таңдаңыз", cat_cols)
            value = st.selectbox("💰 Сатылым бағанын таңдаңыз", numeric_cols)
            fig = px.bar(df, x=region, y=value, color=region, title="Сатылым сомасы өңірлер бойынша")
            st.plotly_chart(fig)

        elif template == "Клиент жынысына қарай орташа чек":
            gender = st.selectbox("👤 Жыныс бағаны", cat_cols)
            value = st.selectbox("💳 Чек бағаны", numeric_cols)
            fig = px.box(df, x=gender, y=value, title="Орташа чек (жыныс бойынша)")
            st.plotly_chart(fig)

        elif template == "Ай сайынғы табыс динамикасы":
            date_col = st.selectbox("📅 Күн бағанын таңдаңыз", df.select_dtypes(include=["datetime", "object"]).columns.tolist())
            df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
            df["Ай"] = df[date_col].dt.to_period("M").astype(str)
            value = st.selectbox("📈 Табыс бағаны", numeric_cols)
            fig = px.line(df, x="Ай", y=value, title="Ай сайынғы табыс динамикасы")
            st.plotly_chart(fig)
    else:
        st.info("Алдымен дерек жүктеңіз.")
