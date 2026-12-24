#!/usr/bin/env python3
"""Confere uma nota de wiki reescrita contra a versão antiga.

Uso:
  python3 scripts/wiki.py antiga.md nova.md [--vault PASTA]
  python3 scripts/wiki.py nota.md                 # só procura sinais de empilhamento

Compara o que dá pra comparar sem julgamento: medidas, links, imagens, cores,
termos em negrito, blocos de código e frontmatter. Com --vault, confere também
se as seções que outras notas apontam ([[Nota#Seção]]) continuam existindo.
Um item em SUMIU ou NOVO não é erro por si: pede explicação.
Código de saída 1 só se quebrar link de seção, frontmatter ou bloco de código.
"""
import argparse
import pathlib
import re
import sys
from collections import Counter

DATA = r"\d{4}-\d{2}-\d{2}"
CONTRADICAO = re.compile(r"^> \[!warning\][-+]?\s*Contradição \(", re.I)
HISTORICO = re.compile(r"^> \[!\w+\][-+]?\s*Histórico", re.I)


def separa(texto):
    m = re.match(r"---\n(.*?)\n---\n", texto, re.S)
    return (m.group(1), texto[m.end():]) if m else ("", texto)


def titulos(corpo):
    sem_codigo = re.sub(r"```.*?```", "", corpo, flags=re.S)
    return [m.group(1).strip() for m in re.finditer(r"^#{1,6} (.+)$", sem_codigo, re.M)]


def normal(titulo):
    """O Obsidian ignora pontuação e links ao casar títulos."""
    t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", titulo)
    return re.sub(r"[\W_]+", " ", t).strip().lower()


def itens(corpo):
    links = re.findall(r"(?<!!)\[\[([^\]|\\#]+)", corpo)
    imagens = re.findall(r"!\[\[([^\]|\\]+)", corpo)
    limpo = re.sub(r"!?\[\[[^\]]*\]\]", " ", corpo)
    cores = re.findall(r"#[0-9A-Fa-f]{6}\b", limpo)
    limpo = re.sub(r"#[0-9A-Fa-f]{6}\b|" + DATA, " ", limpo)
    return {
        "números": Counter(re.findall(r"\d+(?:[.,]\d+)?", limpo)),
        "links": Counter(x.strip() for x in links),
        "imagens": Counter(x.strip() for x in imagens),
        "cores": Counter(c.lower() for c in cores),
        "negrito": Counter(b.strip(" .:").lower() for b in re.findall(r"\*\*(.+?)\*\*", corpo)),
    }


def empilhamento(corpo):
    achados, no_historico, antes = [], False, True
    for n, linha in enumerate(corpo.split("\n"), 1):
        if HISTORICO.match(linha):
            no_historico = True
        elif not linha.startswith(">"):
            no_historico = False
        if linha.startswith("## "):
            antes = False
        if no_historico:
            continue
        if antes and re.match(r"> \[!", linha):
            achados.append((n, "callout antes da primeira seção"))
        if re.search(DATA, linha) and not CONTRADICAO.match(linha):
            achados.append((n, "data fora do Histórico"))
        if re.search(r"~~.+?~~", linha):
            achados.append((n, "texto riscado: resolver e tirar"))
    return achados


def quebrados(nota, corpo, vault):
    """Seções apontadas por outras notas, ou pela própria, que não existem."""
    existem = {normal(t) for t in titulos(corpo)}
    fontes = [("(a própria nota)", corpo)]
    if vault:
        fontes += [(str(f.relative_to(vault)), f.read_text(encoding="utf-8"))
                   for f in sorted(pathlib.Path(vault).rglob("*.md")) if f.stem != nota]
    ruins = []
    for onde, texto in fontes:
        for alvo, secao in re.findall(r"\[\[([^\]|#]*)#([^\]|\\]+)", texto):
            if (alvo == nota or (alvo == "" and texto is corpo)) and normal(secao.split("#")[-1]) not in existem:
                ruins.append(f"{onde} -> #{secao}")
    return ruins


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("antiga")
    ap.add_argument("nova", nargs="?")
    ap.add_argument("--vault")
    args = ap.parse_args()
    fm_a, a = separa(pathlib.Path(args.antiga).read_text(encoding="utf-8"))
    erro = False

    if args.nova:
        fm_n, n = separa(pathlib.Path(args.nova).read_text(encoding="utf-8"))
        ia, inn = itens(a), itens(n)
        for tipo in ia:
            sumiu = sorted(set(ia[tipo]) - set(inn[tipo]))
            novo = sorted(set(inn[tipo]) - set(ia[tipo]))
            if sumiu:
                print(f"SUMIU {tipo}: " + " | ".join(sumiu))
            if novo and tipo != "negrito":
                print(f"NOVO {tipo}: " + " | ".join(novo))
        if fm_a != fm_n:
            print("[ERRO] frontmatter mudou")
            erro = True
        for bloco in re.findall(r"```.*?```", a, re.S):
            if bloco not in n:
                print("[ERRO] bloco de código sumiu ou mudou")
                erro = True
        print(f"palavras: {len(a.split())} -> {len(n.split())}")
    else:
        n = a

    # O nome da nota vem do arquivo antigo: o rascunho pode ter outro nome.
    for r in quebrados(pathlib.Path(args.antiga).stem, n, args.vault):
        print(f"[ERRO] link pra seção que não existe: {r}")
        erro = True
    for linha, msg in empilhamento(n):
        print(f"corpo:{linha}: [AVISO] {msg}")
    return 1 if erro else 0


if __name__ == "__main__":
    sys.exit(main())
