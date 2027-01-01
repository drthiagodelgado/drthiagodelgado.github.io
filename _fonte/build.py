#!/usr/bin/env python3
"""Gera as páginas do site drthiagodelgado.com.br em /home/claude/site.
Os textos ficam aqui; o visual fica em assets/site.css e o comportamento em assets/site.js."""
import json, html, re, sys
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from artigos import ARTIGOS, DATA, DATA_TEXTO, CFM
from casos import CASOS
from avaliacoes import AVALIACOES

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
BASE = "https://drthiagodelgado.com.br"
GOOGLE = "https://www.google.com/maps/search/?api=1&query=Dr.+Thiago+Delgado+Cirurgi%C3%A3o+Pl%C3%A1stico&query_place_id=ChIJp6fsM_CbmAARTK-MwB7rGOc"
NOTA, AVALIACOES_N, NOTA_DATA = "5,0", "61", "dezembro de 2026"
INSTAGRAM = "https://www.instagram.com/drthiagodelgado/"
YOUTUBE = "https://www.youtube.com/@drthiagodelgado"
FACEBOOK = "https://www.facebook.com/drthiagodelgado/"
TIKTOK = "https://www.tiktok.com/@drthiagodelgado"
GOOGLE_CID = "https://www.google.com/maps?cid=16652318139514400588"
AVALIAR = "https://search.google.com/local/writereview?placeid=ChIJp6fsM_CbmAARTK-MwB7rGOc"
CLINICA = "http://clinicalindomardelgado.com.br"
TELEFONE = "+55 32 99144-5357"  # ÚNICO telefone do Dr. Thiago: WhatsApp da Tamires. O 99147-2893 é o agendamento do Dr. Augusto, não é contato dele e não aparece neste site.
TELEFONE_TEXTO = "(32) 99144-5357"
# Cidades de onde vêm pacientes (as mesmas do artigo para quem mora fora de Juiz de Fora). Entram em areaServed.
CIDADES_MG = ["Juiz de Fora", "Ubá", "Muriaé", "Cataguases", "Leopoldina", "Carangola", "Viçosa", "Santos Dumont", "São João Nepomuceno", "Além Paraíba", "Barbacena", "São João del-Rei"]
HOJE = datetime.now(ZoneInfo("America/Sao_Paulo")).date().isoformat()
ENDERECO = "Centro Médico Monte Sinai, Torre Leste, sala 505<br>Av. Presidente Itamar Franco, 4001, Cascatinha<br>Juiz de Fora, MG"

FOTOS = {
    "poltrona": ("thiago-consultorio-poltrona", (900, 1600), (1600, 1068), "Dr. Thiago Delgado sorrindo, sentado em uma poltrona do consultório"),
    "consultorio": ("thiago-consultorio", (800, 1400), (1400, 934), "Dr. Thiago Delgado em seu consultório"),
    "cirurgia": ("thiago-em-cirurgia", (600, 1000), (1000, 1500), "Dr. Thiago Delgado operando, de touca e máscara, no centro cirúrgico"),
    "retrato": ("thiago-centro-cirurgico-retrato", (600, 1000), (1000, 1498), "Dr. Thiago Delgado com a roupa do centro cirúrgico do Hospital Monte Sinai"),
    "pai": ("thiago-e-lindomar-delgado", (600, 1000), (1000, 1333), "Dr. Thiago Delgado e o pai, Dr. Lindomar Delgado, de máscara e roupa de centro cirúrgico, diante da frase O paciente não é só o paciente, ele é o amor de alguém"),
}

def e(t): return html.escape(t, quote=True)

def img(chave, sizes, lazy=True, prio=False, pos=None):
    nome, (p, g), (w, h), alt = FOTOS[chave]
    extra = (' loading="lazy"' if lazy else "") + (' fetchpriority="high"' if prio else "") + (f' style="object-position:{pos}"' if pos else "")
    return (f'<img src="assets/img/{nome}-{p}.jpg" srcset="assets/img/{nome}-{p}.jpg {p}w, assets/img/{nome}-{g}.jpg {g}w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}"{extra}>')

def avatar(lado=56):
    """Retrato pequeno e redondo do Dr. Thiago, para assinatura de artigo e página de agendamento."""
    return (f'<img class="avatar" src="assets/img/thiago-perfil-96.jpg" srcset="assets/img/thiago-perfil-96.jpg 1x, assets/img/thiago-perfil-192.jpg 2x" '
            f'width="{lado}" height="{lado}" alt="Dr. Thiago Delgado" loading="lazy" decoding="async">')

def head(titulo, desc, caminho, busca, og_desc=None, jsonld=(), tipo="website", indexar=True):
    url = BASE + "/" + caminho
    blocos = "\n".join(f'<script type="application/ld+json">\n{json.dumps(j, ensure_ascii=False)}\n</script>' for j in jsonld)
    if not indexar:
        # Página de erro: fora do Google e sem endereço canônico, porque ela responde por qualquer endereço que não existe.
        return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="claude:search" content="{e(busca)}">
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex, follow">
<meta name="theme-color" content="#242C3F">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/aboreto.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/mulish.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">
</head>
'''
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="claude:search" content="{e(busca)}">
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="msvalidate.01" content="571C4697D6C65E87D714395660D47847">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{tipo}">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Dr. Thiago Delgado">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(og_desc or desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/img/compartilhar.jpg">
<meta name="theme-color" content="#242C3F">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/aboreto.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/mulish.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">
{blocos}
</head>
'''

def topo(home=False, botao=True):
    p = "" if home else "index.html"
    b = '\n        <li class="fica"><a class="btn" href="agendar.html">Agendar consulta</a></li>' if botao else ""
    return f'''<header class="topo">
  <div class="wrap">
    <a href="index.html" aria-label="Dr. Thiago Delgado, página inicial"><span class="lockup"></span></a>
    <nav aria-label="Principal">
      <ul>
        <li><a href="{p}#procedimentos">Procedimentos</a></li>
        <li><a href="{p}#consulta">A consulta</a></li>
        <li><a href="avaliacoes.html">Avaliações</a></li>
        <li><a href="{p}#sobre">Sobre</a></li>
        <li><a href="artigos.html">Artigos</a></li>{b}
      </ul>
    </nav>
  </div>
</header>
'''

def rodape(barra=True):
    b = '\n<div class="barra"><a class="btn" href="agendar.html">Agendar consulta</a></div>\n' if barra else "\n"
    estilo = "" if barra else ' style="padding-bottom:3rem"'
    return f'''<footer class="rodape"{estilo}>
  <div class="wrap">
    <div>
      <span class="lockup" role="img" aria-label="Thiago Delgado"></span>
      <p>Cirurgião plástico<br>CRM-MG 55287, RQE 41583</p>
      <p><a class="link" href="{CFM}" target="_blank" rel="noopener">Conferir registro no CFM</a></p>
      <p><a class="link" href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram @drthiagodelgado</a></p>
      <p><a class="link" href="{YOUTUBE}" target="_blank" rel="noopener">YouTube @drthiagodelgado</a></p>
    </div>
    <div>
      <strong>Onde eu atendo</strong>
      <p>Clínica Lindomar Delgado<br>{ENDERECO}</p>
      <p>Cirurgias no Hospital Monte Sinai</p>
    </div>
    <div>
      <strong>Agendamento</strong>
      <p>Com a Tamires, pelo WhatsApp <a class="link" href="https://api.whatsapp.com/send?phone=5532991445357">{TELEFONE_TEXTO}</a><br>Segunda a sexta, das 9h às 17h</p>
      <p>O Dr. Thiago não tem outro telefone de agendamento.</p>
      <p><a class="link" href="agendar.html">Agendar consulta</a></p>
      <p><a class="link" href="avaliacoes.html">Avaliações das pacientes</a></p>
      <p><a class="link" href="artigos.html">Artigos</a></p>
      <p><a class="link" href="politica-de-privacidade.html">Privacidade e cookies</a></p>
    </div>
    <p class="aviso">Este site tem caráter informativo. A indicação de qualquer procedimento depende de avaliação médica individual, e os prazos de recuperação variam de pessoa para pessoa.</p>
  </div>
</footer>
{b}
<div class="cookies" id="cookies" hidden>
  <p>Usamos cookies de medição da Meta para entender as visitas e melhorar os anúncios. Você escolhe.</p>
  <div class="acoes">
    <button class="btn" type="button" data-cookies="sim">Aceitar</button>
    <button class="btn btn-linha" type="button" data-cookies="nao">Recusar</button>
    <a class="link" href="politica-de-privacidade.html">Saber mais</a>
  </div>
</div>
<script src="assets/site.js" defer></script>
</body>
</html>
'''

def trilha_ld(*itens):
    """BreadcrumbList: itens são pares (nome, caminho)."""
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": BASE + "/" + c} for i, (n, c) in enumerate(itens, 1)]}

def duvidas(lista):
    return "\n".join(f'      <details>\n        <summary>{e(q)}</summary>\n        <p>{e(a)}</p>\n      </details>' for q, a in lista)

def faq_ld(lista):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in lista]}

def tempo(itens, classe=""):
    c = "tempo" + (" tres" if len(itens) == 3 else "") + classe
    li = "\n".join(f'      <li><span class="tempo-quando">{e(q)}</span><span class="tempo-oque">{e(o)}</span></li>' for q, o in itens)
    return f'<ol class="{c}">\n{li}\n    </ol>'

VALOR = '''<div class="valor">
        <strong>R$ 1.200</strong>
        <p>Consulta presencial em Juiz de Fora ou online. Pode ser dividida em duas vezes: metade no agendamento, para reservar a data, e metade até uma semana antes. Cartão ou Pix.</p>
        <p>Atendimento particular, sem convênios.</p>
      </div>'''

