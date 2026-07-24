import os
import json
from typing import Dict, List, Optional

from fastapi import FastAPI, HTTPException, Query
from app.schemas import (
    GoalRecord,
    StatusResponse,
    TeamStatistic,
    TeamStatisticsResponse,
)

app = FastAPI(title="Cross-Era World Cup Statistics Engine", version="1.0.0")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(BASE_DIR, "data", "worldcup_goals.json")


def init_database() -> List[Dict]:
    if not os.path.exists(DATA_FILE):
        raise FileNotFoundError(f"Data file not found: {DATA_FILE}")
    with open(DATA_FILE, "r", encoding="utf-8") as stream:
        raw_data = json.load(stream)
    if not isinstance(raw_data, list):
        raise ValueError("Expected JSON array of goal records.")
    return raw_data


all_goals = init_database()


@app.get("/", response_model=StatusResponse, tags=["System"])
def home():
    return {
        "title": app.title,
        "status": "online",
        "total_records_loaded": len(all_goals),
    }


@app.get("/goals", response_model=List[GoalRecord], tags=["Statistics"])
def get_goals(
    player: Optional[str] = Query(None, description="Filter goals by player name"),
    year: Optional[int] = Query(None, description="Filter goals by tournament year"),
):
    results = all_goals
    if player:
        results = [
            record
            for record in results
            if player.lower() in str(record.get("player", "")).lower()
        ]
    if year is not None:
        results = [record for record in results if record.get("year") == year]
    return results


def build_team_statistics(data: List[Dict]) -> List[TeamStatistic]:
    aggregate: Dict[str, Dict] = {}
    for record in data:
        team_name = record.get("opponent", "Unknown Team")
        bucket = aggregate.setdefault(
            team_name,
            {
                "total_goals": 0,
                "possession_values": [],
                "years": set(),
                "stages": set(),
            },
        )
        bucket["total_goals"] += 1
        possession_pct = record.get("team_possession_pct")
        if possession_pct is not None:
            bucket["possession_values"].append(float(possession_pct))
        bucket["years"].add(record.get("year"))
        bucket["stages"].add(record.get("stage"))

    return [
        TeamStatistic(
            team_name=team_name,
            total_goals=bucket["total_goals"],
            average_possession_pct=(
                round(sum(bucket["possession_values"]) / len(bucket["possession_values"]), 2)
                if bucket["possession_values"]
                else None
            ),
            years_recorded=sorted(bucket["years"]),
            stages_seen=sorted(bucket["stages"]),
        )
        for team_name, bucket in sorted(
            aggregate.items(), key=lambda item: (-item[1]["total_goals"], item[0])
        )
    ]


@app.get("/team-stats", response_model=TeamStatisticsResponse, tags=["Statistics"])
def get_team_statistics(
    team: Optional[str] = Query(None, description="Filter team statistics by exact or partial team name")
):
    stats = build_team_statistics(all_goals)
    if team:
        filtered = [
            stat for stat in stats if team.lower() in stat.team_name.lower()
        ]
        if not filtered:
            raise HTTPException(status_code=404, detail=f"Team '{team}' not found")
        stats = filtered
    return {
        "total_teams": len(stats),
        "total_goals": sum(stat.total_goals for stat in stats),
        "team_stats": stats,
    }
