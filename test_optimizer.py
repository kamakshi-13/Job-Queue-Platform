from datetime import datetime
from app.optimizer import optimize_slot

def test_finds_working_hours_slot():
    req = {
      "title":"Planning", "participants":["a","b"], "durationMinutes":30,
      "windowStart":datetime(2026,12,7,9,0), "windowEnd":datetime(2026,12,7,12,0),
      "workingDayStart":"09:00", "workingDayEnd":"17:00",
      "preferredHours":["10:00"], "timezone":"Asia/Kolkata"
    }
    result = optimize_slot(req)
    assert result["feasible"] is True
    assert result["startsAt"].endswith("10:00:00")

def test_rejects_impossible_window():
    req = {
      "title":"Late", "participants":["a"], "durationMinutes":60,
      "windowStart":datetime(2026,12,7,18,0), "windowEnd":datetime(2026,12,7,19,0),
      "workingDayStart":"09:00", "workingDayEnd":"17:00",
      "preferredHours":[], "timezone":"UTC"
    }
    assert optimize_slot(req)["feasible"] is False
