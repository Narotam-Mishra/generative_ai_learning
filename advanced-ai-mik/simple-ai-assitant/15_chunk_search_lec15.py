import os
from openai import OpenAI
from dotenv import load_dotenv
import numpy as np
import json

load_dotenv(override=True)

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

EMBED_MODEL = os.getenv("EMBEDDING_MODEL")
KB_FOLDER = os.getenv("KB_FOLDER")
VECTOR_STORE_FILE=os.getenv("VECTOR_STORE_FILE")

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


# add embeddings in the chunks
def add_embeddings(chunks):
    for chunk in chunks:
        vector = get_embedding(chunk["text"])
        chunk["vector"] = vector

    return chunks

# search method to search the top_k chunks for a user query
def search(query, chunks, top_k=3):
    if top_k <= 0:
        return []
    query_vector = get_embedding(query)

    results = []
    for chunk in chunks:
        score = cosine_similarity(query_vector, chunk["vector"])
        results.append(
            {
                "score": float(score),
                "source": chunk["source"],
                "chunk_id": chunk["chunk_id"],
                "text": chunk["text"],
                "size": len(chunk["text"]),
            }
        )

    results.sort(key=lambda rec: rec["score"], reverse=True)
    return results[:top_k]

# takes one file and create multiple chunks from it
# one section = one chunk
def chunk_document(document):
    chunks = []

    chunk_id = 0
    for part in document["text"].split("\n\n"):
        # remove extra spaces
        part = part.strip()

        if part:
            chunks.append(
                {
                    "source": document["source"],
                    "chunk_id": chunk_id,
                    "text": part,
                }
            )
            chunk_id += 1

    return chunks

# create chunk using `chunk_document`
def create_chunks():
    documents = load_documents()
    chunks = []

    for document in documents:
        chunks.extend(chunk_document(document))

    return chunks

def save_vector_store(chunks):
    with open(VECTOR_STORE_FILE, "w", encoding="utf-8") as f:
        json.dump(chunks, f, indent=4)

def load_vector_store(chunks):
    with open(VECTOR_STORE_FILE, "r", encoding="utf-8") as f:
        # return the chunks
        return json.load(f)

def test(user_query, chunks, top_k=3):
    print(f"\nUser Query: {user_query}\n")

    results = search(user_query, chunks, top_k)

    if not results:
        print("No chunks found. Check that the knowledge base contains .txt files.")

    for r in results:
        print(f" {r['score']:2f} - {r['source']} - {r['size']} characters")
        print(f"  {r['text']}\n")

# lets start testing
chunks = []

if os.path.exists(VECTOR_STORE_FILE):
    chunks = load_vector_store(chunks)
    print(f"Loaded {len(chunks)} chunks from the vector store file {VECTOR_STORE_FILE}")
else:
    chunks = create_chunks() 
    chunks = add_embeddings(chunks)
    save_vector_store(chunks)
    print(f"Created and embedded {len(chunks)} chunks and saved to the vector store file {VECTOR_STORE_FILE}")

print(f"We have embedded {len(chunks)} chunks from our knowledge base")

user_query = "What are benefits of Maternity Leave?"

test(user_query, chunks, 3)
