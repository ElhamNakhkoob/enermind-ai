from app.data.energy_report import EnergyReport
from app.agents.manager_copilot import ManagerCopilot


def test_manager_copilot_requires_approval_when_above_target():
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

    copilot = ManagerCopilot()
    result = copilot.review_energy_report(report)

    assert result["overall_status"] == "Needs Attention"
    assert result["human_approval_required"] is True
    assert "Management review is recommended" in result["recommendation"]