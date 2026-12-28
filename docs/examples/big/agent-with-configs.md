# 07 — Agent with presets and skills

> Use `DISCOVERY_AGENT` preset (memory, guardrails, execution) with `skills/`.

# Example — 07 — Agent with presets and skills

**Category:** Big (AI agent, needs OPENAI_API_KEY) · **Script:** [`examples/big/07_agent_with_configs.py`](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/big/07_agent_with_configs.py)

Use `DISCOVERY_AGENT` preset (memory, guardrails, execution) with `skills/`.

## How to run

```bash
pip install praisonai-bio
export OPENAI_API_KEY=sk-...
python examples/big/07_agent_with_configs.py
```

## Example code

```python
import praisonai_bio
from praisonaiagents import Agent

from praisonai_bio.config.presets import DISCOVERY_AGENT
from praisonai_bio.skills.bridge import skills_config_kwargs

agent = Agent(
    model="gpt-4o-mini",
    toolsets=["biomodels-readonly"],
    **DISCOVERY_AGENT,
    **skills_config_kwargs(),
)
print(agent.start("Search BioModels for curated glycolysis models and name one ID."))
```

## Tested output

Captured live via `./scripts/capture_example_outputs.sh`.

```text
- **Model ID**: [BIOMD0000000428](https://www.biomodels.org/BIOMD0000000428)
```

---

[← Agent examples](https://bio.praison.ai/docs/examples/big.md) · [← All examples](https://bio.praison.ai/docs/examples.md)

## Related pages

- [03 — Agent: discovery study](https://bio.praison.ai/docs/examples/big/discovery-study.md)
- [05 — Agent: perturb and compare](https://bio.praison.ai/docs/examples/big/perturb-compare.md)
- [06 — Agent: full repro study](https://bio.praison.ai/docs/examples/big/full-repro-study.md)
