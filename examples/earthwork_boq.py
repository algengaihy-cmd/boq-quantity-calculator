"""Price an earthwork BOQ item. Run from the repo root:

    python examples/earthwork_boq.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from boq import average_end_area, item_total

volume_m3 = average_end_area(12.0, 18.0, 25.0)
print(f"Excavation volume: {volume_m3:.2f} m3")
print(f"Priced total: {item_total(volume_m3, 850.0):,.2f}")
