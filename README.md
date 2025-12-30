# Budget-Aware Support Bot  
### Cost-Optimized Generative AI System

## Problem Statement

Customer-support GenAI systems often become **expensive and slow** because every user query is sent to a large language model, even when the question is simple or repeated.  
At scale, this leads to unpredictable costs, higher latency, and poor budget control.

## Solution Overview

This project implements a **budget-aware GenAI pipeline** that intelligently controls cost and latency by:

- Classifying incoming user queries
- Routing queries to appropriate model tiers
- Estimating token usage and inference cost
- Caching responses to eliminate redundant inference

The system demonstrates how real-world GenAI applications are designed for **cost efficiency, scalability, and observability**.

---

## System Architecture
```pgsql
User Query
   ↓
Cache Check
   ├─ Hit → Return cached response (cost = $0)
   └─ Miss
        ↓
Query Classification
        ↓
Model Routing (small / medium / large)
        ↓
Token Estimation
        ↓
Cost Estimation
        ↓
Response Generation
        ↓
Cache Store
```

---

## Key Features

- **Query Classification**
  - Categorizes queries into:
    - FAQ
    - Support Issue
    - Complex Reasoning
    - Unknown
- **Model Routing**
  - Routes queries to:
    - Small model (cheap & fast)
    - Medium model (balanced)
    - Large model (high reasoning)
- **Token Estimation**
  - Estimates input and output tokens per request
- **Cost Estimation**
  - Calculates estimated inference cost based on model tier
- **Response Caching**
  - Repeated queries are served instantly with **zero cost**
- **Clear Logging**
  - Shows routing decisions, cost incurred, and cost avoided

---

## Business Value

- Reduces GenAI inference costs significantly
- Improves response latency for repeated queries
- Enables predictable and auditable AI spending
- Mirrors real SaaS and enterprise GenAI architectures
- Demonstrates production-level decision-making, not just API usage

---

## Tech Stack

- **Python**
- Modular `src/` project structure
- Rule-based query classification
- Policy-based model routing
- In-memory caching (for demonstration)
- Simulated LLM responses (API-agnostic)

---

## How to Run

From the project root:

```bash
python -m src.main
```

---

## Example Output
```yaml
Query: What are your support hours?
Cache miss ❌
Model Tier: small
Estimated Cost: $0.000012

Query: What are your support hours?
Cache hit ✅
Cost avoided: $0.00
```

---

## Design Decisions
- Rule-based classification was chosen for speed, explainability, and zero cost

- Routing policy is data-driven, not hardcoded logic

- Caching is checked before inference to maximize savings

- Token and cost estimation is simulated to focus on system behavior rather than vendor APIs

---

## Future Enhancements
- Replace in-memory cache with Redis

- Add TTL-based cache eviction

- Use real LLM APIs and tokenizers

- Introduce budget thresholds and alerts

- Add request-level observability and dashboards

---

## What This Project Demonstrates
This project showcases how to think like a Generative AI Engineer, focusing on:
- cost control

- scalability

- explainability

- real-world system design
It goes beyond building a chatbot and instead demonstrates how GenAI systems are made production-ready.

---

## Author

**Raghuramreddy Thirumalareddy**

Aspiring Generative AI Engineer focused on building **production-grade GenAI systems** 

🔗 GitHub: https://github.com/RaghuramReddy9  
🔗 LinkedIn: https://www.linkedin.com/in/raghuramreddy-ai

---