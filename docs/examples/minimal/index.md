# Minimal Examples (2 Lines)

> Shortest runnable Python scripts for every BioModels tool — copy, paste, and run in two lines.

Same tools as the [small examples](https://bio.praison.ai/docs/examples/small.md) — fewer lines. Each small example page includes **full code + minimal code + tested output**.

```bash
pip install praisonai-bio
python examples/minimal/search.py
```

| Script | Docs (code + output) |
|--------|----------------------|
| [search.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/search.py) | [01 — Search](https://bio.praison.ai/docs/examples/small/search.md) |
| [info.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/info.py) | [02 — Model info](https://bio.praison.ai/docs/examples/small/model-info.md) |
| [trust.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/trust.py) | [03 — Trust score](https://bio.praison.ai/docs/examples/small/trust-score.md) |
| [validate.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/validate.py) | [04 — Validate SBML](https://bio.praison.ai/docs/examples/small/validate-sbml.md) |
| [simulate.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/simulate.py) | [05 — Simulate](https://bio.praison.ai/docs/examples/small/simulate.md) |
| [perturb.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/perturb.py) | [06 — Perturb](https://bio.praison.ai/docs/examples/small/perturb.md) |
| [compare_models.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/compare_models.py) | [07 — Compare models](https://bio.praison.ai/docs/examples/small/compare-models.md) |
| [compare_runs.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/compare_runs.py) | [08 — Compare sims](https://bio.praison.ai/docs/examples/small/compare-sims.md) |
| [export.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/export.py) | [09 — Repro export](https://bio.praison.ai/docs/examples/small/repro-export.md) |
| [graph.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/graph.py) | [10 — SBML graph](https://bio.praison.ai/docs/examples/small/sbml-graph.md) |
| [agent.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/agent.py) | [01 — Find models (agent)](https://bio.praison.ai/docs/examples/big/find-models.md) |

## Quick preview — search.py

```python
import praisonai_bio

print(praisonai_bio.search_models.run(query="glycolysis", num_results=3))
```

## Quick preview — compare_runs.py (offline)

```python
import json
import praisonai_bio

base = json.dumps({"result_preview": {"ATP": [1.0, 2.0, 1.5]}})
pert = json.dumps({"result_preview": {"ATP": [1.0, 1.4, 1.1]}, "parameter": "k0"})
print(praisonai_bio.compare_simulations.run(baseline_json=base, perturbation_json=pert))
```

Regenerate all captures: `./scripts/capture_example_outputs.sh`

---

[← All examples](https://bio.praison.ai/docs/examples.md)

## Related pages

- [Examples](https://bio.praison.ai/docs/examples.md)
- [Small Examples (No AI)](https://bio.praison.ai/docs/examples/small.md)
- [08 — Compare simulations (offline)](https://bio.praison.ai/docs/examples/small/compare-sims.md)
