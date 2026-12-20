#!/usr/bin/env python3
"""Lint mecânico dos contos da Lizzie.

Uso:
  python3 scripts/lint.py contos/era-4/arquivo.md [...]   # checa
  python3 scripts/lint.py --fix arquivo.md                # checa e atualiza `palavras:`
  python3 scripts/lint.py --todos                         # checa contos e capítulos não-protótipo

Só checa o que dá pra checar sem julgamento. Tom, modo, focal, fatos de canon
continuam com o revisor (checagens da skill de conto).
Saída: uma linha por achado, `arquivo:linha: [ERRO|AVISO] mensagem`.
Código de saída 1 se houver ERRO.
"""
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent

# Nenhuma palavra que nomeie roedores (guia/narrativa.md). "roedor" é tolerado
# quando inevitável; "mouse" só vale como mouse de computador.
ROEDORES = [
    "rato", "rata", "ratinho", "ratinha", "ratazana", "camundongo", "esquilo",
    "castor", "hamster", "porquinho-da-índia", "porquinho-da-india", "cobaia",
    "capivara", "preá", "marmota", "chinchila", "paca", "cutia", "gerbil",
    "gerbo", "arganaz", "lemingue", "toupeira-rato", "rattus", "roedor", "roedores",
]
ROEDORES_AVISO = {"roedor", "roedores", "paca", "cobaia"}  # tolerados/ambíguos

# Grafias canônicas: forma errada (regex, sem acento/caixa) -> forma certa.
GRAFIAS = {
    r"\bredwoods?\b": "sequoia",
    r"\bkaelith\b": "Khaelith",
    r"\bkhalith\b": "Khaelith",
    r"\bzenylith\b": "Zenilith",
    r"\bzenelith\b": "Zenilith",
    r"\bcaelyth\b": "Caelith",
    r"\bkaelis\b": "Caelis",
    r"\bumbrith\b": "Umbryth",
    r"\bumbreth\b": "Umbryth",
    r"\bchernobog\b": "Chernabog",
    r"\bgwargbiest\b": "Gwargbeist",
    r"\bgwargbeast\b": "Gwargbeist",
    r"\bthalasia\b": "Thalassia",
    r"\bboreallis\b": "Borealis",
    r"\bethereal[ -]blade\b": "Etherealblade",
    r"\bsickle[ -]blade\b": "Sickleblade",
    r"\bchris[ -]ward\b": "Chrisward",
}
NOMES_CANONICOS = ["Khaelith", "Zenilith", "Caelith", "Umbryth", "Chernabog",
                   "Gwargbeist", "Thalassia", "Borealis", "Etherealblade",
                   "Sickleblade", "Chrisward", "Caelis"]

CAMPOS_CONTO = ["titulo", "era", "personagens", "canon", "guia", "status", "palavras"]
CAMPOS_FECHADO = ["titulo", "era", "partes", "canon", "status", "palavras"]
CAMPOS_CAPITULO = ["titulo", "era", "contos", "canon", "guia", "status", "palavras"]
ESCALARES = {"titulo", "era", "canon", "guia", "status", "palavras"}
STATUS = {"rascunho", "relido", "aprovado", "absorvido", "prototipo"}
SECOES_FINAIS = ("## Liberdades tomadas", "## Em aberto contornado")


def separa(texto):
    linhas = texto.split("\n")
    if not linhas or linhas[0] != "---":
        return {}, 0, linhas
    fim = linhas.index("---", 1)
    fm = {}
    for l in linhas[1:fim]:
        m = re.match(r"^([a-z_]+):\s*(.*)$", l)
        if m:
            fm[m.group(1)] = re.sub(r"\s+#.*$", "", m.group(2)).strip()
    return fm, fim + 1, linhas


def fim_do_texto(linhas, ini):
    for i in range(ini, len(linhas)):
        if linhas[i].startswith(SECOES_FINAIS + ("## Costura", "## Liberdades novas")):
            return i
    return len(linhas)


def conta_palavras(linhas):
    corpo = "\n".join(l for l in linhas if l.strip() != "---" and not l.lstrip().startswith("<!--"))
    return len(re.findall(r"[0-9A-Za-zÀ-ÿ]+(?:[-'’][0-9A-Za-zÀ-ÿ]+)*", corpo))


