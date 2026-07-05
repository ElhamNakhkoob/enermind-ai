from app.data.energy_report import EnergyReport
from app.agents.recommendation_agent import RecommendationAgent


def test_recommendation_agent_returns_ai_recommendation():
    report = EnergyReport(
        site_name="EcoSteel Plant A",
        reporting_month="March 2026",
        electricity_kwh=451200,
        gas_kwh=299000,
        production_tons=840,
        specific_energy_kwh_per_ton=537.1,
        co2_kg=185000,
        target_specific_energy=520.0,
        status="Above Target",
        manager_comment="Compressed air demand increased.",
    )

    agent = RecommendationAgent()
    result = agent.generate(report)

    assert "ai_recommendation" in result
    assert isinstance(result["ai_recommendation"], str)
    assert len(result["ai_recommendation"]) > 20