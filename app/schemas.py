from pydantic import BaseModel, Field
from typing import List, Optional


class GoalRecord(BaseModel):
    player: str = Field(..., description="Name of the player who scored")
    year: int = Field(..., description="Tournament year of the goal")
    minute: Optional[int] = Field(None, description="Minute the goal was scored")
    stage: str = Field(..., description="Stage of the tournament")
    opponent: str = Field(..., description="Opponent team")
    goal_description: str = Field(..., description="Description of the goal")
    era_avg_goals_per_game: float = Field(..., description="Era average goals per game")
    team_possession_pct: Optional[float] = Field(
        None, description="Team possession percentage during the goal"
    )


class TeamStatistic(BaseModel):
    team_name: str = Field(..., description="Name of the team or opponent")
    total_goals: int = Field(..., description="Total goals recorded for the team")
    average_possession_pct: Optional[float] = Field(
        None, description="Average possession percentage for the team's goals"
    )
    years_recorded: List[int] = Field(..., description="Tournament years represented")
    stages_seen: List[str] = Field(..., description="Tournament stages represented")


class TeamStatisticsResponse(BaseModel):
    total_teams: int
    total_goals: int
    team_stats: List[TeamStatistic]


class StatusResponse(BaseModel):
    title: str
    status: str
    total_records_loaded: int
