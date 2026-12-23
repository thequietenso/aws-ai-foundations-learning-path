#!/usr/bin/env python3
"""Retrieval-only teaching demo: no embeddings, no LLM, no network."""
import argparse
import re

# Original synthetic public toy material: no real people or private information.
DOCUMENTS = (
    {"id": "TOY-01", "text": "The toy library lends books. Return borrowed books at the library desk."},
    {"id": "TOY-02", "text": "The toy garden collects rainwater. Garden seedlings need water and sunlight."},
    {"id": "TOY-03", "text": "The toy bicycle workshop checks brakes. Bicycle tires need air before a ride."},
    {"id": "TOY-04", "text": "The toy bakery sells bread. Bread dough contains flour and water."},
)
EVALUATION_CASES = (
    ("library books", {"TOY-01"}),
    ("garden seedlings", {"TOY-02"}),
    ("bicycle brakes", {"TOY-03"}),
    ("water", {"TOY-02", "TOY-04"}),
)


def tokenize(text):
    """Lowercase ASCII words; no stemming, semantic matching or stopword removal."""
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def retrieve(query, k=2):
    """Rank positive word-overlap counts, breaking ties by source ID."""
    if k < 1:
        raise ValueError("k must be positive")
    terms = tokenize(query)
    hits = []
    for document in DOCUMENTS:
        overlap = terms & tokenize(document["text"])
        if overlap:
            hits.append({**document, "score": len(overlap), "matched": sorted(overlap)})
    return sorted(hits, key=lambda hit: (-hit["score"], hit["id"]))[:k]


def recall_at_k(retrieved_ids, expected_ids, k):
    """Unique expected IDs found in the first k results / all expected IDs."""
    expected = set(expected_ids)
    if k < 1 or not expected:
        raise ValueError("Positive k and nonempty expected IDs are required")
    return len(set(retrieved_ids[:k]) & expected) / len(expected)


def evaluate(k=2):
    cases = []
    for query, expected in EVALUATION_CASES:
        hits = retrieve(query, k)
        ids = [hit["id"] for hit in hits]
        cases.append({"query": query, "expected": sorted(expected), "retrieved": ids,
                      "recall": recall_at_k(ids, expected, k)})
    return {"cases": cases, "mean_recall": sum(case["recall"] for case in cases) / len(cases)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", default="library books", help="Try synonyms or an empty string")
    parser.add_argument("--k", type=int, default=2)
    args = parser.parse_args(argv)
    if args.k < 1:
        parser.error("--k must be positive")
    print("Retrieval-only toy: no embeddings, no LLM, no generated answer; not production RAG.")
    print(f"Query: {args.query!r}; k={args.k}")
    hits = retrieve(args.query, args.k)
    for hit in hits:
        print(f"[{hit['id']}] overlap={hit['score']}; matched={', '.join(hit['matched'])}")
        print(f"  Evidence: {hit['text']}")
    if not hits:
        print("No evidence: query is empty or has no lexical overlap. Do not invent an answer.")
    print("\nFixed toy evaluation (not a production benchmark):")
    report = evaluate(args.k)
    for case in report["cases"]:
        print(f"  {case['query']!r}: expected={case['expected']}; retrieved={case['retrieved']}; "
              f"recall@{args.k}={case['recall']:.2f}")
    print(f"Mean recall@{args.k}: {report['mean_recall']:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
