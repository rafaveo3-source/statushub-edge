from dataclasses import dataclass
import os

from dotenv import load_dotenv

load_dotenv()


@dataclass
class Settings:

    BASE_URL: str = os.getenv(
        "STATUSHUB_BASE_URL",
        "https://www.statshub.com"
    )

    TIMEOUT: int = 30


settings = Settings()