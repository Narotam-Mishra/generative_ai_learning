import os
from openai import OpenAI
from dotenv import load_dotenv
import numpy as np

load_dotenv(override=True)

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

EMBED_MODEL = os.getenv("EMBEDDING_MODEL")
KB_FOLDER = os.getenv("KB_FOLDER")

# load the documents
def load_documents(folder=KB_FOLDER):
    if not folder:
        raise ValueError("KB_FOLDER is not set. Set it in your .env file.")
    if not os.path.isdir(folder):
        raise FileNotFoundError(f"Knowledge base folder not found: {folder!r}")

    documents = []

    for filename in sorted(os.listdir(folder)):
        if not filename.endswith(".txt"):
            continue

        path = os.path.join(folder, filename)
        with open(path, "r", encoding="utf-8") as f:
            documents.append(
                {
                    "source": filename,
                    "text": f.read()
                }
            )

    return documents

# embedding logic
def get_embedding(text):
    response = client.embeddings.create(
        model=EMBED_MODEL,
        input=text
    )

    return response.data[0].embedding

# get the cosine similarity between two vectors
def cosine_similarity(A,B):
    dot_prod = np.dot(A, B)
    norm_a = np.linalg.norm(A)
    norm_b = np.linalg.norm(B)
    denominator = norm_a * norm_b
    if denominator == 0:
        return 0.0
    return dot_prod / denominator


# add embeddings in the documents
def add_embeddings(documents):
    for document in documents:
        vector = get_embedding(document["text"])
        document["vector"] = vector

    return documents

# search method to search the top_k documents for a user query
def search(query, documents, top_k=3):
    if top_k <= 0:
        return []
    query_vector = get_embedding(query)

    results = []
    for document in documents:
        score = cosine_similarity(query_vector, document["vector"])
        results.append(
            {
                "score": float(score),
                "source": document["source"],
                "text": document["text"],
                "size": len(document["text"]),
            }
        )

    results.sort(key=lambda rec: rec["score"], reverse=True)
    return results[:top_k]

def test(user_query, documents, top_k=3):
    print(f"\nUser Query: {user_query}\n")

    results = search(user_query, documents, top_k)

    if not results:
        print("No documents found. Check that the knowledge base contains .txt files.")

    for r in results:
        print(f" {r['score']:2f} - {r['source']} - {r['size']} characters")

# lets start testing
documents = load_documents()
emd_documents = add_embeddings(documents)

print(f"We have embedded {len(emd_documents)} documents")

user_query = "How many days I will get for paternity leave?"

test(user_query, emd_documents, 3)
