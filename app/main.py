from fastapi import Depends, FastAPI
from pydantic import BaseModel

from app.auth import get_current_member
from app.qa import SaccoQAEngine
from app.store import TenantDocumentStore

app = FastAPI(title="SACCO Multi-Tenant Policy QA")
store = TenantDocumentStore()
qa_engine = SaccoQAEngine(store)


class AskRequest(BaseModel):
    question: str


@app.post("/ask")
def ask_policy(payload: AskRequest, member: dict = Depends(get_current_member)):
    return qa_engine.answer(sacco_id=member["sacco_id"], question=payload.question)
