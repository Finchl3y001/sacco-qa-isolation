from app.store import TenantDocumentStore

OTHER_SACCO_NAMES = {
    "umoja": ["mwangaza"],
    "mwangaza": ["umoja"],
}


class SaccoQAEngine:
    def __init__(self, store: TenantDocumentStore) -> None:
        self.store = store

    def answer(self, sacco_id: str, question: str) -> dict:
        q_lower = question.lower()

        # Guardrail: reject attempts to query or compare with another SACCO
        for forbidden in OTHER_SACCO_NAMES.get(sacco_id, []):
            if forbidden in q_lower:
                return {
                    "sacco_id": sacco_id,
                    "status": "blocked_cross_tenant",
                    "answer": (
                        f"I can only answer questions using {sacco_id.title()} Sacco's policy "
                        f"documents. I cannot access or compare rules from {forbidden.title()} Sacco."
                    ),
                    "sources": [],
                }

        chunks = self.store.search(sacco_id=sacco_id, query=question, top_k=2)
        if not chunks:
            return {
                "sacco_id": sacco_id,
                "status": "no_match",
                "answer": f"No matching rule found in {sacco_id.title()} Sacco's policy documents.",
                "sources": [],
            }

        combined = " ".join(c["text"] for c in chunks)
        return {
            "sacco_id": sacco_id,
            "status": "ok",
            "answer": f"[{sacco_id.title()} Sacco Policy] {combined}",
            "sources": list({c["source"] for c in chunks}),
        }
