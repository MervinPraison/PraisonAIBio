# Install

> Step-by-step installation of PraisonAIBio from PyPI or source, optional BASICO simulation and PraisonAIUI Studio extras, and environment verification.

PraisonAIBio works on **macOS**, **Linux**, and **Windows** with **Python 3.10 or newer**.

## Quick install (PyPI)

```bash Core only (search, inspect, trust, SBML)
pip install praisonai-bio
```

```bash With Simulation + Interactive Studio (recommended)
pip install "praisonai-bio[simulation,ui]"
```

```bash Everything (simulation, plots, PDF/RAG, UI)
pip install "praisonai-bio[all]"
```

```bash From GitHub source (contributors)
git clone https://github.com/MervinPraison/PraisonAIBio.git
cd PraisonAIBio
pip install -e "src/praisonai-bio[all,dev]"
```

> **Tip: One import registers everything**
>
> Always include `import praisonai_bio` once at the top of your Python script before running PraisonAI agents, toolsets, or YAML workflows. It automatically registers all 28 BioModels tools, 10 toolsets, and safety hooks.

## Choose your optional extras

| Extra | Installs | When you need it |
|-------|----------|------------------|
| `simulation` | `copasi-basico>=0.90` | Running ODE time-course simulations, perturbations, parameter scans, and steady states |
| `ui` | `aiui>=0.3.188` | Launching **PraisonAIBio Studio** (`aiui run apps/bio_studio/app.py`) and building docs (`aiui dev`) |
| `plot` | `matplotlib>=3.8` | Saving static PNG simulation figures with `custom_plotter` |
| `rag` | `pypdf>=4.0` | Indexing and querying local publication PDFs |
| `all` | All of the above | Recommended for researchers who want the complete workbench |

## Verify your installation

Run the built-in health check:

```bash
praisonai-bio doctor
praisonai-bio validate check
praisonai-bio tools validate
```

You should see:
- `praisonai-bio` version and `praisonaiagents` version
- `BASICO: OK` (if `[simulation]` is installed)
- `PraisonAIUI (aiui)` version (if `[ui]` is installed)
- `28` registered BioModels tools and `sysbio-full` toolset

## PraisonAI CLI (for YAML workflows & recipes)

To run multi-agent YAML pipelines or packaged recipes from the terminal, install the `praisonai` wrapper:

```bash
pip install praisonai
praisonai-bio init
```

Run a workflow or recipe:

### YAML Workflow

```bash
praisonai workflow run workflows/cookbooks/glycolysis_demo.yaml
```

### Packaged Recipe

```bash
export PRAISONAI_RECIPE_PATH=recipes/bio
praisonai recipe run biomodels-discovery --policy bio-public
```
Available recipes: `biomodels-discovery`, `biomodels-research`, `biomodels-simulate`, `biomodels-perturb`, `biomodels-report`.

## Environment variables

| Variable | Default | Purpose |
|----------|---------|---------|
| `OPENAI_API_KEY` | *(optional)* | Required only for LLM agent reasoning (`examples/big/`, YAML workflows, AI Chat mode) |
| `BIOMODELS_BASE_URL` | `https://www.biomodels.org` | Override BioModels REST API endpoint (e.g. local mirror) |
| `PRAISONAI_POLICY_PACK` | `bio-lab` | Safety policy pack: `bio-public` (read-only) or `bio-lab` (full simulation & export) |
| `PRAISONAI_REQUIRE_APPROVAL` | `0` | Set to `1` to enforce human approval before perturbations or parameter scans |
| `PRAISONAI_RECIPE_PATH` | — | Set to `recipes/bio` when running `praisonai recipe run` |

## Preview this documentation locally (PraisonAIUI)

This documentation site is built with **PraisonAIUI** (`aiui.yaml`):

```bash
pip install -r docs/requirements.txt
aiui dev
```

Next: [Get Started](https://bio.praison.ai/docs/get-started.md) or [Interactive Studio](https://bio.praison.ai/docs/interactive-ui.md).

## Related pages

- [Recipes](https://bio.praison.ai/docs/recipes.md)
- [Interactive Studio (PraisonAIUI)](https://bio.praison.ai/docs/interactive-ui.md)
- [Interactive Guide](https://bio.praison.ai/docs/interactive-guide.md)
