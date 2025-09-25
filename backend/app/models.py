from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean
from .db import Base

class Feedback(Base):
    __tablename__ = "feedback"
    id = Column(Integer, primary_key=True, index=True)
    ts = Column(DateTime)
    slot = Column(String, index=True)  # e.g., '2025-09-25 09:00'
    decision = Column(String)  # e.g., 'RUN', 'STUDY', 'MEETING'
    up = Column(Boolean)

class Adherence(Base):
    __tablename__ = "adherence"
    id = Column(Integer, primary_key=True, index=True)
    slot = Column(String, index=True)      # hourly slot
    completed = Column(Boolean)
    activity = Column(String)

class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    difficulty = Column(Integer)  # 1-5
    duration = Column(Integer)    # minutes
    deadline = Column(String)     # ISO date
    category = Column(String)     # study/workout/etc.
