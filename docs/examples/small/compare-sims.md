# 08 — Compare simulations (offline)

> Compare baseline vs perturbed trajectories with RMSE, peak time, and AUC.

# Example — 08 — Compare simulations (offline)

**Category:** Small (offline — no network) · **Script:** [`examples/small/08_compare_sims.py`](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/small/08_compare_sims.py)

Compare baseline vs perturbed trajectories with RMSE, peak time, and AUC.

## How to run

```bash
pip install praisonai-bio
python examples/small/08_compare_sims.py
```

## Example code

### Full script (examples/small/08_compare_sims.py)

```python
import json, praisonai_bio
b = json.dumps({"result_preview": {"ATP": [1.0, 0.9, 0.8]}})
v = json.dumps({"result_preview": {"ATP": [1.0, 0.85, 0.75]}})
print(praisonai_bio.compare_simulations.run(baseline_json=b, perturbation_json=v))
```

### Minimal (examples/minimal/compare_runs.py)

```python
import json, praisonai_bio
b = json.dumps({"result_preview": {"ATP": [1.0, 0.9, 0.8]}})
v = json.dumps({"result_preview": {"ATP": [1.0, 0.85, 0.75]}})
print(praisonai_bio.compare_simulations.run(baseline_json=b, perturbation_json=v))
```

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

[← Small examples](https://bio.praison.ai/docs/examples/small.md) · [← All examples](https://bio.praison.ai/docs/examples.md)

## Related pages

- [05 — Agent: perturb and compare](https://bio.praison.ai/docs/examples/big/perturb-compare.md)
- [05 — Simulate model](https://bio.praison.ai/docs/examples/small/simulate.md)
- [06 — Parameter perturbation](https://bio.praison.ai/docs/examples/small/perturb.md)
