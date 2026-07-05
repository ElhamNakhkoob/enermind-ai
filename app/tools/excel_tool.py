from openpyxl import load_workbook

from app.data.energy_report import EnergyReport


class ExcelTool:
    """Reads simple Excel energy data and converts it into EnergyReport."""

    def read_energy_report(self, file_path: str) -> EnergyReport:
        workbook = load_workbook(file_path, data_only=True)
        sheet = workbook.active

        headers = [cell.value for cell in sheet[1]]
        values = [cell.value for cell in sheet[2]]

        data = dict(zip(headers, values))

        return EnergyReport(
            site_name=data.get("site_name"),
            reporting_month=data.get("reporting_month"),
            electricity_kwh=float(data.get("electricity_kwh", 0)),
            gas_kwh=float(data.get("gas_kwh", 0)),
            production_tons=float(data.get("production_tons", 0)),
            specific_energy_kwh_per_ton=float(
                data.get("specific_energy_kwh_per_ton", 0)
            ),
            co2_kg=float(data.get("co2_kg", 0)),
            target_specific_energy=float(data.get("target_specific_energy", 0)),
            status=data.get("status", "Unknown"),
            manager_comment=data.get("manager_comment"),
        )