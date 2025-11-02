import streamlit as st
from openai import OpenAI

# ✅ Direct key version (quick test)
client = OpenAI(api_key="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")

st.title("💬 AI Chatbot")

if "messages" not in st.session_state:
    st.session_state["messages"] = []

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).markdown(msg["content"])

if prompt := st.chat_input("Say something..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").markdown(prompt)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=st.session_state.messages
    )
    reply = response.choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").markdown(reply)
