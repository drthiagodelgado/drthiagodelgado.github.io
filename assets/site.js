/* Dr. Thiago Delgado — site.js
   1) Medição: pixel da Meta, carregado só depois que a pessoa aceita os cookies, e contador de visitas do Metricool (sem cookies).
   2) Origem: por onde a pessoa chegou ao site (Instagram, Google...), para entrar na mensagem do WhatsApp.
   3) Agendamento: as perguntas da página agendar.html e o link do WhatsApp.
   Para trocar o pixel, o número da Tamires ou o texto da mensagem, edite as constantes abaixo. */

const PIXEL_ID = "869462821011120"; // conjunto de dados "Pixel de Thiago Delgado". Vazio = medição desligada.
const METRICOOL_HASH = "ea0d5307b5fceaa6995424c56283c62e"; // site conectado no Metricool. Vazio = contador desligado.
const WHATSAPP = "5532991445357";
const SAUDACAO = "Olá, Tamires! Vim pelo site do Dr. Thiago, vi o valor da consulta e quero agendar.";
const SAUDACAO_CURTA = "Olá, Tamires! Vim pelo site do Dr. Thiago e quero agendar uma consulta.";

/* ───────── Origem da visita ─────────
   Sem cookies e sem identificar ninguém: só o canal, guardado no navegador durante a visita.
   A pessoa vê essa linha na mensagem antes de enviar. A Tamires usa para etiquetar o lead no Pipedrive.
   Para marcar um link específico, acrescente ?o=código ao endereço (ex.: /agendar?o=story). */

const CHAVE_ORIGEM = "td-origem";
const CODIGOS_ORIGEM = {
  bio: "Instagram (link da bio)",
  story: "Instagram (story)",
  dm: "Instagram (Direct)",
  ig: "Instagram",
  ad: "Anúncio",
  yt: "YouTube",
  google: "Perfil do Google",
  tiktok: "TikTok",
  doc: "Doctoralia",
};
let origemMemoria = null;

function detectarOrigem() {
  let codigo = null;
  try { codigo = new URLSearchParams(location.search).get("o"); } catch (e) {}
  if (codigo && CODIGOS_ORIGEM[codigo]) return { nome: CODIGOS_ORIGEM[codigo], forte: true };
  const ua = navigator.userAgent || "";
  let host = "";
  try { host = document.referrer ? new URL(document.referrer).hostname.toLowerCase() : ""; } catch (e) {}
  if (host === location.hostname) return null; // navegação dentro do próprio site
  const vem = (dominio) => host === dominio || host.endsWith("." + dominio);
  if (/Instagram/i.test(ua) || vem("instagram.com")) return { nome: "Instagram" };
  if (/FBAN|FBAV/i.test(ua) || vem("facebook.com")) return { nome: "Facebook" };
  if (/TikTok|musical_ly/i.test(ua) || vem("tiktok.com")) return { nome: "TikTok" };
  if (vem("youtube.com") || vem("youtu.be")) return { nome: "YouTube" };
  if (vem("chatgpt.com") || vem("openai.com") || vem("claude.ai") || vem("perplexity.ai") || host === "gemini.google.com" || vem("copilot.microsoft.com")) return { nome: "Assistente de IA" };
  if (/(^|\.)google\.[a-z.]+$/.test(host)) return { nome: "Google" };
  if (vem("bing.com") || vem("duckduckgo.com") || vem("yahoo.com")) return { nome: "Busca (outros)" };
  if (vem("doctoralia.com.br")) return { nome: "Doctoralia" };
  if (host) return { nome: "Outro site" };
  return null; // endereço digitado ou link sem referência: não dá para saber
}

function origemDaVisita() {
  let salva = null;
  try { salva = sessionStorage.getItem(CHAVE_ORIGEM); } catch (e) { salva = origemMemoria; }
  const agora = detectarOrigem();
  // Vale a primeira origem da visita; um link marcado com ?o= sempre prevalece.
  if (agora && (agora.forte || !salva)) {
    salva = agora.nome;
    origemMemoria = salva;
    try { sessionStorage.setItem(CHAVE_ORIGEM, salva); } catch (e) {}
  }
  return salva || origemMemoria;
}

function linhaOrigem() {
  const o = origemDaVisita();
  return o ? "\nCheguei por: " + o : "";
}

function linkWhatsApp(texto) {
  return "https://api.whatsapp.com/send?phone=" + WHATSAPP + "&text=" + encodeURIComponent(texto + linhaOrigem());
}

/* ───────── Medição ───────── */

const CHAVE_COOKIES = "td-cookies";
function lerEscolha() { try { return localStorage.getItem(CHAVE_COOKIES); } catch (e) { return null; } }
function gravarEscolha(v) { try { localStorage.setItem(CHAVE_COOKIES, v); } catch (e) {} }

