# 09 — Reproducibility bundle export

> Export SBML, metadata, COMBINE archive, commands, and SHA-256 checksums.

# Example — 09 — Reproducibility bundle export

**Category:** Small (direct tool, no AI) · **Script:** [`examples/small/09_repro_export.py`](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/small/09_repro_export.py)

Export SBML, metadata, COMBINE archive, commands, and SHA-256 checksums.

## How to run

```bash
pip install praisonai-bio
python examples/small/09_repro_export.py
```

## Example code

### Full script (examples/small/09_repro_export.py)

```python
import praisonai_bio
print(praisonai_bio.repro_export.run(model_id="BIOMD0000000206", output_dir="/tmp/glycolysis_bundle", run_id="demo"))
```

### Minimal (examples/minimal/export.py)

```python
import praisonai_bio
print(praisonai_bio.repro_export.run(model_id="BIOMD0000000206", output_dir="/tmp/glycolysis_bundle", run_id="demo"))
```

## Tested output

Captured live via `./scripts/capture_example_outputs.sh`.

```text
{
  "model_id": "BIOMD0000000206",
  "bundle_dir": "/private/tmp/glycolysis_bundle",
  "files": [
    "BIOMD0000000206_combine.zip",
    "README.md",
    "checksums.sha256",
    "combine_manifest.json",
    "commands.sh",
    "metadata.json",
    "model.sbml"
  ],
  "session_dir": "/Users/praison/.praisonai/biomodels-runs/demo"
}
```

---

[← Small examples](https://bio.praison.ai/docs/examples/small.md) · [← All examples](https://bio.praison.ai/docs/examples.md)

## Related pages

- [06 — Agent: full repro study](https://bio.praison.ai/docs/examples/big/full-repro-study.md)
- [07 — Compare two models](https://bio.praison.ai/docs/examples/small/compare-models.md)
- [02 — Model metadata](https://bio.praison.ai/docs/examples/small/model-info.md)
