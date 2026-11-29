---
title: PraisonAIBio
nav_title: Overview
description: Open-source AI agents and interactive web studio for systems biology — discover, inspect, simulate, and compare curated models from BioModels.org.
---

# PraisonAIBio

Discover, inspect, simulate, and compare curated systems-biology models from [BioModels.org](https://www.biomodels.org) — using an **interactive web studio**, plain Python tools, AI agents, or YAML workflows.

Built for biologists, lab scientists, and computational modellers on [PraisonAI](https://github.com/MervinPraison/PraisonAI) and [PraisonAIUI](https://ui.praison.ai).

<CardGroup cols={3}>
<Card title="Get Started" icon="rocket" href="get-started/index.md">
Zero-to-first-result step-by-step guide — no heavy coding required.
</Card>
<Card title="Interactive Studio" icon="sparkles" href="interactive-ui.md">
Launch a point-and-click web workbench for search, trust scores, and live charts.
</Card>
<Card title="For Lab Scientists" icon="microscope" href="for-researchers.md">
Plain-English walkthrough of discovery, assumption checks, and simulations.
</Card>
<Card title="Examples" icon="flask-conical" href="examples/index.md">
Minimal 2-line scripts, direct tools, and AI agent studies with tested outputs.
</Card>
<Card title="28 BioModels Tools" icon="wrench" href="tools-at-a-glance.md">
Search, trust scorecards, SBML graphs, BASICO simulations, and repro bundles.
</Card>
<Card title="YAML Workflows" icon="git-branch" href="concepts/workflows.md">
Multi-agent pipelines with human approval gates and safety policies.
</Card>
</CardGroup>

## Try it in 60 seconds

<Steps>
<Step title="Install PraisonAIBio">
<CodeGroup>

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

</CodeGroup>
</Step>
<Step title="Verify your setup">
```bash
praisonai-bio doctor
```
This checks your BioModels tools (28), BASICO simulator, and PraisonAIUI installation.
</Step>
<Step title="Pick how you want to work">
<Tabs>
<Tab title="Interactive Web Studio (No code)">
```bash
aiui run apps/bio_studio/app.py
```
Opens **PraisonAIBio Studio** in your browser with BioModels Explorer, Model Inspector, Simulate & Perturb charts, Repro Bundle exporter, and AI Chat.
</Tab>
<Tab title="Direct Python tool (No API key)">
```python
import praisonai_bio

print(praisonai_bio.search_models.run(query="glycolysis", num_results=5))
```
</Tab>
<Tab title="AI Agent">
```python
import praisonai_bio
from praisonaiagents import Agent
from praisonai_bio.config.presets import DISCOVERY_AGENT

agent = Agent(**DISCOVERY_AGENT, toolsets=["biomodels-readonly"])
print(agent.start("Find the most trustworthy curated yeast glycolysis model"))
```
</Tab>
<Tab title="YAML Workflow">
```bash
praisonai workflow run workflows/cookbooks/glycolysis_demo.yaml
```
</Tab>
</Tabs>
</Step>
</Steps>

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

<Tip title="Recommended starter model">
Try **BIOMD0000000206** (*Wolf 2000 — Yeast Glycolytic Oscillations*). It is manually curated (Trust Score **100/100, Grade A**), simulates cleanly in under 1 second, and is used throughout our guides and benchmarks.
</Tip>

## Next steps

<CardGroup cols={2}>
<Card title="Interactive Decision Guide" icon="map" href="interactive-guide.md">
Not sure which workflow fits your study? Follow our guided self-check.
</Card>
<Card title="Copy-Paste Quick Tasks" icon="zap" href="quick-tasks.md">
One-command snippets for searching, validating, simulating, and exporting.
</Card>
</CardGroup>
