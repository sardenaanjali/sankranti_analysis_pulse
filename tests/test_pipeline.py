import pytest
from unittest.mock import MagicMock, patch

from config import Config
from pipeline import SankranthiSentimentPipeline
from schemas import SankranthiSentimentReport
from search_tools import _is_safe_http_url


def test_url_sanitization():
    assert _is_safe_http_url("https://agmarknet.gov.in") is True
    assert _is_safe_http_url("http://example.com") is True
    assert _is_safe_http_url("javascript:alert(1)") is False
    assert _is_safe_http_url("not-a-url") is False


def test_missing_api_key_raises_environment_error(monkeypatch):
    monkeypatch.setattr(Config, "GOOGLE_API_KEY", "")
    with pytest.raises(EnvironmentError):
        Config.validate()


def test_empty_topic_raises_value_error(monkeypatch):
    monkeypatch.setattr(Config, "GOOGLE_API_KEY", "test-valid-key-12345")
    with patch("pipeline.ChatGoogleGenerativeAI"), patch("pipeline.LiveSentimentRetriever"):
        pipe = SankranthiSentimentPipeline()
        with pytest.raises(ValueError):
            pipe.run(topic="   ", season_context="January 2027")