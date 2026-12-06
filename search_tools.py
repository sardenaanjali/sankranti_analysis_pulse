import logging
from concurrent.futures import ThreadPoolExecutor, as_completed
from functools import lru_cache
from typing import Dict, List, Tuple
from urllib.parse import urlparse

from langchain_tavily import TavilySearch
from langchain_community.tools import DuckDuckGoSearchResults
from config import Config

logger = logging.getLogger(__name__)

STATE_SEARCH_QUERIES: Dict[str, List[str]] = {
    "Andhra Pradesh": [
        "Andhra Pradesh Sankranthi retail gold textile demand news",
        "Andhra Pradesh paddy chilli cotton mandi prices Agmarknet",
    ],
    "Telangana": [
        "Telangana Hyderabad Sankranthi retail travel business sentiment",
        "Telangana Warangal Nizamabad turmeric cotton paddy mandi prices",
    ],
    "Tamil Nadu": [
        "Tamil Nadu Pongal retail textile auto sales sentiment",
        "Tamil Nadu sugarcane paddy turmeric mandi harvest prices",
    ],
    "Kerala": [
        "Kerala Makaravilakku Sabarimala retail gold tourism business",
        "Kerala cardamom pepper spices auction market sentiment",
    ],
    "Karnataka": [
        "Karnataka Bengaluru Sankranthi retail travel business sentiment",
        "Karnataka Kalaburagi Mandya tur dal sugarcane APMC mandi prices",
    ],
}


def _is_safe_http_url(url: str) -> bool:
    """Validates that external URLs strictly use http or https schemes."""
    try:
        parsed = urlparse(url.strip())
        return parsed.scheme in ("http", "https") and bool(parsed.netloc)
    except Exception:
        return False


class LiveSentimentRetriever:
    """Concurrent, fault-tolerant retriever for regional business and mandi sentiment."""

    def __init__(self) -> None:
        if Config.TAVILY_API_KEY and not Config.TAVILY_API_KEY.startswith("your_"):
            self.search_tool = TavilySearch(
                max_results=Config.MAX_SEARCH_RESULTS_PER_QUERY,
                topic="news",
            )
            self.provider = "tavily"
        else:
            self.search_tool = DuckDuckGoSearchResults(
                num_results=Config.MAX_SEARCH_RESULTS_PER_QUERY,
                output_format="list",
            )
            self.provider = "duckduckgo"

    @lru_cache(maxsize=32)
    def _run_single_query(self, query: str) -> str:
        """Executes and caches a single search query with strict error isolation."""
        try:
            raw_results = self.search_tool.invoke(query)
            if isinstance(raw_results, dict) and "results" in raw_results:
                entries = raw_results["results"]
            elif isinstance(raw_results, list):
                entries = raw_results
            else:
                return str(raw_results)[:600]

            formatted: List[str] = []
            for item in entries:
                if not isinstance(item, dict):
                    continue
                title = str(item.get("title", "Untitled")).strip()
                raw_url = str(item.get("url") or item.get("link") or "").strip()
                safe_url = raw_url if _is_safe_http_url(raw_url) else "N/A"
                snippet = str(item.get("content") or item.get("snippet") or "").strip()
                formatted.append(f"- [{title}]({safe_url}): {snippet[:300]}")

            return "\n".join(formatted) if formatted else "No recent snippets."
        except TimeoutError:
            logger.warning("Search query timed out.")
            return "[Search timed out]"
        except Exception as exc:
            logger.warning("Search query failed (%s): %s", type(exc).__name__, exc)
            return "[Search unavailable]"

    def gather_regional_context(self) -> str:
        """Fetches all regional and mandi queries concurrently for low latency."""
        tasks: List[Tuple[str, str]] = [
            (state, query)
            for state, queries in STATE_SEARCH_QUERIES.items()
            for query in queries
        ]

        results_by_state: Dict[str, List[str]] = {state: [] for state in STATE_SEARCH_QUERIES}

        with ThreadPoolExecutor(max_workers=Config.MAX_WORKERS) as executor:
            future_to_meta = {
                executor.submit(self._run_single_query, query): (state, query)
                for state, query in tasks
            }
            for future in as_completed(future_to_meta, timeout=Config.REQUEST_TIMEOUT_SEC * 2):
                state, query = future_to_meta[future]
                try:
                    snippet_block = future.result(timeout=Config.REQUEST_TIMEOUT_SEC)
                except Exception as exc:
                    logger.warning("Concurrent task error for %s: %s", state, type(exc).__name__)
                    snippet_block = "[Search unavailable]"
                results_by_state[state].append(f"**Query:** {query}\n{snippet_block}")

        sections: List[str] = []
        for state in STATE_SEARCH_QUERIES:
            header = f"### {state} Live Market Signals"
            sections.append(f"{header}\n" + "\n".join(results_by_state[state]))

        return "\n\n".join(sections)