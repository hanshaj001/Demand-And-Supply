import glob
import os
import sys
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from groq import Groq

sys.stdout.reconfigure(encoding="utf-8")

base_dir = Path(__file__).resolve().parent
load_dotenv(base_dir / ".env")
APIkey = os.getenv("GROQ_API_KEY")
if not APIkey:
    raise ValueError("GROQ_API_KEY was not found. Check your .env file.")

client = Groq(api_key=APIkey)

reports = ""
for path in glob.glob(str(base_dir / "knowledge" / "*.md")):
    with open(path, "r", encoding="utf-8") as file:
        reports += file.read() + "\n"
print(len(reports), "characters loaded")

data = pd.read_csv(base_dir / "data" / "demand_supply_data.csv")
data = data.drop_duplicates()
summary = data.describe().to_string()

messages = [
    {
        "role": "system",
        "content": (
            "You are an agricultural expert. Give short, simple and practical answers. "
            "Answer only from the reports and data summary below. "
            "If the answer is not there, say: 'Our data does not answer this.'\n\n"
            "REPORTS:\n" + reports + "\n\nDATA SUMMARY:\n" + summary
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
