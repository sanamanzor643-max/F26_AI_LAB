import json
from pathlib import Path

docs = {
    "late": "Late submission is normally penalized. Illness extensions require medical evidence before the deadline. Students must contact the department for approval. " * 10,

    "password": "A forgotten password can be reset using the recovery link. Never share recovery codes. Students should keep their accounts secure. " * 10,

    "assignment": "Assignments must be uploaded through the learning portal. Submit the final file as a PDF. Check your uploaded file before the deadline. " * 10,

    "contractor": "Contractors can work remotely only if the signed contract permits it. Employee rules do not apply to contractors. " * 10,

    "printer": "For blank printer pages, check ink levels and run the cleaning utility. Print a test page afterwards. Contact IT support if the problem continues. " * 10
}

questions = [
    ("What is required for illness extensions?", "late", "dev"),
    ("How do I reset my password?", "password", "dev"),
    ("Where do I upload assignments?", "assignment", "dev"),
    ("Can contractors work remotely?", "contractor", "dev"),
    ("What do I do for blank printer pages?", "printer", "test"),
    ("How can I recover my login access?", "password", "test"),
    ("How should I submit my coursework?", "assignment", "test"),
    ("What proof is needed when I was ill?", "late", "test"),
    ("What are tomorrow's flight prices?", None, "test"),
    ("Who won the football match?", None, "test")
]

queries = []

for q, doc, split in questions:

    queries.append({
        "query": q,
        "doc": doc,
        "evidence": None if doc is None else docs[doc].split(". ")[1] if doc == "late" else None,
        "split": split
    })

# Set exact evidence for answerable questions
evidence = {
    "late": "Illness extensions require medical evidence before the deadline.",
    "password": "A forgotten password can be reset using the recovery link.",
    "assignment": "Assignments must be uploaded through the learning portal.",
    "contractor": "Contractors can work remotely only if the signed contract permits it.",
    "printer": "For blank printer pages, check ink levels and run the cleaning utility."
}

for q in queries:
    if q["doc"] is not None:
        q["evidence"] = evidence[q["doc"]]

Path("corpus.json").write_text(
    json.dumps(docs, indent=2),
    encoding="utf-8"
)

Path("queries.json").write_text(
    json.dumps(queries, indent=2),
    encoding="utf-8"
)

print("Dataset created successfully!")