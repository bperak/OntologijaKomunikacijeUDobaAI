#!/usr/bin/env bash
# Gradi HTML verziju knjige (MkDocs Material) iz rukopis/ + figure/ + data/.
# Pokreće se lokalno i u GitHub Actions (deploy.yml) — jedinstveni ulaz za oba.
set -euo pipefail
cd "$(dirname "$0")/.."

rm -rf web site
mkdir -p web
cp -r rukopis web/
cp -r figure web/
cp -r data web/
cp kod/index-web.md web/index.md

python3 -m mkdocs build
