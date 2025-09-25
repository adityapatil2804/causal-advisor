from typing import List, Dict, Tuple

def merge_calendar_blocks(slots: List[str], events: List[Tuple[str,str,str]]):
    busy = set()
    def hour_range(s, e):
        sh = int(s.split(':')[0])
        eh = int(e.split(':')[0])
        return [f"{h:02d}:00" for h in range(sh, eh)]
    for s,e,_title in events:
        for h in hour_range(s, e):
            busy.add(h)
    return [h for h in slots if h not in busy], busy
