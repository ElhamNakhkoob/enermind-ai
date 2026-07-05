from app.data.energy_report import EnergyReport
from app.agents.energy_analyst import EnergyAnalystAgent


def test_energy_analyst_basic_flow():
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

    agent = EnergyAnalystAgent()
    result = agent.analyze(report)

    assert result["overall_status"] == "Needs Attention"
    assert "above the target" in result["observations"][0] or result["observations"][1]
    assert "EcoSteel Plant A" in result["summary"]