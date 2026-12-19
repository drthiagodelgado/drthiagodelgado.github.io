/* Dr. Thiago Delgado — site.js
   1) Medição: pixel da Meta, carregado só depois que a pessoa aceita os cookies.
   2) Agendamento: as perguntas da página agendar.html e o link do WhatsApp.
   Para trocar o pixel, o número da Tamires ou o texto da mensagem, edite as constantes abaixo. */

const PIXEL_ID = "869462821011120"; // conjunto de dados "Pixel de Thiago Delgado". Vazio = medição desligada.
const WHATSAPP = "5532991445357";
const SAUDACAO = "Olá, Tamires! Vim pelo site do Dr. Thiago, vi o valor da consulta e quero agendar.";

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
  if (aviso && PIXEL_ID && !escolha) aviso.hidden = false;
  document.addEventListener("click", (ev) => {
    const b = ev.target.closest("[data-cookies]");
    if (!b) return;
    const v = b.dataset.cookies;
    if (v === "rever") { if (aviso) aviso.hidden = false; return; }
    gravarEscolha(v);
    if (aviso) aviso.hidden = true;
    if (v === "sim") carregarPixel();
  });
  document.addEventListener("click", (ev) => {
    if (ev.target.closest('a[href*="api.whatsapp.com"], a[href*="wa.me"]')) medir("Contact");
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
    elResultado.querySelector("[data-zap]").href =
      "https://api.whatsapp.com/send?phone=" + WHATSAPP + "&text=" + encodeURIComponent(msg);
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

iniciarCookies();
if (window.claude?.hot?.ready) window.claude.hot.ready((d) => iniciarAgendamento(d));
else iniciarAgendamento(window.claude?.hot?.data ?? {});
