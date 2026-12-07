import config  # noqa: F401
from rag import load_documents, split_documents

documents = load_documents()
chunks = split_documents(documents)

print(f"Documents: {len(documents)}   Chunks: {len(chunks)}\n")

for number, chunk in enumerate(chunks, start=1):
    print(f"--- Chunk {number} | source: {chunk.metadata['source']} | {len(chunk.page_content)} characters ---")
    print(chunk.page_content)
    print()