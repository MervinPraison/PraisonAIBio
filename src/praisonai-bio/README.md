# praisonai-bio

PraisonAI domain plugin and interactive PraisonAIUI workbench for BioModels.org systems biology.

## Install

```bash
pip install "praisonai-bio[simulation,ui]"
# or core only
pip install praisonai-bio
# or from source
pip install -e ".[all,dev]"
```

## Quick start

```python
import praisonai_bio
from praisonaiagents import Agent
from praisonai_bio.config.presets import DISCOVERY_AGENT

agent = Agent(**DISCOVERY_AGENT, toolsets=["biomodels-readonly"])
print(agent.start("Find curated glycolysis models"))
```

## Interactive Studio (PraisonAIUI)

```bash
aiui run apps/bio_studio/app.py
```

## Workflows and recipes

```bash
praisonai workflow run workflows/cookbooks/full_platform_pipeline.yaml
export PRAISONAI_RECIPE_PATH=recipes/bio
praisonai recipe run biomodels-discovery --policy bio-public
```

## MCP

```bash
praisonai-bio-mcp
```

Exposes the full `sysbio-full` toolset (28 tools).

## Docs

https://bio.praison.ai
