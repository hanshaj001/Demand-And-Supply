import os
import sys
from groq import Groq
from dotenv import load_dotenv

sys.stdout.reconfigure(encoding="utf-8")

load_dotenv()
APIkey = os.getenv("GROQ_API_KEY")
if not APIkey:
    raise ValueError("GROQ_API_KEY was not found. Check your .env file.")

client = Groq(api_key=APIkey)
messages = [
    {
        "role": "system",
        "content": (
            "You are an agricultural expert. "
            "Give short, simple and practical answers."
        ),
    }
]

while True:
    x = input("YOU: ")
    if x.lower() in ["exit", "quit"]:
        break

    messages.append({"role": "user", "content": x})
    output = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
    )
    reply = output.choices[0].message.content
    print("AGRICULTURE AI:", reply)
    messages.append({"role": "assistant", "content": reply})
    # Long chats grow the messages list and use more context.