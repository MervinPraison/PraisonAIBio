---
title: "04 — Validate SBML"
description: "Download and validate SBML structure (species, reactions, root element)."
---

# Example — 04 — Validate SBML

**Category:** Small (direct tool, no AI) · **Script:** [`examples/small/04_validate_sbml.py`](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/small/04_validate_sbml.py)

Download and validate SBML structure (species, reactions, root element).

## How to run

```bash
pip install praisonai-bio
python examples/small/04_validate_sbml.py
```

## Example code

<Tabs>
<Tab title="Full script (examples/small/04_validate_sbml.py)">

```python
import praisonai_bio
print(praisonai_bio.sbml_validate.run(model_id="BIOMD0000000206"))
```

</Tab>
<Tab title="Minimal (examples/minimal/validate.py)">

```python
import praisonai_bio
print(praisonai_bio.sbml_validate.run(model_id="BIOMD0000000206"))
```

</Tab>
</Tabs>

## Tested output

Captured live via `./scripts/capture_example_outputs.sh`.

```text
{
  "valid": true,
  "species_count": 9,
  "reaction_count": 11,
  "issues": []
}
```

---

[← Small examples](index.md) · [← All examples](../index.md)
