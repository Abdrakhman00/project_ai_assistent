# # app.py

# import streamlit as st
# from multiapp import MultiApp
# from auth import require_login, logout_button
# # from apps import data_assistant_plus  # Жаңа модуль
# # from apps import ai_analytics  # Жаңа модуль
# from apps import report_generator
# from apps import hr_dashboard
# from apps import forecast_anomaly
# from apps import chatlog_analysis
# from apps import sql_dashboard


# # Барлық модульдерді импорттау
# from apps import home, data_assistant, dashboard_builder, calculator, templates
# from data.database import init_db
# init_db()

# # OpenAI API кілтін сақтау
# if 'OPENAI_API_KEY' not in st.session_state:
#     st.session_state['OPENAI_API_KEY'] = ""

# # Мульти-қосымшаны іске қосу
# app = MultiApp()

# # Қолданбаларды қосу
# app.add_app("🏠 Басты бет", lambda: home.app())
# # app.add_app("🤖 ЖИ Аналитика Ассистенті", lambda: data_assistant.app(st.session_state['OPENAI_API_KEY']))
# app.add_app("📊 Менің Дашбордым", dashboard_builder.app)
# app.add_app("🧮 Формула Калькулятор", calculator.app)
# app.add_app("📈 Дашборд Шаблондар Галереясы", templates.app)
# # app.add_app("🧠 GPT+PandasAI Ассистенті", lambda: data_assistant_plus.app())
# app.add_app("🧠 GPT Аналитика (Жалпы + Нақты)", lambda: ai_analytics.app())
# app.add_app("📄 AI Есеп Генерациясы", lambda: report_generator.app())
# app.add_app("👥 HR Аналитика", hr_dashboard.app)
# app.add_app("📉 Болжау және Аномалия", forecast_anomaly.app)
# app.add_app("🤖 Чат-лог Анализі", chatlog_analysis.app)
# app.add_app("🗃 SQL дашборд + GPT", sql_dashboard.app)

# # Іске қосу
# require_login()  # Логин болмаса, тоқтатады
# logout_button()  # Бүйір панельде шығу батырмасы
# app.run()

# app.py
import streamlit as st
from multiapp import MultiApp
from auth import require_login, logout_button

# Қолданылатын модульдер
from apps import (
    home,
    dashboard_builder,
    calculator,
    templates,
    ai_analytics,
    report_generator,
    hr_dashboard,
    forecast_anomaly,
    chatlog_analysis,
    sql_dashboard,
    api_data_analysis  # 🔥 Жаңа модуль
)

from data.database import init_db
init_db()

# OpenAI API кілтін сақтау
if 'OPENAI_API_KEY' not in st.session_state:
    st.session_state['OPENAI_API_KEY'] = ""

# Мульти-қосымшаны іске қосу
app = MultiApp()

# Қолданбаларды қосу
app.add_app("🏠 Басты бет", lambda: home.app())
app.add_app("📊 Менің Дашбордым", dashboard_builder.app)
app.add_app("🧮 Формула Калькулятор", calculator.app)
app.add_app("📈 Дашборд Шаблондар Галереясы", templates.app)
app.add_app("🧠 GPT Аналитика (Жалпы + Нақты)", lambda: ai_analytics.app())
app.add_app("📄 AI Есеп Генерациясы", lambda: report_generator.app())
app.add_app("👥 HR Аналитика", hr_dashboard.app)
app.add_app("📉 Болжау және Аномалия", forecast_anomaly.app)
app.add_app("🤖 Чат-лог Анализі", chatlog_analysis.app)
app.add_app("🗃 SQL дашборд + GPT", sql_dashboard.app)
app.add_app("🌐 API Дерек + GPT", api_data_analysis.app)  # ✅ ҚОСЫЛДЫ

# Іске қосу
require_login()
logout_button()
app.run()
