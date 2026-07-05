# ⚡ EnerMind AI

AI-powered Energy Management Copilot for ISO 50001 Energy Managers.

---

## Overview

EnerMind AI is an AI-powered energy management copilot designed to help industrial energy managers analyze energy performance, summarize audit documents, generate AI recommendations, and support management decisions.

The project demonstrates a production-style multi-agent architecture built with Google ADK concepts while keeping the implementation lightweight and suitable for an MVP.

---

## Features

- Upload Energy KPI Excel files
- Upload Energy / Audit PDF documents
- Energy KPI analysis and visualization
- AI-generated management recommendations
- PDF document summarization
- Multi-agent workflow simulation
- Human approval workflow
- AI chat about uploaded documents
- Download AI Management Report (PDF)

---

## Technology Stack

- Python
- Streamlit
- Google Gemini API
- Google ADK
- Pandas
- PyMuPDF
- ReportLab
- Pytest

---

## Project Structure

```text
enermind-ai/
├── app/
│   ├── adk/                 # Google ADK agent definitions
│   ├── agents/              # AI agents
│   ├── services/            # Gemini service
│   ├── tools/               # Excel, PDF and Report tools
│   ├── ui/                  # Streamlit dashboard
│   ├── workflows/           # Energy workflow
│   └── data/                # Example data
├── tests/                   # Unit tests
├── docs/                    # Documentation
├── pyproject.toml
└── README.md
```

---

## Installation

Using uv:

```bash
uv sync
```

or

```bash
pip install -e .
```

---

## Run the Dashboard

```bash
streamlit run app/ui/dashboard.py
```

---

## Demo Files

Example files are included in the project root directory for testing the dashboard:

```text
demo_energy_report.xlsx
Internal_Energy_Audit_Report_2026.pdf
```

To test the dashboard:

1. Run the Streamlit app.
2. Click **Upload Energy KPI Excel**.
3. Select `demo_energy_report.xlsx` from the project folder.
4. Click **Upload Energy / Audit PDF**.
5. Select `Internal_Energy_Audit_Report_2026.pdf` from the project folder.
6. EnerMind AI will analyze the Excel data, summarize the PDF, generate AI recommendations, and enable report download.

---

## Running Tests

```bash
uv run pytest
```

---

## Current Workflow

1. Upload an Energy KPI Excel file
2. (Optional) Upload an Energy / Audit PDF
3. Analyze energy performance
4. Generate AI recommendations
5. Summarize uploaded PDF
6. Review recommendations
7. Human approval
8. Download AI Management Report
9. Ask questions about uploaded documents

---

## Multi-Agent Components

- Manager Copilot Agent
- Energy Agent
- Recommendation Agent
- Document Intelligence Agent
- Human Approval Workflow

---

## Future Improvements

- Native Google ADK orchestration
- MCP server integration
- Compliance Agent
- Action Prioritization Agent
- Report Generator Agent
- RAG document search
- Database integration
- Deployment on Google Cloud Run