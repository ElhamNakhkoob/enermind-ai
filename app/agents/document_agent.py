from pathlib import Path


class DocumentAgent:
    """
    MVP Document Intelligence Agent.

    Current responsibilities:

    - Identify PDF documents
    - Generate simple document metadata
    - Produce a lightweight summary

    Future versions will use Gemini.
    """

    def __init__(self):
        self.name = "Document Agent"

    def analyze_document(self, file_path: str) -> dict:

        path = Path(file_path)

        if not path.exists():
            return {
                "status": "error",
                "message": "Document not found."
            }

        document_type = self.detect_document_type(path.name)

        return {
            "status": "success",
            "document_name": path.name,
            "document_type": document_type,
            "summary": f"{document_type} detected and ready for AI analysis.",
            "key_findings": [
                "Document uploaded successfully.",
                "Ready for Gemini processing."
            ]
        }

    def detect_document_type(self, filename: str) -> str:

        name = filename.lower()

        if "audit" in name:
            return "Internal Audit Report"

        if "review" in name:
            return "Management Review"

        if "policy" in name:
            return "Energy Policy"

        if "energy" in name:
            return "Energy Report"

        return "Unknown Document"