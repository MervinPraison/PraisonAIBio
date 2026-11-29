#!/usr/bin/env python3
"""Generate example doc pages with inlined source code and tested output (PraisonAIUI + GitHub compatible)."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PAGES = [
    {
        "md": "docs/examples/small/01-search.md",
        "title": "01 — Search BioModels",
        "cat": "Small (direct tool, no AI)",
        "script": "examples/small/01_search.py",
        "minimal": "examples/minimal/search.py",
        "out": "docs/examples/small/01-search/output.txt",
        "run": "python examples/small/01_search.py",
        "desc": "Search BioModels.org for curated glycolysis models without an LLM key.",
    },
    {
        "md": "docs/examples/small/02-model-info.md",
        "title": "02 — Model metadata",
        "cat": "Small (direct tool, no AI)",
        "script": "examples/small/02_model_info.py",
        "minimal": "examples/minimal/info.py",
        "out": "docs/examples/small/02-model-info/output.txt",
        "run": "python examples/small/02_model_info.py",
        "desc": "Fetch metadata and curation fields for **BIOMD0000000206**.",
    },
    {
        "md": "docs/examples/small/03-trust-score.md",
        "title": "03 — Trust scorecard",
        "cat": "Small (direct tool, no AI)",
        "script": "examples/small/03_trust_score.py",
        "minimal": "examples/minimal/trust.py",
        "out": "docs/examples/small/03-trust-score/output.txt",
        "run": "python examples/small/03_trust_score.py",
        "desc": "Compute curation and publication trust score for **BIOMD0000000206**.",
    },
    {
        "md": "docs/examples/small/04-validate-sbml.md",
        "title": "04 — Validate SBML",
        "cat": "Small (direct tool, no AI)",
        "script": "examples/small/04_validate_sbml.py",
        "minimal": "examples/minimal/validate.py",
        "out": "docs/examples/small/04-validate-sbml/output.txt",
        "run": "python examples/small/04_validate_sbml.py",
        "desc": "Download and validate SBML structure (species, reactions, root element).",
    },
    {
        "md": "docs/examples/small/05-simulate.md",
        "title": "05 — Simulate model",
        "cat": "Small (BASICO simulation)",
        "script": "examples/small/05_simulate.py",
        "minimal": "examples/minimal/simulate.py",
        "out": "docs/examples/small/05-simulate/output.txt",
        "run": 'pip install "praisonai-bio[simulation]"\npython examples/small/05_simulate.py',
        "desc": "Run a time-course simulation of **BIOMD0000000206** with BASICO/COPASI.",
    },
    {
        "md": "docs/examples/small/06-perturb.md",
        "title": "06 — Parameter perturbation",
        "cat": "Small (BASICO simulation)",
        "script": "examples/small/06_perturb.py",
        "minimal": "examples/minimal/perturb.py",
        "out": "docs/examples/small/06-perturb/output.txt",
        "run": "python examples/small/06_perturb.py",
        "desc": "Run a perturbed simulation with an overridden parameter on **BIOMD0000000206**.",
    },
    {
        "md": "docs/examples/small/07-compare-models.md",
        "title": "07 — Compare two models",
        "cat": "Small (direct tool, no AI)",
        "script": "examples/small/07_compare_models.py",
        "minimal": "examples/minimal/compare_models.py",
        "out": "docs/examples/small/07-compare-models/output.txt",
        "run": "python examples/small/07_compare_models.py",
        "desc": "Compare **BIOMD0000000206** and **BIOMD0000000064** metadata and SBML structure.",
    },
    {
        "md": "docs/examples/small/08-compare-sims.md",
        "title": "08 — Compare simulations (offline)",
        "cat": "Small (offline — no network)",
        "script": "examples/small/08_compare_sims.py",
        "minimal": "examples/minimal/compare_runs.py",
        "out": "docs/examples/small/08-compare-sims/output.txt",
        "run": "python examples/small/08_compare_sims.py",
        "desc": "Compare baseline vs perturbed trajectories with RMSE, peak time, and AUC.",
    },
    {
        "md": "docs/examples/small/09-repro-export.md",
        "title": "09 — Reproducibility bundle export",
        "cat": "Small (direct tool, no AI)",
        "script": "examples/small/09_repro_export.py",
        "minimal": "examples/minimal/export.py",
        "out": "docs/examples/small/09-repro-export/output.txt",
        "run": "python examples/small/09_repro_export.py",
        "desc": "Export SBML, metadata, COMBINE archive, commands, and SHA-256 checksums.",
    },
    {
        "md": "docs/examples/small/10-sbml-graph.md",
        "title": "10 — SBML reaction graph",
        "cat": "Small (direct tool, no AI)",
        "script": "examples/small/10_sbml_graph.py",
        "minimal": "examples/minimal/graph.py",
        "out": "docs/examples/small/10-sbml-graph/output.txt",
        "run": "python examples/small/10_sbml_graph.py",
        "desc": "Convert **BIOMD0000000206** into a species-reaction graph (nodes and edges).",
    },
    {
        "md": "docs/examples/big/01-find-models.md",
        "title": "01 — Agent: find models",
        "cat": "Big (AI agent, needs OPENAI_API_KEY)",
        "script": "examples/big/01_find_models.py",
        "minimal": "examples/minimal/agent.py",
        "out": "docs/examples/big/01-find-models/output.txt",
        "run": "export OPENAI_API_KEY=sk-...\npython examples/big/01_find_models.py",
        "desc": "Ask an AI agent with `biomodels-readonly` to find and recommend glycolysis models.",
    },
    {
        "md": "docs/examples/big/02-summarise-model.md",
        "title": "02 — Agent: summarise model",
        "cat": "Big (AI agent, needs OPENAI_API_KEY)",
        "script": "examples/big/02_summarise_model.py",
        "out": "docs/examples/big/02-summarise-model/output.txt",
        "run": "export OPENAI_API_KEY=sk-...\npython examples/big/02_summarise_model.py",
        "desc": "Agent inspects **BIOMD0000000206** and writes a plain-English summary.",
    },
    {
        "md": "docs/examples/big/03-discovery-study.md",
        "title": "03 — Agent: discovery study",
        "cat": "Big (AI agent, needs OPENAI_API_KEY)",
        "script": "examples/big/03_discovery_study.py",
        "out": "docs/examples/big/03-discovery-study/output.txt",
        "run": "export OPENAI_API_KEY=sk-...\npython examples/big/03_discovery_study.py",
        "desc": "Multi-tool discovery: search, rank, and score curated glycolysis models.",
    },
    {
        "md": "docs/examples/big/04-glycolysis-demo.md",
        "title": "04 — Agent: full glycolysis demo",
        "cat": "Big (AI agent, needs OPENAI_API_KEY)",
        "script": "examples/big/04_glycolysis_demo.py",
        "out": "docs/examples/big/04-glycolysis-demo/output.txt",
        "run": "export OPENAI_API_KEY=sk-...\npython examples/big/04_glycolysis_demo.py",
        "desc": "End-to-end agent study of **BIOMD0000000206** with `sysbio-core`.",
    },
    {
        "md": "docs/examples/big/05-perturb-compare.md",
        "title": "05 — Agent: perturb and compare",
        "cat": "Big (AI agent + BASICO, needs OPENAI_API_KEY)",
        "script": "examples/big/05_perturb_compare.py",
        "out": "docs/examples/big/05-perturb-compare/output.txt",
        "run": "export OPENAI_API_KEY=sk-...\npython examples/big/05_perturb_compare.py",
        "desc": "Simulation agent compares baseline vs parameter perturbation.",
    },
    {
        "md": "docs/examples/big/06-full-repro-study.md",
        "title": "06 — Agent: full repro study",
        "cat": "Big (AI agent, needs OPENAI_API_KEY)",
        "script": "examples/big/06_full_repro_study.py",
        "out": "docs/examples/big/06-full-repro-study/output.txt",
        "run": "export OPENAI_API_KEY=sk-...\npython examples/big/06_full_repro_study.py",
        "desc": "Agent exports a complete reproducibility bundle for **BIOMD0000000206**.",
    },
    {
        "md": "docs/examples/big/07-agent-with-configs.md",
        "title": "07 — Agent with presets and skills",
        "cat": "Big (AI agent, needs OPENAI_API_KEY)",
        "script": "examples/big/07_agent_with_configs.py",
        "out": "docs/examples/big/07-agent-with-configs/output.txt",
        "run": "export OPENAI_API_KEY=sk-...\npython examples/big/07_agent_with_configs.py",
        "desc": "Use `DISCOVERY_AGENT` preset (memory, guardrails, execution) with `skills/`.",
    },
]

OUTPUT_COLLAPSE_BYTES = 2500
MAX_OUTPUT_CHARS = 8000


def _read_text(rel: str) -> str:
    path = ROOT / rel
    if not path.is_file():
        return ""
    return path.read_text(encoding="utf-8", errors="replace").strip()


def _code_section(page: dict) -> str:
    script = page["script"]
    minimal = page.get("minimal")
    full_code = _read_text(script)
    if minimal:
        min_code = _read_text(minimal)
        return (
            "## Example code\n\n"
            "<Tabs>\n"
            f'<Tab title="Full script ({script})">\n\n'
            f"```python\n{full_code}\n```\n\n"
            "</Tab>\n"
            f'<Tab title="Minimal ({minimal})">\n\n'
            f"```python\n{min_code}\n```\n\n"
            "</Tab>\n"
            "</Tabs>\n"
        )
    return f"## Example code\n\n```python\n{full_code}\n```\n"


def _output_section(page: dict) -> str:
    out_ref = page["out"]
    text = _read_text(out_ref)
    if not text:
        return "## Tested output\n\nRun the command above to view live output.\n"
    size = len(text.encode("utf-8"))
    if len(text) > MAX_OUTPUT_CHARS:
        text = text[:MAX_OUTPUT_CHARS] + "\n... (truncated for readability)"
    if size > OUTPUT_COLLAPSE_BYTES:
        return (
            "## Tested output\n\n"
            "Captured live via `./scripts/capture_example_outputs.sh`.\n\n"
            f'<Accordion title="Expand full output ({size:,} bytes)">\n\n'
            f"```text\n{text}\n```\n\n"
            "</Accordion>\n"
        )
    return (
        "## Tested output\n\n"
        "Captured live via `./scripts/capture_example_outputs.sh`.\n\n"
        f"```text\n{text}\n```\n"
    )


def _footer(page: dict) -> str:
    md = page["md"]
    if "/small/" in md:
        return "[← Small examples](index.md) · [← All examples](../index.md)"
    if "/big/" in md:
        return "[← Agent examples](index.md) · [← All examples](../index.md)"
    return "[← All examples](../index.md)"


def render(page: dict) -> str:
    run_block = page["run"]
    run_md = f"```bash\npip install praisonai-bio\n{run_block}\n```"
    gh_url = f"https://github.com/MervinPraison/PraisonAIBio/blob/main/{page['script']}"
    return f"""---
title: "{page["title"]}"
description: "{page["desc"].replace('"', "'")}"
---

# Example — {page["title"]}

**Category:** {page["cat"]} · **Script:** [`{page["script"]}`]({gh_url})

{page["desc"]}

## How to run

{run_md}

{_code_section(page).rstrip()}

{_output_section(page).rstrip()}

---

{_footer(page)}
"""


def main() -> None:
    for page in PAGES:
        out_path = ROOT / page["md"]
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(render(page), encoding="utf-8")
        print(f"Wrote {page['md']}")


if __name__ == "__main__":
    main()