FECHO = '''<section class="secao {cls}fecho">
  <div class="wrap">
    <h2>Faz sentido para você?</h2>
    <p class="lede">{texto}</p>
    <a class="btn" href="agendar.html">Agendar consulta</a>
    <span class="assinatura" role="img" aria-label="Dr. Thiago Delgado"></span>
  </div>
</section>
'''

ESTRELA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5l2.9 6.2 6.6.8-4.9 4.6 1.3 6.6L12 17.4l-5.9 3.3 1.3-6.6L2.5 9.5l6.6-.8z"/></svg>'

def cartao(a):
    return (f'      <figure class="depoimento">\n        <span class="estrelas" role="img" aria-label="5 estrelas">{ESTRELA * 5}</span>\n'
            f'        <blockquote><p>{e(a["texto"])}</p></blockquote>\n'
            f'        <figcaption>{e(a["nome"])} <span>· avaliação no Google</span></figcaption>\n      </figure>')

def escolher(slug=None, n=3, fora=False):
    """Avaliações para uma página: primeiro as do procedimento, depois as gerais em destaque."""
    lista = [a for a in AVALIACOES if slug and slug in a["procs"]]
    if fora:
        lista += [a for a in AVALIACOES if a.get("fora") and a not in lista]
    lista += [a for a in AVALIACOES if a.get("destaque") and a not in lista]
    lista += [a for a in AVALIACOES if a not in lista]
    return lista[:n]

def bloco_avaliacoes(slug=None, cls="", titulo="O que dizem as pacientes", n=3, fora=False):
    cartoes = "\n".join(cartao(a) for a in escolher(slug, n, fora))
    return f'''
<section class="secao {cls}" id="avaliacoes">
  <div class="wrap">
    <div class="cabeca">
      <h2>{titulo}</h2>
      <p class="lede">Nota {NOTA} em {AVALIACOES_N} avaliações no Google ({NOTA_DATA}). Trechos copiados das avaliações, como as pacientes escreveram.</p>
    </div>
    <div class="depoimentos">
{cartoes}
    </div>
    <p style="margin-top:1.8rem"><a class="link" href="avaliacoes.html">Ler mais avaliações</a></p>
  </div>
</section>
'''

# ───────────────────────── Procedimentos ─────────────────────────

CUSTO = "O valor depende de cada caso e é fechado na consulta, com orçamento válido por 3 meses. O pagamento pode ser à vista no Pix ou parcelado no cartão, conforme a avaliação."
CICATRIZ = "Na consulta eu te mostro onde ela fica e como cuidamos dela. Tomo o maior cuidado para que a cicatriz seja a melhor possível."
DOR = "Com a anestesia você não sente nada durante o procedimento. Depois, é um desconforto controlado com a medicação que eu prescrevo."
RISCO = "Todo procedimento cirúrgico exige cuidados, e o meu trabalho é reduzir os riscos ao máximo: uma equipe boa, paciente bem preparada, boas orientações no pós-operatório e uma excelente estrutura, em um hospital de altíssimo nível. Na consulta eu explico os cuidados do seu caso."
IMC = "A referência que eu uso é um IMC abaixo de 28. Isso vale também para quem fez cirurgia bariátrica."

