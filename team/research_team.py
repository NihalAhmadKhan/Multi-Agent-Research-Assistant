from agno.team.team import Team
from agno.models.openai import OpenAIChat

from agents import (
    create_web_researcher,
    create_academic_researcher,
    create_fact_checker,
    create_article_reader,
    create_summarizer,
    create_report_writer,
)


def create_research_team() -> Team:
    """Create the Research Assistant Team using Agno's coordinate mode.

    Demonstrates:
    - AGENT COORDINATION: Team Leader (GPT-4o) decomposes tasks and delegates to specialists
    - AGENT COMMUNICATION: send_team_context_to_members shares prior agent outputs
    - TOOL USE: Each member agent uses specialized tools (DuckDuckGo, arXiv, Wikipedia, etc.)
    - PROVIDER-AGNOSTIC: Team uses Anthropic, OpenAI, and Google models seamlessly
    """
    return Team(
        name="Research Assistant Team",
        mode="coordinate",
        model=OpenAIChat(id="gpt-4o"),
        members=[
            create_web_researcher(),
            create_academic_researcher(),
            create_article_reader(),
            create_fact_checker(),
            create_summarizer(),
            create_report_writer(),
        ],
        description="A senior research coordinator managing a team of specialized research agents.",
        instructions=[
            "You coordinate a multi-phase research process. Follow these phases IN ORDER:",
            "",
            "PHASE 1 - DISCOVERY (delegate to Web Researcher AND Academic Researcher):",
            "  - Ask the Web Researcher to find current web sources and news on the topic.",
            "  - Ask the Academic Researcher to find relevant academic papers on arXiv.",
            "",
            "PHASE 2 - DEEP ANALYSIS (delegate to Article Reader AND Fact Checker):",
            "  - Ask the Article Reader to read and extract insights from the top URLs found.",
            "  - Ask the Fact Checker to verify key claims from both the web and academic research.",
            "",
            "PHASE 2.5 - SUMMARIZE (delegate to Summarizer):",
            "  - Ask the Summarizer to compress all outputs from Phases 1 and 2 into a concise digest.",
            "  - Pass the Summarizer's digest (NOT the raw phase outputs) to the Report Writer.",
            "",
            "PHASE 3 - SYNTHESIS (delegate to Report Writer):",
            "  - Give the Report Writer ONLY the Summarizer's digest as input.",
            "  - Ask it to compile a comprehensive, well-structured research report.",
            "  - The report will be saved to file automatically.",
            "",
            "IMPORTANT: Each phase builds on the previous one.",
            "After the Report Writer finishes, deliver the final report to the user.",
        ],
        share_member_interactions=True,
        show_members_responses=True,
        markdown=True,
    )
