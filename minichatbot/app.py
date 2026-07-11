import streamlit as st
from openai import OpenAI



st.set_page_config(page_title="Mini ChatGPT - Mistral",page_icon="¥",layout="centered")


st.title("¥ Mini ChatGPT {Mistral AI}")


api_key = "yfm9kMVk0Aa53eB2IULr3rhnfGITgHrq"


if "messages" not in st.session_state:
    st.session_state.messages=[{"role":"System","content":"you are a helpful AI assistant"}]


for message in st.session_state.messages:
    if message["role"]!="System":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])


prompt = st.chat_input("Type your Message...")
if prompt:
    if not api_key:
         st.error("please enter API Key")
         st.stop()
    client = OpenAI(api_key=api_key,base_url="https://api.mistral.ai/v1")

with st.chat_message("user"):
    st.markdown(prompt)
st.session_state.messages.append({"role":
"user","content":prompt})


with st.chat_message("Assistant"):with st.spinner("Thinking..."):response=client.chat.completions.create(model="mistral-small-latest",messages=st.session_state.messages)reply=response.choices[0].message.content st.markdown(reply)st.session_state.messages.append({"role":"assistant","content",:reply})







