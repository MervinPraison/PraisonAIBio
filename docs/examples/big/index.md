# AI Agent Examples

> Multi-tool PraisonAI agent scripts for BioModels discovery, summarisation, simulation, perturbation comparison, and reproducible export.

# Agent examples

**AI agent** · Uses `gpt-4o-mini` · Needs `OPENAI_API_KEY`.

PraisonAI agents call BioModels tools on your behalf and return plain-English summaries.

## Setup

```bash
pip install "praisonai-bio[simulation]"
export OPENAI_API_KEY=sk-...
```

## Examples

| # | What it does | Docs |
|---|--------------|------|
| 01 | Find glycolysis models | [01 — Find models](https://bio.praison.ai/docs/examples/big/find-models.md) |
| 02 | Summarise one model | [02 — Summarise](https://bio.praison.ai/docs/examples/big/summarise-model.md) |
| 03 | Mini discovery study | [03 — Discovery](https://bio.praison.ai/docs/examples/big/discovery-study.md) |
| 04 | Glycolysis walkthrough | [04 — Glycolysis](https://bio.praison.ai/docs/examples/big/glycolysis-demo.md) |
| 05 | Perturb + compare | [05 — Perturb compare](https://bio.praison.ai/docs/examples/big/perturb-compare.md) |
| 06 | Full repro export | [06 — Full repro](https://bio.praison.ai/docs/examples/big/full-repro-study.md) |
| 07 | Presets + skills | [07 — Agent configs](https://bio.praison.ai/docs/examples/big/agent-with-configs.md) |

> **Note: Each doc page**
>
> Full **Python source** plus **tested output** — read the code, then compare with the captured live run. LLM wording varies slightly across runs.

---

[← All examples](https://bio.praison.ai/docs/examples.md) · [Small examples](https://bio.praison.ai/docs/examples/small.md)

## Related pages

- [03 — Agent: discovery study](https://bio.praison.ai/docs/examples/big/discovery-study.md)
- [05 — Agent: perturb and compare](https://bio.praison.ai/docs/examples/big/perturb-compare.md)
- [01 — Agent: find models](https://bio.praison.ai/docs/examples/big/find-models.md)
