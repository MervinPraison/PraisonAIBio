---
title: Interactive Guide
nav_title: Interactive Guide
description: Plain-English decision guide, BASICO checklist, trust score explanation, and troubleshooting for biologists and non-developers.
---

# Interactive Guide

**Who this is for:** biologists, wet-lab scientists, and systems modellers — no software engineering background needed.

## At a glance

| Capability | Status | Plain English |
|------------|--------|---------------|
| Interactive Web Studio | Ready | Point-and-click search, trust scorecards, live charts, and AI chat (`aiui run apps/bio_studio/app.py`) |
| Find & rank models | Ready | Search curated BioModels.org entries in seconds |
| Read model structure | Ready | Summarise SBML species, reactions, annotations, and Mermaid pathway maps |
| Simulate & perturb | Optional extra | Full ODE simulations, perturbations, parameter scans, and steady states via **BASICO/COPASI** |
| Compare & trust | Ready | 0–100 Trust Score (Grade A–D), structural diff, and trajectory RMSE/AUC comparison |
| Export study bundle | Ready | Self-contained SBML, metadata, COMBINE archive, `commands.sh`, and SHA-256 checksums |
| Safety policies | Ready | `bio-public` (read-only) and `bio-lab` (full export) with git-repo protection |
| Ready-made workflows | Ready | 32 validated YAML pipelines + 5 recipes + 16 agent skills |
| Connect to Cursor / Claude | Ready | 28 BioModels tools exposed via MCP (`praisonai-bio-mcp`) |

<Tip title="One model to try first">
**BIOMD0000000206** (*Wolf 2000 — Yeast Glycolytic Oscillations*) is manually curated (Trust Score **100/100 · Grade A**) and simulates in under 1 second.
</Tip>

## Which path should I take?

<Tabs>
<Tab title="Point-and-click Web Studio">
**Best when:** you prefer a clean visual interface instead of editing scripts.

1. Install: `pip install "praisonai-bio[simulation,ui]"`
2. Launch: `aiui run apps/bio_studio/app.py`
3. Use **Explorer**, **Model Inspector**, **Simulate & Perturb**, **Repro Bundle**, and **Chat**.

Works **without** an OpenAI key (and upgrades Chat automatically if you add one).
</Tab>
<Tab title="Quick Python lookup (no AI)">
**Best when:** you know the pathway or model ID and want instant JSON output.

1. Install: `pip install praisonai-bio`
2. Pick a [quick task](quick-tasks.md) — copy, paste, run.
3. Start with `examples/small/01_search.py`.

Needs internet access to BioModels.org. No OpenAI key required.
</Tab>
<Tab title="Ask an AI agent">
**Best when:** your question is open-ended (*"Which curated models study p53 oscillations under DNA damage?"*).

1. Install + set `OPENAI_API_KEY`
2. Run `python examples/big/01_find_models.py`
3. Or run: `praisonai workflow run workflows/discovery/biomodels_discovery_pipeline.yaml`
</Tab>
<Tab title="Full automated study">
**Best when:** you want discovery → validation → approval → simulation → perturbation → comparison → repro bundle in one pipeline.

```bash
praisonai workflow run workflows/cookbooks/full_platform_pipeline.yaml
```

Eight steps with an interactive human approval checkpoint before simulations run.
</Tab>
</Tabs>

## Do I need BASICO?

<AccordionGroup>
<Accordion title="Will you run ODE time-course simulations or parameter perturbations?" defaultOpen>
**Yes** → install simulation support:
```bash
pip install "praisonai-bio[simulation]"
```
**No** → model discovery, trust scorecards, SBML validation, pathway graphs, and metadata comparisons all work without BASICO.
</Accordion>
<Accordion title="Will you only search, inspect, and compare SBML models?">
**Yes** → no BASICO needed. Use the **Explorer** and **Model Inspector** pages in the Studio, or `examples/small/01`–`04` and `10`.
</Accordion>
<Accordion title="Will you use Jupyter notebooks?">
Notebooks **01–02** work without BASICO. Notebooks **03–04** require `pip install "praisonai-bio[simulation]"` and internet access.
</Accordion>
</AccordionGroup>

