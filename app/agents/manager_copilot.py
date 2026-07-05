from app.data.energy_report import EnergyReport
from app.agents.energy_analyst import EnergyAnalystAgent


class ManagerCopilot:
    """
    MVP coordinator agent.

    Responsibilities:
    - Receive an EnergyReport
    - Call the EnergyAnalystAgent
    - Prepare a management-friendly response
    """

    def __init__(self):
        self.name = "Manager Copilot"
        self.energy_analyst = EnergyAnalystAgent()

    def review_energy_report(self, report: EnergyReport) -> dict:
        analysis = self.energy_analyst.analyze(report)

        decision_required = analysis["overall_status"] == "Needs Attention"

        if decision_required:
            recommendation = (
                "Management review is recommended because the specific energy "
                "consumption is above target."
            )
        else:
            recommendation = (
                "No immediate management action is required. Continue monitoring."
            )

        return {
            "copilot": self.name,
            "analysis_summary": analysis["summary"],
            "overall_status": analysis["overall_status"],
            "observations": analysis["observations"],
            "recommendation": recommendation,
            "human_approval_required": decision_required,
        }