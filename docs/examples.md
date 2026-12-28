# Examples

> Runnable Python scripts, interactive notebooks, and AI agent studies with captured live outputs from BioModels.org.

Runnable scripts with **recorded sample output** (captured from live runs against BioModels.org).

- [Minimal — 2 lines](https://bio.praison.ai/docs/examples/minimal.md)
  Shortest possible scripts. Same tools, fewest lines.
- [Small — no AI](https://bio.praison.ai/docs/examples/small.md)
  10 direct tool calls. No API key. Fastest learning path.
- [Agent — with AI](https://bio.praison.ai/docs/examples/big.md)
  7 PraisonAI agent walkthroughs using BioModels toolsets and presets.
- [Notebooks](https://bio.praison.ai/docs/examples/notebooks.md)
  Interactive Jupyter notebooks for step-by-step discovery and simulation.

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

Not sure which path to pick? Try the [Interactive Guide](https://bio.praison.ai/docs/interactive-guide.md) or launch the [Interactive Studio](https://bio.praison.ai/docs/interactive-ui.md).

## All examples

### Small — direct tools (no AI)

| Example | Script | Docs |
|---------|--------|------|
| Search models | `examples/small/01_search.py` | [01 — Search](https://bio.praison.ai/docs/examples/small/search.md) |
| Model metadata | `examples/small/02_model_info.py` | [02 — Model info](https://bio.praison.ai/docs/examples/small/model-info.md) |
| Trust score | `examples/small/03_trust_score.py` | [03 — Trust score](https://bio.praison.ai/docs/examples/small/trust-score.md) |
| Validate SBML | `examples/small/04_validate_sbml.py` | [04 — Validate SBML](https://bio.praison.ai/docs/examples/small/validate-sbml.md) |
| Simulate | `examples/small/05_simulate.py` | [05 — Simulate](https://bio.praison.ai/docs/examples/small/simulate.md) |
| Perturb | `examples/small/06_perturb.py` | [06 — Perturb](https://bio.praison.ai/docs/examples/small/perturb.md) |
| Compare models | `examples/small/07_compare_models.py` | [07 — Compare models](https://bio.praison.ai/docs/examples/small/compare-models.md) |
| Compare sims | `examples/small/08_compare_sims.py` | [08 — Compare sims](https://bio.praison.ai/docs/examples/small/compare-sims.md) |
| Repro export | `examples/small/09_repro_export.py` | [09 — Repro export](https://bio.praison.ai/docs/examples/small/repro-export.md) |
| SBML graph | `examples/small/10_sbml_graph.py` | [10 — SBML graph](https://bio.praison.ai/docs/examples/small/sbml-graph.md) |

### Agent — with AI

| Example | Script | Docs |
|---------|--------|------|
| Find models | `examples/big/01_find_models.py` | [01 — Find models](https://bio.praison.ai/docs/examples/big/find-models.md) |
| Summarise model | `examples/big/02_summarise_model.py` | [02 — Summarise](https://bio.praison.ai/docs/examples/big/summarise-model.md) |
| Discovery study | `examples/big/03_discovery_study.py` | [03 — Discovery](https://bio.praison.ai/docs/examples/big/discovery-study.md) |
| Glycolysis demo | `examples/big/04_glycolysis_demo.py` | [04 — Glycolysis](https://bio.praison.ai/docs/examples/big/glycolysis-demo.md) |
| Perturb + compare | `examples/big/05_perturb_compare.py` | [05 — Perturb compare](https://bio.praison.ai/docs/examples/big/perturb-compare.md) |
| Full repro study | `examples/big/06_full_repro_study.py` | [06 — Full repro](https://bio.praison.ai/docs/examples/big/full-repro-study.md) |
| Presets + skills | `examples/big/07_agent_with_configs.py` | [07 — Agent configs](https://bio.praison.ai/docs/examples/big/agent-with-configs.md) |

> **Note: Agent output varies**
>
> LLM replies differ slightly each run. Captured outputs on each page come from real live runs.

## YAML workflows

```bash
praisonai workflow run workflows/cookbooks/glycolysis_demo.yaml
```

See [Workflows](https://bio.praison.ai/docs/concepts/workflows.md).

## Related pages

- [Minimal Examples (2 Lines)](https://bio.praison.ai/docs/examples/minimal.md)
- [Small Examples (No AI)](https://bio.praison.ai/docs/examples/small.md)
- [Notebooks](https://bio.praison.ai/docs/examples/notebooks.md)
