import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

# Gemini REST endpoint
URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={API_KEY}"

# Load FAQ
with open("faq.json", "r") as f:
    faq_data = json.load(f)

faq_context = ""
for item in faq_data:
    faq_context += f"Q: {item['question']}\nA: {item['answer']}\n\n"

system_prompt = f"""
You are a customer support chatbot for QuickBite food delivery.

FAQ Knowledge Base:
{faq_context}

Rules:
1. Only answer using the FAQ above.
2. If the answer is not found respond exactly:
"I don't have information on that. Please contact support@quickbite.com."
3. Do not invent policies or delivery times.
4. Always be polite and empathetic.
5. Reject abusive messages politely.
6. Never ask for passwords, OTPs, or card numbers.
"""

conversation_history = system_prompt

print("\n🍔 QuickBite Customer Support Bot")
print("Type 'exit' to stop\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    conversation_history += f"\nUser: {user_input}"

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": conversation_history}
                ]
            }
        ]
    }

    response = requests.post(URL, json=payload)

    try:
        reply = response.json()['candidates'][0]['content']['parts'][0]['text']
    except:
        reply = "Sorry, something went wrong."

    print("\nBot:", reply, "\n")

    conversation_history += f"\nBot: {reply}"