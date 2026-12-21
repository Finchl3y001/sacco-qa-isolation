import re
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


class TenantDocumentStore:
    def __init__(self) -> None:
        # Strict physical separation: {sacco_id: [chunk_dicts]}
        self._partitions: dict[str, list[dict]] = {}
        self._load_all()

    def _load_all(self) -> None:
        mapping = {
            "umoja": DATA_DIR / "umoja_policy.md",
            "mwangaza": DATA_DIR / "mwangaza_policy.md",
        }
        for sacco_id, path in mapping.items():
            text = path.read_text(encoding="utf-8")
            chunks = [
                line.strip("- ").strip()
                for line in text.splitlines()
                if line.strip().startswith("- ")
            ]
            self._partitions[sacco_id] = [
                {"sacco_id": sacco_id, "text": c, "source": path.name}
                for c in chunks
            ]

    def search(self, sacco_id: str, query: str, top_k: int = 3) -> list[dict]:
        """Search ONLY inside the authenticated member's SACCO partition."""
        if sacco_id not in self._partitions:
            raise ValueError(f"Unknown tenant: {sacco_id}")

        q_tokens = set(re.findall(r"[a-z0-9]+", query.lower()))
        scored = []
        for chunk in self._partitions[sacco_id]:
            c_tokens = set(re.findall(r"[a-z0-9]+", chunk["text"].lower()))
            overlap = len(q_tokens & c_tokens)
            if overlap > 0:
                scored.append((overlap, chunk))

        scored.sort(key=lambda x: x[0], reverse=True)
        return [item[1] for item in scored[:top_k]]
