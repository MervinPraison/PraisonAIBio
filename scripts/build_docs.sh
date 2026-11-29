#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
pip install -r docs/requirements.txt -q
aiui validate
aiui build --output site --minify --base-path auto
if [ -f CNAME ]; then cp CNAME site/CNAME; fi
echo "Built site/ with PraisonAIUI — run 'aiui dev' for live preview"
