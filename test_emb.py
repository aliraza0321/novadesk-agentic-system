import numpy as np

from embeddings import get_embeddings

emb = get_embeddings()

question = emb.embed_query("How many sick days do I get?")
related = emb.embed_query("Sick leave is 10 working days per year")
unrelated = emb.embed_query("The office opens at 9 AM")


def similarity(a, b):
    a, b = np.array(a), np.array(b)
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


print("Vector length:", len(question))
print("Question vs related sentence:  ", round(similarity(question, related), 3))
print("Question vs unrelated sentence:", round(similarity(question, unrelated), 3))