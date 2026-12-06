import sys
from pipeline import SankranthiSentimentPipeline


def main():
    topic = "Cultural, business, harvesting sentiment for upcoming Sankranthi festival in South Indian states"
    season_context = "January 15, 2027 Sankranthi / Pongal Harvest Season"

    try:
        print("Initializing pipeline and running live regional search...")
        pipeline = SankranthiSentimentPipeline()
        report = pipeline.run(topic, season_context)

        output_json = report.model_dump_json(indent=2)
        with open("sample_output.json", "w", encoding="utf-8") as f:
            f.write(output_json)

        print("\nPipeline executed successfully! Output saved to sample_output.json")
        print(output_json[:600] + "...\n[Output truncated for display]")
    except Exception as e:
        print(f"Pipeline execution failed: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
