import streamlit as st
from chatbot import chat_response

st.set_page_config(page_title="SQL Chatbot", page_icon="🤖")

st.title("🤖 SQL Chatbot")
st.write("Ask me anything about your database in plain English!")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
if prompt := st.chat_input("Ask a question about your data..."):
    
    # Show user message
    with st.chat_message("user"):
        st.write(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Get and show AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = chat_response(prompt)
        st.write(response)
    st.session_state.messages.append({"role": "assistant", "content": response})