# Lightweight causal stubs for v1
# We model simple pathways:
# sleep_hours -> energy -> focus
# mood -> focus
# weather -> run_preference
def energy_from_sleep(sleep_hours: float) -> float:
    if sleep_hours >= 7.5: return 1.0
    if sleep_hours >= 6.5: return 0.8
    if sleep_hours >= 5.5: return 0.6
    return 0.4

def focus_score(energy: float, mood: int) -> float:
    m = max(1, min(5, mood))
    return 0.5*energy + 0.5*(m/5.0)

def run_window(weather: str) -> bool:
    return weather in ("cool","cloudy","rainy")  # prefer earlier/later if hot (handled in scheduler)
