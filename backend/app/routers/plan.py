from fastapi import APIRouter, Depends
from ..schema import PlanRequest, PlanResponse, PlanSlot
from ..planner.scheduler import schedule_day
from ..deps import get_db

router = APIRouter()

@router.post("/generate", response_model=PlanResponse)
def generate_plan(req: PlanRequest, db=Depends(get_db)):
    cal = [c.model_dump() for c in req.calendar]
    tks = [t.model_dump() for t in req.tasks]
    plan = schedule_day(req.state.model_dump(), cal, tks)
    return {"date": req.state.date, "slots": [PlanSlot(**p) for p in plan]}
