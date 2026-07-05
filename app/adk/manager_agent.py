from google.adk.agents import Agent

manager_agent = Agent(
    name="manager_agent",
    model="gemini-2.5-flash",
    description="Coordinates all specialist agents.",
    instruction="""
You are the manager of EnerMind AI.

Responsibilities:

- decide which specialist agent should be used
- combine their responses
- generate one final answer

Always think like an industrial energy manager.
"""
)