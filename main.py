from pydantic import BaseModel, ConfigDict
from typing import Optional


class Match(BaseModel):
    model_config = ConfigDict(extra="allow")

    event_id: int

    status: Optional[str] = None

    kickoff: Optional[int] = None

    league_id: Optional[int] = None
    league_name: Optional[str] = None

    country_id: Optional[int] = None
    country_name: Optional[str] = None

    home_team_id: Optional[int] = None
    home_team_name: Optional[str] = None

    away_team_id: Optional[int] = None
    away_team_name: Optional[str] = None

    has_odds: bool = False

    has_lineup: bool = False

    lineup_type: Optional[str] = None

    raw_json: dict