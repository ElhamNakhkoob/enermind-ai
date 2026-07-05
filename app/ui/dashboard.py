import tempfile

import pandas as pd
import streamlit as st

from app.services.gemini_service import GeminiService
from app.tools.excel_tool import ExcelTool
from app.tools.pdf_tool import PDFTool
from app.tools.report_tool import ReportTool
from app.workflows.energy_workflow import EnergyWorkflow


st.set_page_config(
    page_title="EnerMind AI",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
<style>
[data-testid="stHeader"] {
    background: rgba(0,0,0,0);
}

#MainMenu, footer {
    visibility: hidden;
}

.stApp {
    background: linear-gradient(135deg, #020617 0%, #071426 45%, #0f172a 100%);
    color: #f8fafc;
}

.block-container {
    padding-top: 2rem;
    padding-left: 3rem;
    padding-right: 3rem;
    max-width: 1500px;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #020617 0%, #0f172a 100%);
    border-right: 1px solid rgba(148, 163, 184, 0.15);
}

h1, h2, h3, h4, p, label, span {
    color: #f8fafc !important;
}

.small-muted {
    color: #cbd5e1 !important;
    font-size: 14px;
}

.glass-card {
    background: rgba(15, 23, 42, 0.85);
    border: 1px solid rgba(148, 163, 184, 0.25);
    border-radius: 18px;
    padding: 24px;
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.25);
    margin-bottom: 18px;
}

.blue-card {
    border: 1px solid rgba(59, 130, 246, 0.55);
}

.green-card {
    border: 1px solid rgba(16, 185, 129, 0.55);
}

.purple-card {
    border: 1px solid rgba(124, 58, 237, 0.55);
}

.kpi-card {
    background: rgba(15, 23, 42, 0.9);
    border: 1px solid rgba(148, 163, 184, 0.25);
    border-radius: 16px;
    padding: 20px;
    min-height: 145px;
}

.kpi-label {
    color: #cbd5e1 !important;
    font-size: 14px;
}

.kpi-value {
    color: #ffffff !important;
    font-size: 26px;
    font-weight: 800;
    margin-top: 8px;
}

/* File uploader fix */
[data-testid="stFileUploader"] {
    background: rgba(15, 23, 42, 0.85) !important;
    border: 1px dashed rgba(96, 165, 250, 0.7) !important;
    border-radius: 16px !important;
    padding: 18px !important;
}

[data-testid="stFileUploader"] section {
    background: rgba(15, 23, 42, 0.95) !important;
    border: 1px dashed rgba(96, 165, 250, 0.6) !important;
    border-radius: 14px !important;
}

