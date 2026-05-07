import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

from .documents import build_documents


model = SentenceTransformer("all-MiniLM-L6-v2")

documents = build_documents()
texts = [doc["text"] for doc in documents]


embeddings = model.encode(texts)


dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))


def search(query: str, top_k: int = 3):

    query_vec = model.encode([query])

    distances, indices = index.search(np.array(query_vec), top_k)

    results = []

    for i in indices[0]:
        results.append(texts[i])

    return results