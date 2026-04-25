from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.arxiv import ArxivTools


def create_academic_researcher() -> Agent:
    """Create an Academic Researcher agent powered by GPT-4o + arXiv.
    """
    return Agent(
        name="Academic Researcher",
        role="Searches academic papers and extracts scholarly insights",
        model=OpenAIChat(id="gpt-4o"),
        tools=[
            ArxivTools(
                enable_search_arxiv=True,
                enable_read_arxiv_papers=True,
            ),
        ],
        instructions=[
            "You are an academic research specialist.",
            "Search arXiv for papers related to the research topic.",
            "Find 3-5 most relevant academic papers.",
            "For each paper, extract: title, authors, year, key findings, and methodology.",
            "Identify the current state of academic consensus on the topic.",
            "Note any conflicting findings or open research questions.",
            "Summarize how academic research relates to the practical aspects of the topic.",
        ],
        add_datetime_to_context=True,
        markdown=True,
    )
