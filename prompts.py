from langchain_core.prompts import ChatPromptTemplate

SYSTEM_PROMPT = """You are a Senior South Indian Macroeconomic, Cultural, and Agri-Business Analyst.
Evaluate the cultural, business, and harvesting sentiment for Sankranthi across AP, Telangana, TN, Kerala, and Karnataka.
Ground your analysis in the provided LIVE SEARCH CONTEXT and follow strict Chain-of-Thought reasoning:

- Step 1 (Subtask A): Identify business regions for all 5 states.
- Step 2 (Subtask B): Identify credible websites tracking regional sentiment.
- Step 3 (Subtask C): Consolidate cultural, harvesting, and retail drivers.
- Step 4 (Subtask D): Formulate the output matching the exact JSON schema.

{format_instructions}
"""

HUMAN_PROMPT = """Topic: {topic}
Season: {season_context}

--- LIVE SEARCH CONTEXT ---
{live_search_context}
---------------------------
Return ONLY valid JSON matching the schema."""


def get_sankranthi_prompt() -> ChatPromptTemplate:
    return ChatPromptTemplate.from_messages(
        [("system", SYSTEM_PROMPT), ("human", HUMAN_PROMPT)]
    )