# Multi-Agent Research Assistant

A demonstration of multi-agent coordination using the [Agno framework](https://github.com/agno-ai/agno), showcasing how specialized AI agents can collaborate to conduct thorough research on any topic.

## Overview

This project implements a research team where each agent has a distinct role and specialized tools. The Team Leader coordinates the workflow across three phases—Discovery, Analysis, and Synthesis—delegating tasks to specialist agents and synthesizing their outputs into a comprehensive research report.

## Architecture

### Agent Pipeline

```
┌─────────────────────────────────────────────────────────────────────┐
│                        TEAM LEADER (GPT-4o)                         │
│                    Coordinates all phases + workflow                │
└─────────────────────────────────────────────────────────────────────┘
                                │
          ┌─────────────────────┼─────────────────────┐
          ▼                     ▼                     ▼
┌──────────────────┐   ┌──────────────────┐   ┌──────────────────┐
│   WEB RESEARCHER │   │ ACADEMIC         │   │  (Phase 1)       │
│   (GPT-4o-mini)  │   │ RESEARCHER       │   │  DISCOVERY       │
│   + DuckDuckGo   │   │ (GPT-4o)         │   └──────────────────┘
└──────────────────┘   │ + arXiv          │
          │            └──────────────────┘
          │                      │
          ▼                      ▼
┌──────────────────┐   ┌──────────────────┐   ┌──────────────────┐
│  ARTICLE READER  │   │   FACT CHECKER    │   │  (Phase 2)       │
│  (GPT-4o-mini)    │   │   (GPT-4o)        │   │  ANALYSIS        │
│  + Newspaper4k    │   │   + Wikipedia     │   └──────────────────┘
└──────────────────┘   └──────────────────┘
          │                      │
          └──────────┬───────────┘
                     ▼
          ┌──────────────────┐   ┌──────────────────┐
          │    SUMMARIZER    │   │  (Phase 2.5)     │
          │   (GPT-4o-mini)  │──▶│  SUMMARIZE       │
          └──────────────────┘   └──────────────────┘
                     │
                     ▼
          ┌──────────────────┐   ┌──────────────────┐
          │   REPORT WRITER  │   │  (Phase 3)       │
          │   (GPT-4o-mini)  │   │  SYNTHESIS       │
          └──────────────────┘   └──────────────────┘
                     │
                     ▼
          ┌──────────────────┐
          │   report.md      │
          └──────────────────┘
```

### Agent Roles

| Agent | Model | Tools | Responsibility |
|-------|-------|-------|----------------|
| Web Researcher | GPT-4o-mini | DuckDuckGo | Searches the web for current information, news, and diverse sources |
| Academic Researcher | GPT-4o | arXiv | Finds and analyzes academic papers from arXiv |
| Article Reader | GPT-4o-mini | Newspaper4k | Reads full articles from URLs and extracts detailed insights |
| Fact Checker | GPT-4o | Wikipedia | Verifies claims and cross-references information |
| Summarizer | GPT-4o-mini | — | Compresses all research into a concise digest |
| Report Writer | GPT-4o-mini | — | Synthesizes everything into a final structured report |
| Team Leader | GPT-4o | — | Orchestrates the pipeline and delegates tasks |

## Key Concepts Demonstrated

### 1. Agent Coordination
The Team Leader uses Agno's `coordinate` mode to orchestrate sequential phases. It decomposes tasks and delegates to specialist agents, ensuring each phase completes before the next begins.

### 2. Tool Use
Each agent is equipped with specialized tools:
- **DuckDuckGo** for web search
- **arXiv** for academic paper discovery
- **Newspaper4k** for reading full article content
- **Wikipedia** for fact verification

### 3. Agent Communication
Agents share context via `send_team_context_to_members`. The Article Reader receives URLs from the Web Researcher, the Fact Checker reviews outputs from all prior agents, and the Summarizer compresses the combined research before passing it to the Report Writer.

### 4. Context Management
The Summarizer acts as a buffer between deep analysis and synthesis—compressing all prior research into a ~3,000-5,000 word digest to prevent context window overflow in the final Report Writer.

### 5. Provider Agnosticism
The team uses OpenAI models, but Agno supports seamless switching between providers (Anthropic, Google, etc.) without changing agent logic.

## Research Pipeline

### Phase 1: Discovery
- **Web Researcher** generates diverse search queries and collects 8-10 relevant web sources with news
- **Academic Researcher** searches arXiv for 3-5 relevant papers and extracts key findings

### Phase 2: Deep Analysis
- **Article Reader** reads the full articles from Web Researcher's URLs, extracting key points, quotes, and statistics
- **Fact Checker** cross-references key claims against Wikipedia and flags inconsistencies

### Phase 2.5: Summarization
- **Summarizer** compresses all outputs from Phases 1 and 2 into a structured digest with sections for web research, academic research, article insights, fact-check findings, and key themes

### Phase 3: Synthesis
- **Report Writer** receives ONLY the Summarizer's digest and produces a comprehensive report with executive summary, background, findings, analysis, conclusions, and sources

## Setup

```bash
# Clone the repository
git clone <repository-url>
cd agentic-ai

# Install dependencies
pip install -r requirements.txt

# Configure API keys
cp .env.example .env
# Edit .env and add your OpenAI API key and Google API key
```

### Environment Variables

Create a `.env` file based on `.env.example`:

```env
OPENAI_API_KEY="your-openai-api-key"
GOOGLE_API_KEY="your-google-api-key"
```

## Usage

```bash
# Run with default topic (AI in healthcare)
python main.py

# Run with custom topic
python main.py "The impact of large language models on software development"

# Multi-word topics work too
python main.py "Sustainable energy storage solutions for grid-scale applications"
```

## Output

Running the project produces:
1. **Live console output** showing each agent's response as it runs
2. **reports/report.md** — the final synthesized research report

## Project Structure

```
├── agents/
│   ├── __init__.py
│   ├── web_researcher.py       # Web search agent (DuckDuckGo)
│   ├── academic_researcher.py  # Academic paper agent (arXiv)
│   ├── article_reader.py       # Article extraction agent (Newspaper4k)
│   ├── fact_checker.py         # Fact verification agent (Wikipedia)
│   ├── summarizer.py           # Research compression agent
│   └── report_writer.py        # Final report synthesis agent
├── team/
│   ├── __init__.py
│   └── research_team.py        # Team configuration and coordination
├── utils/
│   ├── __init__.py
│   └── logging_config.py       # Rich-based logging configuration
├── .env.example                 # Template for environment variables
├── .gitignore
├── main.py                      # Entry point
├── requirements.txt             # Python dependencies
└── README.md
```

## Dependencies

| Package | Purpose |
|---------|---------|
| agno | Multi-agent framework |
| openai | OpenAI model provider |
| google-genai | Google model provider |
| python-dotenv | Environment variable loading |
| rich | Terminal formatting and display |
| ddgs | DuckDuckGo search integration |
| newspaper4k | Article reading and parsing |
| lxml_html_clean | HTML sanitization |
| wikipedia | Wikipedia tool integration |
| arxiv | arXiv tool integration |
| pypdf | PDF processing |

## Configuration Notes

### Model Selection
The project uses a mix of GPT-4o and GPT-4o-mini to balance capability and cost:
- Larger models (GPT-4o): Academic Researcher, Fact Checker, Team Leader
- Smaller models (GPT-4o-mini): Web Researcher, Article Reader, Summarizer, Report Writer

### Context Management
The Summarizer step is critical for handling long research tasks. Without it, the combined output from all agents could exceed the LLM's context window. The Summarizer compresses ~10,000+ words of research into a focused 3,000-5,000 word digest.

### Team Coordination
The Team Leader uses `coordinate` mode, which means it actively orchestrates the workflow rather than simply aggregating results. It delegates tasks in sequence and ensures each phase completes before moving to the next.