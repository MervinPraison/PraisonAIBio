# PraisonAIBio

**Open-source AI agents and interactive web studio for systems biology** — discover, inspect, simulate, and compare curated models from [BioModels.org](https://www.biomodels.org).

Built on [PraisonAI](https://github.com/MervinPraison/PraisonAI) and [PraisonAIUI](https://ui.praison.ai).

- **Documentation:** [bio.praison.ai](https://bio.praison.ai) *(built with PraisonAIUI)*
- **PyPI:** [`praisonai-bio`](https://pypi.org/project/praisonai-bio/)
- **Interactive Studio:** `aiui run apps/bio_studio/app.py`

---

## Install

```bash
# Recommended: BioModels tools + BASICO/COPASI simulator + Interactive Web Studio
pip install "praisonai-bio[simulation,ui]"

# Minimal (search, trust scorecards, SBML inspection only)
pip install praisonai-bio

# Everything (simulation, plots, PDF/RAG, Interactive Studio)
pip install "praisonai-bio[all]"
```

Verify your installation:

```bash
praisonai-bio doctor
praisonai-bio validate check
```

---

## Four ways to use PraisonAIBio

### 1. Interactive Web Studio (no coding, no API key required)

```bash
aiui run apps/bio_studio/app.py
```

Opens **PraisonAIBio Studio** at `http://127.0.0.1:8000` with:
- **Explorer** — live search across curated BioModels.org entries
- **Model Inspector** — Trust Scorecard (0–100, Grade A–D), species/reactions tables, annotations, and Mermaid pathway maps
- **Simulate & Perturb** — BASICO/COPASI time-course charts, parameter overrides, and baseline-vs-perturbation RMSE/AUC tables
- **Repro Bundle** — export SBML, metadata, COMBINE archive, `commands.sh`, and SHA-256 checksums
- **Chat** — works locally without an API key, or upgrades to full AI agent reasoning with `OPENAI_API_KEY`

See the step-by-step guide: [Interactive Studio](docs/interactive-ui.md).

### 2. Direct Python tools (no AI key needed)

```python
import praisonai_bio

# Search curated yeast glycolysis models
print(praisonai_bio.search_models.run(query="glycolysis", num_results=5))

# Score trustworthiness (0–100, Grade A–D)
print(praisonai_bio.trust_scorecard.run(model_id="BIOMD0000000206"))

# Run a baseline ODE simulation (requires [simulation])
print(praisonai_bio.simulate_model.run(model_id="BIOMD0000000206", duration=20.0, step=0.5))
```

### 3. AI Agent (needs `OPENAI_API_KEY`)

```python
import praisonai_bio  # registers 28 tools + 10 toolsets + safety hooks
from praisonaiagents import Agent
from praisonai_bio.config.presets import DISCOVERY_AGENT

agent = Agent(**DISCOVERY_AGENT, toolsets=["biomodels-readonly"])
print(agent.start("Find curated yeast glycolysis models and explain their assumptions."))
```

### 4. YAML Workflows & Recipes

```bash
pip install praisonai
export OPENAI_API_KEY=sk-...
praisonai workflow run workflows/cookbooks/glycolysis_demo.yaml
```

Or run a packaged recipe:

```bash
export PRAISONAI_RECIPE_PATH=recipes/bio
praisonai recipe run biomodels-discovery --policy bio-public
```

---

## What is included

| Component | Count | Highlights |
|-----------|-------|------------|
| **BioModels & SBML Tools** | 28 | Full Talk2BioModels parity (11) + discovery, trust scorecards, SBML graphs, SED-ML, perturbations, parameter scans, and repro bundles (17) |
| **Interactive Studio** | 5 pages | Explorer, Model Inspector, Simulate & Perturb, Repro Bundle, and Chat via PraisonAIUI |
| **Toolsets** | 10 | `biomodels-readonly`, `sysbio-safe`, `sysbio-core`, `simulation`, `reporting`, `repro`, `sysbio-full`, and more |
| **YAML Workflows** | 32 | Discovery pipelines, Gadkar lifecycle stages, HITL approval gates, and cookbooks |
| **Agent Skills** | 16 | Modular `SKILL.md` guides in `skills/` |
| **MCP Server** | 1 | `praisonai-bio-mcp` exposes all 28 tools to Cursor, Claude Desktop, and MCP clients |

---

## Documentation (PraisonAIUI)

All step-by-step researcher and developer documentation lives in [`docs/`](docs/index.md) and is built with **PraisonAIUI** (`aiui.yaml`).

- [Get Started](docs/get-started/index.md) — 4-step beginner walkthrough
- [Interactive Studio](docs/interactive-ui.md) — browser workbench guide
- [For Researchers](docs/for-researchers.md) — plain-English study workflow
- [Interactive Guide](docs/interactive-guide.md) — decision guide, BASICO checklist, and troubleshooting
- [Tools Reference](docs/tools-reference.md) — all 28 tools and parameters
- [Examples](docs/examples/index.md) — minimal, direct-tool, agent, and notebook examples

Preview the documentation site locally:

```bash
pip install -r docs/requirements.txt
aiui dev
```

---

## Development & Tests

```bash
pip install -e "src/praisonai-bio[all,dev]"
ruff check src/praisonai-bio/praisonai_bio
pytest tests/unit -q
pytest tests/integration -q
python scripts/validate_repo.py
aiui validate --strict
```

## License

MIT — see [LICENSE](LICENSE).
