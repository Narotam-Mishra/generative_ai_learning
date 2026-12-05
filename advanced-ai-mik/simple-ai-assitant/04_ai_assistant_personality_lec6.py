from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv(override=True)

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
)

messages = []

messages.append(
    {
        "role": "system",
        "content": "Act like a very smart agent and respond always under 100 words"
    }
)

while True:
    user_input = input("\nUser:")

    if user_input.lower() in ["exit", "quit", "bye", "goodbye"]:
        break

    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    res = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )

    messages.append(
        {
            "role": "assistant",
            "content": res.choices[0].message.content
        }
    )

    print(f"Assistant: {res.choices[0].message.content}")
    print(f"Role: {res.choices[0].message.role}")