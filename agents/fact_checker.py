from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.wikipedia import WikipediaTools


def create_fact_checker() -> Agent:
    """Create a Fact Checker agent powered by GPT-4o + Wikipedia.
    """
    return Agent(
        name="Fact Checker",
        role="Verifies facts and cross-references claims using Wikipedia",
        model=OpenAIChat(id="gpt-4o"),
        tools=[
            WikipediaTools(),
        ],
        instructions=[
            "You are a meticulous fact-checker.",
            "Review the research findings provided by other team members.",
            "Cross-reference key claims and statistics against Wikipedia.",
            "Search Wikipedia for background context on the main topic and subtopics.",
            "Flag any inconsistencies, outdated information, or unverifiable claims.",
            "Provide a fact-check summary with: verified facts, unverified claims, and corrections.",
            "Add important context or background that other researchers may have missed.",
        ],
        add_datetime_to_context=True,
        markdown=True,
    )
