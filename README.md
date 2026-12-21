# SACCO Multi-Tenant Policy QA

A minimal FastAPI QA service demonstrating strict tenant isolation between two SACCOs (**Umoja Sacco** and **Mwangaza Sacco**) with contradicting loan, fee, and dividend policies.

## Setup
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
