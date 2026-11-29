# PraisonAIBio

> Open-source AI agents and interactive web studio for systems biology — discover, inspect, simulate, and compare curated models from BioModels.org.

Discover, inspect, simulate, and compare curated systems-biology models from [BioModels.org](https://www.biomodels.org) — using an **interactive web studio**, plain Python tools, AI agents, or YAML workflows.

Built for biologists, lab scientists, and computational modellers on [PraisonAI](https://github.com/MervinPraison/PraisonAI) and [PraisonAIUI](https://ui.praison.ai).

- [Get Started](https://bio.praison.ai/docs/get-started.md)
  Zero-to-first-result step-by-step guide — no heavy coding required.
- [Interactive Studio](https://bio.praison.ai/docs/interactive-ui.md)
  Launch a point-and-click web workbench for search, trust scores, and live charts.
- [For Lab Scientists](https://bio.praison.ai/docs/for-researchers.md)
  Plain-English walkthrough of discovery, assumption checks, and simulations.
- [Examples](https://bio.praison.ai/docs/examples.md)
  Minimal 2-line scripts, direct tools, and AI agent studies with tested outputs.
- [28 BioModels Tools](https://bio.praison.ai/docs/tools-at-a-glance.md)
  Search, trust scorecards, SBML graphs, BASICO simulations, and repro bundles.
- [YAML Workflows](https://bio.praison.ai/docs/concepts/workflows.md)
  Multi-agent pipelines with human approval gates and safety policies.

## Try it in 60 seconds

1. **Install PraisonAIBio**

   ```bash pip
   pip install "praisonai-bio[simulation,ui]"
   ```

   ```bash uv
   uv pip install "praisonai-bio[simulation,ui]"
   ```

   ```bash From source
   git clone https://github.com/MervinPraison/PraisonAIBio.git
   cd PraisonAIBio
   pip install -e "src/praisonai-bio[all]"
   ```

2. **Verify your setup**

   ```bash
   praisonai-bio doctor
   ```
   This checks your BioModels tools (28), BASICO simulator, and PraisonAIUI installation.

3. **Pick how you want to work**

   ### Interactive Web Studio (No code)

   ```bash
   aiui run apps/bio_studio/app.py
   ```
   Opens **PraisonAIBio Studio** in your browser with BioModels Explorer, Model Inspector, Simulate & Perturb charts, Repro Bundle exporter, and AI Chat.

   ### Direct Python tool (No API key)

   ```python
   import praisonai_bio

   print(praisonai_bio.search_models.run(query="glycolysis", num_results=5))
   ```

   ### AI Agent

   ```python
   import praisonai_bio
   from praisonaiagents import Agent
   from praisonai_bio.config.presets import DISCOVERY_AGENT

   agent = Agent(**DISCOVERY_AGENT, toolsets=["biomodels-readonly"])
   print(agent.start("Find the most trustworthy curated yeast glycolysis model"))
   ```

   ### YAML Workflow

   ```bash
   praisonai workflow run workflows/cookbooks/glycolysis_demo.yaml
   ```

## How PraisonAIBio works

```mermaid
flowchart LR
    Q(["Your biological question"]) --> A["PraisonAIBio Studio / AI Agent"]
    A --> B[("BioModels.org REST API")]
    A --> C["SBML Parser & Trust Scorecard"]
    A --> D["BASICO / COPASI Simulator"]
    C --> R["Interactive Report, Charts & Repro Bundle"]
    D --> R
```

> **Tip: Recommended starter model**
>
> Try **BIOMD0000000206** (*Wolf 2000 — Yeast Glycolytic Oscillations*). It is manually curated (Trust Score **100/100, Grade A**), simulates cleanly in under 1 second, and is used throughout our guides and benchmarks.

## Next steps

- [Interactive Decision Guide](https://bio.praison.ai/docs/interactive-guide.md)
  Not sure which workflow fits your study? Follow our guided self-check.
- [Copy-Paste Quick Tasks](https://bio.praison.ai/docs/quick-tasks.md)
  One-command snippets for searching, validating, simulating, and exporting.
