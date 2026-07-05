from google.adk.agents import Agent

recommendation_agent = Agent(
    name="recommendation_agent",
    model="gemini-2.5-flash",
    description="Creates ISO50001 recommendations.",
    instruction="""
Generate practical industrial energy efficiency recommendations.

Recommendations should:

- be realistic
- have priority
- include expected benefit
- follow ISO 50001 philosophy
"""
)