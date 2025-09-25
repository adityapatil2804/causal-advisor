from typing import List, Dict
from datetime import datetime
from .causal import energy_from_sleep, focus_score, run_window

HOURS = [f"{h:02d}:00" for h in range(6, 24)]  # 06:00..23:00

def schedule_day(state: dict, calendar: List[dict], tasks: List[dict]) -> List[dict]:
    # Build availability
    busy = set()
    for ev in calendar:
        sh = int(ev['start'].split(':')[0]); eh = int(ev['end'].split(':')[0])
        for h in range(sh, eh):
            busy.add(f"{h:02d}:00")

    # Scores
    energy = energy_from_sleep(state.get("sleep_hours", 7.0))
    focus = focus_score(energy, state.get("mood", 3))

    # Preferences & limits
    prefs = state.get("preferences", {})
    no_late_coding = prefs.get("no_late_coding", True)
    morning_run = prefs.get("morning_run", True)
    nutrition = state.get("constraints", {}).get("nutrition", {"lunch":[12,14]})

    plan = []
    # Allocate: meetings first
    for h in HOURS:
        if h in busy:
            plan.append({"time": h, "activity": "MEETING", "reason": "Fixed calendar event"})
        else:
            plan.append({"time": h, "activity": "FREE", "reason": "Available"})

    # Insert lunch window
    l0,l1 = nutrition.get("lunch",[12,14])
    for i,slot in enumerate(plan):
        hh = int(slot["time"][:2])
        if l0<=hh<l1 and slot["activity"]=="FREE":
            plan[i] = {"time": slot["time"], "activity":"LUNCH", "reason":"Nutrition window"}

    # Schedule run (if morning & weather ok, else evening)
    placed_run = False
    if morning_run and state.get("weather","cool") in ("cool","cloudy","rainy"):
        for i,slot in enumerate(plan):
            hh = int(slot["time"][:2])
            if 6<=hh<=8 and slot["activity"]=="FREE":
                plan[i] = {"time": slot["time"], "activity":"RUN", "reason":"Cool weather + morning preference"}
                placed_run = True; break
    if not placed_run:
        for i,slot in enumerate(plan):
            hh = int(slot["time"][:2])
            if 18<=hh<=20 and slot["activity"]=="FREE":
                plan[i] = {"time": slot["time"], "activity":"RUN", "reason":"Evening fallback slot"}
                placed_run = True; break

    # Sort tasks by (deadline proximity, difficulty vs focus)
    def task_key(t):
        # earlier deadlines first, then match difficulty to focus
        try:
            d = datetime.fromisoformat(t["deadline"])
        except:
            d = datetime.max
        diff_gap = abs((t["difficulty"]/5.0) - focus)
        return (d, diff_gap)
    tasks_sorted = sorted(tasks, key=task_key)

    # Fill study/work blocks (prefer high-focus hours: mid-morning & late afternoon)
    focus_hours = [9,10,11,15,16,17]
    for t in tasks_sorted:
        remaining = max(1, t["duration"]//60)  # hours
        # pass 1: focus hours
        for i,slot in enumerate(plan):
            if remaining==0: break
            hh = int(slot["time"][:2])
            if slot["activity"]=="FREE" and hh in focus_hours and not (no_late_coding and hh>=22):
                plan[i] = {"time": slot["time"], "activity": f"STUDY: {t['title']}", "reason": "High-focus window"}
                remaining -= 1
        # pass 2: any free
        for i,slot in enumerate(plan):
            if remaining==0: break
            hh = int(slot["time"][:2])
            if slot["activity"]=="FREE" and not (no_late_coding and hh>=22):
                plan[i] = {"time": slot["time"], "activity": f"STUDY: {t['title']}", "reason": "Available slot"}
                remaining -= 1

    # Fill remaining with RECOVERY/ADMIN based on energy
    for i,slot in enumerate(plan):
        if slot["activity"]=="FREE":
            plan[i] = {"time": slot["time"],
                       "activity": "RECOVERY" if energy<0.7 else "ADMIN",
                       "reason": "Low energy → rest" if energy<0.7 else "Light admin tasks"}
    return plan
