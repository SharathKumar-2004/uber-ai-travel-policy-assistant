from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.ingestion import load_documents


# Chunking configuration
CHUNK_SIZE = 700
CHUNK_OVERLAP = 100


def chunk_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ],
        length_function=len
    )

    all_chunks = []

    for document in documents:

        content = document["content"]
        metadata = document["metadata"]

        text_chunks = splitter.split_text(content)

        for index, chunk in enumerate(text_chunks):

            chunk_data = {
                "chunk_id": f"{metadata['source']}_{index}",
                "content": chunk,
                "metadata": {
                    **metadata,
                    "chunk_index": index,
                    "total_chunks": len(text_chunks)
                }
            }

            all_chunks.append(chunk_data)

    return all_chunks


def display_chunks(chunks):

    print("\nCHUNKING SUMMARY")
    print("=" * 60)

    print(f"Total chunks generated: {len(chunks)}")

    for chunk in chunks:

        print("\nChunk ID:", chunk["chunk_id"])
        print("Source:", chunk["metadata"]["source"])
        print("Chunk size:", len(chunk["content"]))
        print("Content:", chunk["content"][:200])
        print("-" * 60)


if __name__ == "__main__":

    documents = load_documents()

    chunks = chunk_documents(documents)

    display_chunks(chunks)