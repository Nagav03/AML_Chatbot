import streamlit as st
from app import ask_llm

st.title(":blue[AML & Fraud Detection Co-Pilot]")

# Clear chat history
if st.button(":blue[Clear Chat History]"):
    st.session_state.messages = []

# Initialize chat history
# Initialize session state for messages
if "messages" not in st.session_state:
    st.session_state.messages = [
        # Pre-load the history with the agent's welcome message
        {
            "role": "assistant", 
            "content": "👋 Hello! I am your AML & Fraud Detection Co-Pilot. How can I help you today?"
        }
    ]
#if "messages" not in st.session_state:
 #   st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"]) 
        
# Accept user input
if prompt := st.chat_input("Ask about AML / SAR filing / Sanctions Screening"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Display user message in chat message container
    print(f'PROMPT -> {prompt}')
    with st.chat_message("user"):
        st.markdown(prompt)

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        response_full = ask_llm(prompt)
        print(f'REPONSE -> {response_full}')
        response = st.write_stream(chunk.choices[0].delta.content or ""
                                   for chunk in response_full)
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})