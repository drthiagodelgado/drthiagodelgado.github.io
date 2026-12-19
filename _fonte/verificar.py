#!/usr/bin/env python3
"""Confere o site gerado: links internos, dados estruturados e palavras proibidas. Sai com erro se achar problema."""
import glob, json, os, re, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
os.chdir(RAIZ)
erros = []
PROIBIDAS = ["perfeita", "perfeito", "garantido", "garantida", "o melhor cirurgião", "o melhor médico", "a melhor clínica", "o melhor da região", "único", "única"]
for f in sorted(glob.glob("*.html")):
    s = open(f, encoding="utf-8").read()
    for h in set(re.findall(r'href="([^"#]+)', s)):
        if h.startswith(("http", "mailto", "tel")):
            continue
        if not os.path.exists(h):
            erros.append(f"{f}: link quebrado para {h}")
    for bloco in re.findall(r'<script type="application/ld\+json">\n(.*?)\n</script>', s, flags=re.S):
        try:
            json.loads(bloco)
        except Exception as e:
            erros.append(f"{f}: dado estruturado inválido ({e})")
    texto = re.sub(r"<script.*?</script>|<[^>]+>", " ", s, flags=re.S).lower()
    for p in PROIBIDAS:
        if re.search(r"\b" + re.escape(p) + r"\b", texto):
            erros.append(f"{f}: palavra proibida '{p}'")
    if re.search(r"R\$\s*\d", texto.replace("r$ 1.200", "")):
        erros.append(f"{f}: valor em reais diferente do valor da consulta")
print(f"{len(glob.glob('*.html'))} páginas conferidas, {len(erros)} problema(s)")
for e in erros:
    print(" -", e)
sys.exit(1 if erros else 0)
