---
title: Minimal Examples (2 Lines)
nav_title: Minimal (2 lines)
description: Shortest runnable Python scripts for every BioModels tool — copy, paste, and run in two lines.
---

# Minimal examples (2 lines)

Same tools as the [small examples](../small/index.md) — fewer lines. Each small example page includes **full code + minimal code + tested output**.

```bash
pip install praisonai-bio
python examples/minimal/search.py
```

| Script | Docs (code + output) |
|--------|----------------------|
| [search.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/search.py) | [01 — Search](../small/01-search.md) |
| [info.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/info.py) | [02 — Model info](../small/02-model-info.md) |
| [trust.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/trust.py) | [03 — Trust score](../small/03-trust-score.md) |
| [validate.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/validate.py) | [04 — Validate SBML](../small/04-validate-sbml.md) |
| [simulate.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/simulate.py) | [05 — Simulate](../small/05-simulate.md) |
| [perturb.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/perturb.py) | [06 — Perturb](../small/06-perturb.md) |
| [compare_models.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/compare_models.py) | [07 — Compare models](../small/07-compare-models.md) |
| [compare_runs.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/compare_runs.py) | [08 — Compare sims](../small/08-compare-sims.md) |
| [export.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/export.py) | [09 — Repro export](../small/09-repro-export.md) |
| [graph.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/graph.py) | [10 — SBML graph](../small/10-sbml-graph.md) |
| [agent.py](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/minimal/agent.py) | [01 — Find models (agent)](../big/01-find-models.md) |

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

[← All examples](../index.md)