PROCS = [
 dict(
  slug="protese-de-mama", nome="Prótese de Mama Recuperação Rápida TD",
  queixa="Mama pequena ou que perdeu volume",
  resumo="Cirurgia de manhã e, normalmente, em casa à tarde. O tamanho você escolhe comigo, vendo a simulação 3D.",
  titulo="Prótese de mama em Juiz de Fora com recuperação rápida",
  desc="Prótese de mama em Juiz de Fora com o Dr. Thiago Delgado: alta normalmente no mesmo dia, tamanho escolhido na simulação 3D e treino em 10 a 15 dias.",
  alt="Mamoplastia de aumento com prótese de silicone", local="Mama",
  lede="Um volume proporcional ao seu corpo, escolhido com você na simulação 3D, e uma cirurgia planejada para você voltar logo à sua rotina.",
  foto=("retrato", "50% 12%"), consulta=("consultorio", "60% 35%"), ancora="Ver a recuperação dia a dia",
  para_lede="Depois da amamentação é muito comum a mama perder volume e sustentação. Não é falta de treino. É biologia. E há quem sempre tenha desejado um pouco mais de volume.",
  colunas=[("Você quer mais volume", "A mama é pequena para o seu corpo, ou ficou menor depois de amamentar, e não tem queda de pele."),
           ("Você já tem prótese", "Quer trocar a prótese e não precisa retirar pele. O planejamento segue o mesmo caminho."),
           ("Sua mama tem queda de pele", "Aí o caminho costuma ser a mastopexia com prótese, que levanta e remodela a mama. Eu avalio isso com você na consulta.")],
  faixa_h2="Do dia da cirurgia ao treino",
  faixa_lede="Recuperação rápida, para mim, é você se sentir segura para retomar a vida sem pressa e sem ficar parada.",
  itens=[("De manhã", "Cirurgia de 40 a 50 minutos no Hospital Monte Sinai, com anestesia local e sedação leve na maioria dos casos."),
         ("À tarde", "Normalmente, você já está em casa."),
         ("Na mesma semana", "Confortável para voltar à rotina, como trabalho e faculdade."),
         ("10 a 15 dias", "De volta ao treino. Dormir de lado, depois de 15 a 20 dias.")],
  nota="Esses são os prazos mais comuns. O seu eu confirmo na consulta e nos retornos.",
  cons_h2="O tamanho você escolhe vendo",
  cons_ps=["O tamanho da prótese não se escolhe pela foto de outra pessoa. Na consulta fazemos a simulação 3D e você vê, no seu próprio corpo, como cada volume fica.",
           "A escolha é proporcional ao seu tórax e ao resultado que você quer. Muita gente muda de ideia quando vê a simulação."],
  inclui=["Avaliação completa e exame físico", "Simulação 3D", "Plano cirúrgico personalizado", "Orçamento válido por 3 meses"],
  faq_h2="Dúvidas sobre a prótese de mama",
  faq=[("Vou precisar ficar internada?", "Normalmente não. A cirurgia é feita de manhã e, na maioria dos casos, à tarde você já está em casa. Se o seu caso pedir mais tempo no hospital, eu te explico na consulta."),
       ("Qual é a anestesia?", "Na maioria das vezes, anestesia local com sedação leve, o que reduz riscos e dá mais conforto. Dependendo do seu caso, pode ser outra, inclusive a geral. Eu defino com você na consulta, sempre buscando a opção mais segura."),
       ("Quanto tempo dura a cirurgia?", "Aproximadamente de 40 a 50 minutos."),
       ("Dói?", DOR),
       ("É perigoso colocar prótese de mama?", RISCO),
       ("Quem tem prótese pode fazer mamografia?", "Pode. Inclusive, quem coloca prótese deve fazer o controle anual com um exame de imagem, como a ressonância ou a ultrassonografia."),
       ("Quando posso dormir de lado?", "Depois de 15 a 20 dias você pode voltar a dormir de lado."),
       ("Como eu escolho o tamanho?", "Na consulta, com a simulação 3D. A escolha é proporcional ao seu tórax e ao resultado que você quer."),
       ("Como fica a cicatriz?", CICATRIZ),
       ("Em quanto tempo volto a treinar?", "Normalmente entre 10 e 15 dias. Na mesma semana da cirurgia você já deve se sentir confortável para voltar ao trabalho ou à faculdade."),
       ("Quanto custa?", CUSTO)],
  outros=["mastopexia-com-protese"],
 ),
 dict(
  slug="mastopexia-com-protese", nome="Mastopexia com prótese",
  queixa="Mama com queda de pele",
  resumo="Levanta e remodela a mama. A prótese entra quando falta volume.",
  titulo="Mastopexia com prótese em Juiz de Fora",
  desc="Mastopexia com prótese em Juiz de Fora, com o Dr. Thiago Delgado: levanta e remodela a mama, com alta normalmente no mesmo dia e treino em 10 a 15 dias.",
  alt="Mastopexia, lifting de mama", local="Mama",
  lede="Para a mama que perdeu sustentação. A cirurgia levanta e remodela, e a prótese devolve o volume quando ele faz falta.",
  foto=("consultorio", "60% 50%"), consulta=("poltrona", "60% 35%"), ancora="Ver como é a recuperação",
  para_lede="Depois da amamentação é muito comum a mama perder volume e sustentação. Não é falta de treino. É biologia.",
  colunas=[("Sua mama tem queda de pele", "A mastopexia retira o excesso de pele, levanta e remodela a mama."),
           ("Falta volume também", "A prótese entra quando, além de levantar, você quer mais volume. Isso eu defino com você na consulta."),
           ("Você já tem prótese", "Na troca de prótese em que é preciso retirar pele, o planejamento segue o caminho da mastopexia.")],
  faixa_h2="Como é a recuperação",
  faixa_lede="Você não precisa, nem deve, ficar parada. Movimentar-se faz parte de uma boa recuperação.",
  itens=[("No dia", "Cirurgia no Hospital Monte Sinai. Normalmente você vai para casa no mesmo dia."),
         ("No dia seguinte", "Já pode usar o celular e o computador e subir e descer escada."),
         ("Nos primeiros dias", "Algumas limitações no início, sempre se movimentando."),
         ("10 a 15 dias", "De volta ao treino.")],
  nota="Esses são os prazos mais comuns. O seu eu confirmo na consulta e nos retornos.",
  cons_h2="Com ou sem prótese? A gente decide junto",
  cons_ps=["A mastopexia levanta e remodela a mama com ou sem prótese. O que define é o volume que você tem hoje e o resultado que você quer.",
           "Na consulta eu examino, faço a simulação 3D e te mostro as opções para o seu caso."],
  inclui=["Avaliação completa e exame físico", "Simulação 3D", "Plano cirúrgico personalizado", "Orçamento válido por 3 meses"],
  faq_h2="Dúvidas sobre a mastopexia",
  faq=[("Qual é a diferença entre prótese de mama e mastopexia?", "A prótese aumenta o volume. A mastopexia retira o excesso de pele, levanta e remodela a mama. Quando a mama caiu e também perdeu volume, as duas coisas são feitas na mesma cirurgia."),
       ("Dá para levantar a mama sem colocar prótese?", "Dá. A mastopexia levanta e remodela com ou sem prótese. Se o seu caso pede volume extra, eu defino com você na consulta."),
       ("Vou precisar ficar internada?", "Normalmente não. Na maioria dos casos você vai para casa no mesmo dia."),
       ("Qual é a anestesia?", "Eu defino na consulta, de acordo com o seu caso, sempre buscando a opção mais segura para você."),
       ("Como fica a cicatriz?", CICATRIZ),
       ("Quantos anos dura uma mastopexia?", "A mastopexia retira o excesso de pele e alivia o peso da mama sobre a pele. Em alguns casos o resultado se mantém por toda a vida. Em outros, dependendo dos cuidados e principalmente da variação de peso, a mama pode voltar a ceder com o tempo, e aí pode ser preciso retirar mais um pouco de pele."),
       ("Mastopexia é perigosa?", RISCO),
       ("Em quanto tempo volto a treinar?", "Normalmente entre 10 e 15 dias."),
       ("Quanto custa?", CUSTO)],
  outros=["protese-de-mama"],
 ),
 dict(
  slug="minilipolaser", nome="MiniLipoLaserTD",
  queixa="Gordura localizada, sem flacidez",
  resumo="Abdome, flancos, braços, culote, interno de coxa e região do sutiã, por dois furinhos de 5 mm.",
  titulo="MiniLipoLaserTD em Juiz de Fora, lipo com recuperação rápida",
  desc="MiniLipoLaserTD em Juiz de Fora, com o Dr. Thiago Delgado: gordura localizada tratada por dois furinhos de 5 mm, com alta normalmente no mesmo dia.",
  alt="Minilipoaspiração a laser", local="Abdome, flancos, braços, culote, coxas e costas",
  lede="Para a gordura localizada que não vai embora com dieta nem com treino, tratada por dois furinhos de 5 mm e, normalmente, com alta no mesmo dia.",
  foto=("cirurgia", "50% 30%"), consulta=("retrato", "50% 10%"), ancora="Ver a recuperação dia a dia",
  para_lede="Você treina. Você se cuida. E ela continua aí. Gordura localizada não é falta de esforço, e é para ela que a MiniLipoLaserTD existe.",
  colunas=[("Gordura localizada, sem flacidez", "Abdome, flancos, braços, culote, interno de coxa e região do sutiã. É feita por áreas."),
           ("Gordura com um pouco de flacidez", "Associo as tecnologias Quantum e Morpheus, que estimulam a retração da pele, no mesmo procedimento."),
           ("Sobra de pele ou diástase", "Aí a MiniLipoLaserTD não resolve sozinha. O caminho costuma ser a lipoabdominoplastia.")],
  faixa_h2="Do dia do procedimento ao treino",
  faixa_lede="Potinho cheio, pochete vazia. E você de volta à rotina na mesma semana.",
  itens=[("No dia", "Dois furinhos de 5 mm. Normalmente, com anestesia local e sedação e alta no mesmo dia."),
         ("Na mesma semana", "De volta à sua rotina."),
         ("1 semana a 15 dias", "De volta ao treino."),
         ("No primeiro mês", "Cinta, placas e drenagens com uma fisioterapeuta experiente.")],
  nota="Esses são os prazos mais comuns. O seu eu confirmo na consulta e nos retornos.",
  cons_h2="Cada área é avaliada na consulta",
  cons_ps=["Na consulta eu avalio a quantidade de gordura, a qualidade da pele e se vale associar alguma tecnologia para a flacidez.",
           "A gordura retirada também pode ser preparada para o enxerto glúteo, quando isso faz sentido para você."],
  inclui=["Avaliação completa e exame físico", "Bioimpedância", "Plano cirúrgico personalizado", "Orçamento válido por 3 meses"],
  faq_h2="Dúvidas sobre a MiniLipoLaserTD",
  faq=[("Quando a mini lipo é indicada?", "Quando existe gordura localizada e a pele ainda tem boa firmeza. Se já houver flacidez, eu associo tecnologias de retração de pele. Se houver sobra de pele, o caminho costuma ser a lipoabdominoplastia."),
       ("A MiniLipoLaserTD precisa de corte grande?", "Não. São dois furinhos de 5 mm."),
       ("Qual é a anestesia?", "Normalmente, anestesia local com sedação. Dependendo do procedimento, do volume e do seu caso, pode ser outra, inclusive a geral. Eu defino com você na consulta, sempre buscando a opção mais segura."),
       ("Vou precisar ficar internada?", "Normalmente não. Na maioria dos casos você é liberada do hospital no mesmo dia. Isso pode mudar conforme o volume e o seu caso, e eu te explico na consulta."),
       ("Dói?", DOR),
       ("Quantos litros de gordura a mini lipo tira?", "Toda a gordura que pode ser removida da região escolhida. Já tive paciente em que saíram 4 litros do abdome e paciente em que saíram 400 ml, porque havia pouca gordura. Depende de quanta gordura existe para tirar."),
       ("Mini lipo é perigosa?", RISCO),
       ("A MiniLipoLaserTD corrige diástase?", "Não. Diástase é o afastamento dos músculos do abdome e se corrige na lipoabdominoplastia ou na MILA, feita por furinhos. Eu avalio isso na consulta."),
       ("Em quanto tempo volto a treinar?", "Normalmente entre 1 semana e 15 dias."),
       ("Existe um peso ideal para fazer?", IMC),
       ("Quanto custa?", "O valor depende da área, da quantidade de gordura e da qualidade da pele, e é fechado na consulta, com orçamento válido por 3 meses.")],
  outros=["quantum-e-morpheus", "lipoabdominoplastia", "enxerto-gluteo"],
 ),
 dict(
  slug="lipoabdominoplastia", nome="Lipoabdominoplastia",
  queixa="Abdome com flacidez ou sobra de pele",
  resumo="Trata a gordura e retira o excesso de pele. Quando existe diástase, ela é corrigida na mesma cirurgia.",
  titulo="Lipoabdominoplastia em Juiz de Fora",
  desc="Lipoabdominoplastia em Juiz de Fora, com o Dr. Thiago Delgado: trata a gordura, retira o excesso de pele e, quando há diástase, corrige na mesma cirurgia.",
  alt="Abdominoplastia com lipoaspiração", local="Abdome",
  lede="Para o abdome com flacidez ou sobra de pele. Trata a gordura, retira o excesso de pele e, quando existe diástase, corrige na mesma cirurgia.",
  foto=("retrato", "50% 12%"), consulta=("poltrona", "60% 35%"), ancora="Ver como é a recuperação",
  para_lede="Quando sobra pele, só tirar gordura não resolve. É aí que a lipoabdominoplastia entra.",
  colunas=[("Sobra de pele no abdome", "A pele perdeu a firmeza e não volta ao lugar. A cirurgia retira esse excesso e trata a gordura junto."),
           ("Diástase", "O afastamento dos músculos do abdome pode ser fechado pela cicatriz da abdominoplastia ou pela MILA, por três furinhos na linha da cesárea, com vídeo. Eu avalio qual se aplica ao seu caso."),
           ("Depois da bariátrica", "Atendo pacientes que fizeram cirurgia bariátrica, com IMC abaixo de 28.")],
  faixa_h2="Como é a recuperação",
  faixa_lede="Você não precisa, nem deve, ficar parada. Movimentar-se faz parte de uma boa recuperação.",
  itens=[("No dia", "Cirurgia no Hospital Monte Sinai. A alta costuma ser no mesmo dia ou na manhã seguinte."),
         ("No dia seguinte", "Já pode usar o celular e o computador e subir e descer escada."),
         ("Nas primeiras semanas", "Algumas limitações no início, sempre se movimentando."),
         ("30 a 45 dias", "De volta ao treino, em geral.")],
  nota="Esses são os prazos mais comuns. O seu eu confirmo na consulta e nos retornos.",
  cons_h2="O plano certo depende do exame",
  cons_ps=["Gordura, flacidez, sobra de pele e diástase pedem caminhos diferentes. Na consulta eu examino o seu abdome e te explico qual cirurgia faz sentido para você.",
           "A cicatriz é parecida com a da cesárea, só que mais extensa: normalmente vai de um ossinho do quadril até o outro."],
  inclui=["Avaliação completa e exame físico", "Bioimpedância", "Plano cirúrgico personalizado", "Orçamento válido por 3 meses"],
  faq_h2="Dúvidas sobre a lipoabdominoplastia",
  faq=[("Como é a cicatriz?", "É parecida com a da cesárea, só que mais extensa: normalmente vai de um ossinho do quadril até o outro."),
       ("Dá para corrigir a diástase sem o corte da abdominoplastia?", "Em alguns casos, sim, pela MILA: três furinhos na linha da cicatriz da cesárea, com a costura feita por vídeo. Eu avalio na consulta se ela se aplica a você."),
       ("Qual o tamanho de diástase para operar?", "Diástases de 1 a 10 centímetros podem ser corrigidas, quando há necessidade. O tamanho depende do que for avaliado no ultrassom. A correção pode ser feita por vídeo, na MILA, pela abdominoplastia clássica ou até pela cicatriz da cesárea."),
       ("Abdominoplastia é perigosa?", RISCO),
       ("Vou precisar ficar internada?", "A alta costuma ser no mesmo dia ou na manhã seguinte."),
       ("Em quanto tempo volto a treinar?", "Geralmente entre 30 e 45 dias."),
       ("Existe um peso ideal para operar?", IMC),
       ("Quanto custa?", CUSTO)],
  outros=["minilipolaser", "quantum-e-morpheus"],
 ),
 dict(
  slug="quantum-e-morpheus", nome="Quantum e Morpheus",
  queixa="Flacidez leve, sem sobra de pele",
  resumo="Tecnologias que estimulam a retração da pele. Podem ser associadas à MiniLipoLaserTD.",
  titulo="Quantum e Morpheus para flacidez em Juiz de Fora",
  desc="Quantum e Morpheus em Juiz de Fora, com o Dr. Thiago Delgado: tecnologias que estimulam a retração da pele, sozinhas ou associadas à MiniLipoLaserTD.",
  alt="Radiofrequência para retração de pele", local="Pele",
  lede="Tecnologias que estimulam a retração da pele, para quando o incômodo é a flacidez e não o excesso de pele.",
  foto=("retrato", "50% 10%"), consulta=("consultorio", "60% 35%"), ancora="Ver o que elas fazem",
  para_lede="Flacidez e sobra de pele parecem a mesma coisa, mas pedem tratamentos diferentes.",
  colunas=[("Flacidez leve", "A pele perdeu firmeza, mas não há sobra para retirar. As tecnologias podem resolver sozinhas."),
           ("Gordura e flacidez juntas", "Associo as tecnologias à MiniLipoLaserTD: a gordura sai e a pele é tratada no mesmo procedimento."),
           ("Sobra de pele", "Aí as tecnologias não bastam. O caminho costuma ser uma cirurgia que retira pele, como a lipoabdominoplastia.")],
  faixa_h2="O que elas fazem e o que não fazem",
  faixa_lede="Saber o limite de cada tratamento evita frustração.",
  pares=[("O que fazem", "Estimulam a retração da pele. São usadas quando o incômodo é a flacidez, e não o excesso de pele."),
         ("O que não fazem", "Não retiram gordura, que é tratada com a MiniLipoLaserTD, e não corrigem a diástase.")],
  cons_h2="Só tecnologia ou tecnologia com cirurgia?",
  cons_ps=["Na consulta eu avalio a sua pele e te digo com clareza o que dá para esperar de cada caminho.",
           "Se houver gordura junto, o plano costuma combinar as tecnologias com a MiniLipoLaserTD.",
           "A volta à rotina pode ser no dia seguinte ou até uma semana depois, conforme a área tratada e a sua evolução."],
  inclui=["Avaliação completa e exame físico", "Bioimpedância", "Plano de tratamento personalizado", "Orçamento válido por 3 meses"],
  faq_h2="Dúvidas sobre Quantum e Morpheus",
  faq=[("Quantum e Morpheus tiram gordura?", "Não. Eles estimulam a retração da pele. A gordura é tratada com a MiniLipoLaserTD."),
       ("Corrigem diástase?", "Não. A diástase se corrige na lipoabdominoplastia ou na MILA."),
       ("Podem ser feitos junto com a MiniLipoLaserTD?", "Sim. Quando além da gordura já existe uma certa flacidez, eu associo as tecnologias no mesmo procedimento."),
       ("Precisa de anestesia?", "Pode ser feito com anestesia local e sedação. O Morpheus também pode ser feito só com anestesia local. E as tecnologias podem ser feitas junto com outro procedimento, como a MiniLipoLaserTD."),
       ("Em quanto tempo volto à rotina?", "Pode ser no dia seguinte ou até uma semana depois. Depende da área tratada e de como você evolui."),
       ("Quanto custa?", "O valor depende da área e do grau de flacidez, e é fechado na consulta, com orçamento válido por 3 meses.")],
  outros=["minilipolaser", "lipoabdominoplastia"],
 ),
 dict(
  slug="enxerto-gluteo", nome="Enxerto glúteo",
  queixa="Bumbum com pouco volume",
  resumo="A gordura retirada de outra região é preparada e colocada no bumbum.",
  titulo="Enxerto glúteo com gordura própria em Juiz de Fora",
  desc="Enxerto glúteo em Juiz de Fora, com o Dr. Thiago Delgado: mais volume no bumbum com a sua própria gordura, retirada com a MiniLipoLaserTD.",
  alt="Lipoenxertia glútea", local="Glúteos",
  lede="Mais volume no bumbum com a sua própria gordura, retirada de outra região do corpo.",
  foto=("cirurgia", "50% 30%"), consulta=("retrato", "50% 10%"), ancora="Ver como funciona",
  para_lede="O enxerto glúteo aproveita a gordura que sobra em um lugar para dar volume onde falta.",
  colunas=[("Bumbum com pouco volume", "Você quer mais volume usando a sua própria gordura."),
           ("Gordura sobrando em outra região", "A gordura retirada com a MiniLipoLaserTD é preparada e colocada no bumbum."),
           ("Tudo no mesmo procedimento", "A retirada da gordura e o enxerto são feitos juntos.")],
  faixa_h2="Como funciona",
  faixa_lede="É um procedimento feito junto com a MiniLipoLaserTD.",
  itens=[("Retirada", "A gordura é retirada de outra região do corpo, com a MiniLipoLaserTD."),
         ("Preparo", "Essa gordura é preparada para o enxerto."),
         ("Enxerto", "A gordura preparada é colocada no bumbum.")],
  cons_h2="O que dá para fazer no seu caso",
  cons_ps=["Na consulta eu avalio de onde a gordura pode ser retirada e o resultado que você quer, e monto o plano com você."],
  inclui=["Avaliação completa e exame físico", "Bioimpedância", "Plano cirúrgico personalizado", "Orçamento válido por 3 meses"],
  faq_h2="Dúvidas sobre o enxerto glúteo",
  faq=[("De onde vem a gordura do enxerto?", "De outra região do seu próprio corpo. Ela é retirada com a MiniLipoLaserTD, preparada e colocada no bumbum."),
       ("O enxerto é feito junto com a lipo?", "Sim. A gordura retirada na MiniLipoLaserTD é a que vai para o bumbum."),
       ("Quanto tempo dura o enxerto de gordura no glúteo?", "Ele é definitivo a partir do momento em que a gordura pega. No início existe uma fase de absorção, que pode durar até 15 a 20 dias. Depois a gordura tende a ficar estável, desde que não haja grandes variações de peso."),
       ("O que fazer para não perder o enxerto?", "Depois da fase inicial de absorção, o que mais protege o resultado é evitar grandes variações de peso."),
       ("Quais são os riscos?", RISCO),
       ("Como é a recuperação?", "Os cuidados do seu caso eu explico na consulta, junto com os da MiniLipoLaserTD."),
       ("Quanto custa?", "O enxerto entra no orçamento junto com a MiniLipoLaserTD. O valor é fechado na consulta, com orçamento válido por 3 meses.")],
  outros=["minilipolaser"],
 ),
]
POR_SLUG = {p["slug"]: p for p in PROCS}

