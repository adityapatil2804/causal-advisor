
# Causality-Aware Daily Decision Advisor

**Stack**: FastAPI (Python 3.11) • SQLite • Next.js (React + TS) • Tailwind • DoWhy (stub v1) • XGBoost/Optuna (scaffolded for v2)

## ✨ What it does (v1, daily schedule)
- Generates a **daily plan timeline (hourly)** for sleep/workout/study blocks.
- Uses inputs: **Calendar**, **Weather (manual for now)**, **Sleep**, **Mood**, **Task list**, **Past adherence**.
- Applies constraints: **fixed events, preferences, work/sleep limits, nutrition windows**.
- Shows **task completion rate by time-of-day** (metric scaffold).
- Lightweight **causal reasoning** (SCM stubs + rule engine). Upgradable to uplift/bandits later.
- Feedback with **thumbs up/down**.

## 🚀 Quickstart (local laptop)
### Backend
```bash
cd backend
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
- API root: http://localhost:8000
- Docs: http://localhost:8000/docs

### Frontend
```bash
cd frontend
npm i
npm run dev
```
- App: http://localhost:3000

## 📁 Repo Layout
```
backend/
  app/
    main.py
    deps.py
    models.py
    schema.py
    db.py
    planner/
      __init__.py
      causal.py
      constraints.py
      scheduler.py
    routers/
      __init__.py
      plan.py
      feedback.py
      bootstrap.py
  tests/
    test_scheduler.py
  requirements.txt
frontend/
  package.json
  next.config.js
  tsconfig.json
  postcss.config.js
  tailwind.config.ts
  app/page.tsx
  app/layout.tsx
  styles/globals.css
  components/Timeline.tsx
  components/FeedbackBar.tsx
  lib/api.ts
docs/
  architecture.md
data/
  seed_tasks.csv
  seed_calendar.csv
  seed_adherence.csv
docker-compose.yml
Dockerfile.backend
Dockerfile.frontend
.github/workflows/ci.yml
.env.example
```

## 🧠 Roadmap
- v1 (2–3 weeks): nicer UI, metrics, import GCal, better constraint solver, causal graph visual hints.
- v2: uplift modeling (intervention selection), bandits, scheduling under uncertainty, weather API, auth.

## 📝 License
MIT
