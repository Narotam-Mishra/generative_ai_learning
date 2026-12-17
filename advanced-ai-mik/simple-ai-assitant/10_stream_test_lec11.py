
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv(override=True)

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
)

stream = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[{ "role": "user", "content": "Explain API in simple 100 words also no need to mention number of words used"}],
    stream=True,
)

full_response = ""
# print("Response: ", end="", flush=True)

for chunk in stream:
    if not chunk.choices:
        continue
    
    piece = chunk.choices[0].delta.content
    if piece:
        print(piece, end="", flush=True)
        full_response += piece

print(f"\n Full response: {full_response}")