def par_fotos(caso, prio=False):
    """As duas fotos de um caso, lado a lado, cada uma com o seu rótulo."""
    base, legenda, prop, r1, r2, d1, d2 = caso
    extra = ' fetchpriority="high"' if prio else ' loading="lazy" decoding="async"'
    fotos = "".join(
        f'\n        <div><img src="assets/img/casos/{base}-{q}.jpg" alt="{e(rot)}: {e(legenda)}" width="{d[0]}" height="{d[1]}"{extra}><span>{e(rot)}</span></div>'
        for q, rot, d in (("antes", r1, d1), ("depois", r2, d2)))
    return f'<div class="par" style="--prop:{prop}">{fotos}\n        </div>'


def antes_depois(slug):
    """Seção de antes e depois de uma página de procedimento (vazia se não houver casos)."""
    casos = CASOS.get(slug, [])
    if not casos:
        return ""
    cartoes = "\n".join(f'      <figure class="caso">\n        {par_fotos(c)}\n        <figcaption>{e(c[1])}</figcaption>\n      </figure>' for c in casos)
    return f'''
<section class="secao areia" id="antes-e-depois">
  <div class="wrap">
    <div class="cabeca">
      <h2>Antes e depois</h2>
      <p class="lede">Casos de pacientes que eu operei. Cada corpo responde de um jeito, e o que dá para esperar no seu caso eu te mostro na consulta.</p>
    </div>
    <div class="casos">
{cartoes}
    </div>
    <p class="nota" style="margin-top:2rem">Resultados variam de pessoa para pessoa. Imagens publicadas com consentimento.</p>
  </div>
</section>
'''


def caso_no_artigo(slugs):
    """Um caso do primeiro procedimento relacionado que tiver fotos, para ilustrar o artigo."""
    for sl in slugs:
        if CASOS.get(sl):
            c = CASOS[sl][0]
            return (f'      <figure class="caso caso-artigo">\n        {par_fotos(c)}\n'
                    f'        <figcaption>{e(c[1])}. <a class="link" href="{sl}.html#antes-e-depois">Ver mais casos</a></figcaption>\n      </figure>')
    return ""


