from pydantic import BaseModel
from typing import List, Optional

class InputState(BaseModel):
    date: str                        # 'YYYY-MM-DD'
    location: str = "Pune"
    weather: Optional[str] = None    # 'cool', 'hot', 'rainy' (manual v1)
    sleep_hours: float
    mood: int                        # 1-5
    preferences: Optional[dict] = None
    constraints: Optional[dict] = None

class CalendarEvent(BaseModel):
    start: str
    end: str
    title: str

class TaskItem(BaseModel):
    title: str
    difficulty: int
    duration: int
    deadline: str
    category: str

class PlanSlot(BaseModel):
    time: str               # 'HH:00'
    activity: str
    reason: str

class PlanResponse(BaseModel):
    date: str
    slots: List[PlanSlot]

class PlanRequest(BaseModel):
    state: InputState
    calendar: List[CalendarEvent]
    tasks: List[TaskItem]