## What does the Trust Score mean?

<AccordionGroup>
<Accordion title="How the 0–100 score and A–D grade work" defaultOpen>
`trust_scorecard` inspects live BioModels metadata and awards points for:
- **+40** Manually curated on BioModels (`CURATED`)
- **+25** Linked peer-reviewed publication (PubMed / DOI)
- **+15** Author or curator attribution metadata
- **+10** Named model entry
- **+10** Formal SBML / modelling approach metadata

Grades: **A** (85–100), **B** (65–84), **C** (40–64), **D** (0–39).
</Accordion>
<Accordion title="Curated vs non-curated models">
**Manually curated** entries have been verified by BioModels curators against the original published paper. Always prefer **Grade A / Curated** models for research and publication.
</Accordion>
<Accordion title="Human approval gates (HITL)">
Multi-step workflows pause before expensive parameter scans or perturbations so a scientist can inspect assumptions first. Set `PRAISONAI_REQUIRE_APPROVAL=1` to enforce this in code too.
</Accordion>
</AccordionGroup>

## Your first glycolysis study in 5 steps

```mermaid
flowchart LR
  A["1. Search"] --> B["2. Trust check"]
  B --> C["3. SBML map"]
  C --> D["4. Simulate & perturb"]
  D --> E["5. Export bundle"]
```

<Steps>
<Step title="Search curated glycolysis models">
`python examples/small/01_search.py` (or **Explorer** in PraisonAIBio Studio)
</Step>
<Step title="Check trustworthiness">
`python examples/small/03_trust_score.py` (or **Model Inspector**)
</Step>
<Step title="Build the SBML reaction map">
`python examples/small/10_sbml_graph.py`
</Step>
<Step title="Run baseline and perturbed simulations">
`python examples/small/05_simulate.py` and `python examples/small/06_perturb.py` *(requires `[simulation]`)*
</Step>
<Step title="Export an auditable reproducibility bundle">
`python examples/small/09_repro_export.py` (or **Repro Bundle** in Studio)
</Step>
</Steps>

## Troubleshooting

<AccordionGroup>
<Accordion title="Simulation failed or 'Install simulation support'">
Install BASICO:
```bash
pip install "praisonai-bio[simulation]"
praisonai-bio doctor
```
Confirm the model ID is valid (try `BIOMD0000000206`).
</Accordion>
<Accordion title="BioModels network timeout or offline lab machine">
PraisonAIBio retries transient BioModels 429/5xx errors automatically. To test offline without network access, pass a local SBML file such as `demo_data/sbml/BIOMD0000000206.xml`, or set `BIOMODELS_BASE_URL` to a local mirror.
</Accordion>
<Accordion title="Agent or workflow cannot find tools">
Make sure `import praisonai_bio` runs in the session before launching a workflow, and set `OPENAI_API_KEY` for LLM steps. Install the CLI wrapper with `pip install praisonai`.
</Accordion>
<Accordion title="Save or export blocked by policy">
Switch from public read-only mode to lab mode:
```bash
export PRAISONAI_POLICY_PACK=bio-lab
```
Note: `repro_export` also refuses to overwrite a git repository root directly — omit `output_dir` to write safely to `~/.praisonai/biomodels-runs/`.
</Accordion>
</AccordionGroup>

## Next steps

<CardGroup cols={2}>
<Card title="Interactive Studio" icon="sparkles" href="interactive-ui.md">
Open the browser workbench now.
</Card>
<Card title="Quick Tasks" icon="zap" href="quick-tasks.md">
Copy-paste commands for every common operation.
</Card>
<Card title="Tools at a Glance" icon="wrench" href="tools-at-a-glance.md">
Plain-English summary of all 28 BioModels tools.
</Card>
<Card title="Notebooks" icon="book-open" href="examples/notebooks/index.md">
Run guided Jupyter notebooks step by step.
</Card>
</CardGroup>
