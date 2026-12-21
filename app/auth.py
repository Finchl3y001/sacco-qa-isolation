from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

security = HTTPBearer()

TOKEN_TO_MEMBER = {
    "tok_umoja_alice": {"member_id": "U-101", "sacco_id": "umoja"},
    "tok_mwangaza_bob": {"member_id": "M-202", "sacco_id": "mwangaza"},
}


def get_current_member(
    credentials: HTTPAuthorizationCredentials = Depends(security),
) -> dict:
  member = TOKEN_TO_MEMBER.get(credentials.credentials)
  if not member:
    raise HTTPException(
        status_code=401, detail="Invalid or missing member token."
    )
  return member
