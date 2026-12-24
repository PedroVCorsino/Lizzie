#!/usr/bin/env python3
"""Lista as contradições marcadas no vault, da mais antiga pra mais nova.

Uso: python3 scripts/contradicoes.py PASTA_DO_VAULT

Marca procurada: callout `[!warning] Contradição (aaaa-mm-dd): assunto`.
Lê também o formato antigo, `[!warning] Conflito...`. Os callouts "Migrado de"
que citam conflitos saem só como lista de notas, no fim.
"""
import pathlib
import re
import sys

MARCA = re.compile(r"^> \[!warning\][-+]?\s*((?:Contradição|Conflito).*)$", re.I)
MIGRADO = re.compile(r"^> \[!warning\][-+]?\s*Migrado de", re.I)


def callouts(linhas):
    i = 0
    while i < len(linhas):
        if linhas[i].startswith("> [!"):
            fim = i + 1
            while fim < len(linhas) and linhas[fim].startswith(">") and not linhas[fim].startswith("> [!"):
                fim += 1
            yield i + 1, linhas[i], [l.lstrip("> ").rstrip() for l in linhas[i + 1:fim]]
            i = fim
        else:
            i += 1


def main():
    if len(sys.argv) != 2 or not pathlib.Path(sys.argv[1]).is_dir():
        print(__doc__)
        return 2
    vault = pathlib.Path(sys.argv[1])
    marcadas, migradas = [], []
    for f in sorted(vault.rglob("*.md")):
        nota = f.relative_to(vault)
        for n, topo, corpo in callouts(f.read_text(encoding="utf-8").split("\n")):
            m = MARCA.match(topo)
            if m:
                data = re.search(r"\d{4}-\d{2}-\d{2}", topo)
                marcadas.append((data.group(0) if data else "sem data", nota, n, m.group(1), corpo))
            elif MIGRADO.match(topo) and any("conflito" in l.lower() for l in corpo):
                migradas.append(str(nota))
    # Sem data vem primeiro: é marca antiga.
    marcadas.sort(key=lambda x: (x[0] != "sem data", x[0], str(x[1])))
    print(f"{len(marcadas)} contradições marcadas\n")
    for _, nota, n, titulo, corpo in marcadas:
        print(f"## {nota}:{n} — {titulo}")
        print("\n".join(corpo) + "\n")
    if migradas:
        print(f"Notas migradas com conflitos antigos ({len(migradas)}): " + " | ".join(migradas))
    return 0


if __name__ == "__main__":
    sys.exit(main())
