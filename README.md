# Site do Dr. Thiago Delgado

Site estático de https://drthiagodelgado.com.br, servido pelo GitHub Pages a partir da raiz do branch `main`.

## Como o site é gerado

- `_fonte/build.py` gera todas as páginas HTML na raiz do repositório.
- `_fonte/artigos.py` guarda os artigos. Cada artigo responde uma pergunta.
- `assets/site.css` é o visual; `assets/site.js` cuida das perguntas de agendamento e do pixel da Meta.
- Para regenerar: `python3 _fonte/build.py`

## Regras de conteúdo

1. Nada de conteúdo clínico inventado. Só entra o que o Dr. Thiago já disse, em `_conteudo/respostas-validadas.md` ou em posts dele registrados em `_conteudo/posts-instagram.md`.
2. Texto em primeira pessoa, no tom dele, falando com uma pessoa só.
3. Não mostrar valor de cirurgia. O valor da consulta (R$ 1.200) pode aparecer.
4. Palavras proibidas: "perfeita", "garantido", "o melhor", "único".
5. Um artigo por pergunta, com a resposta direta no resumo.

## Google

- `google0a0918ebaaa9f6ee.html` é o arquivo de verificação do Google Search Console. Não apagar.
- Os links internos saem sem `.html` (iguais ao canonical e ao sitemap). O `build.py` faz essa troca na saída.
- O `sitemap.xml` é gerado pelo `build.py`, com a data de cada página.
