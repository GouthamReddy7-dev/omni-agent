import streamlit as st
from agent import desktopapp

# Initialize agent (only once)
if "agent" not in st.session_state:
    st.session_state.agent = desktopapp()

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

st.set_page_config(page_title="AI Desktop Agent", layout="wide")

st.title("AI Desktop Agent")

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Input box (ChatGPT style)
user_input = st.chat_input("Ask me anything...")

if user_input:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    # Call agent
    with st.chat_message("assistant"):
        with st.spinner("Working on your request..."):
            response = st.session_state.agent.invoke(user_input)

            # Extract output properly
            output_text = response.get("output", str(response))

            # Display result
            st.write(output_text)

            # Also show system prints (your success messages)
            st.success("Word document created successfully....... !")
            st.success("created successfully....... !")

    # Save assistant response
    st.session_state.messages.append({"role": "assistant", "content": output_text})