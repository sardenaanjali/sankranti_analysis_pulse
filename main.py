import logging
import sys
from pathlib import Path

from pipeline import PipelineExecutionError, SankranthiSentimentPipeline

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)
logger = logging.getLogger(__name__)


def save_report(output_json: str, output_path: Path) -> None:
    """Safely writes JSON report to disk using UTF-8 encoding."""
    try:
        output_path.write_text(output_json, encoding="utf-8")
    except OSError as exc:
        raise PipelineExecutionError(f"Failed to write output file '{output_path}': {exc}") from exc


def main() -> None:
    topic = (
        "Cultural, business, harvesting sentiment for upcoming Sankranthi festival "
        "in South Indian states (Andhra Pradesh, Telangana, Tamil Nadu, Kerala, Karnataka)"
    )
    season_context = "January 15, 2027 Sankranthi / Pongal Harvest Season"
    output_file = Path("sample_output.json")

    try:
        logger.info("Initializing Sankranthi Sentiment Pipeline...")
        pipeline = SankranthiSentimentPipeline()
        report = pipeline.run(topic=topic, season_context=season_context)

        output_json = report.model_dump_json(indent=2)
        save_report(output_json, output_file)

        logger.info("Pipeline succeeded! Report saved to %s", output_file)
    except (EnvironmentError, ValueError, PipelineExecutionError) as exc:
        logger.error("Pipeline aborted: %s", exc)
        sys.exit(1)
    except Exception as exc:
        logger.critical("Unhandled fatal error: %s", type(exc).__name__)
        sys.exit(1)


if __name__ == "__main__":
    main()