#!/usr/bin/env bash
# Roda o lint nos contos e capítulos que estão no stage (menos protótipos).
# Usado pelo hook do Claude Code (.claude/settings.json) e pelo hook do git (.githooks/pre-commit).
# Sai com 1 se o lint achar [ERRO].
set -uo pipefail
RAIZ="$(git rev-parse --show-toplevel)"
cd "$RAIZ"
mapfile -t arqs < <(git diff --cached --name-only --diff-filter=ACMR -- 'contos/*.md' 'capitulos/*.md')
alvo=()
for f in "${arqs[@]}"; do
  [ -f "$f" ] || continue
  grep -q '^status: prototipo' "$f" && continue
  alvo+=("$f")
done
[ ${#alvo[@]} -eq 0 ] && exit 0
python3 scripts/lint.py "${alvo[@]}"
