# BOQ Quantity Calculator

Standard-library helpers for bill-of-quantities work: earthwork volumes (average end area and prismoidal), concrete/reinforcement estimates, item totals with waste allowance, and CSV export of a priced BOQ.

## Usage

```python
from boq import average_end_area, item_total
print(average_end_area(120, 95, 25))   # m3
print(item_total(quantity=50, rate=120, waste_pct=5))
```

## License
MIT
