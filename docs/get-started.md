# Get Started

> Step-by-step beginner guide to installing PraisonAIBio, searching BioModels.org, launching the interactive web studio, and running your first simulation.

Follow these four steps to go from zero to exploring and simulating BioModels.org — no software engineering background needed.

1. **Install PraisonAIBio**

   Open your terminal (Terminal on macOS/Linux, PowerShell on Windows) and run:

   ```bash Recommended (with Simulation + Web Studio)
   pip install "praisonai-bio[simulation,ui]"
   ```

   ```bash Minimal (Search & SBML inspection only)
   pip install praisonai-bio
   ```

   ```bash From GitHub source
   git clone https://github.com/MervinPraison/PraisonAIBio.git
   cd PraisonAIBio
   pip install -e "src/praisonai-bio[all]"
   ```

   Check that everything installed cleanly:

   ```bash
   praisonai-bio doctor
   ```

   Full options and troubleshooting: [Install guide](https://bio.praison.ai/docs/install.md).

2. **Run your first BioModels search (no AI key needed)**

   Copy and run this command:

   ```bash
   python -c "import praisonai_bio; print(praisonai_bio.search_models.run(query='glycolysis', num_results=3))"
   ```

   **What you get:** a clean JSON list of manually curated glycolysis models from BioModels.org (including `BIOMD0000000206`).

3. **Launch the Interactive Web Studio (recommended for non-developers)**

   Prefer clicking buttons, reading trust scorecards, and viewing interactive simulation charts in your browser?

   ```bash
   aiui run apps/bio_studio/app.py
   ```

   This opens **PraisonAIBio Studio** (`http://127.0.0.1:8000`) with four focused pages:
   - **Explorer** — search curated models by pathway or gene
   - **Model Inspector** — trust score (0–100, Grade A–D), species/reactions tables, and Mermaid pathway diagram
   - **Simulate & Perturb** — live BASICO/COPASI time-course charts and parameter perturbations
   - **Repro Bundle** — export verified SBML + COMBINE archives with SHA-256 checksums

   Full walkthrough: [Interactive Studio](https://bio.praison.ai/docs/interactive-ui.md).

4. **Optional: Ask an AI agent in plain English**

   Set your OpenAI API key, then ask an open-ended biological question:

   ```bash
   export OPENAI_API_KEY=sk-...
   python examples/big/01_find_models.py
   ```

   **What you get:** an AI-synthesised shortlist explaining which BioModels entries match your question and why.

## Where to go next

- [Interactive Studio](https://bio.praison.ai/docs/interactive-ui.md)
  Point-and-click browser workbench for search, inspection, and live charts.
- [For Researchers](https://bio.praison.ai/docs/for-researchers.md)
  Plain-English study flow from biological question to reproducible report.
- [Interactive Guide](https://bio.praison.ai/docs/interactive-guide.md)
  Choose the right path and check which extras you need.
- [Quick Tasks](https://bio.praison.ai/docs/quick-tasks.md)
  Copy-paste one-liners for common BioModels tasks.

## Quick commands cheat sheet

| Goal | Command |
|------|---------|
| Health check | `praisonai-bio doctor` |
| Launch Interactive Studio | `aiui run apps/bio_studio/app.py` |
| Inspect one model | `python examples/small/02_model_info.py` |
| Check trust score | `python examples/small/03_trust_score.py` |
| Validate SBML | `python examples/small/04_validate_sbml.py` |
| Run ODE simulation | `python examples/small/05_simulate.py` |
| Run full YAML workflow | `praisonai workflow run workflows/cookbooks/glycolysis_demo.yaml` |

## Related pages

- [Interactive Studio (PraisonAIUI)](https://bio.praison.ai/docs/interactive-ui.md)
- [Interactive Guide](https://bio.praison.ai/docs/interactive-guide.md)
- [Install](https://bio.praison.ai/docs/install.md)
