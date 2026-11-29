import streamlit as st
import requests
import uuid


# -----------------------------
# Page configuration
# -----------------------------

st.set_page_config(
    page_title="Student Career & Research Assistant",
    page_icon="🎓",
    layout="centered"
)


# -----------------------------
# Custom styling
# -----------------------------

st.markdown(
    """
    <style>
    .main-title {
        font-size: 2.2rem;
        font-weight: 700;
        margin-bottom: 0.2rem;
    }

    .subtitle {
        color: #666666;
        margin-bottom: 1.5rem;
    }

    .info-box {
        padding: 1rem;
        border-radius: 10px;
        background-color: #f5f7fa;
        margin-bottom: 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# -----------------------------
# Title
# -----------------------------

st.markdown(
    '<div class="main-title">🎓 AI-Powered Student Career & Research Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your AI assistant for career research, learning, data analysis, and more.</div>',
    unsafe_allow_html=True
)


# -----------------------------
# Conversation ID
# -----------------------------

if "thread_id" not in st.session_state:

    st.session_state.thread_id = str(
        uuid.uuid4()
    )


# -----------------------------
# Chat history
# -----------------------------

if "messages" not in st.session_state:

    st.session_state.messages = []


# -----------------------------
# Sidebar
# -----------------------------

with st.sidebar:

    st.header("About")

    st.write(
        "This AI-powered assistant uses "
        "LangGraph, LangChain, FastAPI, "
        "Streamlit, and Groq."
    )

    st.subheader("Available Tools")

    st.write("🧮 Calculator")
    st.write("🌐 Web Search")
    st.write("📰 News Search")
    st.write("💱 Currency Converter")
    st.write("📊 Python Data Analysis")

    st.divider()

    st.write(
        "Conversation memory is enabled "
        "using SQLite."
    )


# -----------------------------
# Welcome message
# -----------------------------

if not st.session_state.messages:

    st.info(
        "👋 Welcome! Ask me about careers, "
        "research, calculations, data analysis, "
        "or other student-related questions."
    )


# -----------------------------
# Display previous messages
# -----------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(
            message["content"]
        )


# -----------------------------
# Chat input
# -----------------------------

user_message = st.chat_input(
    "Ask me anything..."
)


if user_message:

    # Display user message

    with st.chat_message("user"):

        st.markdown(
            user_message
        )

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_message
        }
    )


    # -----------------------------
    # Send request to FastAPI
    # -----------------------------

    try:

        response = requests.post(
            "http://127.0.0.1:8000/chat",

            json={
                "message": user_message,
                "thread_id": st.session_state.thread_id
            },

            timeout=120
        )


        # -----------------------------
        # Successful response
        # -----------------------------

        if response.status_code == 200:

            data = response.json()

            if "response" in data:

                ai_response = data["response"]

            elif "error" in data:

                ai_response = (
                    f"Backend Error: {data['error']}"
                )

            else:

                ai_response = (
                    f"Unexpected API response: {data}"
                )


        # -----------------------------
        # Rate limit error
        # -----------------------------

        elif response.status_code == 429:

            ai_response = (
                "⚠️ The AI service is temporarily "
                "unavailable because the API rate "
                "limit has been reached. Please try "
                "again later."
            )


        # -----------------------------
        # Other API errors
        # -----------------------------

        else:

            ai_response = (
                f"⚠️ API Error: {response.status_code}\n\n"
                f"{response.text}"
            )


    # -----------------------------
    # Connection error
    # -----------------------------

    except requests.exceptions.RequestException:

        ai_response = (
            "⚠️ Unable to connect to the FastAPI backend. "
            "Please make sure the FastAPI server is running."
        )


    # -----------------------------
    # Clean response formatting
    # -----------------------------

    ai_response = ai_response.replace(
        "<br>",
        "\n"
    )

    ai_response = ai_response.replace(
        "<br/>",
        "\n"
    )

    ai_response = ai_response.replace(
        "<br />",
        "\n"
    )


    # -----------------------------
    # Display AI response
    # -----------------------------

    with st.chat_message("assistant"):

        st.markdown(
            ai_response
        )


    # Save assistant response

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": ai_response
        }
    )