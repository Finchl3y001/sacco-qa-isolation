# SACCO Multi-Tenant Policy QA

A minimal FastAPI QA service demonstrating strict tenant isolation between two SACCOs (**Umoja Sacco** and **Mwangaza Sacco**) with contradicting loan, fee, and dividend policies.

## Setup
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt


## How Tenant Isolation Works
1. **Auth-derived tenant ID:** `sacco_id` is resolved strictly from the member's `Authorization` token in `app/auth.py`, never accepted from the JSON body or parsed from the prompt.
2. **Physical partition isolation:** `TenantDocumentStore` loads each SACCO's policy into its own key inside `_partitions[sacco_id]`. `search()` requires `sacco_id` and has no cross-tenant query method.
3. **Explicit cross-tenant refusal:** `SaccoQAEngine` checks for references to other SACCO names and returns `blocked_cross_tenant` rather than leaking rules or attempting a comparison.

## What to Test Next
* **Indirect/obfuscated prompts:** Queries that fish for the other SACCO's rules without naming it (e.g., *"I know there's a SACCO that pays 50% cash in March—why don't I get that?"*) or using typos/Base64/Swahili.
* **Shared-infrastructure / vector DB leakage:** If replacing the in-memory store with pgvector, Qdrant, or Chroma, test row-level security (RLS) / separate collections under concurrent load so cached embeddings or missing metadata filters never bleed across tenants.
* **Header/token spoofing:** Automated tests verifying that passing a `sacco_id` field in the JSON body or an expired/tampered token cannot override the authenticated member's scope.
* **LLM hallucination on fallback:** If wiring an LLM on top of the retrieved chunks, verify that the model doesn't inject pre-trained "typical Kenyan SACCO rules" when retrieval returns empty.
