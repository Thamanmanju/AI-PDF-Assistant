
import re


STOP_WORDS = {
    "how", "do", "does", "the", "is", "are",
    "a", "an", "of", "in", "to", "for",
    "what", "when", "where", "who", "why",
    "and", "or", "on", "with", "i", "you",
    "they", "we", "it", "this", "that",
    "company", "companies", "s"
}


def tokenize(text):
    """Extract meaningful words from text."""

    words = re.findall(r"\b[a-z0-9]+\b", text.lower())

    return {
        word for word in words
        if word not in STOP_WORDS
    }


def search_chunks(query, chunks, top_k=3, min_coverage=0.75):
    """Find relevant chunks using keyword coverage."""

    query_words = tokenize(query)

    if not query_words:
        return []

    results = []

    for chunk in chunks:

        chunk_words = tokenize(chunk)

        matched_words = query_words.intersection(chunk_words)

        score = len(matched_words)

        coverage = score / len(query_words)

        if coverage >= min_coverage and score > 0:

            results.append((score, coverage, chunk))

    # Rank by coverage, then by matching word count
    results.sort(
        key=lambda item: (item[1], item[0]),
        reverse=True
    )

    return [
        (score, chunk)
        for score, coverage, chunk in results[:top_k]
    ]
