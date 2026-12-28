# 02 — Agent: summarise model

> Agent inspects **BIOMD0000000206** and writes a plain-English summary.

# Example — 02 — Agent: summarise model

**Category:** Big (AI agent, needs OPENAI_API_KEY) · **Script:** [`examples/big/02_summarise_model.py`](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/big/02_summarise_model.py)

Agent inspects **BIOMD0000000206** and writes a plain-English summary.

## How to run

```bash
pip install praisonai-bio
export OPENAI_API_KEY=sk-...
python examples/big/02_summarise_model.py
```

## Example code

```python
import praisonai_bio
from praisonaiagents import Agent
print(Agent(name="analyst", toolsets=["sbml_analysis"], llm="gpt-4o-mini").start("Summarise BIOMD0000000206"))
```

## Tested output

Captured live via `./scripts/capture_example_outputs.sh`.

```text
The model **BIOMD0000000206**, titled **Wolf2000_Glycolytic_Oscillations**, has the following key details:
- **Species**: 9
- **Reactions**: 11
- **Compartments**: 1
- **Parameters**: 18
If you need further details or specific aspects of this model, let me know!
```

---

[← Agent examples](https://bio.praison.ai/docs/examples/big.md) · [← All examples](https://bio.praison.ai/docs/examples.md)

## Related pages

- [06 — Agent: full repro study](https://bio.praison.ai/docs/examples/big/full-repro-study.md)
- [03 — Agent: discovery study](https://bio.praison.ai/docs/examples/big/discovery-study.md)
- [05 — Agent: perturb and compare](https://bio.praison.ai/docs/examples/big/perturb-compare.md)
