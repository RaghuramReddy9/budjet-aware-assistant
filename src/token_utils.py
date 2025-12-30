def estimate_tokens(text: str) -> int:
    """
    Very rough token estimation.
    Approx: 1 token ≈ 0.75 words
    """
    word_count = len(text.split())
    return int(word_count / 0.75) + 1
