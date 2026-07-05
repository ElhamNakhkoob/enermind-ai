from app.data.energy_report import EnergyReport


class EnergyAnalystAgent:
    """
    First MVP version of the Energy Analyst.

    Responsibilities:
    - Read an EnergyReport
    - Generate a simple management summary
    - Detect basic energy status
    - Return observations

    (No Gemini, No ADK, No MCP yet)
    """

    def __init__(self):
        self.name = "Energy Analyst"

    def analyze(self, report: EnergyReport) -> dict:

        observations = []

        # Production check
        if report.production_tons <= 0:
            observations.append("No production data available.")

        # Target comparison
        if report.specific_energy_kwh_per_ton > report.target_specific_energy:
            status = "Needs Attention"
            observations.append(
                "Specific energy consumption is above the target."
            )
        else:
            status = "Good"
            observations.append(
                "Specific energy consumption is within the target."
            )

        summary = (
            f"Site {report.site_name} reported "
            f"{report.specific_energy_kwh_per_ton:.1f} kWh/t "
            f"for {report.reporting_month}. "
            f"Overall status: {status}."
        )

        return {
            "summary": summary,
            "overall_status": status,
            "observations": observations,
        }