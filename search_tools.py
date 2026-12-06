import logging
from typing import Dict, List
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


class LiveSentimentRetriever:

    def __init__(self) -> None:
        if Config.TAVILY_API_KEY:
            self.search_tool = TavilySearch(
                max_results=Config.MAX_SEARCH_RESULTS_PER_QUERY,
                topic="news",
                tavily_api_key=Config.TAVILY_API_KEY,
            )
            self.provider = "tavily"
        else:
            self.search_tool = DuckDuckGoSearchResults(
                num_results=Config.MAX_SEARCH_RESULTS_PER_QUERY, output_format="list"
            )
            self.provider = "duckduckgo"

    def _run_single_query(self, query: str) -> str:
        try:
            raw_results = self.search_tool.invoke(query)
            if isinstance(raw_results, dict) and "results" in raw_results:
                entries = raw_results["results"]
            elif isinstance(raw_results, list):
                entries = raw_results
            else:
                return str(raw_results)

            formatted = []
            for item in entries:
                title = item.get("title", "Untitled")
                url = item.get("url") or item.get("link", "N/A")
                snippet = item.get("content") or item.get("snippet", "")
                formatted.append(f"- [{title}]({url}): {snippet[:300]}")
            return "\n".join(formatted) if formatted else "No recent snippets."
        except Exception as exc:
            logger.warning(f"Search query failed ('{query}'): {exc}")
            return "[Search unavailable]"

    def gather_regional_context(self) -> str:
        sections: List[str] = []
        for state, queries in STATE_SEARCH_QUERIES.items():
            state_blocks = [f"### {state} Live Market Signals"]
            for q in queries:
                state_blocks.append(
                    f"**Query:** {q}\n{self._run_single_query(q)}"
                )
            sections.append("\n".join(state_blocks))
        return "\n\n".join(sections)