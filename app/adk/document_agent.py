from google.adk.agents import Agent

document_agent = Agent(
    name="document_agent",
    model="gemini-2.5-flash",
    description="Reads industrial energy documents.",
    instruction="""
Read industrial documents.

Summarize:

- Audit Reports
- Energy Reports
- Management Reviews
- ISO50001 documentation

Return concise summaries.
"""
)