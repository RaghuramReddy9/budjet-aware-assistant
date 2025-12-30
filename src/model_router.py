from typing import Literal
from src.query_classifier import classify_query


ModelTier = Literal[
    "small",
    "medium",
    "large",
]

QueryType = Literal[
    "faq",
    "support_issue",
    "complex_reasoning",
    "unknown",
]

ROUTING_TABLE = {
    "faq": "small",
    "support_issue": "medium",
    "complex_reasoning": "large",
    "unknown": "small",  # default to small for unknown queries
}


def route_model(query: str) -> ModelTier:
    """
    Routes the query to the appropriate model tier based on its classification.
    """

    query_type: QueryType = classify_query(query)
    return ROUTING_TABLE.get(query_type, "small")


if __name__ == "__main__":
    # Example usage
    test_queries = [
        "What are your support hours?",
        "I can't login to my account",
        "Why was I charged twice last month?",
        "Something feels off",
    ]

    for q in test_queries:
        tier = route_model(q)
        print(f"Query: {q}")
        print(f"→ Routed to model tier: {tier}\n")                                