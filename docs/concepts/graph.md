# Model graph

> Turn SBML into a reaction graph for assumption review and reporting.

Turn SBML into a **reaction graph** for assumption review and reporting.

## Tool

```python
import praisonai_bio
print(praisonai_bio.sbml_to_graph.run(model_id="BIOMD0000000206"))
```

CLI via agent toolset `sbml_analysis` or `sysbio-full`.

## Graph JSON shape

```json
{
  "model_id": "BIOMD0000000206",
  "nodes": [{"id": "s1", "type": "species"}],
  "edges": [{"source": "s1", "target": "v1", "role": "reactant"}],
  "counts": {"species": 15, "reactions": 10}
}
```

## Example

```bash
python examples/small/10_sbml_graph.py
```

Docs: [10 — SBML graph](https://bio.praison.ai/docs/examples/small/sbml-graph.md)

Used in `workflows/cookbooks/full_platform_pipeline.yaml` (Graph pillar).

## Related pages

- [10 — SBML reaction graph](https://bio.praison.ai/docs/examples/small/sbml-graph.md)
- [Tools at a glance](https://bio.praison.ai/docs/tools-at-a-glance.md)
- [Tools reference](https://bio.praison.ai/docs/tools-reference.md)
