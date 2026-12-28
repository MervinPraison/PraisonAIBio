# 06 — Agent: full repro study

> Agent exports a complete reproducibility bundle for **BIOMD0000000206**.

# Example — 06 — Agent: full repro study

**Category:** Big (AI agent, needs OPENAI_API_KEY) · **Script:** [`examples/big/06_full_repro_study.py`](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/big/06_full_repro_study.py)

Agent exports a complete reproducibility bundle for **BIOMD0000000206**.

## How to run

```bash
pip install praisonai-bio
export OPENAI_API_KEY=sk-...
python examples/big/06_full_repro_study.py
```

## Example code

```python
import praisonai_bio  # noqa: F401
from praisonaiagents import Agent

print(
    Agent(
        name="repro-publisher",
        toolsets=["repro"],
        model="gpt-4o-mini",
    ).start(
        "Export a repro bundle for BIOMD0000000206 with run_id demo-repro-study "
        "(omit output_dir so it saves safely under ~/.praisonai/biomodels-runs/)."
    )
)
```

## Tested output

Captured live via `./scripts/capture_example_outputs.sh`.

```text
The reproducibility bundle for model **BIOMD0000000206** has been successfully exported. Here are the details:
- **Bundle Directory:** `/Users/praison/PraisonAIBio`
- **Files Included:**
  - `BIOMD0000000206_combine.zip`
  - `README.md`
  - `checksums.sha256`
  - `combine_manifest.json`
  - `commands.sh`
  - `metadata.json`
  - `model.sbml`
- **Session Directory:** `/Users/praison/.praisonai/biomodels-runs/demo-repro-study`
If you need further assistance or additional tasks, feel free to ask!
```

---

[← Agent examples](https://bio.praison.ai/docs/examples/big.md) · [← All examples](https://bio.praison.ai/docs/examples.md)

## Related pages

- [04 — Agent: full glycolysis demo](https://bio.praison.ai/docs/examples/big/glycolysis-demo.md)
- [03 — Agent: discovery study](https://bio.praison.ai/docs/examples/big/discovery-study.md)
- [02 — Agent: summarise model](https://bio.praison.ai/docs/examples/big/summarise-model.md)
