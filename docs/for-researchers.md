# For Researchers

> Plain-language guide for biologists and lab scientists explaining how PraisonAIBio accelerates BioModels discovery, assumption review, simulation, and reproducible reporting.

PraisonAIBio helps biologists and computational modellers **find**, **verify**, **simulate**, and **archive** curated mechanistic models from [BioModels.org](https://www.biomodels.org) — without spending days browsing XML files or wiring COPASI manually.

## What changes in your day-to-day workflow

| Traditional manual workflow | With PraisonAIBio |
|-----------------------------|-------------------|
| Browsing hundreds of BioModels pages by hand | Ranked, curated shortlist in seconds via **Explorer** or `search_models` |
| Reading papers & raw SBML XML to check quality | Instant **Trust Scorecard** (0–100, Grade A–D) + species/reaction tables + Mermaid map |
| Manually configuring COPASI for each perturbation | One-click **Simulate & Perturb** charts or `simulate_perturbation` + `parameter_scan` |
| Manually zipping files for supplementary material | Auditable **Repro Bundle** with SBML, COMBINE archive, `commands.sh`, and SHA-256 checksums |

## Three ways to work (pick what feels comfortable)

- [1. Interactive Web Studio](https://bio.praison.ai/docs/interactive-ui.md)
  Zero coding. Search models, view trust scores, plot simulations, and export bundles in your browser (`aiui run apps/bio_studio/app.py`).
- [2. Direct Python Scripts](https://bio.praison.ai/docs/examples/small.md)
  Short 2–5 line scripts for repeatable lookups, validation, and batch simulations. No AI API key needed.
- [3. AI Agents & Workflows](https://bio.praison.ai/docs/concepts/workflows.md)
  Ask open-ended questions in plain English or run multi-step YAML pipelines with human approval checkpoints.

## Typical research study flow

```mermaid
flowchart TD
    A["Research question"] --> B["Search BioModels (curated)"]
    B --> C["Rank & Trust Scorecard (Grade A–D)"]
    C --> D["SBML structure & assumption review"]
    D --> E{"Assumptions valid?"}
    E -->|Yes| F["Simulate baseline & perturbations"]
    E -->|No| B
    F --> G["Compare RMSE / AUC & Export Repro Bundle"]
```

## Ready-to-run research pipelines

YAML workflows in `workflows/discovery/` and `workflows/cookbooks/` automate the study flow above:

| Workflow file | What it does |
|---------------|--------------|
| `workflows/discovery/biomodels_discovery_pipeline.yaml` | Research question → curated, ranked shortlist |
| `workflows/discovery/biomodels_assumption_review.yaml` | Structural & assumption check with a human approval pause |
| `workflows/discovery/biomodels_baseline_simulation.yaml` | Run baseline ODE simulation via BASICO |
| `workflows/discovery/biomodels_full_research_workflow.yaml` | All discovery, review, and simulation phases together |
| `workflows/cookbooks/full_platform_pipeline.yaml` | Eight-step end-to-end study with repro bundle export |

Run any pipeline from your terminal:

```bash
praisonai workflow run workflows/discovery/biomodels_discovery_pipeline.yaml
```

> **Tip: Try the glycolysis benchmark first**
>
> Start with **BIOMD0000000206** (*Wolf 2000 — Yeast Glycolytic Oscillations*). It is manually curated, fast to simulate, and lets you test every feature in under 2 minutes.

## Quick guide: which entry point should I pick?

| If you… | Start here |
|---------|------------|
| Prefer a browser UI with no coding | `aiui run apps/bio_studio/app.py` ([Interactive Studio](https://bio.praison.ai/docs/interactive-ui.md)) |
| Already have a BioModels ID | `python examples/small/02_model_info.py` |
| Only have a pathway or disease name | `python examples/big/01_find_models.py` |
| Want an automated end-to-end study | `praisonai workflow run workflows/cookbooks/glycolysis_demo.yaml` |

Continue to [Tools at a Glance](https://bio.praison.ai/docs/tools-at-a-glance.md) or [Interactive Guide](https://bio.praison.ai/docs/interactive-guide.md).

## Related pages

- [Workflows](https://bio.praison.ai/docs/concepts/workflows.md)
- [Interactive Guide](https://bio.praison.ai/docs/interactive-guide.md)
- [Small Examples (No AI)](https://bio.praison.ai/docs/examples/small.md)
