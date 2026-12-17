"""Core of ARA 1190 Healthy Relationships Companion (Companheiro de Relações Saudáveis)."""
import datetime

KINDS = {"quality", "checkin", "appreciation", "care", "repair"}
DEMO = {'reference_date': '2026-12-17', 'routines': [{'relationship': 'Partner', 'task': 'Screen-free dinner and talk', 'kind': 'quality', 'weekday': 3, 'time': '19:30', 'minutes': 60, 'done': True}, {'relationship': 'Partner', 'task': 'Weekly check-in: needs and appreciation', 'kind': 'checkin', 'weekday': 6, 'time': '10:00', 'minutes': 30, 'done': False}, {'relationship': 'Best friend', 'task': 'Call and really listen', 'kind': 'checkin', 'weekday': 2, 'time': '18:00', 'minutes': 25, 'done': True}, {'relationship': 'Best friend', 'task': 'Walk together', 'kind': 'quality', 'weekday': 5, 'time': '09:00', 'minutes': 45, 'done': False}, {'relationship': 'Sister', 'task': 'Message of appreciation', 'kind': 'appreciation', 'weekday': 1, 'time': '12:00', 'minutes': 5, 'done': True}, {'relationship': 'Sister', 'task': 'Repair talk after the argument', 'kind': 'repair', 'weekday': 2, 'time': '20:00', 'minutes': 40, 'done': False}, {'relationship': 'Mother', 'task': 'Sunday lunch call', 'kind': 'quality', 'weekday': 6, 'time': '12:30', 'minutes': 35, 'done': False}, {'relationship': 'Mother', 'task': 'Help with paperwork', 'kind': 'care', 'weekday': 3, 'time': '15:00', 'minutes': 50, 'done': True}, {'relationship': 'Neighbor', 'task': 'Thank-you note for the plants', 'kind': 'appreciation', 'weekday': 4, 'time': '17:00', 'minutes': 10, 'done': False}]}

def analyze(data):
    routines = data.get("routines") or []
    if not routines:
        raise ValueError("no routines")
    ref = datetime.date.fromisoformat(data.get("reference_date", "2026-12-17"))
    ref_wd = ref.weekday()  # Mon=0
    by = {}
    overdue, pending = [], []
    done = 0
    for r in routines:
        if r.get("kind") not in KINDS:
            raise ValueError(f"kind must be one of {sorted(KINDS)}")
        if not (0 <= int(r["weekday"]) <= 6):
            raise ValueError("weekday must be 0-6 (Mon=0)")
        if int(r["minutes"]) < 0:
            raise ValueError("minutes must be >= 0")
        rel = by.setdefault(r["relationship"], {"total": 0, "done": 0, "minutes": 0, "pending": 0})
        rel["total"] += 1
        rel["minutes"] += int(r["minutes"])
        if r.get("done"):
            done += 1
            rel["done"] += 1
        else:
            rel["pending"] += 1
            pending.append(r)
            if r["kind"] in ("care", "repair") and int(r["weekday"]) < ref_wd:
                overdue.append({"relationship": r["relationship"], "task": r["task"],
                                 "kind": r["kind"], "weekday": int(r["weekday"]), "time": r["time"]})
    upcoming = sorted(pending, key=lambda r: ((int(r["weekday"]) - ref_wd) % 7, r["time"]))
    next_up = None
    if upcoming:
        u = upcoming[0]
        next_up = {"relationship": u["relationship"], "task": u["task"],
                    "weekday": int(u["weekday"]), "time": u["time"], "kind": u["kind"]}
    minutes = [v["minutes"] for v in by.values()]
    spread = (max(minutes) - min(minutes)) if minutes else 0
    completion = done / len(routines)
    if any(o["kind"] == "repair" for o in overdue):
        suggestion = "repair"
    elif completion >= 0.85:
        suggestion = "celebrate"
    elif spread >= 90:
        suggestion = "balance"
    else:
        suggestion = "focus"
    return {"reference_date": ref.isoformat(), "total": len(routines), "done": done,
             "completion": completion, "total_minutes": sum(minutes),
             "by_relationship": by, "overdue": overdue, "next_up": next_up,
             "spread_minutes": spread, "suggestion": suggestion}

def chart_svg(data=None):
    """Deterministic SVG: planned minutes per relationship as book spines."""
    s = analyze(data or DEMO)
    items = list(s["by_relationship"].items())
    maxm = max(v["minutes"] for _, v in items) or 1
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 360" font-family="sans-serif">',
             '<rect width="760" height="360" fill="#170b02"/>',
             '<text x="36" y="42" fill="#fff7ed" font-size="24" font-weight="700">ARA 1190 — Healthy Relationships</text>',
             '<text x="36" y="68" fill="#e7c9a9" font-size="14">planned minutes per relationship/week (demo, 2026-12-17)</text>']
    colors = ["#92400e", "#d97706", "#b45309", "#f59e0b", "#a16207"]
    bw = 620 / max(len(items), 1)
    for i, (name, v) in enumerate(items):
        h = v["minutes"] / maxm * 190
        x = 60 + i * bw
        parts.append(f'<rect x="{x:.1f}" y="{300-h:.1f}" width="{bw-18:.1f}" height="{h:.1f}" rx="6" fill="{colors[i % len(colors)]}"/>')
        parts.append(f'<text x="{x+(bw-18)/2:.1f}" y="{288-h:.1f}" fill="#fff7ed" font-size="15" text-anchor="middle">{v["minutes"]}m</text>')
        parts.append(f'<text x="{x+(bw-18)/2:.1f}" y="324" fill="#e7c9a9" font-size="12" text-anchor="middle">{name}</text>')
    parts.append('<rect x="44" y="300" width="672" height="10" fill="#451a03"/>')
    parts.append('</svg>')
    return "\n".join(parts) + "\n"
