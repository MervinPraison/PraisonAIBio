# 04 — Agent: full glycolysis demo

> End-to-end agent study of **BIOMD0000000206** with `sysbio-core`.

# Example — 04 — Agent: full glycolysis demo

**Category:** Big (AI agent, needs OPENAI_API_KEY) · **Script:** [`examples/big/04_glycolysis_demo.py`](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/big/04_glycolysis_demo.py)

End-to-end agent study of **BIOMD0000000206** with `sysbio-core`.

## How to run

```bash
pip install praisonai-bio
export OPENAI_API_KEY=sk-...
python examples/big/04_glycolysis_demo.py
```

## Example code

```python
import praisonai_bio
from praisonaiagents import Agent
print(Agent(name="glycolysis", toolsets=["sysbio-full"], llm="gpt-4o-mini").start("Summarise and simulate BIOMD0000000206 briefly"))
```

## Tested output

Captured live via `./scripts/capture_example_outputs.sh`.

```text
### Summary of Model BIOMD0000000206
- **Model ID:** BIOMD0000000206
- **Title:** Wolf 2000 - Glycolytic Oscillations
- **Structure:**
  - **Species:** 9
  - **Reactions:** 11
  - **Compartments:** 1
  - **Parameters:** 18
### Simulation Outcomes (Duration: 50 units)
The simulation results show the dynamics of several key species:
1. **ATP Concentration:**
   - Initial: 2.0
   - Variations: Peaks and troughs observed with values fluctuating up to 3.0.
   
2. **Triose (Gly3Phos + DHAP):**
   - Near initial concentration of 0.6, tending to stabilize around 0.5.
3. **Acetaldehyde:**
   - Fluctuates between 0.07 and 0.08.
4. **NAD:**
   - Starts at 0.6 with slight fluctuations.
5. **Pyruvate:**
   - Steady initial concentration around 8, showing minor perturbations.
6. **Glucose:**
   - Fluctuations observed from 1.0 down to roughly 0.26 at troughs.
### Notable Trend
- The concentrations of ATP and Pyruvate exhibit oscillatory behavior, reflecting the model's focus on glycolytic dynamics.
This summary and simulation provide insights into the oscillatory characteristics of glycolysis as modeled in BIOMD0000000206. If you need further details or specific analyses, feel free to ask!
```

---

[← Agent examples](https://bio.praison.ai/docs/examples/big.md) · [← All examples](https://bio.praison.ai/docs/examples.md)

## Related pages

- [06 — Agent: full repro study](https://bio.praison.ai/docs/examples/big/full-repro-study.md)
- [03 — Agent: discovery study](https://bio.praison.ai/docs/examples/big/discovery-study.md)
- [02 — Agent: summarise model](https://bio.praison.ai/docs/examples/big/summarise-model.md)
