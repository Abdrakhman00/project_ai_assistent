# calculator.py
import streamlit as st
import pandas as pd
from apps.utils import ensure_data
from data.database import save_user_table, load_user_table

def app():
    st.title("🧮 Формула арқылы есептейтін калькулятор")

    email = st.session_state.get("user", "guest")

    df = ensure_data("📁 Есептейтін деректі жүктеңіз")
    if df is not None:
        st.dataframe(df.head())

        st.markdown("### 💾 Деректі сақтау")
        table_name = st.text_input("Сақтау аты (мысалы: finance2024)", value="default_table")

        if st.button("📥 Деректі сақтау"):
            save_user_table(email, table_name, df)
            st.success("✅ Дерекқорға сақталды!")

        if st.button("📤 Деректі қайта жүктеу"):
            loaded = load_user_table(email, table_name)
            if loaded is not None:
                st.session_state["uploaded_df"] = loaded
                st.success("📋 Сақталған дерек жүктелді")
                st.dataframe(loaded)
            else:
                st.error("🔍 Мұндай атаумен дерек табылмады")

        # Калькулятор бөлімі
        col_names = df.columns.tolist()
        st.markdown("### ➕ Формула жазу")
        st.code(", ".join(col_names))

        formula = st.text_input("Формула (мысалы: `табыс - шығын`)")
        new_column = st.text_input("Жаңа баған аты", value="есеп")

        if st.button("📊 Есептеу"):
            try:
                # қауіпті кодтардан қорғау
                if any(term in formula for term in ['__', 'import', 'os', 'eval', 'exec', 'open']):
                    raise ValueError("❌ Қауіпті код анықталды!")
                df[new_column] = df.eval(formula)
                st.session_state["uploaded_df"] = df
                st.success("✅ Формула қолданылды!")
                st.dataframe(df)
            except SyntaxError:
                st.error("❌ Синтаксистік қате: Формуланы дұрыс енгізіңіз.")
            except Exception as e:
                st.error(f"❌ Қате: {e}")

        # График
        if new_column in df.columns:
            st.markdown("### 📈 Нәтиже графигі")
            st.bar_chart(df[new_column])

        # Бірнеше формула жазу
        st.markdown("### ➕ Бірнеше формуланы бірден орындау")
        multi_formulas = st.text_area("Формулалар (әрқайсысы жаңа жолда):", height=150)

        if st.button("🧮 Барлығын есептеу"):
            try:
                for line in multi_formulas.strip().split('\n'):
                    if '=' in line:
                        col, expr = line.split('=')
                        col = col.strip()
                        expr = expr.strip()
                        if any(term in expr for term in ['__', 'import', 'os', 'eval', 'exec', 'open']):
                            raise ValueError(f"⚠️ Қауіпті код анықталды: {expr}")
                        df[col] = df.eval(expr)
                st.session_state["uploaded_df"] = df
                st.success("✅ Барлық формулалар орындалды!")
                st.dataframe(df)
            except SyntaxError:
                st.error("❌ Синтаксистік қате: Формулаларды дұрыс енгізіңіз.")
            except Exception as e:
                st.error(f"❌ Қате: {e}")

        # Шаблон формулалар
        st.markdown("### 🧩 Дайын формула үлгілері")
        templates = {
            "Таза табыс": "табыс - шығын",
            "Тиімділік (%)": "(табыс - шығын) / табыс * 100"
        }
        template_choice = st.selectbox("Шаблон таңдау", [""] + list(templates.keys()))
        if template_choice:
            st.info(f"Таңдалған формула: `{templates[template_choice]}`")

        st.download_button("⬇️ CSV жүктеу", df.to_csv(index=False), file_name="есеп.csv", mime="text/csv")
    else:
        st.info("Алдымен дерек жүктеңіз.")







# import streamlit as st
# import pandas as pd
# from apps.utils import ensure_data
# from data.database import save_user_table, load_user_table
# from io import StringIO

# def app():
#     st.title("🧮 Формула арқылы есептейтін калькулятор")

#     email = st.session_state.get("user", "guest")

#     df = ensure_data("📁 Есептейтін деректі жүктеңіз")
#     if df is not None:
#         st.dataframe(df.head())

#         st.markdown("### 💾 Деректі сақтау")
#         table_name = st.text_input("Сақтау аты (мысалы: finance2024)", value="default_table")

#         if st.button("📥 Деректі сақтау"):
#             save_user_table(email, table_name, df)
#             st.success("✅ Дерекқорға сақталды!")

#         if st.button("📤 Деректі қайта жүктеу"):
#             loaded = load_user_table(email, table_name)
#             if loaded is not None:
#                 st.session_state["uploaded_df"] = loaded
#                 st.success("📋 Сақталған дерек жүктелді")
#                 st.dataframe(loaded)
#             else:
#                 st.error("🔍 Мұндай атаумен дерек табылмады")

#         # Калькулятор бөлімі
#         col_names = df.columns.tolist()
#         st.markdown("### ➕ Формула жазу")
#         st.code(", ".join(col_names))

#         formula = st.text_input("Формула (мысалы: `табыс - шығын`)")
#         new_column = st.text_input("Жаңа баған аты", value="есеп")

#         if st.button("📊 Есептеу"):
#             try:
#                 df[new_column] = df.eval(formula)
#                 st.session_state["uploaded_df"] = df  # жаңартылғанды сессияға қайта сақтаймыз
#                 st.success("✅ Формула қолданылды!")
#                 st.dataframe(df)
#             except Exception as e:
#                 st.error(f"❌ Қате: {e}")

#         st.download_button("⬇️ CSV жүктеу", df.to_csv(index=False), file_name="есеп.csv", mime="text/csv")
#     else:
#         st.info("Алдымен дерек жүктеңіз.")





