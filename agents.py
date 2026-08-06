import os
import time
from dotenv import load_dotenv
from crewai import Agent, LLM
from crewai.tools import tool
from duckduckgo_search import DDGS

load_dotenv()

gemini_llm = LLM(
    model="gemini/gemini-2.5-flash",
    api_key=os.getenv("GEMINI_API_KEY"),
)

@tool("DuckDuckGo Search")
def search_tool(query: str) -> str:
    """Search the web for real-time information on a given topic."""
    time.sleep(1)  # Brief pause to respect DDG rate limits
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=3))
            if not results:
                return "No search results returned. Proceed using foundational knowledge on this topic."
            return str(results)
    except Exception as e:
        return f"Search service busy: {str(e)}. Proceed using alternative query or internal domain knowledge."

researcher = Agent(
    role="Senior Web Researcher",
    goal="Gather comprehensive and factual information about {topic}.",
    backstory="Expert researcher specializing in gathering core metrics and developments.",
    tools=[search_tool],
    verbose=True,
    memory=False,
    llm=gemini_llm,
    max_rpm=10,   # Increased from 2 to avoid execution bottlenecks
    max_iter=2,
)

analyst = Agent(
    role="Data & Insights Analyst",
    goal="Analyze research findings on {topic} and extract core trends.",
    backstory="Data analyst skilled at turning raw research into clean summaries.",
    verbose=True,
    memory=False,
    llm=gemini_llm,
    max_rpm=10,
)

writer = Agent(
    role="Technical Report Writer",
    goal="Draft a well-structured executive report on {topic}.",
    backstory="Technical writer crafting concise executive documents.",
    verbose=True,
    memory=False,
    llm=gemini_llm,
    max_rpm=10,
)

editor = Agent(
    role="Chief Editor & Quality Auditor",
    goal="Polish the report for tone, layout, and source citations.",
    backstory="Quality auditor ensuring clean Markdown layout and reference links.",
    verbose=True,
    memory=False,
    llm=gemini_llm,
    max_rpm=10,
) 