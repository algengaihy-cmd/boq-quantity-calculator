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

## Context

Bills of quantities drive cost control on civil works — marine structures, irrigation channels and earthworks alike. Small arithmetic slips in earthwork volumes or waste allowances propagate directly into priced totals and claims. These helpers encode the standard formulas (average end area, prismoidal, waste-adjusted item totals) in tested code so quantity take-off is reproducible and auditable.

## Example

```bash
python examples/earthwork_boq.py
```

## Testing

```bash
PYTHONPATH=. pytest -q
```

CI runs the tests on Python 3.10–3.12. See [CONTRIBUTING.md](CONTRIBUTING.md).
