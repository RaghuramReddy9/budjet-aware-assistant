from src.cost_config import MODEL_PRICING


def estimate_cost(
        model_tier: str,
        input_tokens: int,
        output_tokens: int,
) -> float:
    """
    Estimate the cost of a model call based on token usage and model tier.
    """
    pricing = MODEL_PRICING[model_tier]

    input_cost = (input_tokens / 1000) * pricing["input_per_1k_tokens"]
    output_cost = (output_tokens / 1000) * pricing["output_per_1k_tokens"]

    total_cost = round(input_cost + output_cost, 6)
    return total_cost