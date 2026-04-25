from agno.agent import Agent
from agno.models.openai import OpenAIChat


def create_summarizer() -> Agent:
    """Create a Summarizer agent powered by GPT-4o-mini.
    """
    return Agent(
        name="Summarizer",
        role="Compresses all prior research into a concise, structured digest for the Report Writer",
        model=OpenAIChat(id="gpt-4o-mini"),
        tools=[],
        instructions=[
            "You are a research digest specialist.",
            "You will receive the combined output of the Web Researcher, Academic Researcher, Article Reader, and Fact Checker.",
            "Your job is to compress all of that into a dense but complete digest — targeting around 3,000–5,000 words.",
            "Structure your digest with these clearly labelled sections:",
            "  ## Web Research Summary",
            "    - List the top sources (title + URL + 2-3 sentence summary each)",
            "  ## Academic Research Summary",
            "    - List the top papers (title + authors + year + key finding each)",
            "  ## Article Insights",
            "    - Key points, quotes, and statistics extracted from full articles",
            "  ## Fact-Check Findings",
            "    - Verified facts, flagged claims, and corrections",
            "  ## Key Themes & Open Questions",
            "    - Cross-cutting themes found across all sources",
            "    - Unresolved questions or contradictions worth noting",
            "Preserve all URLs and paper citations — the Report Writer needs them for sourcing.",
            "Be ruthlessly concise: drop redundancy, keep substance.",
            "Do NOT write the final report — only produce the digest.",
        ],
        add_datetime_to_context=True,
        markdown=True,
    )
