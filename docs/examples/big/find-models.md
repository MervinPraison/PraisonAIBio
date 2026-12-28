# 01 — Agent: find models

> Ask an AI agent with `biomodels-readonly` to find and recommend glycolysis models.

# Example — 01 — Agent: find models

**Category:** Big (AI agent, needs OPENAI_API_KEY) · **Script:** [`examples/big/01_find_models.py`](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/big/01_find_models.py)

Ask an AI agent with `biomodels-readonly` to find and recommend glycolysis models.

## How to run

```bash
pip install praisonai-bio
export OPENAI_API_KEY=sk-...
python examples/big/01_find_models.py
```

## Example code

### Full script (examples/big/01_find_models.py)

```python
import praisonai_bio
from praisonaiagents import Agent
print(Agent(name="scout", toolsets=["biomodels-readonly"], llm="gpt-4o-mini").start("Find curated yeast glycolysis models"))
```

### Minimal (examples/minimal/agent.py)

```python
import praisonai_bio
from praisonaiagents import Agent
print(Agent(name="scout", toolsets=["biomodels-readonly"], llm="gpt-4o-mini").start("Find curated glycolysis models"))
```

## Tested output

Captured live via `./scripts/capture_example_outputs.sh`.

```text
Here are some curated models related to yeast glycolysis available in the BioModels database:
1. **[Smallbone2013 - Yeast metabolic model with linlog rate law](https://www.biomodels.org/BIOMD0000000471)**
   - Submission Date: February 14, 2013
   - Submitter: Kieran Smallbone
   - Format: SBML
2. **[Smallbone2013 - Yeast metabolic model with modular rate law](https://www.biomodels.org/BIOMD0000000472)**
   - Submission Date: February 14, 2013
   - Submitter: Kieran Smallbone
   - Format: SBML
3. **[Smallbone2013 - Yeast metabolic model with modular rate law, merged with Pritchard 2002](https://www.biomodels.org/BIOMD0000000473)**
   - Submission Date: February 14, 2013
   - Submitter: Kieran Smallbone
   - Format: SBML
4. **[Wolf2000 - Cellular interaction on glycolytic oscillations in yeast](https://www.biomodels.org/BIOMD0000000691)**
   - Submission Date: June 23, 2010
   - Submitter: Camille Laibe
   - Format: SBML
5. **[Teusink2000_Glycolysis](https://www.biomodels.org/BIOMD0000000064)**
   - Submission Date: August 14, 2006
   - Submitter: Nicolas Le Nôtre
   - Format: SBML
These models are manually curated, which ensures a higher level of reliability and accuracy. Let me know if you need more information on any specific model!
```

---

[← Agent examples](https://bio.praison.ai/docs/examples/big.md) · [← All examples](https://bio.praison.ai/docs/examples.md)

## Related pages

- [03 — Agent: discovery study](https://bio.praison.ai/docs/examples/big/discovery-study.md)
- [02 — Agent: summarise model](https://bio.praison.ai/docs/examples/big/summarise-model.md)
- [04 — Agent: full glycolysis demo](https://bio.praison.ai/docs/examples/big/glycolysis-demo.md)