function carregarPixel() {
  if (!PIXEL_ID || window.fbq) return;
  !function (f, b, e, v, n, t, s) {
    if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
    if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = "2.0"; n.queue = [];
    t = b.createElement(e); t.async = !0; t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s);
  }(window, document, "script", "https://connect.facebook.net/pt_BR/fbevents.js");
  fbq("init", PIXEL_ID);
  fbq("track", "PageView");
}

// Metricool: conta a visita sem cookies (endereço da página, de onde a pessoa veio e tamanho da tela).
// Não carrega para quem recusou a medição.
function carregarMetricool() {
  if (!METRICOOL_HASH || typeof beTracker !== "undefined") return;
  const s = document.createElement("script");
  s.async = true;
  s.src = "https://tracker.metricool.com/resources/be.js";
  s.onload = () => { if (typeof beTracker !== "undefined") beTracker.t({ hash: METRICOOL_HASH }); };
  document.head.appendChild(s);
}

// Eventos enviados: PageView (toda página), PreAvaliacaoConcluida (viu o valor da consulta) e Contact (clicou no WhatsApp).
// Nenhum evento leva respostas da pessoa nem o nome do procedimento.
function medir(nome, personalizado) {
  if (!window.fbq) return;
  if (personalizado) fbq("trackCustom", nome); else fbq("track", nome);
}

function iniciarCookies() {
  const aviso = document.getElementById("cookies");
  const escolha = lerEscolha();
  if (escolha === "sim") carregarPixel();
  if (escolha !== "nao") carregarMetricool();
  if (aviso && PIXEL_ID && !escolha) aviso.hidden = false;
  document.addEventListener("click", (ev) => {
    const b = ev.target.closest("[data-cookies]");
    if (!b) return;
    const v = b.dataset.cookies;
    if (v === "rever") { if (aviso) aviso.hidden = false; return; }
    gravarEscolha(v);
    if (aviso) aviso.hidden = true;
    if (v === "sim") { carregarPixel(); carregarMetricool(); }
  });
  document.addEventListener("click", (ev) => {
    const a = ev.target.closest('a[href*="api.whatsapp.com"], a[href*="wa.me"]');
    if (!a) return;
    // Links de WhatsApp sem mensagem (rodapé) ganham a saudação e a origem na hora do clique.
    if (!a.hasAttribute("data-zap") && !/[?&]text=/.test(a.getAttribute("href"))) a.href = linkWhatsApp(SAUDACAO_CURTA);
    medir("Contact");
  });
}

/* ───────── Agendamento ───────── */

const PERGUNTAS = {
  regiao: {
    titulo: "O que mais te incomoda hoje?",
    opcoes: [
      ["mama", "Mama"],
      ["abdome", "Abdome"],
      ["gordura", "Gordura localizada em outra região"],
      ["flacidez", "Flacidez"],
      ["bumbum", "Bumbum"],
      ["varias", "Mais de uma região"],
    ],
  },
  mama: {
    titulo: "Como você descreveria a sua mama?",
    opcoes: [
      ["volume", "Quero mais volume, sem queda de pele"],
      ["queda", "Tem queda de pele"],
      ["troca", "Já tenho prótese e quero trocar"],
      ["naosei", "Não sei dizer"],
    ],
  },
  corpo: {
    titulo: "O que você percebe na região?",
    opcoes: [
      ["gordura", "Só gordura"],
      ["gordura_flacidez", "Gordura e flacidez"],
      ["pele", "Sobra de pele"],
      ["naosei", "Não sei dizer"],
    ],
  },
  flacidez: {
    titulo: "A flacidez vem com sobra de pele?",
    opcoes: [
      ["leve", "Não, é uma flacidez leve"],
      ["pele", "Sim, tem sobra de pele"],
      ["naosei", "Não sei dizer"],
    ],
  },
  quando: {
    titulo: "Quando você pensa em realizar?",
    opcoes: [
      ["3m", "Em até 3 meses"],
      ["6m", "Em até 6 meses"],
      ["1a", "Daqui a um ano ou mais"],
    ],
  },
};

function roteiro(r) {
  const passos = ["regiao"];
  if (r.regiao === "mama") passos.push("mama");
  else if (["abdome", "gordura", "varias"].includes(r.regiao)) passos.push("corpo");
  else if (r.regiao === "flacidez") passos.push("flacidez");
  passos.push("quando");
  return passos;
}

