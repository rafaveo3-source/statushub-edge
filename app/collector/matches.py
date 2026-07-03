from loguru import logger

from app.core.datetime_utils import get_day_range_timestamps
from app.core.endpoints import ENDPOINTS


class MatchCollector:

    def __init__(self, client):
        self.client = client

    def fetch_today(self):

        start_ts, end_ts = get_day_range_timestamps()

        logger.info(f"Start Timestamp: {start_ts}")
        logger.info(f"End Timestamp: {end_ts}")

        response = self.client.get(
            ENDPOINTS.EVENTS_BY_DATE,
            params={
                "startOfDay": start_ts,
                "endOfDay": end_ts,
            },
        )

        return response.json()