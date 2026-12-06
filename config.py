import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Centralized, security-hardened configuration."""

    GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY", "").strip()
    TAVILY_API_KEY: str = os.getenv("TAVILY_API_KEY", "").strip()
    GEMINI_MODEL: str = os.getenv("GEMINI_MODEL", "gemini-3.8-flash").strip()
    MAX_SEARCH_RESULTS_PER_QUERY: int = 3
    MAX_WORKERS: int = 5
    REQUEST_TIMEOUT_SEC: int = 15

    @classmethod
    def validate(cls) -> None:
        if not cls.GOOGLE_API_KEY or cls.GOOGLE_API_KEY.startswith("your_"):
            raise EnvironmentError(
                "Configuration Error: Valid GOOGLE_API_KEY not found in environment."
            )
        if not cls.GEMINI_MODEL or "=" in cls.GEMINI_MODEL:
            raise ValueError(
                "Configuration Error: Invalid GEMINI_MODEL format."
            )