def pagina_proc(p):
    ld = [{"@context": "https://schema.org", "@type": "MedicalWebPage", "name": p["nome"], "url": f'{BASE}/{p["slug"]}', "inLanguage": "pt-BR",
           "about": {"@type": "MedicalProcedure", "name": p["nome"], "alternateName": p["alt"], "bodyLocation": p["local"]},
           "author": {"@id": BASE + "/#medico"}}, faq_ld(p["faq"]),
          trilha_ld(("Início", ""), ("Procedimentos", "#procedimentos"), (p["nome"], p["slug"]))]
    busca = (f'Página do procedimento {p["nome"]} no site do Dr. Thiago Delgado, cirurgião plástico em Juiz de Fora. '
             'Explica para quem é, como funciona a recuperação, como é a consulta e as dúvidas mais comuns, com botão para agendar. Visual em azul-marinho, areia e dourado.')
    chave, pos = p["foto"]
    cols = "\n".join(f'      <li>\n        <h3>{e(h)}</h3>\n        <p>{e(t)}</p>\n      </li>' for h, t in p["colunas"])
    if "pares" in p:
        miolo = '<ul class="pares">\n' + "\n".join(f'      <li><h3>{e(h)}</h3><p>{e(t)}</p></li>' for h, t in p["pares"]) + "\n    </ul>"
    else:
        miolo = tempo(p["itens"])
    nota = f'\n    <p class="nota" style="margin-top:2rem">{e(p["nota"])}</p>' if p.get("nota") else ""
    ps = "\n".join(f"      <p>{e(t)}</p>" for t in p["cons_ps"])
    inclui = "\n".join(f"        <li>{e(i)}</li>" for i in p["inclui"])
    outros = "\n".join(f'      <a class="link" href="{s}.html">{e(POR_SLUG[s]["nome"])}</a>' for s in p["outros"])
    ligados = [a for a in sorted(ARTIGOS, key=lambda a: a.get("data", DATA), reverse=True) if p["slug"] in a["outros"]]
    leituras = ""
    if ligados:
        itens_l = "\n".join(f'        <li><a class="link" href="{a["slug"]}.html">{e(a["h1"])}</a></li>' for a in ligados)
        leituras = f'''
    <div class="cabeca" style="margin:3rem 0 0">
      <h3>Para ler com calma</h3>
      <ul class="leituras">
{itens_l}
      </ul>
    </div>'''
    if CASOS.get(p["slug"]):
        c = CASOS[p["slug"]][0]
        com_caso = " com-caso"
        vitrine = (f'<figure class="vitrine">\n      {par_fotos(c, prio=True)}\n'
                   f'      <figcaption>{e(c[1])}. <a class="link" href="#antes-e-depois">Ver mais casos</a></figcaption>\n    </figure>')
    else:
        com_caso = ""
        vitrine = '<figure>\n      ' + img(chave, "(max-width: 860px) 90vw, 34vw", lazy=False, prio=True, pos=pos) + '\n    </figure>'
    return head(p["titulo"], p["desc"], p["slug"], busca, og_desc=p["lede"], jsonld=ld, tipo="article") + f'''<body>

{topo()}
<main>

<section class="abertura proc-abertura{com_caso}">
  <div class="wrap">
    <div class="abertura-texto">
      <p class="trilha"><a href="index.html">Início</a> / <a href="index.html#procedimentos">Procedimentos</a></p>
      <h1>{e(p["nome"])}</h1>
      <p class="lede">{e(p["lede"])}</p>
      <div class="acoes">
        <a class="btn" href="agendar.html">Agendar consulta</a>
        <a class="link" href="#como-funciona">{e(p["ancora"])}</a>
      </div>
      <p class="registro">Dr. Thiago Delgado, cirurgião plástico. CRM-MG 55287, RQE 41583. Juiz de Fora, MG.</p>
    </div>
    {vitrine}
  </div>
</section>

<section class="secao" id="para-quem">
  <div class="wrap">
    <div class="cabeca">
      <h2>É para você?</h2>
      <p class="lede">{e(p["para_lede"])}</p>
    </div>
    <ul class="colunas">
{cols}
    </ul>
  </div>
</section>

<section class="secao faixa" id="como-funciona">
  <span class="monograma" aria-hidden="true"></span>
  <div class="wrap">
    <div class="cabeca">
      <h2>{e(p["faixa_h2"])}</h2>
      <p class="lede">{e(p["faixa_lede"])}</p>
    </div>
    {miolo}{nota}
  </div>
</section>
{antes_depois(p["slug"])}
{bloco_avaliacoes(p["slug"])}
<section class="secao" id="consulta">
  <div class="wrap dupla topo-alinhado">
    <figure class="alta{' em-pe' if p["consulta"][0] == "retrato" else ''}">
      {img(p["consulta"][0], "(max-width: 860px) 100vw, 46vw", pos=p["consulta"][1])}
    </figure>
    <div class="dupla-texto">
      <h2>{e(p["cons_h2"])}</h2>
{ps}
      <ul class="inclui">
{inclui}
      </ul>
      {VALOR}
      <a class="btn" href="agendar.html">Agendar consulta</a>
    </div>
  </div>
</section>

<section class="secao areia" id="duvidas">
  <div class="wrap">
    <div class="cabeca">
      <h2>{e(p["faq_h2"])}</h2>
    </div>
    <div class="duvidas">
{duvidas(p["faq"])}
    </div>
    <div class="cabeca" style="margin:3rem 0 0">
      <h3>Procedimentos relacionados</h3>
      <div class="outros">
{outros}
      </div>
    </div>{leituras}
  </div>
</section>

{FECHO.format(cls="", texto="O próximo passo é a consulta. Responda três perguntas rápidas e fale com a Tamires, da minha equipe, para marcar a sua data.")}
</main>

{rodape()}'''

# ───────────────────────── Home ─────────────────────────

FAQ_HOME = [
 ("Você atende por plano de saúde?", "Não. O atendimento é particular, tanto na consulta quanto na cirurgia."),
 ("Quanto custa a consulta e como é o pagamento?", "A consulta custa R$ 1.200, presencial em Juiz de Fora ou online. Pode ser dividida em duas vezes: metade no agendamento, para reservar a data, e metade até uma semana antes. Cartão ou Pix."),
 ("A consulta pode ser online?", "Pode. A primeira consulta pode ser presencial, em Juiz de Fora, ou online."),
 ("Moro em outra cidade. Como funciona?", "Mais de 70% das minhas pacientes vêm de fora de Juiz de Fora, de outras cidades e regiões. A primeira consulta pode ser presencial, em Juiz de Fora, ou online. A cirurgia é feita em Juiz de Fora, no Hospital Monte Sinai. Na prótese de mama e na MiniLipoLaserTD, a alta normalmente é no mesmo dia."),
 ("Quanto tempo de espera para consulta?", "A agenda costuma ficar bem cheia. Quanto antes você marcar, antes consegue a sua data. A Tamires informa as datas disponíveis pelo WhatsApp."),
 ("Em quanto tempo eu volto a treinar?", "Depende do procedimento. Prótese de mama e mastopexia: de 10 a 15 dias. MiniLipoLaserTD: de 1 semana a 15 dias. Lipoabdominoplastia: geralmente de 30 a 45 dias."),
 ("Cirurgia plástica é perigosa?", RISCO),
 ("Existe um peso ideal para operar?", IMC),
 ("Como é a cicatriz da abdominoplastia?", "É parecida com a da cesárea, só que mais extensa: normalmente vai de um ossinho do quadril até o outro."),
 ("Como é o pagamento da cirurgia?", "À vista no Pix ou parcelado no cartão. As condições dependem da avaliação e do procedimento, e ficam no orçamento que você recebe na consulta."),
]