def sem_acento(s):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()


def checa(caminho, fix=False):
    p = pathlib.Path(caminho)
    texto = p.read_text(encoding="utf-8")
    fm, ini, linhas = separa(texto)
    achados = []

    def a(n, nivel, msg):
        achados.append(f"{p}:{n}: [{nivel}] {msg}")

    # Frontmatter
    if not fm:
        a(1, "ERRO", "sem frontmatter")
    else:
        campos = {"fechado": CAMPOS_FECHADO, "capitulo": CAMPOS_CAPITULO}.get(fm.get("tipo"), CAMPOS_CONTO)
        for c in campos:
            if c not in fm or (fm[c] == "" and c in ESCALARES):
                a(1, "ERRO", f"frontmatter sem `{c}`")
        if fm.get("status") and fm["status"] not in STATUS:
            a(1, "ERRO", f"status desconhecido: {fm['status']}")

    fim = fim_do_texto(linhas, ini)
    corpo = linhas[ini:fim]
    if fm and fm.get("tipo") != "fechado" and fim == len(linhas):
        a(len(linhas), "ERRO", "faltam as seções 'Liberdades tomadas' e 'Em aberto contornado'")

    # Palavras
    n = conta_palavras(corpo)
    if fm.get("palavras") and fm["palavras"] != str(n):
        if fix:
            texto = re.sub(r"(?m)^palavras:.*$", f"palavras: {n}", texto, count=1)
            p.write_text(texto, encoding="utf-8")
            a(1, "AVISO", f"palavras: {fm['palavras']} -> {n} (corrigido)")
        else:
            a(1, "AVISO", f"palavras: frontmatter diz {fm['palavras']}, contagem dá {n} (use --fix)")

    for i, l in enumerate(corpo, start=ini + 1):
        s = l.strip()
        if not s or s.startswith("<!--"):
            continue
        baixo = l.lower()
        # Roedores
        for w in ROEDORES:
            if re.search(rf"(?<![\wÀ-ÿ]){re.escape(w)}s?(?![\wÀ-ÿ])", baixo):
                nivel = "AVISO" if w in ROEDORES_AVISO else "ERRO"
                a(i, nivel, f"palavra de roedor: '{w}'")
        if re.search(r"\bmouses?\b", baixo):
            a(i, "AVISO", "'mouse': só vale como mouse de computador")
        # Grafias
        sa = sem_acento(l)
        for rx, certo in GRAFIAS.items():
            if re.search(rx, sa):
                a(i, "ERRO", f"grafia: use '{certo}'")
        for nome in NOMES_CANONICOS:
            for m in re.finditer(rf"\b{nome}\b", l, re.I):
                if m.group(0) != nome:
                    a(i, "ERRO", f"grafia: '{m.group(0)}' -> '{nome}'")
        # Diálogo
        if re.match(r"^\s*([-–]\s|[\"“«])", l):
            a(i, "ERRO", "diálogo deve abrir com travessão (—), não hífen/meia-risca/aspas")
        # Narrador falando com o leitor (cronista); em fala e itálico é permitido
        narracao = re.sub(r"\*[^*]+\*", "", l)
        if not s.startswith("—"):
            if re.search(r"(?<![\wÀ-ÿ])(você|vocês|leitor|leitora)(?![\wÀ-ÿ])", narracao.lower()):
                a(i, "AVISO", "'você/leitor' na narração: o cronista não fala com o leitor (ok se for indireto livre do focal)")
    return achados


def main(args):
    fix = "--fix" in args
    arqs = [x for x in args if not x.startswith("--")]
    if "--todos" in args:
        for f in sorted([*(RAIZ / "contos").rglob("*.md"), *(RAIZ / "capitulos").rglob("*.md")]):
            fm, _, _ = separa(f.read_text(encoding="utf-8"))
            if fm.get("status") != "prototipo":
                arqs.append(str(f))
    if not arqs:
        print(__doc__)
        return 2
    todos = []
    for f in arqs:
        todos += checa(f, fix)
    print("\n".join(todos) if todos else "lint: nada encontrado")
    return 1 if any("[ERRO]" in x for x in todos) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
