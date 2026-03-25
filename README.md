# Mini Chatbot

A simple terminal chatbot powered by OpenAI GPT-3.5.

## Setup

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set your OpenAI API key**

   Windows (PowerShell):
   ```powershell
   $env:OPENAI_API_KEY = "sk-..."
   ```

   macOS / Linux:
   ```bash
   export OPENAI_API_KEY="sk-..."
   ```

3. **Run the chatbot**
   ```bash
   python chatbot.py
   ```

4. **Type `exit` to quit.**

## Notes

- The full conversation history is sent on every turn, so the model remembers context.
- The system prompt in `chatbot.py` can be edited to give the assistant a different persona.
