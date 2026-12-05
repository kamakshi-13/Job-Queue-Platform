from fastapi import FastAPI
from .schemas import OptimizeRequest
from .optimizer import optimize_slot

app = FastAPI(title="ScheduleIQ AI Service", version="1.0.0")

@app.get("/health")
def health():
    return {"service": "ai-service", "status": "UP"}

@app.post("/interpret")
def interpret(payload: dict):
    # Deterministic safe parser contract; connect a hosted/local LLM behind this boundary later.
    text = str(payload.get("text", "")).strip()
    if not text:
        return {"ok": False, "error": "text is required"}
    return {"ok": True, "intent": "schedule_meeting", "title": text[:120],
            "extracted": {"durationMinutes": 30, "participants": []},
            "parser": "deterministic-fallback",
            "note": "LLM adapter can replace this parser without changing the optimizer contract."}

@app.post("/optimize")
def optimize(request: OptimizeRequest):
    return optimize_slot(request.model_dump())
