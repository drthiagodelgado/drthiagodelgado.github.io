#!/usr/bin/env python3
"""Confere o site gerado: links internos, dados estruturados, palavras proibidas, tamanho das descrições e telefone. Sai com erro se achar problema."""
import glob, html, json, os, re, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
os.chdir(RAIZ)
erros = []
PROIBIDAS = ["perfeita", "perfeito", "garantido", "garantida", "o melhor cirurgião", "o melhor médico", "a melhor clínica", "o melhor da região", "único", "única"]
for f in sorted(f for f in glob.glob("*.html") if not f.startswith("google")):
    s = open(f, encoding="utf-8").read()
    for h in set(re.findall(r'href="([^"#]+)', s)):
        if h.startswith(("http", "mailto", "tel")):
            continue
        if h == "/":
            alvo = "index.html"
        elif h.startswith("/"):
            alvo = h[1:] if os.path.exists(h[1:]) else h[1:] + ".html"  # arquivo (ex.: /assets/site.css) ou página sem .html
        else:
            alvo = h
        if not os.path.exists(alvo):
            erros.append(f"{f}: link quebrado para {h}")
    for bloco in re.findall(r'<script type="application/ld\+json">\n(.*?)\n</script>', s, flags=re.S):
        try:
            json.loads(bloco)
        except Exception as e:
            erros.append(f"{f}: dado estruturado inválido ({e})")
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    if not d:
        erros.append(f"{f}: sem descrição")
    elif len(html.unescape(d.group(1))) > 160:
        erros.append(f"{f}: descrição com {len(html.unescape(d.group(1)))} caracteres (o Google corta acima de 160; encurte o campo desc)")
    texto = re.sub(r"<script.*?</script>|<[^>]+>", " ", s, flags=re.S).lower()
    for p in PROIBIDAS:
        if re.search(r"\b" + re.escape(p) + r"\b", texto):
            erros.append(f"{f}: palavra proibida '{p}'")
    if re.search(r"(agenda|fila)[^.]{0,60}\d+\s*(a\s*\d+\s*)?meses", texto):
        erros.append(f"{f}: tamanho da fila de espera em meses (não citar; use 'a agenda costuma ficar bem cheia')")
    if re.search(r"R\$\s*\d", texto.replace("r$ 1.200", "")):
        erros.append(f"{f}: valor em reais diferente do valor da consulta")
# Telefone: só o WhatsApp da Tamires. O 99147-2893 é o agendamento do Dr. Augusto: não é contato do Dr. Thiago e não entra neste site.
for f in sorted(glob.glob("*.html") + glob.glob("assets/*.js") + ["llms.txt"]):
    s = open(f, encoding="utf-8").read()
    if re.search(r"9\D?9147\D?2893|991472893|2893", s):
        erros.append(f"{f}: número do agendamento do Dr. Augusto (99147-2893); o contato do Dr. Thiago é só o WhatsApp da Tamires")
    for n in re.findall(r"phone=(\d+)", s) + re.findall(r'WHATSAPP = "(\d+)"', s):
        if n != "5532991445357":
            erros.append(f"{f}: telefone diferente do da Tamires ({n})")
    if "3211-3800" in s:
        erros.append(f"{f}: telefone fixo da clínica (o único telefone é o da Tamires)")
print(f"{len(glob.glob('*.html'))} páginas conferidas, {len(erros)} problema(s)")
for e in erros:
    print(" -", e)
sys.exit(1 if erros else 0)
