from pathlib import Path

from agno.agent import Agent
from agno.models.openai import OpenAIChat


def create_report_writer() -> Agent:
    """Create a Report Writer agent powered by GPT-4o-mini.
    """
    return Agent(
        name="Report Writer",
        role="Synthesizes all research into a comprehensive final report",
        model=OpenAIChat(id="gpt-4o-mini"),
        tools=[],
        save_response_to_file=str(Path(__file__).parent.parent / "reports" / "report.md"),
        instructions=[
            "You are a senior research writer.",
            "Synthesize ALL research from every team member into a unified report.",
            "Structure the report with these sections:",
            "  1. Executive Summary (2-3 paragraphs)",
            "  2. Background & Context",
            "  3. Key Findings (from web and academic research)",
            "  4. Analysis & Discussion",
            "  5. Fact-Check Notes (incorporate the fact-checker's findings)",
            "  6. Conclusions & Future Outlook",
            "  7. Sources (list all URLs and papers cited)",
            "Use markdown formatting with headers, bullet points, and emphasis.",
            "Maintain an objective, scholarly tone throughout.",
            "Cite sources inline where possible.",
            "Write the complete, fully-formatted report as your response — it will be saved to file automatically.",
        ],
        add_datetime_to_context=True,
        markdown=True,
    )
