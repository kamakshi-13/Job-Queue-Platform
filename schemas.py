from datetime import datetime
from pydantic import BaseModel, Field, model_validator
from typing import List

class OptimizeRequest(BaseModel):
    title: str = Field(min_length=1, max_length=240)
    participants: List[str] = Field(min_length=1)
    durationMinutes: int = Field(gt=0, le=480)
    windowStart: datetime
    windowEnd: datetime
    workingDayStart: str = "09:00"
    workingDayEnd: str = "17:00"
    preferredHours: List[str] = []
    timezone: str = "UTC"

    @model_validator(mode="after")
    def validate_window(self):
        if self.windowStart >= self.windowEnd:
            raise ValueError("windowStart must be before windowEnd")
        return self
