import os
import json
from typing import List, Optional
from fastapi import FastAPI, HTTPException, Query
from app.schemas import GoalRecord, StatusResponse

app = FastAPI(title="Cross-Era World Cup Statistics Engine", version="1.0.0")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(BASE_DIR, "data", "worldcup_goals.json")

def init_database() -> List[dict]:
    """Safely loads World Cup historical records on startup."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []

all_goals = init_database()

@app.get("/", response_model=StatusResponse, tags=["System"])
def home():
    """Root endpoint to check API status and verify database load."""
    return {
        "title": app.title,
        "status": "online",
        "total_records_loaded": len(all_goals)
    }

@app.get("/goals", response_model=List[GoalRecord], tags=["Statistics"])
def get_goals(player: Optional[str] = Query(None, description="Filter goals by player name")):
    """Retrieve World Cup goal records with optional search filtering."""
    if player:
        filtered_goals = [g for g in all_goals if player.lower() in g.get("player", "").lower()]
        return filtered_goals
    return all_goals