from datetime import timedelta
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from ...auth import create_access_token
from ...schemas import Token

router = APIRouter()


class TokenRequest(BaseModel):
    client_id: str
    secret: str


@router.post("/token", response_model=Token)
async def login_for_access_token(req: TokenRequest):
    if not req.client_id or not req.secret:
        raise HTTPException(status_code=400, detail="Invalid client credentials")

    access_token = create_access_token(data={"sub": req.client_id})
    return {"access_token": access_token, "token_type": "bearer"}
