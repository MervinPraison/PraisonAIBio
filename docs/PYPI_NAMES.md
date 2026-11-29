# PyPI package names

| Name | Status | Blocker |
|------|--------|---------|
| `praisonai-bio` | **Published** `0.2.0` | Canonical package (`src/praisonai-bio`) |
| `aibio` | **Blocked** (similarity) | Ultranormalises to `a1b10` — collides with active [`albi0`](https://pypi.org/project/albi0/) (Unity asset extractor) |
| `bioai` | **Taken** | Abandoned `0.0.0.1` by Billy (`liangbilin0324@163.com`), [BioAI-kits/BioAI](https://github.com/BioAI-kits/BioAI) |

PyPI strips `-`/`_`/`.` and maps `i`/`l`→`1`, `o`→`0` before comparing names. That is why `aibio` ≈ `albi0`, and why `ai-bio` / `praisonaibio` also fail (same or related rules).

## Install targets (desired)

```bash
pip install aibio         # needs PyPI exception vs albi0
pip install bioai         # needs ownership transfer / PEP 541
pip install praisonai-bio # works today
```

Thin meta-packages under `src/aibio/` and `src/bioai/` depend on `praisonai-bio` and expose the same CLI entry points. Publish them only after the names are free.

## Claiming `bioai` (abandoned name)

1. **Contact owner** (required before PEP 541):
   - Email: `liangbilin0324@163.com`
   - GitHub: https://github.com/BioAI-kits/BioAI
   - Ask for PyPI ownership transfer of project `bioai` to PraisonAI / MervinPraison

2. **If no response** (typically wait ≥ weeks): open a [PEP 541](https://peps.python.org/pep-0541/) request:  
   https://github.com/pypi/support/issues/new?template=name-reclaim.yml  
   Criteria: abandoned project, single ancient release (`0.0.0.1`), no active maintenance, name needed for active open-source product.

3. **After transfer**:  
   `gh workflow run release.yml -f publish_bioai=true`

### Suggested owner email

```
Subject: Request to transfer PyPI project "bioai"

Hi Billy,

I maintain PraisonAI Bio (https://github.com/MervinPraison/PraisonAIBio,
https://pypi.org/project/praisonai-bio/). We would like to use the short
install name `pip install bioai` for our systems-biology agent package.

Your PyPI project `bioai` (0.0.0.1) appears unused. Would you be willing
to transfer ownership on PyPI to my account (MervinPraison), or delete
the project so we can publish under that name?

Happy to credit the prior stub if useful. Thank you.
```

## Claiming `aibio` (similarity exception)

`aibio` is not taken, but upload is rejected as too similar to **`albi0`** (active releases through 0.6.0). Options:

1. **PyPI support / name request** — ask admins for an exception to register `aibio` despite the `albi0` collision (legitimate distinct product; different domain). Start from https://pypi.org/help/#project-name / https://github.com/pypi/support  
2. Do **not** expect the `albi0` owner to rename; that package is maintained.

Until then, document `pip install praisonai-bio` (and console script `aibio` already registered on the canonical package).

## Local publish (after names are free)

```bash
# Requires ~/.pypirc with PyPI token
cd src/praisonai-bio && python -m build && twine upload dist/*
cd ../aibio && python -m build && twine upload dist/*
cd ../bioai && python -m build && twine upload dist/*
```
