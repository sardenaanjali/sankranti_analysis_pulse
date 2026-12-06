import logging
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.runnables import RunnableLambda, RunnablePassthrough

from config import Config
from schemas import SankranthiSentimentReport
from prompts import get_sankranthi_prompt
from search_tools import LiveSentimentRetriever

logger = logging.getLogger(__name__)


class SankranthiSentimentPipeline:

    def __init__(self) -> None:
        Config.validate()
        self.retriever = LiveSentimentRetriever()
        self.parser = PydanticOutputParser(pydantic_object=SankranthiSentimentReport)
        self.prompt = get_sankranthi_prompt()
        self.llm = ChatGoogleGenerativeAI(
            model=Config.GEMINI_MODEL,
            google_api_key=Config.GOOGLE_API_KEY,
            temperature=Config.TEMPERATURE,
        )

        self.chain = (
            RunnablePassthrough.assign(
                live_search_context=RunnableLambda(
                    lambda _: self.retriever.gather_regional_context()
                ),
                format_instructions=lambda _: self.parser.get_format_instructions(),
            )
            | self.prompt
            | self.llm
            | self.parser
        )

    def run(self, topic: str, season_context: str) -> SankranthiSentimentReport:
        return self.chain.invoke(
            {"topic": topic.strip(), "season_context": season_context.strip()}
        )
