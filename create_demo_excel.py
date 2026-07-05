from openpyxl import Workbook

wb = Workbook()
ws = wb.active

ws.append([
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

ws.append([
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

wb.save("demo_energy_report.xlsx")
print("demo_energy_report.xlsx created")