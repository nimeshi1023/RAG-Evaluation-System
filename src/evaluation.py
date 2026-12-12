
def precision_at_k(retrieved, relevant, k):

    retrieved_top_k = retrieved[:k]

    if k == 0:
        return 0

    relevant_count = sum(
        1 for doc_id in retrieved_top_k
        if doc_id in relevant
    )

    return relevant_count / k


def recall_at_k(retrieved, relevant, k):

    if not relevant:
        return None

    retrieved_top_k = retrieved[:k]

    relevant_count = sum(
        1 for doc_id in retrieved_top_k
        if doc_id in relevant
    )

    return relevant_count / len(relevant)


def reciprocal_rank(retrieved, relevant):

    for rank, doc_id in enumerate(retrieved, start=1):

        if doc_id in relevant:
            return 1 / rank

    return 0


def mean_reciprocal_rank(all_results):

    if not all_results:
        return 0

    scores = [
        reciprocal_rank(retrieved, relevant)
        for retrieved, relevant in all_results
    ]

    return sum(scores) / len(scores)
