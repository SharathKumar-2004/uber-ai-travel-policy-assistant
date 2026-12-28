
from sentence_transformers import SentenceTransformer
from src.ingestion import load_documents
from src.chunking import chunk_documents

# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embeddings(chunks):
    texts = [chunk["content"] for chunk in chunks]

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    return embeddings


if __name__ == "__main__":
    documents = load_documents()
    chunks = chunk_documents(documents)

    embeddings = generate_embeddings(chunks)

    print("Total chunks:", len(chunks))
    print("Embedding shape:", embeddings.shape)
    print("First embedding:")
    print(embeddings[0][:10])
