# 03 — Agent: discovery study

> Multi-tool discovery: search, rank, and score curated glycolysis models.

# Example — 03 — Agent: discovery study

**Category:** Big (AI agent, needs OPENAI_API_KEY) · **Script:** [`examples/big/03_discovery_study.py`](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/big/03_discovery_study.py)

Multi-tool discovery: search, rank, and score curated glycolysis models.

## How to run

```bash
pip install praisonai-bio
export OPENAI_API_KEY=sk-...
python examples/big/03_discovery_study.py
```

## Example code

```python
import praisonai_bio
from praisonaiagents import Agent
print(Agent(name="researcher", toolsets=["sysbio-orchestrator"], llm="gpt-4o-mini").start("Best curated MAPK model for cell signalling?"))
```

## Tested output

Captured live via `./scripts/capture_example_outputs.sh`.

```text
Here are some of the best curated MAPK models for cell signalling:
1. **[Sarma2012 - Oscillations in MAPK cascade (S2)](https://www.biomodels.org/BIOMD0000000442)**  
   - **ID:** BIOMD0000000442  
   - **Submitter:** Uddipan Sarma  
   - **Submission Date:** December 19, 2011  
2. **[Neves2008 - Role of cell shape and size in controlling intracellular signalling](https://www.biomodels.org/BIOMD0000000182)**  
   - **ID:** BIOMD0000000182  
   - **Submitter:** Harish Dharuri  
   - **Submission Date:** August 14, 2008  
3. **[Hornberg2005 - MAPK signalling](https://www.biomodels.org/BIOMD0000000667)**  
   - **ID:** BIOMD0000000667  
   - **Submitter:** Vijayalakshmi Chelliah  
   - **Submission Date:** April 28, 2009  
4. **[Pappalardo2016 - PI3K/AKT and MAPK Signaling Pathways in Melanoma Cancer](https://www.biomodels.org/BIOMD0000000666)**  
   - **ID:** BIOMD0000000666  
   - **Submitter:** Francesco Pappalardo  
   - **Submission Date:** September 19, 2016  
5. **[Shin2016 - Unveiling Hidden Dynamics of Hippo Signalling](https://www.biomodels.org/BIOMD0000000832)**  
   - **ID:** BIOMD0000000832  
   - **Submitter:** Johannes Meyer  
   - **Submission Date:** September 25, 2019  
These models are all curated and provide various perspectives on MAPK cell signalling mechanisms. You can explore them further via the provided links.
```

---

[← Agent examples](https://bio.praison.ai/docs/examples/big.md) · [← All examples](https://bio.praison.ai/docs/examples.md)

## Related pages

- [06 — Agent: full repro study](https://bio.praison.ai/docs/examples/big/full-repro-study.md)
- [04 — Agent: full glycolysis demo](https://bio.praison.ai/docs/examples/big/glycolysis-demo.md)
- [01 — Search BioModels](https://bio.praison.ai/docs/examples/small/search.md)
