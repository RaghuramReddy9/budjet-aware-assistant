from typing import Literal


QueryType = Literal[
    "faq",
    "support_issue",
    "complex_reasoning",
    "unknown",
]


WEIGHTS = {
    "faq_length": 2,
    "faq_keyword": 1,
    "support_keyword": 2,
    "reasoning_keyword": 3,
    "long_query": 2,
}


def classify_query(query: str) -> QueryType:
    """
    Score-based query classifier.
    Uses multiple signals instead of early returns.
    """

    if not query or not query.strip():
        return "unknown"

    q = query.lower().strip()
    # small typo normalization for common misspellings / contractions
    import re
    typo_map = {
        "whar": "what",
        "cant": "can't",
        "cant't": "can't",
        "dont": "don't",
    }
    for k, v in typo_map.items():
        q = re.sub(r"\b" + re.escape(k) + r"\b", v, q)

    words = q.split()
    word_count = len(words)

    # Initialize scores
    scores = {
        "faq": 0,
        "support_issue": 0,
        "complex_reasoning": 0,
    }

    # FAQ signals
    faq_keywords = [
        "hours",
        "time",
        "location",
        "price",
        "cost",
        "contact",
        "support",
    ]

    for kw in faq_keywords:
        if kw in q:
            scores["faq"] += WEIGHTS["faq_keyword"]

    # Support issue signals (strong vs weak)
    support_strong = [
        "account",
        "login",
        "password",
        "reset",
        "billing",
        "charged",
        "subscription",
        "payment",
    ]
    support_weak = ["invoice", "refund", "error", "issue"]

    for kw in support_strong:
        if kw in q:
            scores["support_issue"] += WEIGHTS["support_keyword"]

    for kw in support_weak:
        if kw in q:
            scores["support_issue"] += max(1, WEIGHTS["support_keyword"] - 1)

    # Complex reasoning signals
    reasoning_keywords = [
        "why",
        "how",
        "explain",
        "analyze",
        "compare",
        "difference",
        "reason",
    ]

    for kw in reasoning_keywords:
        if kw in q:
            scores["complex_reasoning"] += WEIGHTS["reasoning_keyword"]

    if word_count > 20:
        scores["complex_reasoning"] += WEIGHTS["long_query"]

    # Boosts for question punctuation / starting question words
    if "?" in query:
        scores["faq"] += WEIGHTS["faq_length"]

    question_words = {"what", "when", "where", "who", "which", "is", "are", "do", "does", "can", "could", "should"}
    if words and words[0] in question_words:
        scores["faq"] += WEIGHTS["faq_length"]

    # Decision logic
    best_label = max(scores, key=scores.get)
    best_score = scores[best_label]

    # Confidence threshold: require a reasonably strong signal
    threshold = max(3, WEIGHTS["reasoning_keyword"])
    if best_score < threshold:
        return "unknown"

    return best_label


# Example usage
if __name__ == "__main__":
    test_queries = [
        "what are the best time i can get you- like what the ur business hours?",
        "why i am not able to login to my account?",
        "why i was charged extra this month?",
        "if i ask something its never getting replied",
    ]

    for query in test_queries:
        classification = classify_query(query)
        print(f"Query: '{query}' => Classification: '{classification}'")