function indicacao(r) {
  const d = r.mama || r.corpo || r.flacidez;
  if (r.regiao === "mama") {
    if (d === "volume") return "a Prótese de Mama Recuperação Rápida TD";
    if (d === "queda") return "a mastopexia com prótese";
    if (d === "troca") return "a troca de prótese";
    return "a Prótese de Mama Recuperação Rápida TD ou a mastopexia com prótese";
  }
  if (r.regiao === "bumbum") return "o enxerto glúteo, feito com a sua própria gordura";
  if (r.regiao === "varias") return "um plano combinado, que eu monto com você na consulta";
  if (r.regiao === "flacidez") {
    if (d === "leve") return "o tratamento com as tecnologias Quantum e Morpheus";
    return null;
  }
  if (d === "gordura") return "a MiniLipoLaserTD";
  if (d === "gordura_flacidez") return "a MiniLipoLaserTD associada às tecnologias Quantum e Morpheus";
  if (d === "pele" && r.regiao === "abdome") return "a lipoabdominoplastia";
  return null;
}

function rotulo(chave, valor) {
  const achou = PERGUNTAS[chave].opcoes.find(([v]) => v === valor);
  return achou ? achou[1] : "";
}

function iniciarAgendamento(salvo) {
  const raiz = document.getElementById("pre-avaliacao");
  if (!raiz) return;
  const estado = { r: (salvo && salvo.r) || {}, i: (salvo && salvo.i) || 0 };
  window.claude?.hot?.snapshot?.(() => estado);

  const elInfo = raiz.querySelector(".passo-info");
  const elBarra = raiz.querySelector(".progresso span");
  const elPergunta = raiz.querySelector(".pergunta");
  const elResultado = raiz.querySelector(".resultado");

  function desenhar() {
    const passos = roteiro(estado.r);
    if (estado.i >= passos.length) return mostrarResultado();
    const chave = passos[estado.i];
    const p = PERGUNTAS[chave];
    const total = estado.r.regiao ? passos.length : 3;
    elResultado.hidden = true;
    elPergunta.hidden = false;
    elInfo.hidden = false;
    elInfo.textContent = "Pergunta " + (estado.i + 1) + " de " + total;
    elBarra.style.width = Math.round((estado.i / total) * 100) + "%";
    elPergunta.innerHTML = "";
    const h = document.createElement("h2");
    h.textContent = p.titulo;
    h.tabIndex = -1;
    const lista = document.createElement("div");
    lista.className = "opcoes";
    p.opcoes.forEach(([valor, texto]) => {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "opcao";
      b.textContent = texto;
      b.addEventListener("click", () => {
        if (chave === "regiao") estado.r = {};
        estado.r[chave] = valor;
        estado.i += 1;
        desenhar();
      });
      lista.appendChild(b);
    });
    elPergunta.append(h, lista);
    if (estado.i > 0) {
      const v = document.createElement("button");
      v.type = "button";
      v.className = "voltar";
      v.textContent = "Voltar à pergunta anterior";
      v.addEventListener("click", () => { estado.i -= 1; desenhar(); });
      elPergunta.appendChild(v);
      h.focus({ preventScroll: true });
    }
  }

  function mostrarResultado() {
    const r = estado.r;
    const caminho = indicacao(r);
    const detalheChave = r.mama ? "mama" : r.corpo ? "corpo" : r.flacidez ? "flacidez" : null;
    const queixa = rotulo("regiao", r.regiao) + (detalheChave ? " (" + rotulo(detalheChave, r[detalheChave]).toLowerCase() + ")" : "");
    const quando = rotulo("quando", r.quando).toLowerCase();

    elPergunta.hidden = true;
    elInfo.hidden = true;
    elBarra.style.width = "100%";
    elResultado.hidden = false;
    elResultado.querySelector(".indicacao").textContent = caminho
      ? "Pelo que você contou, o caminho mais comum é " + caminho + "."
      : "Pelo que você contou, o seu caso pede uma avaliação presencial para definir o melhor caminho.";
    elResultado.querySelector("[data-queixa]").textContent = queixa;
    elResultado.querySelector("[data-quando]").textContent = rotulo("quando", r.quando);
    elResultado.querySelector("[data-antecedencia]").hidden = r.quando !== "1a";

    const msg = SAUDACAO + "\n\nO que me incomoda: " + queixa + "\nQuando penso em realizar: " + quando;
    elResultado.querySelector("[data-zap]").href = linkWhatsApp(msg);
    elResultado.querySelector(".indicacao").focus({ preventScroll: true });
    medir("PreAvaliacaoConcluida", true);
  }

  raiz.querySelector("[data-refazer]").addEventListener("click", () => {
    estado.r = {};
    estado.i = 0;
    desenhar();
  });

  desenhar();
}

origemDaVisita(); // registra o canal já na primeira página da visita
iniciarCookies();
if (window.claude?.hot?.ready) window.claude.hot.ready((d) => iniciarAgendamento(d));
else iniciarAgendamento(window.claude?.hot?.data ?? {});
