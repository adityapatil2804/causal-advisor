from fastapi import APIRouter, Depends
from pydantic import BaseModel
from datetime import datetime
from sqlalchemy.orm import Session
from ..deps import get_db
from ..models import Feedback
from ..db import Base, engine

Base.metadata.create_all(bind=engine)

router = APIRouter()

class FeedbackIn(BaseModel):
    slot: str
    decision: str
    up: bool

@router.post("")
def submit_feedback(payload: FeedbackIn, db: Session = Depends(get_db)):
    fb = Feedback(ts=datetime.utcnow(), slot=payload.slot, decision=payload.decision, up=payload.up)
    db.add(fb)
    return {"ok": True}
