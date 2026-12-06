from typing import List
from pydantic import BaseModel, Field


class BusinessSource(BaseModel):
    website_name: str = Field(description="Name of the news or market portal")
    url: str = Field(description="Base domain URL")
    data_focus: str = Field(description="Type of sentiment tracked")


class StateSentimentAnalysis(BaseModel):
    state: str = Field(description="South Indian state name")
    festival_variant: str = Field(description="Local name of festival")
    key_business_regions: List[str] = Field(description="Commercial and agri hubs")
    sentiment_websites: List[BusinessSource] = Field(description="Regional sources")
    cultural_sentiment: str = Field(description="Consumer mood and travel drivers")
    business_sentiment: str = Field(description="Retail, gold, and auto demand")
    harvesting_sentiment: str = Field(description="Kharif/Rabi crop yield and liquidity")


class ConsolidatedOutlook(BaseModel):
    overall_regional_mood: str = Field(description="Synthesized macro sentiment")
    top_performing_sectors: List[str] = Field(description="Top festive surges")
    key_economic_drivers: List[str] = Field(description="Rural/urban catalysts")


class SankranthiSentimentReport(BaseModel):
    chain_of_thought_reasoning: str = Field(
        description="Step-by-step breakdown covering Subtasks A, B, and C"
    )
    festival_context: str = Field(description="Season overview")
    state_wise_analysis: List[StateSentimentAnalysis] = Field(description="Per-state data")
    consolidated_summary: ConsolidatedOutlook = Field(description="Consolidation")