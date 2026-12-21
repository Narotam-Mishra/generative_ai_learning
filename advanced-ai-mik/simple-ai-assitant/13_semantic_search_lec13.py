import os
from openai import OpenAI
from dotenv import load_dotenv
import numpy as np

load_dotenv(override=True)

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

def get_embedding(text):
    response = client.embeddings.create(
        model=os.getenv("EMBEDDING_MODEL"),
        input=text
    )

    return response.data[0].embedding

def cosine_similarity(A,B):
    dot_prod = np.dot(A, B)
    norm_a = np.linalg.norm(A)
    norm_b = np.linalg.norm(B)
    return dot_prod / (norm_a * norm_b)

text1 = "Python is a programming language"
text2 = "Python is mostly used for bulding AI app"
text3 = "I love eating Apples every morning"

embedding1 = get_embedding(text1)
embedding2 = get_embedding(text2)
embedding3 = get_embedding(text3)

similarity12 = cosine_similarity(embedding1, embedding2)
similarity13 = cosine_similarity(embedding1, embedding3)

print(f"Similarity between text1 and text2: {similarity12:2f}")
print(f"Similarity between text1 and text3: {similarity13:2f}")