[data-testid="stFileUploader"] button {
    background: linear-gradient(90deg, #1d4ed8, #2563eb) !important;
    color: white !important;
    border-radius: 10px !important;
    border: none !important;
    font-weight: 700 !important;
}

[data-testid="stFileUploader"] small {
    color: #cbd5e1 !important;
}

.stButton button, .stDownloadButton button {
    background: linear-gradient(90deg, #1d4ed8, #2563eb) !important;
    color: white !important;
    border: 0 !important;
    border-radius: 12px !important;
    padding: 0.75rem 1.4rem !important;
    font-weight: 700 !important;
}

/* Download box fix */
.download-box {
    background: rgba(15, 23, 42, 0.9);
    border: 1px solid rgba(59, 130, 246, 0.35);
    border-radius: 18px;
    padding: 26px;
    margin-top: 22px;
    margin-bottom: 24px;
}

.download-button-wrapper {
    display: flex;
    align-items: center;
    justify-content: flex-end;
    height: 100%;
    padding-top: 18px;
}

.stTextInput input {
    background: #0f172a !important;
    color: white !important;
    border: 1px solid rgba(148, 163, 184, 0.35) !important;
    border-radius: 10px !important;
}

.agent-step {
    background: rgba(15, 23, 42, 0.85);
    border: 1px solid rgba(59, 130, 246, 0.28);
    border-radius: 14px;
    padding: 16px;
    min-height: 105px;
}

.agent-ok {
    color: #34d399 !important;
    font-size: 24px;
    font-weight: 900;
}

.footer {
    text-align: center;
    color: #64748b !important;
    margin-top: 35px;
    font-size: 13px;
}
</style>
""",
    unsafe_allow_html=True,
)


st.sidebar.markdown("# ⚡ EnerMind AI")
st.sidebar.markdown("AI Energy Management Copilot")
st.sidebar.divider()
st.sidebar.markdown("### Navigation")
st.sidebar.markdown("🏠 Dashboard")
st.sidebar.markdown("📂 Upload & Analyze")
st.sidebar.markdown("💬 Ask EnerMind AI")
st.sidebar.markdown("📄 Report")
st.sidebar.markdown("🕘 History")
st.sidebar.divider()
st.sidebar.markdown("### ISO 50001")
st.sidebar.info("Energy performance, recommendations and management approval.")
st.sidebar.divider()
st.sidebar.markdown("© 2026 EnerMind AI")


st.markdown('<div class="hero-title">⚡ EnerMind AI</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="hero-subtitle">AI-powered Energy Management Copilot for ISO 50001 Energy Managers</div>',
    unsafe_allow_html=True,
)
st.markdown("")

upload_col, pdf_col, rec_preview_col = st.columns([1.25, 1.25, 1.15])

with upload_col:
    st.markdown('<div class="glass-card blue-card">', unsafe_allow_html=True)
    st.markdown("### 📘 Upload Energy KPI Excel")
    st.markdown('<div class="small-muted">Upload your monthly energy KPI report (.xlsx)</div>', unsafe_allow_html=True)
    uploaded_excel = st.file_uploader(
        "Upload Energy KPI Excel",
        type=["xlsx"],
        label_visibility="collapsed",
    )
    st.markdown("</div>", unsafe_allow_html=True)

with pdf_col:
    st.markdown('<div class="glass-card green-card">', unsafe_allow_html=True)
    st.markdown("### 📄 Upload Energy / Audit PDF")
    st.markdown('<div class="small-muted">Upload energy audit, reports or any related PDF</div>', unsafe_allow_html=True)
    uploaded_pdf = st.file_uploader(
        "Upload Energy / Audit PDF",
        type=["pdf"],
        label_visibility="collapsed",
    )
    st.markdown("</div>", unsafe_allow_html=True)

with rec_preview_col:
    st.markdown('<div class="glass-card purple-card">', unsafe_allow_html=True)
    st.markdown("### 🧠 AI Recommendation")
    st.markdown(
        "Once files are uploaded, EnerMind generates an ISO 50001-style recommendation using Gemini."
    )
    st.markdown("</div>", unsafe_allow_html=True)

pdf_text = ""
pdf_summary = ""

if uploaded_excel is not None:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".xlsx") as tmp:
        tmp.write(uploaded_excel.getbuffer())
        excel_path = tmp.name

    excel_tool = ExcelTool()
    report = excel_tool.read_energy_report(excel_path)

    workflow = EnergyWorkflow()
    result = workflow.run(report)

    deviation = report.specific_energy_kwh_per_ton - report.target_specific_energy
    deviation_percent = (deviation / report.target_specific_energy) * 100

    status_label = "Needs Attention" if result["human_approval_required"] else "On Track"
    status_icon = "🔴" if result["human_approval_required"] else "🟢"
    status_class = "status-bad" if result["human_approval_required"] else "status-good"

    st.success("Analysis completed.")

    st.markdown('<div class="section-title">📊 Energy Performance Overview</div>', unsafe_allow_html=True)

    k1, k2, k3, k4 = st.columns(4)

    with k1:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">🏭 Site</div>
                <div class="kpi-value">{report.site_name}</div>
                <div class="kpi-label">Production Site</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with k2:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">📅 Month</div>
                <div class="kpi-value">{report.reporting_month}</div>
                <div class="kpi-label">Reporting Month</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with k3:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">⚡ Specific Energy</div>
                <div class="kpi-value">{report.specific_energy_kwh_per_ton:.1f} kWh/t</div>
                <div class="{status_class}">{deviation_percent:.1f}% vs target</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with k4:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">✅ Status</div>
                <div class="kpi-value">{status_icon} {status_label}</div>
                <div class="kpi-label">Performance Status</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("")

    chart_left, chart_right = st.columns(2)

    with chart_left:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("### 📈 Specific Energy")
        chart_data = pd.DataFrame(
            {
                "KPI": ["Actual", "Target"],
                "kWh/t": [
                    report.specific_energy_kwh_per_ton,
                    report.target_specific_energy,
                ],
            }
        )
        st.bar_chart(chart_data, x="KPI", y="kWh/t")
        st.markdown("</div>", unsafe_allow_html=True)

    with chart_right:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("### ⚡ Energy Mix")
        energy_mix = pd.DataFrame(
            {
                "Energy Source": ["Electricity", "Gas"],
                "kWh": [report.electricity_kwh, report.gas_kwh],
            }
        )
        st.bar_chart(energy_mix, x="Energy Source", y="kWh")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="section-title">🧠 Multi-Agent Workflow</div>', unsafe_allow_html=True)

    a1, a2, a3, a4 = st.columns(4)

    with a1:
        st.markdown(
            '<div class="agent-step"><div class="agent-ok">✓</div><b>Root Agent</b><br><span class="small-muted">Request received</span></div>',
            unsafe_allow_html=True,
        )
    with a2:
        st.markdown(
            '<div class="agent-step"><div class="agent-ok">✓</div><b>Energy Agent</b><br><span class="small-muted">KPI analysis completed</span></div>',
            unsafe_allow_html=True,
        )
    with a3:
        st.markdown(
            '<div class="agent-step"><div class="agent-ok">✓</div><b>Recommendation Agent</b><br><span class="small-muted">AI recommendation generated</span></div>',
            unsafe_allow_html=True,
        )
    with a4:
        st.markdown(
            '<div class="agent-step"><div class="agent-ok">✓</div><b>Manager Copilot</b><br><span class="small-muted">Approval decision prepared</span></div>',
            unsafe_allow_html=True,
        )

    st.markdown("")

    summary_col, recommendation_col = st.columns([1, 1.25])

    with summary_col:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("## 📋 Management Summary")
        st.write(result["analysis"]["summary"])

        st.markdown("### 🔎 Observations")
        for item in result["analysis"]["observations"]:
            st.write(f"- {item}")
        st.markdown("</div>", unsafe_allow_html=True)

    with recommendation_col:
        st.markdown('<div class="glass-card purple-card">', unsafe_allow_html=True)
        st.markdown("## 🤖 AI Recommendation")
        st.markdown(result["recommendations"]["ai_recommendation"])
        st.markdown("</div>", unsafe_allow_html=True)

    if uploaded_pdf is not None:
        st.markdown("")
        st.markdown('<div class="glass-card green-card">', unsafe_allow_html=True)
        st.markdown("## 📄 PDF Document Intelligence")

        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_pdf:
            tmp_pdf.write(uploaded_pdf.getbuffer())
            pdf_path = tmp_pdf.name

        pdf_tool = PDFTool()
        pdf_result = pdf_tool.extract_text(pdf_path)

        if pdf_result["status"] == "success":
            st.success(
                f"PDF uploaded: {pdf_result['file_name']} "
                f"({pdf_result['page_count']} pages)"
            )

            pdf_text = pdf_result["text"][:6000]

            if pdf_text:
                gemini = GeminiService()
                pdf_summary = gemini.ask(
                    f"""
You are an ISO 50001 energy management expert.

Summarize the following energy-related PDF document for a plant manager.

Focus on:
- key findings
- risks
- energy performance issues
- ISO 50001 relevance
- recommended next actions

Keep it concise and professional.

Document text:
{pdf_text}
"""
                )
                st.markdown(pdf_summary)
            else:
                st.warning("No readable text could be extracted from this PDF.")
        else:
            st.error(pdf_result["message"])

        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("")

    approval_col, chat_col = st.columns(2)

    with approval_col:
        st.markdown('<div class="glass-card green-card">', unsafe_allow_html=True)
        st.markdown("## ✅ Human Approval")

        if result["human_approval_required"]:
            decision = st.radio(
                "This recommendation requires management approval.",
                ["Pending", "Approve", "Reject"],
                horizontal=True,
            )

            if decision == "Approve":
                st.success("Recommendation approved by manager.")
            elif decision == "Reject":
                st.error("Recommendation rejected by manager.")
            else:
                st.warning("Waiting for manager decision.")
        else:
            decision = "No approval required"
            st.success("No approval required.")

        st.markdown("</div>", unsafe_allow_html=True)

    with chat_col:
        st.markdown('<div class="glass-card blue-card">', unsafe_allow_html=True)
        st.markdown("## 💬 Ask EnerMind AI")

        question = st.text_input(
            "Ask a question about the Excel report or uploaded PDF",
            placeholder="Example: What should be the first corrective action?",
        )

        if question:
            gemini = GeminiService()

            chat_prompt = f"""
You are EnerMind AI, an ISO 50001 energy management copilot.

Use the following Excel energy report and optional PDF context to answer the user's question.

Energy Report:
Site: {report.site_name}
Month: {report.reporting_month}
Electricity: {report.electricity_kwh} kWh
Gas: {report.gas_kwh} kWh
Production: {report.production_tons} tons
Specific Energy: {report.specific_energy_kwh_per_ton} kWh/t
Target Specific Energy: {report.target_specific_energy} kWh/t
Status: {report.status}
Manager Comment: {report.manager_comment}

PDF Context:
{pdf_text if pdf_text else "No PDF context available."}

User Question:
{question}

Answer clearly and professionally.
"""

            answer = gemini.ask(chat_prompt)

            st.markdown("### 🤖 EnerMind Answer")
            st.markdown(answer)

        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("")

    st.markdown('<div class="download-box">', unsafe_allow_html=True)

    dl_left, dl_right = st.columns([2.2, 1])

    with dl_left:
        st.markdown("## 📄 Download AI Management Report")
        st.markdown(
            "Download the AI-generated management report including analysis, recommendations, PDF summary and approval status."
        )

    report_tool = ReportTool()
    report_pdf = report_tool.generate_management_report(
        report=report,
        analysis=result["analysis"],
        recommendations=result["recommendations"],
        pdf_summary=pdf_summary,
        approval_status=decision,
    )

    with dl_right:
        st.markdown('<div class="download-button-wrapper">', unsafe_allow_html=True)
        st.download_button(
            label="📄 Download Report (PDF)",
            data=report_pdf,
            file_name="enermind_management_report.pdf",
            mime="application/pdf",
            use_container_width=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(
        '<div class="footer">⚡ EnerMind AI • AI-powered Energy Management Copilot • ISO 50001</div>',
        unsafe_allow_html=True,
    )

else:
    st.info("Please upload an Excel file to start.")