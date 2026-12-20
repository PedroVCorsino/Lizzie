#!/usr/bin/env bash
# Hook PreToolUse do Claude Code: antes de um `git commit`, roda o lint nos contos do stage.
# Bloqueia o commit (exit 2) se houver [ERRO]; o Claude recebe os achados e corrige.
entrada="$(cat)"
cmd="$(printf '%s' "$entrada" | python3 -c 'import json,sys; print(json.load(sys.stdin).get("tool_input",{}).get("command",""))' 2>/dev/null)"
case "$cmd" in
  *"git commit"*|*"git -c"*" commit"*) ;;
  *) exit 0 ;;
esac
cd "${CLAUDE_PROJECT_DIR:-$(git rev-parse --show-toplevel)}" 2>/dev/null || exit 0
saida="$(scripts/lint-staged.sh 2>&1)"
if [ $? -ne 0 ]; then
  printf 'Lint achou erro nos contos do stage. Corrija antes de commitar:\n%s\n' "$saida" >&2
  exit 2
fi
exit 0
