# Mini Chatbot

A simple terminal chatbot powered by [Groq](https://groq.com) and LLaMA 3.1.
Type a message, get an instant AI response. Type `exit` to quit.

---

## Requirements

- Python 3.8+
- A **free** Groq API key - get one at [console.groq.com](https://console.groq.com) (no credit card needed)

---

## Setup

### 1. Clone the repository

    git clone https://github.com/YOUR_USERNAME/mini-chatbot.git
    cd mini-chatbot

### 2. Install dependencies

    pip install -r requirements.txt

### 3. Get your free API key

1. Go to [console.groq.com](https://console.groq.com) and sign up (it is free)
2. Navigate to **API Keys** and click **Create API Key**
3. Copy the key (it starts with gsk_...)

### 4. Set your API key

Windows (PowerShell):

    $env:GROQ_API_KEY = "gsk_your_key_here"

macOS / Linux:

    export GROQ_API_KEY="gsk_your_key_here"

### 5. Run the chatbot

    python chatbot.py

---

## Notes

- Every person who runs this project needs their **own free Groq API key**.
- Your API key is never stored in the code - it is always passed via an environment variable.
- The full conversation history is sent on every turn, so the model remembers context across the session.
- To change the assistant personality, edit the `SYSTEM_PROMPT` variable in `chatbot.py`.
