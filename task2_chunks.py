import re

def word_spans(text):
    return [(m.start(), m.end()) for m in re.finditer(r"\S+", text)]


def windows(text, size=40, overlap=10, offset=0):

    if size <= 0 or not 0 <= overlap < size:
        raise ValueError("Invalid overlap")

    spans = word_spans(text)
    result = []

    for i in range(0, len(spans), size - overlap):

        j = min(i + size, len(spans))

        result.append((
            offset + spans[i][0],
            offset + spans[j-1][1]
        ))

        if j == len(spans):
            break

    return result


def sentence_chunks(text, size=40):

    if size <= 0:
        raise ValueError("Size must be positive")

    cuts = [0] + [
        m.end() for m in re.finditer(r"[.!?]\s+", text)
    ] + [len(text)]

    out = []
    pending = None
    count = 0

    for a, b in zip(cuts, cuts[1:]):

        segment = text[a:b]
        n = len(segment.split())

        if not n:
            continue

        if n > size:

            if pending is not None:
                out.append(pending)

            out.extend(windows(segment, size, 0, a))
            pending = None
            count = 0

        elif pending is not None and count + n <= size:

            pending = (pending[0], b)
            count += n

        else:

            if pending is not None:
                out.append(pending)

            pending = (a, b)
            count = n

    if pending is not None:
        out.append(pending)

    return out


def make_chunks(docs, strategy):

    result = []

    for doc_id, text in docs.items():

        if strategy == "sentence":
            spans = sentence_chunks(text)
        else:
            spans = windows(text, 40, int(strategy))

        for i, (a, b) in enumerate(spans):

            result.append({
                "id": f"{doc_id}:{i}",
                "doc": doc_id,
                "start": a,
                "end": b,
                "text": text[a:b]
            })

    return result


if __name__ == "__main__":

    docs = {
        "doc1": "Students must submit assignments before the deadline. Illness is an exception if medical evidence is provided. " * 10,

        "doc2": "Students can reset passwords using the recovery link. They should keep their recovery codes private. " * 10,

        "doc3": "The university allows online fee payment through the student portal. Students must verify their payment receipt. " * 10
    }

    for strategy in ["0", "10", "sentence"]:

        chunks = make_chunks(docs, strategy)

        print("\nStrategy:", strategy)
        print("Total chunks:", len(chunks))

        for c in chunks:
            print(c["id"], c["start"], c["end"])
            print(c["text"][:100])

    assert windows("") == []
    assert windows("short text") == [(0, 10)]

    try:
        windows("a b", 2, 2)
    except ValueError:
        print("\nInvalid overlap detected.")

    long = " ".join(["word"] * 95) + "."

    assert all(
        len(long[a:b].split()) <= 40
        for a, b in sentence_chunks(long)
    )

    print("\nAll tests passed.")