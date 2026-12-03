#!/usr/bin/env python3
"""Gera docs/ (site MkDocs) a partir dos arquivos Markdown do repositório.

Uso: python3 tools/build_docs.py
"""
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
UNITS_SRC = os.path.join(ROOT, "conteudo")
RESUMOS_SRC = os.path.join(ROOT, "resumos")

UNITS = [
    "unidade-0-introducao",
    "unidade-1-representacao",
    "unidade-2-c-fundamentos",
    "unidade-3-controle",
    "unidade-4-modularizacao-pilha",
    "unidade-5-ponteiros-arrays",
    "unidade-6-escopo-tempo-vida",
    "unidade-7-tipos-usuario",
    "unidade-8-so-memoria",
    "unidade-9-otimizacao",
    "glossario",
    "referencias",
    "apendice-a-y86",
    "apendice-b-python-c",
]

RESUMOS = [
    "u0-introducao",
    "u1-representacao",
    "u2-c-fundamentos",
    "u3-controle",
    "u4-modularizacao-pilha",
    "u5-ponteiros-arrays",
    "u6-escopo-tempo-vida",
    "u7-tipos-usuario",
    "u8-so-memoria",
    "u9-otimizacao",
    "apendice-a-y86",
    "apendice-b-python-c",
]

SLUGS = set(UNITS)


def fix_links(md: str) -> str:
    """Converte links relativos do site original para links locais do MkDocs."""
    def repl(m):
        target = m.group(1)
        anchor = ""
        if "#" in target:
            target, anchor = target.split("#", 1)
            anchor = "#" + anchor
        target = target.strip("/")
        if target.startswith("../"):
            target = target[3:]
        if target in SLUGS:
            return f"]({target}.md{anchor})"
        return m.group(0)

    md = re.sub(r"\]\(<\.\./([^>]+)>\)", repl, md)
    return md


def mermaid(md: str) -> str:
    """Transforma diagramas Mermaid indentados em blocos ```mermaid."""
    lines = md.split("\n")
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        if re.match(r"^    (flowchart|graph|sequenceDiagram|classDiagram|stateDiagram)\b", line):
            block = []
            while i < len(lines) and (lines[i].startswith("    ") or lines[i].strip() == ""):
                if lines[i].strip() == "":
                    # só continua se a próxima linha também for indentada
                    if i + 1 < len(lines) and lines[i + 1].startswith("    "):
                        block.append("")
                        i += 1
                        continue
                    break
                block.append(lines[i][4:])
                i += 1
            out.append("```mermaid")
            out.extend(block)
            out.append("```")
            continue
        out.append(line)
        i += 1
    return "\n".join(out)


def copy_units():
    dst = os.path.join(DOCS, "unidades")
    os.makedirs(dst, exist_ok=True)
    for slug in UNITS:
        src = os.path.join(UNITS_SRC, slug + ".md")
        md = open(src, encoding="utf-8").read()
        md = mermaid(fix_links(md))
        open(os.path.join(dst, slug + ".md"), "w", encoding="utf-8").write(md)


def copy_resumos():
    dst = os.path.join(DOCS, "revisao")
    os.makedirs(dst, exist_ok=True)
    for slug in RESUMOS:
        src = os.path.join(RESUMOS_SRC, slug + ".md")
        md = open(src, encoding="utf-8").read()
        md = mermaid(fix_links(md))
        open(os.path.join(dst, slug + ".md"), "w", encoding="utf-8").write(md)


if __name__ == "__main__":
    copy_units()
    copy_resumos()
    print("docs/unidades:", len(UNITS), "arquivos")
    print("docs/revisao:", len(RESUMOS), "arquivos")
