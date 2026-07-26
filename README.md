# Groq AI Chatbot

A simple AI chatbot built with [Streamlit](https://streamlit.io) that streams
responses from an LLM via the [Groq API](https://console.groq.com) (OpenAI-compatible).

![Screenshot](output.png)

## Features

- Real-time streaming responses
- Adjustable model, temperature, and max tokens from the sidebar
- Dark theme
- Clear chat / reset conversation

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Add your Groq API key. Create `.streamlit/secrets.toml` in the project root:
   ```toml
   GROQ_API_KEY = "add-your-key-here"
   ```
   Get a key at [console.groq.com/keys](https://console.groq.com/keys).

   This file is gitignored and never committed — each person running the app
   needs to add their own key locally.

3. Run the app:
   ```
   streamlit run app.py
   ```

## Configuration

The sidebar lets you change, per session:

- **Model** — any model id available on your Groq account (default: `llama-3.3-70b-versatile`)
- **Temperature** — sampling randomness (0 = deterministic)
- **Max Tokens** — response length cap
