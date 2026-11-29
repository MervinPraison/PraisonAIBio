# Interactive Studio (PraisonAIUI)

> Point-and-click web workbench built with PraisonAIUI for exploring BioModels, inspecting SBML pathways, running BASICO simulations with live charts, and exporting reproducibility bundles.

**PraisonAIBio Studio** gives researchers and non-developers a clean browser interface for BioModels.org — no Python coding required.

It is powered by [PraisonAIUI](https://ui.praison.ai) (`aiui`) in focused app mode: you see only the BioModels pages and Chat, with isolated session history.

## Launch in 3 steps

1. **Install PraisonAIBio with UI and simulation support**

   ```bash
   pip install "praisonai-bio[simulation,ui]"
   ```

2. **Start PraisonAIBio Studio**

   ```bash
   aiui run apps/bio_studio/app.py
   ```
   Your browser opens automatically at `http://127.0.0.1:8000`.

3. **Explore, inspect, and simulate**

   Pick any page from the left sidebar under **BioModels Studio** — or open **Chat** to ask questions in plain English.

> **Tip: Works with or without an OpenAI key**
>
> **Explorer**, **Model Inspector**, **Simulate & Perturb**, and **Repro Bundle** run directly against BioModels.org and local BASICO with **no API key needed**. Even **Chat** automatically falls back to deterministic local BioModels tools when `OPENAI_API_KEY` is not set — and upgrades to full AI agent reasoning as soon as you export `OPENAI_API_KEY`.

## What is inside the Studio

- **Explorer**
  Search curated BioModels by pathway, gene, or keyword. Filters sync to the URL so you can bookmark or share any search with colleagues.
- **Model Inspector**
  Enter any BioModels ID (e.g. `BIOMD0000000206`) to see its Trust Score (0–100 and Grade A–D), curation status, publication metadata, species & reaction tables, MIRIAM annotations, and an interactive Mermaid pathway diagram.
- **Simulate & Perturb**
  Run live BASICO/COPASI time-course simulations, view interactive line charts of species dynamics, and override any global parameter, reaction parameter, or species concentration (e.g. `k0 = 25.0`) to compare baseline vs perturbed RMSE and AUC.
- **Repro Bundle**
  Package `model.sbml`, `metadata.json`, the official COMBINE archive, `commands.sh`, and `checksums.sha256` into a timestamped folder under `~/.praisonai/biomodels-runs/`.

## Step-by-step walkthrough for beginners

**1. Find a curated yeast glycolysis model**

1. Click **Explorer** in the sidebar.
2. Type `glycolysis` in the search box and keep **Manually curated only** switched on.
3. Click **Search BioModels** to see matching curated entries with direct links to BioModels.org.

**2. Check whether a model is trustworthy**

1. Click **Model Inspector** in the sidebar.
2. Enter `BIOMD0000000206` and click **Inspect model**.
3. Review the **Trust score** (`100/100 · Grade A`), open the **Species** and **Reactions** tabs, and inspect the **Pathway Map** diagram.

**3. Run a baseline + perturbation simulation**

1. Click **Simulate & Perturb** in the sidebar.
2. Keep `BIOMD0000000206`, set **Duration** to `20`, and **Step size** to `0.5`.
3. Optionally enter `k0` as the perturbation parameter and `25.0` as the value.
4. Click **Run simulation** to view interactive time-course charts and the baseline-vs-perturbed RMSE/AUC table.

**4. Export a publication-ready reproducibility bundle**

1. Click **Repro Bundle** in the sidebar.
2. Enter `BIOMD0000000206` and a Run ID such as `glycolysis-figure-1`.
3. Click **Export reproducibility bundle** — your verified archive and SHA-256 checksums are saved safely under `~/.praisonai/biomodels-runs/`.

## Headless / remote server usage

To launch on a lab server without opening a local browser window:

```bash
AIUI_NO_BROWSER=1 aiui run apps/bio_studio/app.py --host 0.0.0.0 --port 8765
```

## Build your own custom BioModels app

Because the studio is standard Python using `praisonaiui` and `praisonai_bio`, you can extend it in a few lines:

```python
import praisonaiui as aiui
import praisonai_bio as bio

aiui.set_style("app")
aiui.only_my_pages("chat")

@aiui.page("my-panel", title="My Lab Panel", icon="🧪", group="Lab")
async def my_panel():
    return aiui.layout([
        aiui.header("Custom BioModels Check", level=2),
        aiui.markdown_text("Use any of the 28 `praisonai_bio` tools here."),
    ])
```

## Related pages

- [Get Started](https://bio.praison.ai/docs/get-started.md)
- [Install](https://bio.praison.ai/docs/install.md)
- [Interactive Guide](https://bio.praison.ai/docs/interactive-guide.md)
