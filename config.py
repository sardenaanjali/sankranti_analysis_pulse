import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY", "").strip()
    TAVILY_API_KEY: str = os.getenv("TAVILY_API_KEY", "").strip()
    GEMINI_MODEL: str = os.getenv("GEMINI_MODEL", "gemini-3.8-flash").strip()
    TEMPERATURE: float = 0.2
    MAX_SEARCH_RESULTS_PER_QUERY: int = 3

    @classmethod
    def validate(cls) -> None:
        if not cls.GOOGLE_API_KEY:
            raise EnvironmentError(
                "SECURITY ERROR: GOOGLE_API_KEY is missing in your environment or .env file."
            )
