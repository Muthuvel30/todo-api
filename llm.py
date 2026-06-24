import os
import requests
from dotenv import load_dotenv

load_dotenv()                                    # load .env into the environment

def ask_llm(prompt):
    api_key = os.environ.get("GEMINI_API_KEY")   # read the secret, never hardcoded

    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"

    response = requests.post(
        url,
        headers={
            "x-goog-api-key": api_key,
            "Content-Type": "application/json"
        },
        json={
            "contents": [
                {"parts": [{"text": prompt}]}
            ]
        }
    )

    data = response.json()
    return data["candidates"][0]["content"]["parts"][0]["text"]


if __name__ == "__main__":
    print(ask_llm("Say hello in one short sentence."))
    