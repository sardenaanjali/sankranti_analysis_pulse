import logging
from google.api_core.exceptions import GoogleAPIError, InvalidArgument, ResourceExhausted
from langchain_core.exceptions import OutputParserException
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.runnables import RunnableLambda, RunnablePassthrough
from langchain_google_genai import ChatGoogleGenerativeAI

from config import Config
from prompts import get_sankranthi_prompt
from schemas import SankranthiSentimentReport
from search_tools import LiveSentimentRetriever

logger = logging.getLogger(__name__)


class PipelineExecutionError(Exception):
    """Domain-specific exception for Sankranthi sentiment pipeline failures."""


class SankranthiSentimentPipeline:
    """Modular LCEL pipeline with structured validation and comprehensive error handling."""

    def __init__(self) -> None:
        Config.validate()
        self.retriever = LiveSentimentRetriever()
        self.parser = PydanticOutputParser(pydantic_object=SankranthiSentimentReport)
        self.prompt = get_sankranthi_prompt()
        self.llm = ChatGoogleGenerativeAI(
            model=Config.GEMINI_MODEL,
            max_retries=2,
            timeout=60,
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
        """Validates inputs, executes LCEL CoT pipeline, and handles upstream/parsing errors."""
        if not isinstance(topic, str) or not topic.strip():
            raise ValueError("Input 'topic' must be a non-empty string.")
        if not isinstance(season_context, str) or not season_context.strip():
            raise ValueError("Input 'season_context' must be a non-empty string.")

        try:
            logger.info("Executing Sankranthi CoT pipeline with model=%s", Config.GEMINI_MODEL)
            report: SankranthiSentimentReport = self.chain.invoke(
                {
                    "topic": topic.strip()[:500],
                    "season_context": season_context.strip()[:200],
                }
            )
            if not report.state_wise_analysis:
                raise PipelineExecutionError("Model returned empty state_wise_analysis.")
            return report

        except OutputParserException as exc:
            logger.error("Structured JSON parsing failed: %s", exc)
            raise PipelineExecutionError(
                "LLM output could not be validated against SankranthiSentimentReport schema."
            ) from exc

        except ResourceExhausted as exc:
            logger.error("Gemini API rate limit/quota exceeded.")
            raise PipelineExecutionError(
                "Gemini API quota exceeded. Please retry later."
            ) from exc

        except InvalidArgument as exc:
            logger.error("Invalid request sent to Gemini API: %s", exc)
            raise PipelineExecutionError(
                "Invalid Gemini API argument or model configuration."
            ) from exc

        except GoogleAPIError as exc:
            logger.error("Upstream Gemini API failure: %s", type(exc).__name__)
            raise PipelineExecutionError(
                "Upstream Gemini API communication error."
            ) from exc

        except PipelineExecutionError:
            raise

        except Exception as exc:
            logger.exception("Unexpected error during pipeline execution.")
            raise PipelineExecutionError(f"Unexpected pipeline failure: {type(exc).__name__}") from exc