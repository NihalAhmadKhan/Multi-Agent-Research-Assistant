"""
Multi-Agent Research Assistant
==============================
A Knowledge Sharing Session demo showcasing multi-agent coordination
using the Agno framework with OpenAI models.

Key Concepts Demonstrated:
  - Agent Coordination: Team Leader delegates tasks in phases
  - Tool Use: Each agent uses specialized tools (DuckDuckGo, arXiv, Wikipedia, etc.)
  - Agent Communication: Agents share context via send_team_context_to_members

Agents:
  1. Web Researcher     — GPT-4o-mini + DuckDuckGo
  2. Academic Researcher — GPT-4o + arXiv
  3. Article Reader      — GPT-4o-mini + Newspaper4k
  4. Fact Checker        — GPT-4o + Wikipedia
  5. Summarizer          — GPT-4o-mini (context compression)
  6. Report Writer       — GPT-4o-mini
  Team Leader            — GPT-4o (coordinate mode)

Usage:
  python main.py
  python main.py "Your custom research topic here"
"""

import sys

from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel

from team.research_team import create_research_team
from utils.logging_config import setup_logging

# Load API keys from .env file
load_dotenv()

# Setup logging
setup_logging()

console = Console()


def display_banner():
    """Display a welcome banner showing the agent architecture."""
    banner = (
        "[bold cyan]Multi-Agent Research Assistant[/bold cyan]\n"
        "[dim]Powered by Agno Framework | KSS Demo[/dim]\n\n"
        "[yellow]Agents & Providers:[/yellow]\n"
        "  1. Web Researcher      [green]GPT-4o-mini[/green] + DuckDuckGo\n"
        "  2. Academic Researcher  [green]GPT-4o[/green]     + arXiv\n"
        "  3. Article Reader       [green]GPT-4o-mini[/green] + Newspaper4k\n"
        "  4. Fact Checker         [green]GPT-4o[/green]     + Wikipedia\n"
        "  5. Summarizer           [green]GPT-4o-mini[/green] (context compression)\n"
        "  6. Report Writer        [green]GPT-4o-mini[/green]\n\n"
        "[yellow]Team Leader:[/yellow] [green]GPT-4o[/green] (coordinate mode)\n\n"
        "[yellow]Flow:[/yellow] Discovery -> Analysis -> Summarize -> Synthesis"
    )
    console.print(Panel(banner, title="KSS Demo", border_style="cyan"))


def main():
    display_banner()

    # Get topic from CLI args or use default
    if len(sys.argv) > 1:
        topic = " ".join(sys.argv[1:])
    else:
        topic = "The research and innovation landscape of AI in healthcare"

    console.print(f"\n[bold green]Research Topic:[/bold green] {topic}\n")
    console.print("[dim]Creating research team...[/dim]")

    team = create_research_team()

    console.print("[dim]Starting multi-agent research pipeline...[/dim]\n")

    prompt = (
        f"Research the following topic thoroughly and produce a comprehensive report:\n\n"
        f"TOPIC: {topic}\n\n"
        f"Follow the phased research process:\n"
        f"1. Web + Academic discovery\n"
        f"2. Article reading + Fact checking\n"
        f"2.5. Summarize all research into a concise digest\n"
        f"3. Final report synthesis (based on the digest)\n\n"
        f"Ensure web sources, academic papers, fact-checking, "
        f"summarization, and a final synthesis report are all included."
    )

    # Stream the team's response for live demo visibility
    team.print_response(prompt, stream=True)

    console.print("\n[bold green]Research complete![/bold green]")
    console.print("[dim]Report saved to: reports/report.md[/dim]")


if __name__ == "__main__":
    main()
