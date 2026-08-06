from crewai import Task
from agents import researcher, analyst, writer, editor

# Task 1: Research
research_task = Task(
    description=(
        "Conduct a thorough search on '{topic}'. Find key developments, stats, "
        "challenges, and future trends. Collect reliable source URLs."
    ),
    expected_output="A structured summary of raw research findings with source links.",
    agent=researcher
)

# Task 2: Analysis (Receives research output)
analysis_task = Task(
    description=(
        "Review the research output on '{topic}'. Identify the top 3-5 major takeaways, "
        "categorize core insights, and resolve conflicting information."
    ),
    expected_output="An organized outline highlighting core metrics, challenges, and trends.",
    agent=analyst
)

# Task 3: Writing (Receives analysis output)
write_task = Task(
    description=(
        "Draft a complete research report on '{topic}' based on the analysis. "
        "Include an Executive Summary, Key Insights, Market Trends, and Conclusion."
    ),
    expected_output="A complete draft report formatted in clean Markdown.",
    agent=writer
)

# Task 4: Editing (Final Quality Pass)
edit_task = Task(
    description=(
        "Review the written draft for '{topic}'. Fix grammar, polish formatting, "
        "ensure professional tone, and maintain all source URLs in a final References section."
    ),
    expected_output="A production-ready executive report in final Markdown format.",
    agent=editor
) 