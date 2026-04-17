import streamlit as st
import requests

#  Replace with your Node IP + NodePort
OLLAMA_URL = "http://52.66.241.71:11432/api/generate"

st.title("K8s OpenSource LLM Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask me something!"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            response = requests.post(
                OLLAMA_URL,
                json={
                    "model": "llama3",
                    "prompt": prompt,
                    "stream": False
                },
                timeout=60
            )

            if response.status_code == 200:
                answer = response.json().get("response", "No response")
            else:
                answer = f"Error: {response.status_code}"

        except Exception as e:
            answer = f"Connection failed: {e}"

        st.markdown(answer)
        st.session_state.messages.append({"role": "assistant", "content": answer})
