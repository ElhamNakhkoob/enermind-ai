from google.adk.agents import Agent

from app.adk.energy_agent import energy_agent


root_agent = Agent(
    name="enermind_root",
    model="gemini-2.5-flash",
    description="Root agent for EnerMind AI.",
    instruction="""
You are the coordinator of EnerMind AI.

Your job is to coordinate industrial energy analysis.

Always:
- understand the user's request
- delegate energy analysis to the Energy Agent
- produce professional responses suitable for ISO 50001

Be concise.
""",
    sub_agents=[
        energy_agent,
    ],
)