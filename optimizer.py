from datetime import datetime, timedelta
from ortools.sat.python import cp_model

def optimize_slot(req: dict) -> dict:
    start = datetime.fromisoformat(str(req["windowStart"]).replace("Z", "+00:00"))
    end = datetime.fromisoformat(str(req["windowEnd"]).replace("Z", "+00:00"))
    duration = int(req["durationMinutes"])
    if start.tzinfo is not None:
        start = start.replace(tzinfo=None)
    if end.tzinfo is not None:
        end = end.replace(tzinfo=None)
    if duration <= 0 or start >= end:
        return {"feasible": False, "reason": "Invalid scheduling window"}
    work_start = datetime.strptime(req.get("workingDayStart", "09:00"), "%H:%M").time()
    work_end = datetime.strptime(req.get("workingDayEnd", "17:00"), "%H:%M").time()
    candidates = []
    cursor = start.replace(second=0, microsecond=0)
    # Candidate starts on 15-minute boundaries; each must fit inside one working day.
    while cursor + timedelta(minutes=duration) <= end:
        finish = cursor + timedelta(minutes=duration)
        if cursor.time() >= work_start and finish.time() <= work_end and cursor.date() == finish.date():
            candidates.append(cursor)
        cursor += timedelta(minutes=15)
    if not candidates:
        return {"feasible": False, "reason": "No slot fits the requested window and working hours"}
    model = cp_model.CpModel()
    choice = [model.NewBoolVar(f"slot_{i}") for i in range(len(candidates))]
    model.Add(sum(choice) == 1)
    preferred = set(req.get("preferredHours") or [])
    # Minimize distance from preferred times; if none match, choose earliest feasible slot.
    penalties = []
    for i, slot in enumerate(candidates):
        penalty = 0 if slot.strftime("%H:%M") in preferred else (i + 1 if not preferred else 100 + i)
        penalties.append(penalty * choice[i])
    model.Minimize(sum(penalties))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 2.0
    status = solver.Solve(model)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return {"feasible": False, "reason": "Solver could not find a feasible slot"}
    index = next(i for i, var in enumerate(choice) if solver.Value(var))
    selected = candidates[index]
    return {
        "feasible": True,
        "startsAt": selected.isoformat(),
        "endsAt": (selected + timedelta(minutes=duration)).isoformat(),
        "durationMinutes": duration,
        "participants": req["participants"],
        "explanation": "Selected a slot within the requested window and working hours, prioritizing preferred times and otherwise choosing the earliest feasible slot.",
        "solver": "Google OR-Tools CP-SAT"
    }
