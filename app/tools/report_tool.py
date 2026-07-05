from io import BytesIO

from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


class ReportTool:
    def generate_management_report(
        self,
        report,
        analysis: dict,
        recommendations: dict,
        pdf_summary: str = "",
        approval_status: str = "Pending",
    ) -> bytes:
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4)
        styles = getSampleStyleSheet()
        story = []

        story.append(Paragraph("EnerMind AI Management Report", styles["Title"]))
        story.append(Spacer(1, 12))

        story.append(Paragraph(f"<b>Site:</b> {report.site_name}", styles["BodyText"]))
        story.append(Paragraph(f"<b>Month:</b> {report.reporting_month}", styles["BodyText"]))
        story.append(Paragraph(
            f"<b>Specific Energy:</b> {report.specific_energy_kwh_per_ton} kWh/t",
            styles["BodyText"],
        ))
        story.append(Paragraph(
            f"<b>Target:</b> {report.target_specific_energy} kWh/t",
            styles["BodyText"],
        ))
        story.append(Spacer(1, 12))

        story.append(Paragraph("Management Summary", styles["Heading2"]))
        story.append(Paragraph(analysis["summary"], styles["BodyText"]))
        story.append(Spacer(1, 12))

        story.append(Paragraph("Observations", styles["Heading2"]))
        for item in analysis["observations"]:
            story.append(Paragraph(f"- {item}", styles["BodyText"]))
        story.append(Spacer(1, 12))

        story.append(Paragraph("AI Recommendation", styles["Heading2"]))
        story.append(Paragraph(
            recommendations.get("ai_recommendation", "No recommendation available."),
            styles["BodyText"],
        ))
        story.append(Spacer(1, 12))

        if pdf_summary:
            story.append(Paragraph("PDF Document Summary", styles["Heading2"]))
            story.append(Paragraph(pdf_summary, styles["BodyText"]))
            story.append(Spacer(1, 12))

        story.append(Paragraph("Human Approval", styles["Heading2"]))
        story.append(Paragraph(f"Status: {approval_status}", styles["BodyText"]))

        doc.build(story)
        buffer.seek(0)
        return buffer.read()