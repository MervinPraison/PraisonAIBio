---
title: "08 — Compare simulations (offline)"
description: "Compare baseline vs perturbed trajectories with RMSE, peak time, and AUC."
---

# Example — 08 — Compare simulations (offline)

**Category:** Small (offline — no network) · **Script:** [`examples/small/08_compare_sims.py`](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/small/08_compare_sims.py)

Compare baseline vs perturbed trajectories with RMSE, peak time, and AUC.

## How to run

```bash
pip install praisonai-bio
python examples/small/08_compare_sims.py
```

## Example code

<Tabs>
<Tab title="Full script (examples/small/08_compare_sims.py)">

```python
import json, praisonai_bio
b = json.dumps({"result_preview": {"ATP": [1.0, 0.9, 0.8]}})
v = json.dumps({"result_preview": {"ATP": [1.0, 0.85, 0.75]}})
print(praisonai_bio.compare_simulations.run(baseline_json=b, perturbation_json=v))
```

</Tab>
<Tab title="Minimal (examples/minimal/compare_runs.py)">

```python
import json, praisonai_bio
b = json.dumps({"result_preview": {"ATP": [1.0, 0.9, 0.8]}})
v = json.dumps({"result_preview": {"ATP": [1.0, 0.85, 0.75]}})
print(praisonai_bio.compare_simulations.run(baseline_json=b, perturbation_json=v))
```

</Tab>
</Tabs>

## Tested output

Captured live via `./scripts/capture_example_outputs.sh`.

```text
{
  "baseline_keys": [
    "ATP"
  ],
  "perturbation_keys": [
    "ATP"
  ],
  "parameter_changed": null,
  "metrics": {
    "ATP": {
      "rmse": 0.04082482904638634,
      "peak_time_baseline": 0.0,
      "peak_time_variant": 0.0,
      "auc_baseline": 1.8,
      "auc_variant": 1.725
    }
  },
  "status": "compared"
}
```

---

[← Small examples](index.md) · [← All examples](../index.md)
