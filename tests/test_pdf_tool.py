from app.tools.pdf_tool import PDFTool


def test_pdf_tool_handles_missing_file():
    tool = PDFTool()
    result = tool.extract_text("missing.pdf")

    assert result["status"] == "error"
    assert result["text"] == ""