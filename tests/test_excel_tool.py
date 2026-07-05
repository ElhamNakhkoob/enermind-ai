from openpyxl import Workbook
from app.tools.excel_tool import ExcelTool


def test_excel_tool_reads_energy_report(tmp_path):
    file_path = tmp_path / "energy_report.xlsx"

    workbook = Workbook()
    sheet = workbook.active

    sheet.append([
        "site_name",
        "reporting_month",
        "electricity_kwh",
        "gas_kwh",
        "production_tons",
        "specific_energy_kwh_per_ton",
        "co2_kg",
        "target_specific_energy",
        "status",
        "manager_comment",
    ])

    sheet.append([
        "EcoSteel Plant A",
        "March 2026",
        451200,
        299000,
        840,
        537.1,
        185000,
        520.0,
        "Above Target",
        "Compressed air demand increased.",
    ])

    workbook.save(file_path)

    tool = ExcelTool()
    report = tool.read_energy_report(str(file_path))

    assert report.site_name == "EcoSteel Plant A"
    assert report.reporting_month == "March 2026"
    assert report.specific_energy_kwh_per_ton == 537.1