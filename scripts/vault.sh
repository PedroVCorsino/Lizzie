#!/usr/bin/env bash
# Prepara o vault cosmogonia pra leitura e imprime o commit (vai em `canon:`).
#
# Uso:
#   scripts/vault.sh                 # clona (shallow) ou atualiza; imprime o commit curto
#   scripts/vault.sh --desde <hash>  # lista as notas que mudaram desde <hash> (pra reescrita)
#
# Pasta: $VAULT_DIR; senão ../cosmogonia ao lado da Lizzie, se existir; senão /tmp/cosmogonia. Reaproveita o clone se já existir,
# então rodar de novo na mesma sessão não baixa tudo outra vez.
# O vault é privado: precisa estar ligado à sessão (add_repo) pro clone funcionar.
set -euo pipefail
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
if [ -n "${VAULT_DIR:-}" ]; then DIR="$VAULT_DIR"
elif [ -d "$RAIZ/../cosmogonia/.git" ]; then DIR="$(cd "$RAIZ/../cosmogonia" && pwd)"
else DIR=/tmp/cosmogonia; fi
URL="https://github.com/PedroVCorsino/cosmogonia"

if [ -d "$DIR/.git" ]; then
  git -C "$DIR" fetch -q --depth 1 origin HEAD
  git -C "$DIR" reset -q --hard FETCH_HEAD
else
  git clone -q --depth 1 "$URL" "$DIR"
fi

if [ "${1:-}" = "--desde" ] && [ -n "${2:-}" ]; then
  git -C "$DIR" fetch -q --unshallow 2>/dev/null || git -C "$DIR" fetch -q --deepen 200
  git -C "$DIR" diff --name-only "$2" HEAD -- '*.md'
else
  git -C "$DIR" rev-parse --short HEAD
fi
echo "vault: $DIR" >&2
