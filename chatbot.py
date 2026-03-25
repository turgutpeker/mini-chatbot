# chatbot.py
# A simple terminal-based chatbot powered by Groq's LLaMA 3 model.

import os
from groq import Groq

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

# The Groq client automatically reads the GROQ_API_KEY environment variable.
# Set it before running:  $env:GROQ_API_KEY = "gsk_..."  (Windows PowerShell)
#                         export GROQ_API_KEY="gsk_..."   (macOS / Linux)
client = Groq()

# Model to use — llama-3.1-8b-instant is the official replacement for the
# decommissioned llama3-8b-8192. It is fast and free on Groq.
MODEL = "llama-3.1-8b-instant"

# System prompt: sets the persona / behaviour of the assistant.
SYSTEM_PROMPT = (
    "You are a helpful, friendly assistant. "
    "Answer clearly and concisely."
)

# ---------------------------------------------------------------------------
# Core chat function
# ---------------------------------------------------------------------------

def chat(conversation_history: list[dict]) -> str:
    """
    Send the full conversation history to the Groq Chat Completions API
    and return the assistant's reply as a plain string.

    Keeping the full history lets the model remember earlier turns, enabling
    natural multi-turn conversations.
    """
    response = client.chat.completions.create(
        model=MODEL,
        messages=conversation_history,
    )

    # Extract the text content from the first (and only) choice returned.
    return response.choices[0].message.content


# ---------------------------------------------------------------------------
# Main conversation loop
# ---------------------------------------------------------------------------

def main() -> None:
    print("=" * 50)
    print("  Mini Chatbot  —  powered by Groq LLaMA 3.1")
    print("  Type 'exit' to quit.")
    print("=" * 50)
    print()

    # conversation_history holds every message exchanged so far.
    # The system message is always first and shapes the assistant's behaviour.
    conversation_history: list[dict] = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    while True:
        # Read user input from the terminal.
        user_input = input("You: ").strip()

        # Allow the user to end the session gracefully.
        if user_input.lower() == "exit":
            print("\nGoodbye! Have a great day.")
            break

        # Skip empty lines instead of sending a blank message to the API.
        if not user_input:
            continue

        # Append the user's message to the history before calling the API.
        conversation_history.append({"role": "user", "content": user_input})

        # Call the API and get the assistant's reply.
        try:
            reply = chat(conversation_history)
        except Exception as e:
            # Surface API / network errors without crashing the loop.
            print(f"\n[Error] Could not get a response: {e}\n")
            # Remove the last user message so the history stays consistent.
            conversation_history.pop()
            continue

        # Append the assistant's reply so future turns include it as context.
        conversation_history.append({"role": "assistant", "content": reply})

        # Print the response clearly, with spacing for readability.
        print(f"\nAssistant: {reply}\n")


if __name__ == "__main__":
    main()
