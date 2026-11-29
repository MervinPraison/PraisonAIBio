---
title: Examples
nav_title: Overview
description: Runnable Python scripts, interactive notebooks, and AI agent studies with captured live outputs from BioModels.org.
---

# Examples

Runnable scripts with **recorded sample output** (captured from live runs against BioModels.org).

<CardGroup cols={2}>
<Card title="Minimal — 2 lines" icon="zap" href="minimal/index.md">
Shortest possible scripts. Same tools, fewest lines.
</Card>
<Card title="Small — no AI" icon="database" href="small/index.md">
10 direct tool calls. No API key. Fastest learning path.
</Card>
<Card title="Agent — with AI" icon="bot" href="big/index.md">
7 PraisonAI agent walkthroughs using BioModels toolsets and presets.
</Card>
<Card title="Notebooks" icon="book-open" href="notebooks/index.md">
Interactive Jupyter notebooks for step-by-step discovery and simulation.
</Card>
</CardGroup>

## Before you run

```bash
pip install "praisonai-bio[simulation]"
python -c "import praisonai_bio"
```

Agent examples also need an OpenAI API key:

```bash
export OPENAI_API_KEY=sk-...
```

Regenerate all saved outputs from a source checkout:

```bash
./scripts/capture_example_outputs.sh
```

Not sure which path to pick? Try the [Interactive Guide](../interactive-guide.md) or launch the [Interactive Studio](../interactive-ui.md).

## All examples

### Small — direct tools (no AI)

| Example | Script | Docs |
|---------|--------|------|
| Search models | `examples/small/01_search.py` | [01 — Search](small/01-search.md) |
| Model metadata | `examples/small/02_model_info.py` | [02 — Model info](small/02-model-info.md) |
| Trust score | `examples/small/03_trust_score.py` | [03 — Trust score](small/03-trust-score.md) |
| Validate SBML | `examples/small/04_validate_sbml.py` | [04 — Validate SBML](small/04-validate-sbml.md) |
| Simulate | `examples/small/05_simulate.py` | [05 — Simulate](small/05-simulate.md) |
| Perturb | `examples/small/06_perturb.py` | [06 — Perturb](small/06-perturb.md) |
| Compare models | `examples/small/07_compare_models.py` | [07 — Compare models](small/07-compare-models.md) |
| Compare sims | `examples/small/08_compare_sims.py` | [08 — Compare sims](small/08-compare-sims.md) |
| Repro export | `examples/small/09_repro_export.py` | [09 — Repro export](small/09-repro-export.md) |
| SBML graph | `examples/small/10_sbml_graph.py` | [10 — SBML graph](small/10-sbml-graph.md) |

### Agent — with AI

| Example | Script | Docs |
|---------|--------|------|
| Find models | `examples/big/01_find_models.py` | [01 — Find models](big/01-find-models.md) |
| Summarise model | `examples/big/02_summarise_model.py` | [02 — Summarise](big/02-summarise-model.md) |
| Discovery study | `examples/big/03_discovery_study.py` | [03 — Discovery](big/03-discovery-study.md) |
| Glycolysis demo | `examples/big/04_glycolysis_demo.py` | [04 — Glycolysis](big/04-glycolysis-demo.md) |
| Perturb + compare | `examples/big/05_perturb_compare.py` | [05 — Perturb compare](big/05-perturb-compare.md) |
| Full repro study | `examples/big/06_full_repro_study.py` | [06 — Full repro](big/06-full-repro-study.md) |
| Presets + skills | `examples/big/07_agent_with_configs.py` | [07 — Agent configs](big/07-agent-with-configs.md) |

<Note title="Agent output varies">
LLM replies differ slightly each run. Captured outputs on each page come from real live runs.
</Note>

## YAML workflows

```bash
praisonai workflow run workflows/cookbooks/glycolysis_demo.yaml
```

See [Workflows](../concepts/workflows.md).
