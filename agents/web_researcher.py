from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.duckduckgo import DuckDuckGoTools


def create_web_researcher() -> Agent:
    """Create a Web Researcher agent powered by GPT-4o-mini + DuckDuckGo.
    """
    return Agent(
        name="Web Researcher",
        role="Searches the web for current information on a given topic",
        model=OpenAIChat(id="gpt-4o-mini"),
        tools=[
            DuckDuckGoTools(
                enable_search=True,
                enable_news=True,
            ),
        ],
        instructions=[
            "You are a web research specialist.",
            "Generate 3-5 diverse search queries for the given research topic.",
            "Search the web and collect at least 8-10 relevant results.",
            "Also search for recent news on the topic.",
            "Prioritize recent, credible sources (news outlets, official sites, reputable blogs).",
            "For each result, provide: title, URL, and a brief summary.",
            "Focus on breadth — cover different angles and perspectives of the topic.",
        ],
        add_datetime_to_context=True,
        markdown=True,
    )