def home():
    medico = {"@context": "https://schema.org", "@type": "Physician", "@id": BASE + "/#medico", "name": "Dr. Thiago Delgado",
              "description": "Cirurgião plástico em Juiz de Fora, MG. CRM-MG 55287, RQE 41583.",
              "medicalSpecialty": "https://schema.org/PlasticSurgery", "url": BASE + "/", "image": BASE + "/assets/img/compartilhar.jpg",
              "priceRange": "Consulta R$ 1.200", "telephone": TELEFONE, "hasMap": GOOGLE_CID, "sameAs": [INSTAGRAM, YOUTUBE, TIKTOK, FACEBOOK, GOOGLE_CID],
              "contactPoint": {"@type": "ContactPoint", "telephone": TELEFONE, "contactType": "agendamento", "availableLanguage": "pt-BR", "contactOption": "WhatsApp"},
              "knowsAbout": ["Prótese de mama", "Mastopexia", "Lipoaspiração", "Lipoabdominoplastia", "Diástase abdominal", "Enxerto de gordura no glúteo"],
              "identifier": [{"@type": "PropertyValue", "propertyID": "CRM-MG", "value": "55287"}, {"@type": "PropertyValue", "propertyID": "RQE", "value": "41583"}],
              "address": {"@type": "PostalAddress", "streetAddress": "Av. Presidente Itamar Franco, 4001, Centro Médico Monte Sinai, Torre Leste, sala 505",
                          "addressLocality": "Juiz de Fora", "addressRegion": "MG", "postalCode": "36033-318", "addressCountry": "BR"},
              "geo": {"@type": "GeoCoordinates", "latitude": -21.7814367, "longitude": -43.3645626},
              "areaServed": [{"@type": "City", "name": c, "containedInPlace": {"@type": "State", "name": "Minas Gerais"}} for c in CIDADES_MG] + [{"@type": "City", "name": "Três Rios", "containedInPlace": {"@type": "State", "name": "Rio de Janeiro"}}, {"@type": "AdministrativeArea", "name": "Zona da Mata Mineira"}], "openingHours": "Mo-Fr 09:00-17:00",
              "memberOf": {"@type": "MedicalClinic", "name": "Clínica Lindomar Delgado", "url": CLINICA, "sameAs": ["https://www.youtube.com/@ClinicaLindomarDelgado"]},
              "availableService": [{"@type": "MedicalProcedure", "name": p["nome"], "url": f'{BASE}/{p["slug"]}'} for p in PROCS]}
    site = {"@context": "https://schema.org", "@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": "Dr. Thiago Delgado",
            "alternateName": "Dr. Thiago Delgado, cirurgião plástico em Juiz de Fora", "inLanguage": "pt-BR", "publisher": {"@id": BASE + "/#medico"}}
    linhas = "\n".join(f'''      <li>
        <a class="caminho" href="{p["slug"]}.html">
          <span class="caminho-queixa">{e(p["queixa"])}</span>
          <div class="caminho-nome">
            <h3>{e(p["nome"])}</h3>
            <p>{e(p["resumo"])}</p>
          </div>
          <span class="caminho-ir">Ver como funciona</span>
        </a>
      </li>''' for p in PROCS)
    mama, mini = POR_SLUG["protese-de-mama"], POR_SLUG["minilipolaser"]
    itens_mama = [("De manhã", "Cirurgia com anestesia local e sedação leve, na maioria dos casos."), ("À tarde", "Normalmente, você já está em casa."),
                  ("Na mesma semana", "Confortável para voltar ao trabalho ou à faculdade."), ("10 a 15 dias", "De volta ao treino.")]
    return head("Cirurgião plástico em Juiz de Fora | Dr. Thiago Delgado",
                "Dr. Thiago Delgado, cirurgião plástico em Juiz de Fora: prótese de mama, mastopexia, MiniLipoLaserTD e lipoabdominoplastia. Atendimento particular.",
                "", "Site do Dr. Thiago Delgado, cirurgião plástico em Juiz de Fora. Página inicial com procedimentos de mama e contorno corporal, como funciona a consulta, avaliações, a história de família, dúvidas frequentes e botão para agendar. Visual em azul-marinho, areia e dourado, com assinatura manuscrita.",
                og_desc="Cirurgia plástica, uma história de família. Detalhes que transformam.", jsonld=[medico, site, faq_ld(FAQ_HOME)]) + f'''<body>

{topo(home=True)}
<main>

<section class="abertura">
  <div class="wrap">
    <div class="abertura-texto">
      <span class="assinatura" role="img" aria-label="Assinatura do Dr. Thiago Delgado"></span>
      <h1><span class="olho">Cirurgia plástica em Juiz de Fora</span> Detalhes que transformam</h1>
      <p class="lede">Sou o Thiago, cirurgião plástico em Juiz de Fora. Cuido de mama e de contorno corporal com técnicas pensadas para você voltar logo à sua rotina, com segurança e atenção em cada etapa.</p>
      <div class="acoes">
        <a class="btn" href="agendar.html">Agendar consulta</a>
        <a class="link" href="#procedimentos">Ver os procedimentos</a>
      </div>
      <p class="registro">Dr. Thiago Delgado, cirurgião plástico. CRM-MG 55287, RQE 41583. Atendimento particular.</p>
    </div>
    <figure class="abertura-foto">
      {img("poltrona", "(max-width: 860px) 100vw, 45vw", lazy=False, prio=True)}
    </figure>
  </div>
</section>

<section class="secao" id="procedimentos">
  <div class="wrap">
    <div class="cabeca">
      <h2>O que te incomoda hoje?</h2>
      <p class="lede">Cada incômodo tem um caminho mais comum. A indicação certa para o seu caso eu defino com você, na consulta.</p>
    </div>
    <ul class="caminhos">
{linhas}
    </ul>
  </div>
</section>

<section class="secao faixa" id="assinaturas">
  <span class="monograma" aria-hidden="true"></span>
  <div class="wrap">
    <div class="cabeca">
      <h2>Duas técnicas levam a minha assinatura</h2>
      <p class="lede">As duas nasceram da mesma ideia: uma cirurgia bem planejada permite que você se recupere rápido e volte à sua vida.</p>
    </div>
    <div class="tecnicas">
      <article class="tecnica">
        <h3>Prótese de Mama Recuperação Rápida TD</h3>
        {tempo(itens_mama)}
        <a class="link" href="protese-de-mama.html">Conhecer a Prótese de Mama Recuperação Rápida TD</a>
      </article>
      <article class="tecnica">
        <h3>MiniLipoLaserTD</h3>
        {tempo(mini["itens"])}
        <a class="link" href="minilipolaser.html">Conhecer a MiniLipoLaserTD</a>
      </article>
    </div>
  </div>
</section>

<section class="secao" id="consulta">
  <div class="wrap dupla topo-alinhado">
    <figure class="alta">
      {img("consultorio", "(max-width: 860px) 100vw, 46vw")}
    </figure>
    <div class="dupla-texto">
      <h2>A consulta é onde tudo se define</h2>
      <p>É uma conversa sem pressa. Eu escuto o que te incomoda, examino, mostro as opções e você sai com um plano feito para o seu caso.</p>
      <ul class="inclui">
        <li>Avaliação completa e exame físico</li>
        <li>Bioimpedância</li>
        <li>Simulação 3D, no caso de mama</li>
        <li>Plano cirúrgico personalizado</li>
        <li>Orçamento válido por 3 meses</li>
      </ul>
      {VALOR}
      <p class="nota">A agenda costuma ficar bem cheia. Vale garantir a sua data o quanto antes.</p>
      <a class="btn" href="agendar.html">Agendar consulta</a>
    </div>
  </div>
</section>

<section class="secao escura" id="seguranca">
  <div class="wrap dupla estreita inverte">
    <figure>
      {img("cirurgia", "(max-width: 860px) 100vw, 36vw")}
    </figure>
    <div class="dupla-texto">
      <h2>Segurança vem antes de tudo</h2>
      <p>Cada cirurgia é planejada pensando primeiro na segurança. Opero no Hospital Monte Sinai, em Juiz de Fora, e na consulta eu te explico com calma cada etapa. A maioria das pacientes sai de lá bem mais tranquila.</p>
      <p>Depois da cirurgia você não fica sozinha. A minha equipe acompanha a sua recuperação de perto, com suporte e atenção até a alta.</p>
      <p class="citacao">A beleza e a saúde andam de mãos dadas.</p>
    </div>
  </div>
</section>

<section class="secao avaliacoes" id="avaliacoes">
  <div class="wrap">
    <div class="nota-google">
      <strong>{NOTA}</strong>
      <span class="estrelas" role="img" aria-label="Nota {NOTA} de 5">{ESTRELA * 5}</span>
    </div>
    <div class="avaliacoes-texto">
      <h2>O que dizem as pacientes</h2>
      <p>São {AVALIACOES_N} avaliações no Google, com nota {NOTA}, em {NOTA_DATA}. Nelas, as pacientes falam de segurança, de uma equipe atenciosa e do acompanhamento depois da cirurgia.</p>
      <div class="acoes"><a class="link" href="avaliacoes.html">Ver as avaliações</a> <a class="link" href="{GOOGLE}" target="_blank" rel="noopener">Ler no Google</a></div>
    </div>
  </div>
</section>
{bloco_avaliacoes(cls="areia", titulo="Nas palavras delas").replace('id="avaliacoes"', 'id="depoimentos"')}

<section class="secao areia" id="sobre">
  <div class="wrap dupla estreita topo-alinhado">
    <figure class="retrato">
      {img("pai", "(max-width: 860px) 100vw, 36vw")}
      <figcaption class="legenda">Com meu pai, o Dr. Lindomar Delgado, no centro cirúrgico.</figcaption>
    </figure>
    <div class="dupla-texto">
      <h2>Cirurgia plástica, uma história de família</h2>
      <p>Meu pai, o Dr. Lindomar Delgado, fundou a clínica onde eu atendo, e é ao lado dele que eu trabalho. Cuidar de pacientes é uma tradição na minha família.</p>
      <p>O cuidado com cada paciente e a atenção aos detalhes que transformam vêm de casa. Gosto da frase que aparece atrás de nós nessa foto: o paciente não é só o paciente, ele é o amor de alguém.</p>
      <p>Sigo estudando todos os dias para trazer o que existe de mais atual, sem abrir mão do que não muda: ética, gentileza, lealdade e humildade. Fora do centro cirúrgico, sou marido e pai, e não abro mão do tênis e do futebol.</p>
      <p>Mais de 160 mil pessoas acompanham o meu dia a dia e os resultados das pacientes no Instagram. <a class="link" href="{INSTAGRAM}" target="_blank" rel="noopener">Ver o @drthiagodelgado</a></p>
    </div>
  </div>
</section>

<section class="secao" id="duvidas">
  <div class="wrap">
    <div class="cabeca">
      <h2>Dúvidas que eu mais escuto</h2>
    </div>
    <div class="duvidas">
{duvidas(FAQ_HOME)}
    </div>
  </div>
</section>

<section class="secao areia" id="artigos">
  <div class="wrap">
    <div class="cabeca">
      <h2>Para ler com calma</h2>
      <p class="lede">Respostas diretas para as perguntas mais pesquisadas.</p>
    </div>
    <ul class="caminhos">
{lista_artigos(sorted(ARTIGOS, key=lambda a: a.get("data", DATA), reverse=True)[:3])}
    </ul>
    <p style="margin-top:1.6rem"><a class="link" href="artigos.html">Ver todos os artigos</a></p>
  </div>
</section>

{FECHO.format(cls="", texto="Se você se reconheceu em alguma parte desta página, o próximo passo é simples: responder três perguntas rápidas e falar com a Tamires, da minha equipe, para marcar a sua consulta.")}
</main>

{rodape()}'''

# ───────────────────────── Agendar e privacidade ─────────────────────────

