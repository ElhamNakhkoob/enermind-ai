from app.data.energy_report import EnergyReport
from app.agents.energy_analyst import EnergyAnalystAgent
from app.agents.manager_copilot import ManagerCopilot
from app.agents.recommendation_agent import RecommendationAgent


class EnergyWorkflow:
    """
    MVP workflow engine.

    Flow:
    EnergyReport -> EnergyAnalyst -> RecommendationAgent -> ManagerCopilot
    """

    def __init__(self):
        self.energy_analyst = EnergyAnalystAgent()
        self.recommendation_agent = RecommendationAgent()
        self.manager_copilot = ManagerCopilot()

    def run(self, report: EnergyReport) -> dict:
        analysis = self.energy_analyst.analyze(report)
        recommendations = self.recommendation_agent.generate(report)
        management_review = self.manager_copilot.review_energy_report(report)

        return {
            "workflow": "energy_management_review",
            "site_name": report.site_name,
            "reporting_month": report.reporting_month,
            "analysis": analysis,
            "recommendations": recommendations,
            "management_review": management_review,
            "human_approval_required": management_review[
                "human_approval_required"
            ],
        }