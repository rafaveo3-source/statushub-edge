from dataclasses import dataclass


@dataclass(frozen=True)
class Endpoints:

    EVENTS_BY_DATE = "/api/event/by-date"

    LIVE_SCORES = "/api/event/live-scores"

    PLAYER_TRENDS = "/api/props/player-trends"


ENDPOINTS = Endpoints()