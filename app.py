import streamlit as st
from chatbot import get_answer

# Page configuration
st.set_page_config(
    page_title="Tech FAQ Chatbot",
    page_icon="🤖",
    layout="centered"
)

# App heading
st.title("🤖 Tech FAQ Chatbot")
st.write("Your smart assistant for AI, Python and Computer Science!")

st.divider()

# Store conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
user_question = st.chat_input("Ask me a technology question...")

if user_question:
    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user"):
        st.write(user_question)

    # Get chatbot response
    answer = get_answer(user_question)

    # Display chatbot response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    with st.chat_message("assistant"):
        st.write(answer)

# Sidebar
with st.sidebar:
    st.header("About")
    st.write(
        "This chatbot uses TF-IDF and cosine similarity "
        "to find answers from a predefined FAQ dataset."
    )

    st.subheader("Topics")
    st.write("• Artificial Intelligence")
    st.write("• Python")
    st.write("• Machine Learning")
    st.write("• Cybersecurity")
    st.write("• Computer Science")
