import streamlit as st
import pandas as pd
import requests

def app():
    st.title("🌐 REST API арқылы деректерді алу")

    api_url = st.text_input("🔗 REST API сілтемесі", "https://jsonplaceholder.typicode.com/users")

    if st.button("🔄 Деректерді алу"):
        try:
            r = requests.get(api_url)
            r.raise_for_status()
            data = r.json()
            df = pd.DataFrame(data)
            st.success("✅ Дерек сәтті алынды")
            st.dataframe(df.head())
        except Exception as e:
            st.error(f"❌ Қате: {e}")



# import streamlit as st
# import pandas as pd
# import requests
# from apps.utils import ask_gpt_analysis


# def app():
#     st.title("🌐 REST API + GPT Аналитика")

#     api_url = st.text_input("🔗 REST API сілтемесі", "https://jsonplaceholder.typicode.com/users")
#     query = st.text_input("🤖 GPT-ке сұрақ қойыңыз", "Қандай қалалар жиі кездеседі?")
#     api_key = st.session_state.get("OPENAI_API_KEY", "")

#     if st.button("🔄 Деректі алу және GPT-ке жолдау"):
#         if not api_key:
#             st.warning("Алдымен OpenAI API кілтін енгізіңіз!")
#             return

#         try:
#             r = requests.get(api_url)
#             r.raise_for_status()
#             data = r.json()
#             df = pd.DataFrame(data)
#             st.success("✅ Дерек сәтті алынды")
#             st.dataframe(df.head())

#             with st.spinner("🤖 GPT талдау жасап жатыр..."):
#                 result = ask_gpt_analysis(query, df, api_key)
#                 st.markdown("### 📋 GPT Жауабы:")
#                 st.info(result)

#         except Exception as e:
#             st.error(f"❌ Қате: {e}")