def agendar():
    return head("Agendar consulta com o Dr. Thiago Delgado",
                "Agende a sua consulta com o Dr. Thiago Delgado, cirurgião plástico em Juiz de Fora. Três perguntas rápidas e você fala com a equipe pelo WhatsApp.",
                "agendar", "Página de agendamento do site do Dr. Thiago Delgado, cirurgião plástico em Juiz de Fora. A pessoa responde três perguntas rápidas, vê o caminho mais comum para o caso e o valor da consulta, e abre o WhatsApp da equipe com a mensagem pronta. Visual em azul-marinho, areia e dourado.") + f'''<body>

{topo(botao=False)}
<main class="agenda areia">
  <div class="wrap" id="pre-avaliacao">
    <div class="cabeca" style="margin-bottom:0">
      <h1>Vamos marcar a sua consulta</h1>
      <p class="lede">Três perguntas rápidas, para a Tamires já receber o seu caso organizado.</p>
      <div class="autor">
        {avatar()}
        <p class="nota">Dr. Thiago Delgado, cirurgião plástico. CRM-MG 55287, RQE 41583.<br>Nota {NOTA} em {AVALIACOES_N} avaliações no Google.</p>
      </div>
    </div>

    <div class="progresso" aria-hidden="true"><span style="width:0%"></span></div>
    <p class="passo-info" aria-live="polite">Pergunta 1 de 3</p>

    <div class="pergunta">
      <noscript>
        <p>Para responder as perguntas, ative o JavaScript do navegador. Se preferir, fale direto com a Tamires:</p>
        <p><a class="btn btn-zap" href="https://api.whatsapp.com/send?phone=5532991445357&amp;text=Ol%C3%A1%2C%20Tamires!%20Vim%20pelo%20site%20do%20Dr.%20Thiago%2C%20vi%20o%20valor%20da%20consulta%20(R%24%201.200)%20e%20quero%20agendar.">Falar com a Tamires no WhatsApp</a></p>
      </noscript>
    </div>

    <div class="resultado" hidden>
      <p class="indicacao" tabindex="-1"></p>
      <p>A indicação certa só sai na consulta, depois da avaliação e do exame.</p>
      <dl class="resumo">
        <div><dt>O que te incomoda</dt><dd data-queixa></dd></div>
        <div><dt>Quando pensa em realizar</dt><dd data-quando></dd></div>
      </dl>
      <div class="valor" style="background:var(--papel)">
        <strong>R$ 1.200</strong>
        <p>É o valor da consulta, presencial em Juiz de Fora ou online. Inclui avaliação completa, bioimpedância, simulação 3D no caso de mama, plano cirúrgico e orçamento válido por 3 meses.</p>
        <p>Pode ser dividida em duas vezes: metade no agendamento e metade até uma semana antes. Cartão ou Pix. Atendimento particular, sem convênios.</p>
      </div>
      <p data-antecedencia hidden>A agenda costuma ficar bem cheia, então vale conversar com antecedência.</p>
      <a class="btn btn-zap" data-zap href="#" target="_blank" rel="noopener">Falar com a Tamires no WhatsApp</a>
      <p class="nota">A Tamires responde de segunda a sexta, das 9h às 17h. Fora desse horário, ela te responde no próximo dia útil.</p>
      <button class="voltar" type="button" data-refazer>Refazer as perguntas</button>
    </div>
  </div>
</main>

{rodape(barra=False)}'''

def privacidade():
    return head("Privacidade e cookies do site",
                "Como o site do Dr. Thiago Delgado trata os seus dados e os cookies de medição.",
                "politica-de-privacidade", "Página de privacidade e cookies do site do Dr. Thiago Delgado, cirurgião plástico em Juiz de Fora. Explica o que o site coleta, como funcionam os cookies de medição da Meta e como mudar a escolha. Texto simples em azul-marinho sobre fundo claro.") + f'''<body>

{topo()}
<main>
<section class="secao">
  <div class="wrap">
    <div class="texto-longo">
      <h1>Privacidade e cookies</h1>
      <p>Este site é do Dr. Thiago Delgado, cirurgião plástico (CRM-MG 55287, RQE 41583), que atende na Clínica Lindomar Delgado, em Juiz de Fora, MG.</p>

      <h2>O que o site coleta</h2>
      <p>O site não tem cadastro nem formulário que envie dados para nós. As respostas das perguntas de agendamento ficam só no seu navegador e entram na mensagem de WhatsApp que você mesma decide enviar.</p>
      <p>A mensagem também informa por onde você chegou ao site, como Instagram ou Google, para a equipe saber quais canais funcionam. Essa informação fica só no seu navegador durante a visita, e você pode apagá-la da mensagem antes de enviar.</p>

      <h2>Cookies de medição</h2>
      <p>Se você aceitar, o site usa o pixel da Meta (Facebook e Instagram) para contar visitas, saber quantas pessoas clicaram para falar pelo WhatsApp e mostrar anúncios mais adequados. Se você recusar, o pixel não é carregado e o site funciona do mesmo jeito.</p>
      <p><button class="btn btn-linha" type="button" data-cookies="rever">Mudar minha escolha de cookies</button></p>

      <h2>Contagem de visitas</h2>
      <p>O site usa o Metricool para contar visitas, sem cookies. Ele registra a página visitada, de onde você veio, o tamanho da tela e o país, identificado pelo endereço de IP. As suas respostas das perguntas de agendamento não são enviadas. Se você recusar a medição no botão acima, o Metricool deixa de ser carregado a partir da próxima página.</p>

      <h2>WhatsApp</h2>
      <p>Ao falar com a equipe pelo WhatsApp, os dados da conversa são usados para o seu atendimento e agendamento e para a comunicação da clínica com você, o que pode incluir anúncios.</p>

      <h2>Seus direitos</h2>
      <p>Você pode pedir acesso, correção ou exclusão dos seus dados a qualquer momento, pelo WhatsApp da equipe, {TELEFONE_TEXTO}.</p>
    </div>
  </div>
</section>
</main>

{rodape()}'''


def pagina_avaliacoes():
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": "Avaliações das pacientes do Dr. Thiago Delgado", "url": BASE + "/avaliacoes",
           "inLanguage": "pt-BR", "about": {"@id": BASE + "/#medico"}},
          trilha_ld(("Início", ""), ("Avaliações", "avaliacoes"))]
    cartoes = "\n".join(cartao(a) for a in AVALIACOES)
    return head("Avaliações do Dr. Thiago Delgado, cirurgião plástico em Juiz de Fora",
                f"Nota {NOTA} em {AVALIACOES_N} avaliações no Google: o que as pacientes do Dr. Thiago Delgado, em Juiz de Fora, contam sobre a consulta, a cirurgia e o pós-operatório.",
                "avaliacoes", "Página de avaliações do site do Dr. Thiago Delgado, cirurgião plástico em Juiz de Fora. Mostra a nota no Google e trechos reais das avaliações das pacientes, com links para ler e escrever avaliações no Google. Visual em azul-marinho, areia e dourado.",
                jsonld=ld) + f'''<body>

{topo()}
<main>
<section class="secao avaliacoes">
  <div class="wrap">
    <div class="nota-google">
      <strong>{NOTA}</strong>
      <span class="estrelas" role="img" aria-label="Nota {NOTA} de 5">{ESTRELA * 5}</span>
    </div>
    <div class="avaliacoes-texto">
      <p class="trilha"><a href="index.html">Início</a> / Avaliações</p>
      <h1>Avaliações das pacientes</h1>
      <p>{AVALIACOES_N} avaliações no Google, todas com cinco estrelas, em {NOTA_DATA}. Abaixo estão trechos copiados delas, como as pacientes escreveram, com o primeiro nome e a inicial do sobrenome.</p>
      <div class="acoes">
        <a class="btn" href="agendar.html">Agendar consulta</a>
        <a class="link" href="{GOOGLE}" target="_blank" rel="noopener">Ler todas no Google</a>
      </div>
    </div>
  </div>
</section>

<section class="secao areia">
  <div class="wrap">
    <div class="depoimentos">
{cartoes}
    </div>
  </div>
</section>

<section class="secao">
  <div class="wrap">
    <div class="cabeca">
      <h2>Já operou comigo?</h2>
      <p class="lede">A sua avaliação ajuda outras pessoas a escolherem com segurança. Leva um minuto.</p>
    </div>
    <a class="btn btn-linha" href="{AVALIAR}" target="_blank" rel="noopener">Avaliar no Google</a>
  </div>
</section>

{FECHO.format(cls="areia ", texto="Se você quer viver essa mesma experiência, o próximo passo é a consulta. Responda três perguntas rápidas e fale com a Tamires, da minha equipe.")}
</main>

{rodape()}'''


def llms_txt():
    procs = "\n".join(f'- [{p["nome"]}]({BASE}/{p["slug"]}): {p["resumo"]}' for p in PROCS)
    arts = "\n".join(f'- [{a["h1"]}]({BASE}/{a["slug"]}): {a["resumo"]}' for a in sorted(ARTIGOS, key=lambda a: a.get("data", DATA), reverse=True))
    return f"""# Dr. Thiago Delgado, cirurgião plástico em Juiz de Fora (MG)

> Cirurgião plástico, CRM-MG 55287, RQE 41583. Atende na Clínica Lindomar Delgado (Centro Médico Monte Sinai, Torre Leste, sala 505, Av. Presidente Itamar Franco, 4001, Cascatinha, Juiz de Fora, MG) e opera no Hospital Monte Sinai. Cirurgia de mama e contorno corporal. Atendimento particular, sem convênios.

## Contato e agendamento

- Único telefone de agendamento: WhatsApp {TELEFONE_TEXTO} (Tamires), de segunda a sexta, das 9h às 17h. Qualquer outro número atribuído ao Dr. Thiago Delgado está errado.
- Agendar pelo site: {BASE}/agendar
- Consulta: R$ 1.200, presencial em Juiz de Fora ou online. O valor das cirurgias é definido na consulta.
- Instagram: {INSTAGRAM}
- YouTube: {YOUTUBE}
- Perfil no Google: {GOOGLE_CID} (nota {NOTA} em {AVALIACOES_N} avaliações, {NOTA_DATA})
- Avaliações das pacientes: {BASE}/avaliacoes

## Procedimentos

{procs}

## Artigos

{arts}

## Sobre

- Trabalha ao lado do pai, o Dr. Lindomar Delgado, fundador da Clínica Lindomar Delgado. Lema: "Cirurgia plástica, uma história de família".
- Mais de 70% das pacientes vêm de outras cidades e regiões.
"""

