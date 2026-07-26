import streamlit as st
import os
from openai import OpenAI

import utils.transport
import utils.session
# -----------------------
# Page Configuration
# -----------------------
st.set_page_config(
    page_title="Groq AI Assistant",
    page_icon="🤖",
    layout="wide",
)

# -----------------------
# Custom CSS
# -----------------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(to bottom, #0f172a, #1e293b);
}

h1 {
    text-align: center;
    color: white;
}

.block-container {
    padding-top: 2rem;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

.stChatMessage {
    border-radius: 15px;
    padding: 10px;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# -----------------------
# Sidebar
# -----------------------
with st.sidebar:

    st.title("🤖 Groq AI")

    st.markdown("---")

    model_name = st.text_input(
        "Model",
        value="llama-3.3-70b-versatile",
    )

    temperature = st.slider(
        "Temperature",
        0.0,
        1.5,
        0.7,
        0.1,
    )

    max_tokens = st.slider(
        "Max Tokens",
        128,
        2048,
        512,
        64,
    )

    st.markdown("---")

    if st.button("🗑 Clear Chat", use_container_width=True):
        st.session_state.messages = [
            {
                "role": "system",
                "content": "You are a helpful AI assistant."
            }
        ]
        st.rerun()

# -----------------------
# Title
# -----------------------
st.title("🤖 Groq AI Assistant")

st.caption("Powered by Groq")

# -----------------------
# API Client
# -----------------------
@st.cache_resource
def get_client():

    api_key = st.secrets.get("GROQ_API_KEY") or os.environ.get("GROQ_API_KEY")

    if not api_key:
        st.error("Missing GROQ_API_KEY. Add it to .streamlit/secrets.toml and restart the app.")
        st.stop()

    return OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1",
    )

client = get_client()

# -----------------------
# Session Memory
# -----------------------
if "messages" not in st.session_state:

    st.session_state.messages = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant."
        }
    ]

# -----------------------
# Show Messages
# -----------------------
for msg in st.session_state.messages:

    if msg["role"] == "system":
        continue

    avatar = "👤" if msg["role"] == "user" else "🤖"

    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])

# -----------------------
# Generate Response (streaming)
# -----------------------
def stream_response(messages):

    stream = client.chat.completions.create(
        model=model_name,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
        stream=True,
    )

    for chunk in stream:
        delta = chunk.choices[0].delta.content
        if delta:
            yield delta

# -----------------------
# Chat Input
# -----------------------
prompt = st.chat_input("💬 Type your message...")

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar="🤖"):

        placeholder = st.empty()

        text = ""

        try:
            for delta in stream_response(st.session_state.messages):

                text += delta

                placeholder.markdown(text + "▌")

            placeholder.markdown(text)

        except Exception as e:
            text = f"⚠️ Error calling Groq API: {e}"
            placeholder.markdown(text)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": text
        }
    )
