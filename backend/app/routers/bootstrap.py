from fastapi import APIRouter
import pandas as pd
from pathlib import Path

router = APIRouter()

@router.get("/seed")
def get_seed():
    base = Path(__file__).resolve().parents[3] / "data"
    tasks = pd.read_csv(base / "seed_tasks.csv").to_dict(orient="records")
    cal = pd.read_csv(base / "seed_calendar.csv").to_dict(orient="records")
    adh = pd.read_csv(base / "seed_adherence.csv").to_dict(orient="records")
    return {"tasks": tasks, "calendar": cal, "adherence": adh}
