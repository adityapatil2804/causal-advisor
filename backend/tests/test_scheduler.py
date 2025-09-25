from app.planner.scheduler import schedule_day

def test_plan_has_hours():
    state = {"sleep_hours":7.5, "mood":4, "weather":"cool", "preferences":{"morning_run":True}, "constraints":{"nutrition":{"lunch":[12,14]}}}
    calendar = [{"start":"10:00","end":"11:00","title":"Standup"}]
    tasks = [{"title":"Math Rev","difficulty":3,"duration":120,"deadline":"2025-10-01","category":"study"}]
    plan = schedule_day(state, calendar, tasks)
    assert len(plan) == 18  # 06..23
    assert any(s["activity"].startswith("STUDY") for s in plan)
