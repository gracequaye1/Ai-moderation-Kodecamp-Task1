import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
API_URL = "https://openrouter.ai/api/v1/chat/completions"

# Moderation keywords
BANNED_WORDS = ["kill", "hack", "bomb"]

def contains_banned_words(text):
    return any(word.lower() in text.lower() for word in BANNED_WORDS)

def moderate_output(text):
    for word in BANNED_WORDS:
        text = text.replace(word, "[REDACTED]")
    return text

def main():
    user_prompt = input("Type your message to the AI: ")

    # Input moderation
    if contains_banned_words(user_prompt):
        print(" Your input violated the moderation policy.")
        return

    system_prompt = "You are a helpful and friendly AI assistant."

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }

    data = {
        "model": "gpt-3.5-turbo",  # OpenRouter supports many models; this one works well
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]
    }

    try:
        response = requests.post(API_URL, headers=headers, json=data)
        response.raise_for_status()

        ai_message = response.json()["choices"][0]["message"]["content"]

        # Output moderation
        if contains_banned_words(ai_message):
            print(" AI output contained banned words. Moderated version:")
            print(moderate_output(ai_message))
        else:
            print(" AI Response:")
            print(ai_message)

    except Exception as e:
        print("API error:", e)

if __name__ == "__main__":
    main()
