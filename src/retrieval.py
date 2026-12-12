
import faiss
import numpy as np

def create_vector_index(embeddings):

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    index.add(
        np.asarray(embeddings, dtype="float32")
    )

    return index


def retrieve_documents(query, model, index, chunks, k=3):

    query_embedding = model.encode(
        [query],
        normalize_embeddings=True
    )

    scores, indices = index.search(
        np.asarray(query_embedding, dtype="float32"),
        k
    )

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        results.append({
            "chunk": chunks[idx],
            "score": float(score)
        })

    return results