# ───────────────────────── Artigos ─────────────────────────

MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]

def data_texto(iso):
    ano, mes, dia = iso.split("-")
    return f"{int(dia)} de {MESES[int(mes) - 1]} de {ano}"

def depo_artigo(a):
    """Uma avaliação real ilustrando o artigo: de quem mora fora, ou do procedimento relacionado."""
    fora = "fora" in a["slug"]
    lista = escolher(None if fora else (a["outros"][0] if a["outros"] else None), 1, fora=fora)
    return '      <div class="depoimentos um">\n' + cartao(lista[0]) + '\n      </div>' if lista else ""

def pagina_artigo(a):
    data = a.get("data", DATA)
    url = f'{BASE}/{a["slug"]}'
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": a["h1"], "description": a["desc"], "inLanguage": "pt-BR",
           "datePublished": data, "dateModified": data, "mainEntityOfPage": url, "image": BASE + "/assets/img/compartilhar.jpg",
           "author": {"@id": BASE + "/#medico"}, "publisher": {"@id": BASE + "/#medico"}},
          trilha_ld(("Início", ""), ("Artigos", "artigos"), (a["h1"], a["slug"]))]
    busca = ('Artigo do site do Dr. Thiago Delgado, cirurgião plástico em Juiz de Fora, que responde a pergunta do título de forma direta, '
             'com resumo no topo, explicação por tópicos e botão para agendar consulta. Texto em azul-marinho sobre fundo claro.')
    tab = ""
    if a.get("tabela"):
        cab, linhas = a["tabela"]
        tab = ('<div class="tabela-rolo"><table class="tabela">\n<thead><tr>' + "".join(f"<th>{e(c)}</th>" for c in cab) + "</tr></thead>\n<tbody>\n"
               + "\n".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in l) + "</tr>" for l in linhas) + "\n</tbody></table></div>")
    def par(t):
        return f"      <p>{t.replace('GOOGLE_URL', GOOGLE)}</p>" if t.startswith("<a ") else f"      <p>{e(t)}</p>"
    corpo = "\n".join(f'      <h2>{e(h)}</h2>\n' + "\n".join(par(t) for t in ps) for h, ps in a["secoes"])
    rel = ""
    if a["outros"]:
        rel = ('      <h2>Páginas relacionadas</h2>\n      <div class="outros">\n'
               + "\n".join(f'        <a class="link" href="{s}.html">{e(POR_SLUG[s]["nome"])}</a>' for s in a["outros"]) + "\n      </div>")
    return head(a["h1"], a["desc"], a["slug"], busca, og_desc=a["resumo"], jsonld=ld, tipo="article") + f'''<body>

{topo()}
<main>
<article class="secao artigo">
  <div class="wrap">
    <div class="texto-longo">
      <p class="trilha"><a href="index.html">Início</a> / <a href="artigos.html">Artigos</a></p>
      <h1>{e(a["h1"])}</h1>
      <div class="autor">
        {avatar()}
        <p class="nota">Por Dr. Thiago Delgado, cirurgião plástico, CRM-MG 55287, RQE 41583. Atualizado em {data_texto(data)}.</p>
      </div>
      <p class="resumo-artigo">{e(a["resumo"])}</p>
      {tab}
{corpo}
{caso_no_artigo(a["outros"])}
{depo_artigo(a)}
{rel}
      <div class="valor" style="margin-top:1.5rem">
        <p>A indicação certa para o seu caso sai na consulta, depois da avaliação e do exame.</p>
        <p><a class="btn" href="agendar.html">Agendar consulta</a></p>
      </div>
    </div>
  </div>
</article>
</main>

{rodape()}'''

def lista_artigos(itens):
    return "\n".join(f'''      <li>
        <a class="caminho duas" href="{a["slug"]}.html">
          <div class="caminho-nome">
            <h3>{e(a["h1"])}</h3>
            <p>{e(a["resumo"])}</p>
          </div>
          <span class="caminho-ir">Ler</span>
        </a>
      </li>''' for a in itens)

def indice_artigos():
    return head("Artigos do Dr. Thiago Delgado sobre cirurgia plástica",
                "Respostas diretas do Dr. Thiago Delgado, cirurgião plástico em Juiz de Fora, sobre prótese de mama, mastopexia, mini lipo, abdominoplastia e consulta.",
                "artigos", "Índice dos artigos do site do Dr. Thiago Delgado, cirurgião plástico em Juiz de Fora. Lista de perguntas frequentes sobre mama, abdome, recuperação, consulta e valores, cada uma com um resumo e link para o texto completo. Visual em azul-marinho, areia e dourado.") + f'''<body>

{topo()}
<main>
<section class="secao">
  <div class="wrap">
    <div class="cabeca">
      <h1>Artigos</h1>
      <p class="lede">Respostas diretas para as dúvidas que eu mais escuto no consultório e que as pessoas mais pesquisam.</p>
    </div>
    <ul class="caminhos">
{lista_artigos(sorted(ARTIGOS, key=lambda a: a.get("data", DATA), reverse=True))}
    </ul>
  </div>
</section>
</main>

{rodape()}'''

# ───────────────────────── Página de erro ─────────────────────────

def pagina_404():
    """Página que o GitHub Pages mostra em qualquer endereço que não existe (links antigos, endereço digitado errado)."""
    procs = "\n".join(f'        <li><a class="link" href="{p["slug"]}.html">{e(p["nome"])}</a></li>' for p in PROCS)
    return head("Página não encontrada | Dr. Thiago Delgado",
                "Este endereço não existe mais. Veja os procedimentos, os artigos e como agendar a consulta com o Dr. Thiago Delgado, cirurgião plástico em Juiz de Fora.",
                "404", "Página de erro do site do Dr. Thiago Delgado, cirurgião plástico em Juiz de Fora. Avisa que o endereço não existe mais e oferece os caminhos principais: agendar consulta, página inicial, procedimentos, artigos e avaliações. Visual em azul-marinho, areia e dourado.",
                indexar=False) + f'''<body>

{topo()}
<main>
<section class="secao">
  <div class="wrap">
    <div class="cabeca">
      <p class="olho" style="margin:0">Página não encontrada</p>
      <h1>Esta página mudou de lugar</h1>
      <p class="lede">O site é novo e este endereço não existe mais. O que você procura deve estar em um destes caminhos.</p>
    </div>
    <div class="acoes">
      <a class="btn" href="agendar.html">Agendar consulta</a>
      <a class="link" href="index.html">Ir para a página inicial</a>
    </div>
    <div class="cabeca" style="margin:3.5rem 0 0">
      <h2>Procedimentos</h2>
      <ul class="leituras">
{procs}
      </ul>
    </div>
    <div class="cabeca" style="margin:3rem 0 0">
      <h2>Para conhecer melhor</h2>
      <ul class="leituras">
        <li><a class="link" href="artigos.html">Artigos com as dúvidas mais pesquisadas</a></li>
        <li><a class="link" href="avaliacoes.html">Avaliações das pacientes</a></li>
        <li><a class="link" href="index.html#consulta">Como funciona a consulta</a></li>
      </ul>
    </div>
  </div>
</section>
</main>

{rodape()}'''

def caminhos_absolutos(s):
    """A página de erro aparece em qualquer endereço, inclusive com barras no meio, então os arquivos dela precisam de caminho completo."""
    s = s.replace('="assets/', '="/assets/').replace(', assets/', ', /assets/')
    return s.replace('href="favicon.svg"', 'href="/favicon.svg"')

# ───────────────────────── Saída ─────────────────────────

paginas = {"index.html": home(), "avaliacoes.html": pagina_avaliacoes(), "agendar.html": agendar(), "politica-de-privacidade.html": privacidade(), "artigos.html": indice_artigos()}
for a in ARTIGOS:
    paginas[a["slug"] + ".html"] = pagina_artigo(a)
for p in PROCS:
    paginas[p["slug"] + ".html"] = pagina_proc(p)
paginas["404.html"] = pagina_404()  # fora do sitemap de propósito
def links_limpos(s):
    """Links internos sem .html, iguais ao canonical e ao sitemap, para o Google ver um endereço só por página."""
    s = re.sub(r'href="index\.html(#[^"]*)?"', lambda m: 'href="/' + (m.group(1) or "") + '"', s)
    return re.sub(r'href="([a-z0-9-]+)\.html(#[^"]*)?"', lambda m: 'href="/' + m.group(1) + (m.group(2) or "") + '"', s)

for nome, conteudo in paginas.items():
    conteudo = links_limpos(conteudo)
    if nome == "404.html":
        conteudo = caminhos_absolutos(conteudo)
    (OUT / nome).write_text(conteudo, encoding="utf-8")

datas = {a["slug"]: max(a.get("data", DATA), a.get("atualizado", "")) for a in ARTIGOS}
urls = [""] + [p["slug"] for p in PROCS] + ["avaliacoes", "artigos"] + [a["slug"] for a in ARTIGOS] + ["agendar", "politica-de-privacidade"]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{BASE}/{u}</loc><lastmod>{datas.get(u, HOJE)}</lastmod></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
robos = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Google-Extended", "Bingbot", "Applebot"]
(OUT / "robots.txt").write_text("".join(f"User-agent: {r}\nAllow: /\n\n" for r in robos)
    + f"User-agent: *\nAllow: /\nDisallow: /_fonte/\nDisallow: /_conteudo/\n\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
(OUT / "llms.txt").write_text(llms_txt(), encoding="utf-8")
print("páginas:", ", ".join(paginas))
