import streamlit as st
from openai import OpenAI

# -------------------------------
# Streamlit Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Mini ChatGPT - Mistral",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Mini ChatGPT (Mistral AI)")

# -------------------------------
# API Key
# -------------------------------
api_key = "yfm9kMVk0Aa53eB2IULr3rhnfGITgHrq"

# -------------------------------
# Chat History
# -------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant."
        }
    ]

# Display previous messages
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# -------------------------------
# User Input
# -------------------------------
prompt = st.chat_input("Type your message...")

if prompt:

    if not api_key:
        st.error("Please enter your API Key.")
        st.stop()

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    # Create Mistral Client
    client = OpenAI(
        api_key=api_key,
        base_url="https://api.mistral.ai/v1"
    )

    # Generate Assistant Response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            response = client.chat.completions.create(
                model="mistral-small-latest",
                messages=st.session_state.messages
            )

            reply = response.choices[0].message.content

            st.markdown(reply)

    # Save assistant response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": reply
        }
    )
