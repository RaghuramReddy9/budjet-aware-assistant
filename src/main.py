from src.model_router import route_model
from src.cost_calculator import estimate_cost
from src.token_utils import estimate_tokens
from src.cache import get_cached_response, set_cached_response, normalize_query
from src.model_simulator import generate_response


def handle_query(query: str):
    """
    Handle an incoming query:
    1. Check cache for existing response.
    2. Route to appropriate model tier.
    3. Estimate tokens and cost.
    4. Simulate response generation.
    5. Cache and return the response.
    """
    # Check cache
    key = normalize_query(query)
    cached = get_cached_response(key)
    if cached:
        print("Query:", query)
        print("Cache hit ✅")
        print("Response:", cached)
        print("Cost avoided: $0.00")
        print("-" * 50)
        return
    
    # Route model
    model_tier = route_model(query)

    # Estimate  tokens
    input_tokens = estimate_tokens(query)
    output_tokens = int(input_tokens * 1.2)  # simulate response size

    # Estimate cost
    cost = estimate_cost(
        model_tier=model_tier,
        input_tokens=input_tokens,
        output_tokens=output_tokens,
    )
    
    # Generate response
    response = generate_response(query, model_tier)

    # store in cache
    set_cached_response(key, response)

    # Output results
    print("Query:", query)
    print("Cache miss ❌")
    print("Model Tier:", model_tier)
    print("Estimated Input Tokens:", input_tokens)
    print("Estimated Output Tokens:", output_tokens)
    print("Estimated Cost ($):", cost)
    print("Response:", response)
    print("-" * 50)


if __name__ == "__main__":
    queries = [
        "What are your support hours?",
        "What are your support hours?",
        "I can't login to my account",
        "I can't login to my account",
    ]   

    for q in queries:
        handle_query(q)