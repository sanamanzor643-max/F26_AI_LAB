import json

from task2_chunks import make_chunks
from lab6_search import Retriever

with open("corpus.json", encoding="utf-8") as f:
    docs = json.load(f)

engine = Retriever(
    make_chunks(docs, "sentence"),
    "embedding"
)

print("Evidence assistant. Type exit to stop.")

while True:

    query = input("Question: ")

    if query.strip().lower() == "exit":
        break

    hits = engine.search(query, k=3)

    if not hits:
        print("No candidate evidence.")
        continue

    print("\nCandidate evidence:")

    for i, (r, score) in enumerate(hits, 1):
        print(
            i, r["id"],
            "Score:", round(score, 3),
            "Characters:", r["start"], r["end"]
        )

    choice = input("Choose 1-3 or press Enter: ")

    if choice.isdigit() and 1 <= int(choice) <= len(hits):

        r, score = hits[int(choice)-1]

        print("Evidence:", r["text"])
        print("Source:", r["doc"])
        print("Offsets:", r["start"], r["end"])

    else:
        print("No answer selected.")