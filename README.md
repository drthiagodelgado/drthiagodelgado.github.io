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

## Telefone

- O ÚNICO telefone do Dr. Thiago é o WhatsApp da Tamires: (32) 99144-5357 (5532991445357).
- O número (32) 99147-2893 é de um concorrente e nunca pode aparecer no site. O `verificar.py` barra esse número, qualquer outro número de WhatsApp e o fixo da clínica.

## Avaliações e IAs

- `_fonte/avaliacoes.py` guarda trechos reais das avaliações do Google (só as sobre o Dr. Thiago). Gera `/avaliacoes`, os depoimentos das páginas de procedimento, da página inicial e um por artigo.
- Não usar marcação de estrelas (Review/AggregateRating): o Google não mostra estrelas de avaliações do próprio negócio.
- `llms.txt` (resumo do site para IAs) e o `robots.txt` liberando os robôs de IA são gerados pelo `build.py`.
- Artigos novos: resposta direta no resumo, prazos e números que ele validou, e fonte quando citar dado externo.

- A meta `msvalidate.01` no `<head>` é a verificação do Bing Webmaster Tools. Não apagar.
