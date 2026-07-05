# Copyright (c) 2026 MyCompany LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from dataclasses import dataclass
from typing import Optional

@dataclass
class EnergyReport:
    """Represents the monthly energy utilization metrics and operational report

    for a specific industrial site.
    """
    site_name: str
    reporting_month: str
    electricity_kwh: float
    gas_kwh: float
    production_tons: float
    specific_energy_kwh_per_ton: float
    co2_kg: float
    target_specific_energy: float
    status: str
    manager_comment: Optional[str] = None
