from pathlib import Path
from pypdf import PdfReader


class PDFTool:
    """Reads PDF files and extracts text for the MVP."""

    def extract_text(self, file_path: str) -> dict:
        path = Path(file_path)

        if not path.exists():
            return {
                "status": "error",
                "message": "PDF file not found.",
                "text": "",
            }

        reader = PdfReader(str(path))
        pages_text = []

        for page in reader.pages:
            text = page.extract_text() or ""
            pages_text.append(text)

        full_text = "\n".join(pages_text).strip()

        return {
            "status": "success",
            "file_name": path.name,
            "page_count": len(reader.pages),
            "text": full_text,
        }