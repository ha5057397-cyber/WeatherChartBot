import streamlit as st
from google import genai
import requests

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AI Weather ChatBot",
    page_icon="🤖",
    layout="centered"
)

# -----------------------------
# API Keys
# -----------------------------
GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
OPENWEATHER_API_KEY = st.secrets["OPENWEATHER_API_KEY"]

# -----------------------------
# Gemini Client
# -----------------------------
client = genai.Client(api_key=GEMINI_API_KEY)

# -----------------------------
# Session State
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []


# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("🤖 AI Weather ChatBot")

st.sidebar.write("### 👨‍💻 Developer")
st.sidebar.write("Hasan Ahmad")

st.sidebar.markdown("---")

st.sidebar.write("### 🚀 Features")
st.sidebar.write("✅ AI Chatbot")
st.sidebar.write("✅ Live Weather")
st.sidebar.write("✅ Chat History")
st.sidebar.write("✅ Gemini AI")

st.sidebar.markdown("---")

if st.sidebar.button("🗑 Clear Chat"):
    st.session_state.messages = []

st.sidebar.markdown("---")

st.sidebar.success("Project for Streamlit Assignment")

# -----------------------------
# Title
# -----------------------------
st.title("🤖 AI Weather ChatBot")

st.write("Ask any question or check the weather.")

# ======================================================
# AI CHATBOT
# ======================================================

st.header("💬 AI Chat")

user_input = st.text_input("Ask anything")

if st.button("Send"):

    if user_input.strip() != "":

        with st.spinner("Thinking..."):

            response = client.models.generate_content(
                model="gemini-flash-lite-latest",
                contents=user_input
            )

            answer = response.text

            st.session_state.messages.append(
                {
                    "question": user_input,
                    "answer": answer
                }
            )

    else:
        st.warning("Please enter a question.")

# -----------------------------
# Chat History
# -----------------------------

if st.session_state.messages:

    st.subheader("💬 Chat History")

    for chat in reversed(st.session_state.messages):

        st.markdown(f"**👤 You:** {chat['question']}")

        st.markdown(f"**🤖 Bot:** {chat['answer']}")

        st.divider()

# ======================================================
# WEATHER
# ======================================================

st.header("🌤 Weather Information")

city = st.text_input("Enter City Name")

if st.button("Get Weather"):

    if city.strip() != "":

        url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={OPENWEATHER_API_KEY}&units=metric"

        response = requests.get(url)

        data = response.json()

        if response.status_code == 200:

            st.success("Weather Found!")

            st.subheader(f"📍 {data['city']['name']}")

            # Current Weather
            current = data['list'][0]

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "🌡 Temperature",
                    f"{current['main']['temp']} °C"
                )

            with col2:
                st.metric(
                    "💧 Humidity",
                    f"{current['main']['humidity']} %"
                )


            col3, col4 = st.columns(2)

            with col3:
                st.metric(
                    "🌬 Wind Speed",
                    f"{current['wind']['speed']} m/s"
                )

            with col4:
                st.metric(
                    "☁ Weather",
                    current['weather'][0]['description'].title()
                )


            # 5 Days Forecast
            st.subheader("📅 5 Days Weather Forecast")

            for item in data['list'][::8]:

                st.write(
                    f"""
                    📅 Date: {item['dt_txt']}
                    
                    🌡 Temperature: {item['main']['temp']} °C
                    
                    ☁ Condition: {item['weather'][0]['description'].title()}
                    
                    💧 Humidity: {item['main']['humidity']} %
                    
                    ---
                    """
                )

        else:
            st.error("City not found!")

    else:
        st.warning("Please enter a city name.")