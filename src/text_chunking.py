
def create_chunks(documents, chunk_size=500, overlap=100):

    chunks = []

    for doc in documents:
        words = doc["text"].split()

        start = 0

        while start < len(words):
            end = start + chunk_size

            chunk_text = " ".join(words[start:end])

            chunks.append({
                "chunk_id": len(chunks),
                "document_id": doc["document_id"],
                "page": doc["page"],
                "text": chunk_text
            })

            start += chunk_size - overlap

    return chunks
