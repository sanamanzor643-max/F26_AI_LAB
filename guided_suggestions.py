from task2_chunks import make_chunks
from lab6_search import Retriever, show_hits

docs = {
    "it": "A forgotten password can be reset using the recovery link. " * 10,
    "assessment": "Assignments are uploaded through the learning portal. " * 10,
    "fees": "Students can pay university fees through the student portal. " * 10
}

records = make_chunks(docs, "sentence")

for backend in ["tfidf", "embedding"]:

    engine = Retriever(records, backend)

    print("\nBackend:", backend)

    query = "How can I regain access to my account?"

    hits = engine.search(query, k=3)

    show_hits(hits)