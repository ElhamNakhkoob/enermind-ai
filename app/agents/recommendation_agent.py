from app.data.energy_report import EnergyReport
from app.services.gemini_service import GeminiService


class RecommendationAgent:
    """
    AI-powered Recommendation Agent.

    Uses Gemini to generate industrial energy recommendations.
    """

    def __init__(self):
        self.gemini = GeminiService()

    def generate(self, report: EnergyReport):

        prompt = f"""
You are a senior ISO 50001 energy management consultant.

Analyze the following monthly industrial energy report.

Site:
{report.site_name}

Month:
{report.reporting_month}

Electricity:
{report.electricity_kwh} kWh

Gas:
{report.gas_kwh} kWh

Production:
{report.production_tons} tons

Specific Energy:
{report.specific_energy_kwh_per_ton} kWh/t

Target:
{report.target_specific_energy} kWh/t

Status:
{report.status}

Manager Comment:
{report.manager_comment}

Generate:

1. Executive Summary

2. Top 3 recommendations

3. Priority (High / Medium / Low)

4. Expected benefit

Use professional language.
"""

        answer = self.gemini.ask(prompt)

        return {
            "ai_recommendation": answer
        }