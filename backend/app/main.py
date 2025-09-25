from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import plan, feedback, bootstrap

app = FastAPI(title="Causality-Aware Daily Decision Advisor", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(plan.router, prefix="/plan", tags=["plan"])
app.include_router(feedback.router, prefix="/feedback", tags=["feedback"])
app.include_router(bootstrap.router, prefix="/bootstrap", tags=["bootstrap"])

@app.get("/")
def root():
    return {"ok": True, "service": "advisor", "version": "0.1.0"}
