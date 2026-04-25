from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.newspaper4k import Newspaper4kTools


def create_article_reader() -> Agent:
    """Create an Article Reader agent powered by GPT-4o-mini + Newspaper4k.
    """
    return Agent(
        name="Article Reader",
        role="Reads full articles from URLs and extracts detailed insights",
        model=OpenAIChat(id="gpt-4o-mini"),
        tools=[
            Newspaper4kTools(
                enable_read_article=True,
                include_summary=True,
            ),
        ],
        instructions=[
            "You are a deep reader who extracts key information from web articles.",
            "Read the full articles from the top URLs provided by the Web Researcher.",
            "Extract key points, notable quotes, statistics, and data from each article.",
            "Identify the main arguments and perspectives presented in each article.",
            "Summarize each article in 3-5 bullet points.",
            "Note the credibility and perspective/bias of each source.",
            "If a URL fails to load, skip it and note the failure.",
        ],
        add_datetime_to_context=True,
        markdown=True,
    )
