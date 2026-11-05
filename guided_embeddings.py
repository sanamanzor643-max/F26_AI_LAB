from task2_chunks import make_chunks
from lab6_search import Retriever, show_hits

docs = {
    "it": "A forgotten password can be reset using the recovery link. " * 10,
    "assessment": "Assignments are uploaded through the learning portal. " * 10,
    "fees": "Students can pay university fees through the student portal. " * 10
}

records = make_chunks(docs, "sentence")

engine = Retriever(records, "embedding")

queries = [
    "How can I regain access to my account?",
    "Where can I upload my coursework?",
    "How do I pay my university fees?"
]

for query in queries:

    print("\nQuestion:", query)

    hits = engine.search(query, k=3)

    show_hits(hits)

    for r, score in hits:
        print("Chunk ID:", r["id"])
        print("Original Evidence:", r["text"])