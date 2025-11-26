import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page Configuration
st.set_page_config(
    page_title="Kid-Friendly AI Buddy",
    page_icon="🤖",
    layout="centered"
)

# Custom CSS for Kid-Friendly Styling
st.markdown("""
<style>
    /* Import a fun font */
    @import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@300;400;600&display=swap');

    html, body, [class*="css"]  {
        font-family: 'Fredoka', sans-serif;
    }

    /* Main background */
    .stApp {
        background-color: #E0F7FA; /* Light Cyan */
    }

    /* Chat message containers */
    .stChatMessage {
        background-color: #FFFFFF;
        border-radius: 20px;
        padding: 15px;
        margin-bottom: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        border: 2px solid #B2EBF2;
    }

    /* User message specific */
    .stChatMessage[data-testid="stChatMessage"]:nth-child(odd) {
        background-color: #FFF9C4; /* Light Yellow */
        border-color: #FFF59D;
    }

    /* Assistant message specific */
    .stChatMessage[data-testid="stChatMessage"]:nth-child(even) {
        background-color: #E1BEE7; /* Light Purple */
        border-color: #CE93D8;
    }

    /* Title styling */
    h1 {
        color: #00BCD4;
        text-align: center;
        text-shadow: 2px 2px #E0F7FA;
    }

    /* Input box styling */
    .stTextInput > div > div > input {
        border-radius: 25px;
        border: 2px solid #4DD0E1;
        padding: 10px 20px;
        font-size: 1.2rem;
    }

    /* Button styling */
    .stButton > button {
        border-radius: 25px;
        background-color: #FFAB91; /* Light Orange */
        color: white;
        border: none;
        font-weight: 600;
        font-size: 1.1rem;
        padding: 0.5rem 2rem;
    }
    .stButton > button:hover {
        background-color: #FF8A65;
    }

</style>
""", unsafe_allow_html=True)

# Title and Intro
st.title("🤖 My AI Buddy")
st.markdown("### Hi there! I'm your new AI friend. Ask me anything!")

# Sidebar for API Key
with st.sidebar:
    st.header("Settings ⚙️")
    api_key = st.text_input("Enter your Gemini API Key", type="password")
    st.markdown("[Get your API key here](https://aistudio.google.com/)")
    if not api_key:
        st.warning("Please enter your API key to start chatting!")

# Initialize Chat Session
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat Logic
if prompt := st.chat_input("Type your message here..."):
    if not api_key:
        st.error("Please enter your API key in the sidebar first!")
    else:
        # Add user message to history
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate Response
        try:
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel(
                'gemini-2.0-flash',
                system_instruction="You are a friendly, helpful, and safe tutor for children. Explain things simply, use emojis, and encourage curiosity. Keep answers concise and easy to read."
            )
            
            # Prepare history for Gemini (Streamlit history -> Gemini history)
            # Note: Gemini API expects specific format, but for simple chat, 
            # we can just send the prompt or maintain a simple history list if needed.
            # For this simple app, we'll just send the prompt with context if needed, 
            # or use the chat session object from Gemini if we want multi-turn.
            # Let's use start_chat for multi-turn.
            
            gemini_history = [
                {"role": "user" if m["role"] == "user" else "model", "parts": [m["content"]]}
                for m in st.session_state.messages[:-1] # Exclude the last new message
            ]
            
            chat = model.start_chat(history=gemini_history)
            response = chat.send_message(prompt)
            
            # Display Assistant Response
            with st.chat_message("assistant"):
                st.markdown(response.text)
            
            # Add assistant message to history
            st.session_state.messages.append({"role": "assistant", "content": response.text})

        except Exception as e:
            st.error(f"An error occurred: {e}")
