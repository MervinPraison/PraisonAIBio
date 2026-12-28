---
name: praisonaibio
description: "Read and navigate PraisonAIBio documentation in clean Markdown. Use when answering questions about PraisonAIBio configuration, guides, or APIs."
---

# PraisonAIBio Documentation Skill

> Open-source AI agents and interactive studio for systems biology — BioModels.org discovery, SBML analysis, BASICO simulation, and reproducibility.

## When to use this skill

Use this skill whenever a user asks how to install, configure, integrate, or troubleshoot **PraisonAIBio**.
Prefer fetching the machine-readable Markdown endpoints listed below instead of scraping HTML.

## Machine-readable endpoints

- **Site home**: https://bio.praison.ai/
- **Index (`llms.txt`)**: https://bio.praison.ai/llms.txt — structured table of contents linking every page's `.md` source
- **Complete corpus (`llms-full.txt`)**: https://bio.praison.ai/llms-full.txt — all public documentation pages concatenated
- **XML Sitemap**: https://bio.praison.ai/sitemap.xml
- **Markdown per page**: append `.md` to any documentation route, or send `Accept: text/markdown`
- **API catalog (RFC 9727)**: https://bio.praison.ai/.well-known/api-catalog
- **OpenAPI specification**: https://bio.praison.ai/openapi.json

## Key entry pages

- [PraisonAIBio](https://bio.praison.ai/docs/index.md): Open-source AI agents and interactive web studio for systems biology — discover, inspect, simulate, and compare curated models from BioModels.org.
- [Get Started](https://bio.praison.ai/docs/get-started.md): Step-by-step beginner guide to installing PraisonAIBio, searching BioModels.org, launching the interactive web studio, and running your first simulation.
- [Install](https://bio.praison.ai/docs/install.md): Step-by-step installation of PraisonAIBio from PyPI or source, optional BASICO simulation and PraisonAIUI Studio extras, and environment verification.
- [Interactive Studio (PraisonAIUI)](https://bio.praison.ai/docs/interactive-ui.md): Point-and-click web workbench built with PraisonAIUI for exploring BioModels, inspecting SBML pathways, running BASICO simulations with live charts, and exporting reproducibility bundles.
- [Interactive Guide](https://bio.praison.ai/docs/interactive-guide.md): Plain-English decision guide, BASICO checklist, trust score explanation, and troubleshooting for biologists and non-developers.
- [For Researchers](https://bio.praison.ai/docs/for-researchers.md): Plain-language guide for biologists and lab scientists explaining how PraisonAIBio accelerates BioModels discovery, assumption review, simulation, and reproducible reporting.
- [Quick tasks](https://bio.praison.ai/docs/quick-tasks.md): Pick a task. Copy the command. Run it.
- [FAQ](https://bio.praison.ai/docs/faq.md): No for small examples and YAML workflows. Agent examples need an API key but not writing code.
- [Examples](https://bio.praison.ai/docs/examples.md): Runnable Python scripts, interactive notebooks, and AI agent studies with captured live outputs from BioModels.org.
- [Minimal Examples (2 Lines)](https://bio.praison.ai/docs/examples/minimal.md): Shortest runnable Python scripts for every BioModels tool — copy, paste, and run in two lines.
- [Notebooks](https://bio.praison.ai/docs/examples/notebooks.md): Jupyter notebooks for interactive systems biology workflows.
- [Small Examples (No AI)](https://bio.praison.ai/docs/examples/small.md): Direct BioModels tool calls in 2–10 lines of Python — no AI API key needed.
