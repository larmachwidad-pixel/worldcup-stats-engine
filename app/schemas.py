from pydantic import BaseModel, Field
from typing import Optional

class GoalRecord(BaseModel):
    id: int = Field(..., description="Unique identifier for the goal record")
    player: str = Field(..., description="Name of the player who scored")
    team: str = Field(..., description="National team of the player")
    year: int = Field(..., description="Year of the World Cup tournament")
    opponent: str = Field(..., description="Opponent team in the match")
    minute: Optional[int] = Field(None, description="The minute the goal was scored, if available")

    class Config:
        from_attributes = True

class StatusResponse(BaseModel):
    title: str
    status: str
    total_records_loaded: int