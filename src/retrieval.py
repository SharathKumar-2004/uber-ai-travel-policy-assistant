
import faiss
import pickle
from pathlib import Path

from src.embeddings import model

BASE_DIR = Path(__file__).resolve().parent.parent
VECTOR_DIR = BASE_DIR / "vector_store"


def load_vector_store():

    index_path = VECTOR_DIR / "policy.index"
    chunks_path = VECTOR_DIR / "chunks.pkl"

    if not index_path.exists() or not chunks_path.exists():
        raise FileNotFoundError(
            "Vector store not found. Run src.vector_store first."
        )

    index = faiss.read_index(str(index_path))

    with open(chunks_path, "rb") as file:
        chunks = pickle.load(file)

    return index, chunks



def search_policy(query, top_k=3, min_score=0.40):

    index, chunks = load_vector_store()

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    scores, indices = index.search(query_embedding, top_k)

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        score = float(score)

        # Reject chunks below the similarity threshold
        if score < min_score:
            continue

        results.append({
            "content": chunks[idx]["content"],
            "metadata": chunks[idx]["metadata"],
            "similarity_score": score
        })

    return results



if __name__ == "__main__":

    question = "What is the maximum cab fare allowed in India?"

    results = search_policy(question)

    print("\nSEARCH RESULTS")
    print("=" * 60)

    for result in results:

        print("\nSource:", result["metadata"]["source"])
        print("Similarity:", round(result["similarity_score"], 4))
        print("Content:", result["content"])
        print("-" * 60)
