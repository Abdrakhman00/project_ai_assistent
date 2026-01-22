# import streamlit as st
# import pandas as pd
# import plotly.express as px

# def app():
#     st.title("📊 Күрделі Дашборд Құралы")

#     if "charts" not in st.session_state:
#         st.session_state.charts = []

#     uploaded_file = st.file_uploader("📁 Дерек жүктеу", type=["csv", "xlsx"], key="dashboard_file")

#     if uploaded_file:
#         try:
#             if uploaded_file.name.endswith('.csv'):
#                 df = pd.read_csv(uploaded_file)
#             else:
#                 df = pd.read_excel(uploaded_file)

#             st.success("✅ Дерек жүктелді!")
#             st.dataframe(df.head())

#             numeric_cols = df.select_dtypes(include=['float', 'int']).columns.tolist()
#             cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()

#             st.sidebar.header("⚙️ Диаграмма параметрлері")
#             chart_type = st.sidebar.selectbox("📊 Түрі", ["Bar", "Line", "Pie", "Histogram", "Box"])
#             x_axis = st.sidebar.selectbox("🧭 X осі", cat_cols + numeric_cols)
#             y_axis = st.sidebar.selectbox("🧮 Y осі", numeric_cols)
#             chart_title = st.sidebar.text_input("📌 Атауы", f"{chart_type} Chart")

#             if st.sidebar.button("➕ Диаграмма қосу"):
#                 st.session_state.charts.append((chart_type, x_axis, y_axis, chart_title))

#             st.subheader("🗂 Сақталған диаграммалар")

#             to_delete = []
#             for idx, (ctype, x, y, title) in enumerate(st.session_state.charts):
#                 col1, col2 = st.columns([5, 1])
#                 with col1:
#                     st.markdown(f"### {title}")
#                     if ctype == "Bar":
#                         fig = px.bar(df, x=x, y=y, color=x)
#                     elif ctype == "Line":
#                         fig = px.line(df, x=x, y=y)
#                     elif ctype == "Pie":
#                         fig = px.pie(df, names=x, values=y)
#                     elif ctype == "Histogram":
#                         fig = px.histogram(df, x=x, color=x)
#                     elif ctype == "Box":
#                         fig = px.box(df, x=x, y=y, color=x)
#                     st.plotly_chart(fig, use_container_width=True)
#                 with col2:
#                     if st.button("🗑️ Өшіру", key=f"delete_{idx}"):
#                         to_delete.append(idx)

#             # Диаграммаларды жою
#             for i in sorted(to_delete, reverse=True):
#                 del st.session_state.charts[i]

#         except Exception as e:
#             st.error(f"❌ Қате: {e}")
#     else:
#         st.info("Алдымен дерек жүктеңіз.")


# dashboard_bulder.py
import streamlit as st
import plotly.express as px
from apps.utils import ensure_data
from data.database import save_user_table, load_user_table

def app():
    st.title("📊 Күрделі Дашборд + Аналитика")

    email = st.session_state.get("user", "guest")

    df = ensure_data("📁 Дашборд үшін дерек жүктеңіз")
    if df is not None:
        st.dataframe(df.head())

        st.markdown("### 💾 Деректі сақтау")
        table_name = st.text_input("Сақтау аты", value="dashboard_data")

        if st.button("📥 Сақтау (ДҚ)"):
            save_user_table(email, table_name, df)
            st.success("✅ Дерекқорға сақталды!")

        if st.button("📤 Қайта жүктеу"):
            loaded = load_user_table(email, table_name)
            if loaded is not None:
                st.session_state["uploaded_df"] = loaded
                st.success("📋 Дерек жүктелді")
                st.dataframe(loaded)
                df = loaded
            else:
                st.error("❌ Мұндай дерек табылмады")

        if "charts" not in st.session_state:
            st.session_state.charts = []

        numeric_cols = df.select_dtypes(include=['float', 'int']).columns.tolist()
        cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()

        st.sidebar.header("⚙️ Диаграмма параметрлері")
        chart_type = st.sidebar.selectbox("📊 Түрі", ["Bar", "Line", "Pie", "Histogram", "Box"])
        x_axis = st.sidebar.selectbox("🧭 X осі", cat_cols + numeric_cols)
        y_axis = st.sidebar.selectbox("🧮 Y осі", numeric_cols)
        chart_title = st.sidebar.text_input("📌 Атауы", f"{chart_type} Chart")
        width = st.sidebar.slider("📏 Ені (px)", 300, 1200, 800)
        height = st.sidebar.slider("📐 Биіктігі (px)", 300, 1000, 500)

        if st.sidebar.button("➕ Диаграмма қосу"):
            st.session_state.charts.append({
                "type": chart_type,
                "x": x_axis,
                "y": y_axis,
                "title": chart_title,
                "width": width,
                "height": height
            })

        st.subheader("🗂 Диаграммалар:")
        to_delete = []
        for idx, chart in enumerate(st.session_state.charts):
            col1, col2 = st.columns([5, 1])
            with col1:
                st.markdown(f"### {chart['title']}")
                if chart["type"] == "Bar":
                    fig = px.bar(df, x=chart["x"], y=chart["y"], color=chart["x"])
                elif chart["type"] == "Line":
                    fig = px.line(df, x=chart["x"], y=chart["y"])
                elif chart["type"] == "Pie":
                    fig = px.pie(df, names=chart["x"], values=chart["y"])
                elif chart["type"] == "Histogram":
                    fig = px.histogram(df, x=chart["x"], color=chart["x"])
                elif chart["type"] == "Box":
                    fig = px.box(df, x=chart["x"], y=chart["y"], color=chart["x"])
                fig.update_layout(width=chart["width"], height=chart["height"])
                st.plotly_chart(fig)
            with col2:
                if st.button("🗑️ Өшіру", key=f"delete_{idx}"):
                    to_delete.append(idx)

        for i in sorted(to_delete, reverse=True):
            del st.session_state.charts[i]

        st.markdown("---")
        st.header("📈 Аналитика:")
        selected_column = st.selectbox("Баған (сандық)", numeric_cols)
        if selected_column:
            st.metric("Сумма", f"{df[selected_column].sum():,.2f}")
            st.metric("Орташа", f"{df[selected_column].mean():,.2f}")
            st.metric("Макс", f"{df[selected_column].max():,.2f}")
            st.metric("Мин", f"{df[selected_column].min():,.2f}")
            if st.checkbox("Гистограмма"):
                fig = px.histogram(df, x=selected_column)
                st.plotly_chart(fig)

        st.markdown("### 🧪 Кестені өңдеу")
        editable_df = st.data_editor(df, num_rows="dynamic")

        if st.button("✅ Өңделген кестені сақтау"):
            st.session_state["uploaded_df"] = editable_df
            st.success("Сақталды!")
            df = editable_df

        if "uploaded_df" in st.session_state:
            st.dataframe(st.session_state["uploaded_df"])
    else:
        st.info("Алдымен дерек жүктеңіз.")
