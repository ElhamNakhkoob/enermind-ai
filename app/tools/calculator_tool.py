class CalculatorTool:
    """Simple energy calculation helper for the MVP."""

    def calculate_specific_energy(self, total_energy_kwh: float, production_tons: float) -> float:
        if production_tons <= 0:
            return 0.0
        return total_energy_kwh / production_tons

    def calculate_deviation_percent(self, actual: float, target: float) -> float:
        if target <= 0:
            return 0.0
        return ((actual - target) / target) * 100

    def calculate_total_energy(self, electricity_kwh: float, gas_kwh: float) -> float:
        return electricity_kwh + gas_kwh