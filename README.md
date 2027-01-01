# Site do Dr. Thiago Delgado

Site estático de https://drthiagodelgado.com.br, servido pelo GitHub Pages a partir da raiz do branch `main`.

## Como o site é gerado

- `_fonte/build.py` gera todas as páginas HTML na raiz do repositório.
- `_fonte/artigos.py` guarda os artigos. Cada artigo responde uma pergunta.
- `assets/site.css` é o visual; `assets/site.js` cuida das perguntas de agendamento, do pixel da Meta e do contador de visitas do Metricool (constante `METRICOOL_HASH`; sem cookies, não carrega para quem recusou a medição).
- Para regenerar: `python3 _fonte/build.py`

## Regras de conteúdo

1. Nada de conteúdo clínico inventado. Só entra o que o Dr. Thiago já disse, em `_conteudo/respostas-validadas.md` ou em posts dele registrados em `_conteudo/posts-instagram.md`.
2. Texto em primeira pessoa, no tom dele, falando com uma pessoa só.
3. Não mostrar valor de cirurgia. O valor da consulta (R$ 1.200) pode aparecer.
4. Palavras proibidas: "perfeita", "garantido", "o melhor", "único".
5. Um artigo por pergunta, com a resposta direta no resumo.
6. Não citar o tamanho da fila de espera em meses ("agenda cheia para os próximos 3 a 4 meses"). O texto é "a agenda costuma ficar bem cheia". O `verificar.py` barra a frase antiga.
7. Anestesia e alta no mesmo dia nunca aparecem como regra: escrever "normalmente" ou "na maioria dos casos", porque dependem de cada caso.

## Google

- `google0a0918ebaaa9f6ee.html` é o arquivo de verificação do Google Search Console. Não apagar.
- Os links internos saem sem `.html` (iguais ao canonical e ao sitemap). O `build.py` faz essa troca na saída.
- O `sitemap.xml` é gerado pelo `build.py`, com a data de cada página.

## Telefone

- O ÚNICO telefone do Dr. Thiago é o WhatsApp da Tamires: (32) 99144-5357 (5532991445357).
- O número (32) 99147-2893 é o agendamento do Dr. Augusto, que atende na mesma clínica (informado pelo Dr. Thiago em 29/12/2026). Ele não é contato do Dr. Thiago e não aparece neste site. O `verificar.py` barra esse número, qualquer outro número de WhatsApp e o fixo da clínica.

## Página de erro, descrições e fotos

- `404.html` é gerada pelo `build.py` e aparece em qualquer endereço que não existe (links antigos do site anterior, endereço digitado errado). Ela fica fora do sitemap e do Google de propósito, e usa caminhos completos (`/assets/...`) porque pode abrir em endereços com barras no meio.
- O campo `desc` de cada página e de cada artigo tem no máximo 160 caracteres, porque o Google corta o que passa disso. O `verificar.py` barra descrição maior.
- Cada página de procedimento escolhe a foto do topo em `foto` e a foto da seção de consulta em `consulta` (chaves da lista `FOTOS` do `build.py`). O retrato pequeno da assinatura dos artigos e da página de agendamento vem de `assets/img/thiago-perfil-96.jpg` e `-192.jpg`.
- Os artigos ligados a cada procedimento (campo `outros` do artigo) aparecem sozinhos no fim da página daquele procedimento, em "Para ler com calma".

## Avaliações e IAs

- `_fonte/avaliacoes.py` guarda trechos reais das avaliações do Google (só as sobre o Dr. Thiago). Gera `/avaliacoes`, os depoimentos das páginas de procedimento, da página inicial e um por artigo.
- Não usar marcação de estrelas (Review/AggregateRating): o Google não mostra estrelas de avaliações do próprio negócio.
- `llms.txt` (resumo do site para IAs) e o `robots.txt` liberando os robôs de IA são gerados pelo `build.py`.
- Artigos novos: resposta direta no resumo, prazos e números que ele validou, e fonte quando citar dado externo.

- A meta `msvalidate.01` no `<head>` é a verificação do Bing Webmaster Tools. Não apagar.

## Origem da visita

- O `assets/site.js` descobre por onde a pessoa chegou (Instagram, Google, YouTube, assistente de IA...) pelo navegador e pelo endereço de onde ela veio, sem cookies, e acrescenta a linha "Cheguei por: ..." na mensagem do WhatsApp. Quando não dá para saber, a linha não aparece.
- Para marcar um link específico, acrescente `?o=código` ao endereço: `bio`, `story`, `dm`, `ig`, `ad`, `yt`, `google`, `tiktok`, `doc`. Exemplo: `https://drthiagodelgado.com.br/agendar?o=story`.
- No Pipedrive, a Tamires etiqueta como SITE todo lead cuja mensagem começa com "Vim pelo site" e acrescenta a etiqueta do canal que vier na linha "Cheguei por".
