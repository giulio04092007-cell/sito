#!/bin/zsh
# Ricostruisce il sito e lo manda online (ramo gh-pages di GitHub Pages).
# Uso: ./pubblica.sh   (da lanciare solo dopo il "sì, pubblica" di Giulio)
set -e
cd "$(dirname "$0")"
git add -A && git commit -qm "Aggiornamento del sito" || true
git push -q origin main
rm -rf public && npx quartz build
touch public/.nojekyll
cd public && rm -rf .git && git init -q -b gh-pages && git add -A && git commit -qm "Sito costruito"
git push -qf https://github.com/giulio04092007-cell/sito.git gh-pages && rm -rf .git
echo "Online tra 1-2 minuti: https://giulio04092007-cell.github.io/sito/"
