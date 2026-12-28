# 05 — Agent: perturb and compare

> Simulation agent compares baseline vs parameter perturbation.

# Example — 05 — Agent: perturb and compare

**Category:** Big (AI agent + BASICO, needs OPENAI_API_KEY) · **Script:** [`examples/big/05_perturb_compare.py`](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/big/05_perturb_compare.py)

Simulation agent compares baseline vs parameter perturbation.

## How to run

```bash
pip install praisonai-bio
export OPENAI_API_KEY=sk-...
python examples/big/05_perturb_compare.py
```

## Example code

```python
import praisonai_bio
from praisonaiagents import Agent

print(
    Agent(
        name="perturb-analyst",
        toolsets=["simulation"],
        model="gpt-4o-mini",
    ).start("Compare baseline vs perturbed simulation for BIOMD0000000206 using compare_simulations")
)
```

## Tested output

Captured live via `./scripts/capture_example_outputs.sh`.

```text
To compare the baseline simulation with a perturbed simulation for the model BIOMD0000000206, I'll first run a baseline simulation to obtain the normal behavior of the model, and then I’ll perform a perturbed simulation by changing one of the model parameters. After that, I will compare the results of both simulations.
Let's start with the baseline simulation. I'll set a duration for this simulation. How long would you like the simulation to run? A duration of 100 time units is common, but please specify if you have any preferences.
```

---

[← Agent examples](https://bio.praison.ai/docs/examples/big.md) · [← All examples](https://bio.praison.ai/docs/examples.md)

## Related pages

- [06 — Parameter perturbation](https://bio.praison.ai/docs/examples/small/perturb.md)
- [03 — Agent: discovery study](https://bio.praison.ai/docs/examples/big/discovery-study.md)
- [08 — Compare simulations (offline)](https://bio.praison.ai/docs/examples/small/compare-sims.md)
