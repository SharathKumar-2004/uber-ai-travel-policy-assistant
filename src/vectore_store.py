
import faiss
import pickle
from pathlib import Path

from src.ingestion import load_documents
from src.chunking import chunk_documents
from src.embeddings import generate_embeddings

BASE_DIR = Path(__file__).resolve().parent.parent
VECTOR_DIR = BASE_DIR / "vector_store"


def create_vector_store(chunks, embeddings):
    # Create a FAISS index for 384-dimensional vectors
    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    # Add embeddings to FAISS
    index.add(embeddings)

    # Save FAISS index
    VECTOR_DIR.mkdir(parents=True, exist_ok=True)

    faiss.write_index(
        index,
        str(VECTOR_DIR / "policy.index")
    )

    # Save corresponding chunks and metadata
    with open(VECTOR_DIR / "chunks.pkl", "wb") as file:
        pickle.dump(chunks, file)

    print("FAISS index created successfully!")
    print("Total vectors:", index.ntotal)


if __name__ == "__main__":
    documents = load_documents()
    chunks = chunk_documents(documents)
    embeddings = generate_embeddings(chunks)

    create_vector_store(chunks, embeddings)
