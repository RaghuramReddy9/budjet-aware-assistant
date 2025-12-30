from typing import Dict


# Simple in-memory cache 
RESPONSE_CACHE: Dict[str, str] = {}

def normalize_query(query: str) -> str:
    return query.strip().lower()


def get_cached_response(query: str):
    return RESPONSE_CACHE.get(query)


def set_cached_response(query: str, response: str):
    RESPONSE_CACHE[query] = response    

