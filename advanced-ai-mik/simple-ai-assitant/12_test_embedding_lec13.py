import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv(override=True)

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

response = client.embeddings.create(
    model=os.getenv("EMBEDDING_MODEL"),
    input=["AI is shaping the world", "Python is commonly used for AI application development", "Peter is champion coder"]
)

for i, emb in enumerate(response.data):
    print(f"Embedding {i} length: {len(emb.embedding)}")
    print(f"Top 5 embedding values: {emb.embedding[:5]}")