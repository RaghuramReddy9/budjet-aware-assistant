

def generate_response(query: str, model_tier: str) -> str:
    """Simulate an LLM response."""
    return f"[{model_tier.upper()} MODEL RESPONSE] Answer to: {query}"