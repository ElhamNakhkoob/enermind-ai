from app.data.energy_report import EnergyReport
from app.workflows.energy_workflow import EnergyWorkflow


def test_energy_workflow_runs_end_to_end():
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

    workflow = EnergyWorkflow()
    result = workflow.run(report)

    assert result["workflow"] == "energy_management_review"
    assert result["human_approval_required"] is True
    assert result["analysis"]["overall_status"] == "Needs Attention"
    assert len(result["recommendations"]) >= 1