from pathlib import Path

from app.agents.document_agent import DocumentAgent


def test_document_agent_detects_document(tmp_path):

    pdf = tmp_path / "Internal_Audit_Report.pdf"

    pdf.write_text("Dummy PDF")

    agent = DocumentAgent()

    result = agent.analyze_document(str(pdf))

    assert result["status"] == "success"
    assert result["document_type"] == "Internal Audit Report"