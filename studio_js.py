# -*- coding: utf-8 -*-
"""
JavaScript para o Estúdio Unificado de Estudo, Auto-Progresso,
Estúdio de Vetores 3D (X, Y, Z) e Lousa de Desenho 2D.
"""

STUDIO_JS = r"""
// =========================================================================
// VARIÁVEIS E ESTADO DO ESTÚDIO UNIFICADO
// =========================================================================
let studySessionTimer = null;
let sessionSeconds = 0;
const GUIDE_READ_TARGET_SECONDS = 45; // 45s de leitura ativa na Aula Visual + rolagem pelos 4 cards
let autoProgressEnabled = true;

// Estado em tempo real do Vídeo (YouTube IFrame API) e da Aula Visual
let ytCurrentTime = 0;
let ytMaxTime = 0;
let ytDuration = 0;
let ytPlayerState = -1; // 1 = playing, 2 = paused, 0 = ended
let ytVideoCompleted = false;
let guideReadSeconds = 0;
let guideCardsSeen = { 1: false, 2: false, 3: false, 4: false };
let guideCompleted = false;
let notifiedVideoHalf = false;
let notifiedGuideHalf = false;

try {
  const savedAuto = localStorage.getItem("roteiro-auto-progress");
  if (savedAuto !== null) autoProgressEnabled = savedAuto === "true";
} catch(e) {}

function getYoutubeEmbedUrl(url) {
  if (!url) return "";
  const originParam = (typeof window !== "undefined" && window.location && window.location.origin && window.location.origin.startsWith("http"))
    ? "&origin=" + encodeURIComponent(window.location.origin)
    : "";
  if (url.includes("youtube.com/embed/")) return url;
  const matchV = url.match(/[?&]v=([^&#]+)/);
  if (matchV) return "https://www.youtube.com/embed/" + matchV[1] + "?enablejsapi=1&rel=0&cc_load_policy=1&cc_lang_pref=pt&hl=pt" + originParam;
  const matchShort = url.match(/youtu\.be\/([^?&#]+)/);
  if (matchShort) return "https://www.youtube.com/embed/" + matchShort[1] + "?enablejsapi=1&rel=0&cc_load_policy=1&cc_lang_pref=pt&hl=pt" + originParam;
  const matchL = url.match(/[?&]list=([^&#]+)/);
  if (matchL) return "https://www.youtube.com/embed/videoseries?list=" + matchL[1] + "&enablejsapi=1&rel=0&cc_load_policy=1&cc_lang_pref=pt&hl=pt" + originParam;
  return url;
}

function sendYoutubeListeningHandshake() {
  const iframe = document.getElementById("modal-video-iframe");
  if (!iframe || !iframe.contentWindow || !iframe.src) return;
  try {
    iframe.contentWindow.postMessage(JSON.stringify({ event: "listening", id: 1, channel: "widget" }), "*");
    iframe.contentWindow.postMessage(JSON.stringify({ event: "command", func: "addEventListener", args: ["onStateChange"] }), "*");
  } catch(e) {}
}

if (typeof window !== "undefined" && !window._roteiroYtListenerBound) {
  window._roteiroYtListenerBound = true;
  window.addEventListener("message", (event) => {
    if (!event.origin || (!event.origin.includes("youtube.com") && !event.origin.includes("youtu.be"))) return;
    let data = event.data;
    if (typeof data === "string") {
      try { data = JSON.parse(data); } catch(e) { return; }
    }
    if (!data || typeof data !== "object") return;

    if (data.event === "infoDelivery" && data.info) {
      if (typeof data.info.duration === "number" && data.info.duration > 0) {
        ytDuration = data.info.duration;
      }
      if (typeof data.info.currentTime === "number" && data.info.currentTime >= 0) {
        ytCurrentTime = data.info.currentTime;
        if (ytCurrentTime > ytMaxTime) ytMaxTime = ytCurrentTime;
      }
      if (typeof data.info.playerState === "number") {
        ytPlayerState = data.info.playerState;
        if (ytPlayerState === 0) {
          ytVideoCompleted = true;
        }
      }
      if (ytDuration > 0 && Math.max(ytCurrentTime, ytMaxTime) >= ytDuration * 0.90) {
        ytVideoCompleted = true;
      }
      syncSessionStudyProgressUI();
    } else if (data.event === "onStateChange") {
      if (typeof data.info === "number") {
        ytPlayerState = data.info;
        if (ytPlayerState === 0) {
          ytVideoCompleted = true;
          syncSessionStudyProgressUI();
        }
      }
    }
  });
}

function copyPtGuideToNotebook(topicId) {
  const topicInfo = (typeof TOPICS_MAP !== "undefined" && TOPICS_MAP[topicId]) || {};
  const g = topicInfo.pt_guide;
  if (!g) return;
  const editor = document.getElementById("modal-note-editor");
  if (!editor) return;

  let mdBlock = "";
  if (typeof isPtGuideV2 === "function" && isPtGuideV2(g)) {
    mdBlock = lv2ToMarkdown(g, topicInfo.title);
  } else {
    const cleanIntuicao = (g.intuicao || "").replace(/<\/?[^>]+(>|$)/g, "");
    const cleanExemplo = (g.exemplo || "").replace(/<\/?[^>]+(>|$)/g, "");
    mdBlock = [
      `## 📘 Resumo: ${topicInfo.title || ""}`,
      "",
      `### 🎯 1. Intuição & Conceito`,
      cleanIntuicao,
      "",
      `### 📐 2. Fórmula Matemática & Significado`,
      g.formula || "",
      "",
      `### 🔢 3. Exemplo Prático com Cálculos Passo a Passo`,
      cleanExemplo,
      "",
      `### 🐍 4. Como a IA calcula isso em Python / NumPy`,
      "```python",
      g.codigo || "",
      "```",
      ""
    ].join("\n");
  }

  const cur = editor.value.trim();
  editor.value = cur ? (cur + "\n\n" + mdBlock) : mdBlock;
  onNoteEditorInput();
  setNoteViewMode("split");
  markPtGuideReadNow(true);
  showToast("📘 Resumo da aula copiado para o Caderno!");
}

function showToast(msg) {
  let toast = document.getElementById("app-toast");
  if (!toast) {
    toast = document.createElement("div");
    toast.id = "app-toast";
    toast.className = "toast-notice";
    document.body.appendChild(toast);
  }
  toast.textContent = msg;
  toast.classList.add("show");
  clearTimeout(toast._timer);
  toast._timer = setTimeout(() => toast.classList.remove("show"), 3200);
}

// =========================================================================
// ABRIR E FECHAR O ESTÚDIO UNIFICADO DE ESTUDO & ANOTAÇÕES
// =========================================================================
let CURRENT_MODAL_VIDEO_OPT = 1;

function formatCleanVideoOptLabel(lbl, fallback) {
  if (!lbl) return fallback;
  let s = lbl.replace(/^[▶🎬\s]+/, "")
             .replace(/^2ª\s*Opção:\s*/i, "")
             .replace(/\s*\(PT-BR\)/i, "")
             .replace(/\s*PT-BR/i, "")
             .trim();
  if (s.length > 20) s = s.substring(0, 18).trim() + "…";
  return s || fallback;
}

function switchModalVideoOption(optNum, resetPlayerTimer = false, scrollUp = false) {
  const topicId = CURRENT_MODAL_TOPIC_ID;
  if (!topicId) return;
  const topicInfo = (typeof TOPICS_MAP !== "undefined" && TOPICS_MAP[topicId]) || {};
  const video1Url = topicInfo.url || "";
  const video1Label = topicInfo.label || "▶ Aula 1: Khan Academy";
  const video2Url = topicInfo.url2 || "";
  const video2Label = topicInfo.label2 || "🎬 Opção 2: 3B1B / StatQuest";

  CURRENT_MODAL_VIDEO_OPT = (optNum === 2 && video2Url) ? 2 : 1;
  const activeUrl = CURRENT_MODAL_VIDEO_OPT === 2 ? video2Url : video1Url;
  const activeLabel = CURRENT_MODAL_VIDEO_OPT === 2 ? video2Label : video1Label;

  const iframe = document.getElementById("modal-video-iframe");
  const extLink = document.getElementById("modal-external-link");
  const playerTag = document.getElementById("modal-player-tag");
  const switcherWrap = document.getElementById("modal-video-switcher-wrap");
  const btnOpt1 = document.getElementById("modal-video-opt1-btn");
  const btnOpt2 = document.getElementById("modal-video-opt2-btn");

  const cleanOpt1 = formatCleanVideoOptLabel(video1Label, "Principal");
  const cleanOpt2 = formatCleanVideoOptLabel(video2Label, "Complementar");

  if (switcherWrap) {
    if (video1Url && video2Url) {
      switcherWrap.style.display = "inline-flex";
      // Ocultar tag redundante para não poluir o cabeçalho ao lado dos botões
      if (playerTag) playerTag.style.display = "none";
      if (btnOpt1) {
        btnOpt1.textContent = "1. " + cleanOpt1;
        btnOpt1.className = CURRENT_MODAL_VIDEO_OPT === 1 ? "video-seg-btn active" : "video-seg-btn";
        btnOpt1.title = "Assistir: " + video1Label;
        btnOpt1.style.background = "";
        btnOpt1.style.color = "";
        btnOpt1.style.borderColor = "";
      }
      if (btnOpt2) {
        btnOpt2.textContent = "2. " + cleanOpt2;
        btnOpt2.className = CURRENT_MODAL_VIDEO_OPT === 2 ? "video-seg-btn active" : "video-seg-btn";
        btnOpt2.title = "Assistir: " + video2Label;
        btnOpt2.style.background = "";
        btnOpt2.style.color = "";
        btnOpt2.style.borderColor = "";
      }
    } else {
      switcherWrap.style.display = "none";
      if (playerTag) {
        playerTag.style.display = "inline-flex";
        playerTag.textContent = activeLabel;
      }
    }
  }

  if (activeUrl) {
    if (iframe) {
      ytCurrentTime = 0;
      ytDuration = 0;
      iframe.onload = () => {
        sendYoutubeListeningHandshake();
        setTimeout(sendYoutubeListeningHandshake, 700);
        setTimeout(sendYoutubeListeningHandshake, 1800);
      };
      iframe.src = getYoutubeEmbedUrl(activeUrl);
    }
    if (extLink) {
      extLink.href = activeUrl;
      extLink.style.display = "inline-flex";
      extLink.textContent = "↗ YouTube";
    }
    if (playerTag && (!video1Url || !video2Url)) playerTag.textContent = activeLabel;
  }

  const vWrap = document.getElementById("video-wrapper");
  const cBtn = document.getElementById("modal-collapse-btn");
  if (vWrap && vWrap.classList.contains("collapsed")) {
    vWrap.classList.remove("collapsed");
    if (cBtn) cBtn.textContent = "▲ Ocultar Vídeo";
  }

  if (scrollUp) {
    const p = document.getElementById("study-player-sect");
    if (p) p.scrollTo({ top: 0, behavior: "smooth" });
  }

  if (!resetPlayerTimer) {
    const p = document.getElementById("study-player-sect");
    if (p) p.scrollTo({ top: 0, behavior: "smooth" });
    showToast(`🎬 Reproduzindo: ${activeLabel}`);
  }
}

// -------------------------------------------------------------------------
// PÁGINA DA AULA: abas, caderno recolhível, endereço próprio (#aula/<id>)
// O estúdio deixou de ser modal: a listagem some e a aula ocupa a página.
// -------------------------------------------------------------------------
let LESSON_LIST_SCROLL = 0;
let LESSON_TAB = "overview";

// Mantida por compatibilidade: na página o layout é fixo (conteúdo à esquerda, caderno à direita)
function arrangeStudyColumns() {}

// A Aula Visual agora rola com a própria página
function getGuideScrollContainer() { return null; }

function lessonTab(name, opts) {
  const page = document.getElementById("note-modal");
  if (!page) return;
  const tab = page.querySelector(`.lp-tab[data-tab="${name}"]`);
  if (!tab || tab.hidden) name = "overview";
  LESSON_TAB = name;
  page.querySelectorAll(".lp-tab").forEach(b => b.setAttribute("aria-selected", String(b.dataset.tab === name)));
  page.querySelectorAll(".lp-panel").forEach(p => { p.hidden = p.dataset.panel !== name; });
  if (!(opts && opts.noScroll)) {
    const tabs = page.querySelector(".lp-tabs");
    if (tabs && tabs.getBoundingClientRect().top < 70) tabs.scrollIntoView({ block: "start", behavior: "smooth" });
  }
  if (typeof checkPtGuideScrollAndVisibility === "function") { checkPtGuideScrollAndVisibility(false); syncSessionStudyProgressUI(); }
}

function lessonNotesOpen() {
  try { return localStorage.getItem("roteiro-lesson-notes") !== "0"; } catch (e) { return true; }
}

function toggleLessonNotes(force) {
  const open = typeof force === "boolean" ? force : document.body.classList.contains("lp-notes-off");
  document.body.classList.toggle("lp-notes-off", !open);
  const b = document.getElementById("lp-notes-toggle");
  if (b) b.setAttribute("aria-pressed", String(open));
  try { localStorage.setItem("roteiro-lesson-notes", open ? "1" : "0"); } catch (e) {}
}

// Grava caderno e meta sem sair da aula
function saveLessonNow() {
  const id = CURRENT_MODAL_TOPIC_ID;
  if (!id) return;
  const editor = document.getElementById("modal-note-editor");
  const dateInput = document.getElementById("modal-date-input");
  if (!PR[id]) PR[id] = { s: "z", n: "", d: "" };
  PR[id].n = editor ? editor.value : "";
  PR[id].d = dateInput ? dateInput.value : "";
  saveLocal();
  syncTopicToServer(id);
  showToast("💾 Caderno salvo");
}

// Voltar à trilha: fecha a aula e grava o endereço da lista no histórico
// (o "voltar" do navegador depois disso reabre a aula; não usamos history.back(), que o navegador pode ignorar)
function leaveLesson() {
  if (!CURRENT_MODAL_TOPIC_ID) return;
  closeNoteModal();
  try { history.pushState(null, "", location.pathname + location.search); } catch (e) {}
}

function lessonIdFromHash() {
  const m = /^#aula\/(.+)$/.exec(location.hash || "");
  if (!m) return null;
  let id = m[1];
  try { id = decodeURIComponent(id); } catch (e) {}
  return (typeof TOPICS_MAP !== "undefined" && TOPICS_MAP[id]) ? id : null;
}

function syncLessonWithUrl() {
  const id = lessonIdFromHash();
  if (id) {
    if (id === CURRENT_MODAL_TOPIC_ID) return;
    if (CURRENT_MODAL_TOPIC_ID) closeNoteModal();
    openStudyModal(id, false, 1, { fromUrl: true });
  } else if (CURRENT_MODAL_TOPIC_ID) {
    closeNoteModal();
  }
}

function initLessonPage() {
  document.body.dataset.title = document.title;
  toggleLessonNotes(lessonNotesOpen());
  window.addEventListener("popstate", syncLessonWithUrl);
  window.addEventListener("hashchange", syncLessonWithUrl);
  // A leitura da Aula Visual é medida pela rolagem da página
  window.addEventListener("scroll", () => {
    if (!CURRENT_MODAL_TOPIC_ID) return;
    checkPtGuideScrollAndVisibility(false);
    syncSessionStudyProgressUI();
  }, { passive: true });
  // Fechar a aba ou recarregar: o caderno não se perde
  window.addEventListener("pagehide", () => {
    const id = CURRENT_MODAL_TOPIC_ID, ed = document.getElementById("modal-note-editor");
    if (!id || !ed) return;
    if (!PR[id]) PR[id] = { s: "z", n: "", d: "" };
    PR[id].n = ed.value;
    try { saveLocal(); } catch (e) {}
  });
  // Link direto: espera os scripts do fim da página (treino, aula visual) antes de abrir a aula
  if (lessonIdFromHash()) {
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", syncLessonWithUrl, { once: true });
    else syncLessonWithUrl();
  }
}

const LP_ESC = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

// Visão geral: gancho, objetivos e pré-requisitos da Aula Visual (quando há), com atalhos para as abas
function renderLessonOverview(topicId) {
  const box = document.getElementById("lp-overview");
  if (!box) return;
  const t = (TOPICS_MAP && TOPICS_MAP[topicId]) || {};
  const g = t.pt_guide || null;
  const isV2 = g && typeof isPtGuideV2 === "function" && isPtGuideV2(g);
  let h = "";
  if (isV2) {
    const blocos = g.blocos || [];
    const chips = [];
    if (g.duracao) chips.push(`~${g.duracao} min`);
    if (blocos.length) chips.push(`${blocos.length} etapas`);
    if (blocos.some(b => b.tipo === "widget" || b.tipo === "laboratorio")) chips.push("interativo");
    if (chips.length) h += `<div class="lp-ov-chips">${chips.map(c => `<span>${c}</span>`).join("")}</div>`;
    if (g.gancho) h += `<h2 class="lp-ov-title">Resumo da aula</h2><div class="lp-ov-hook">${g.gancho}</div>`;
    const lists = [];
    if (g.objetivos && g.objetivos.length) lists.push(`<div><div class="lp-ov-sub">Ao final desta aula você vai</div><ul>${g.objetivos.map(o => `<li>${o}</li>`).join("")}</ul></div>`);
    if (g.prerequisitos && g.prerequisitos.length) lists.push(`<div><div class="lp-ov-sub">Você vai reutilizar</div><ul>${g.prerequisitos.map(o => `<li>${o}</li>`).join("")}</ul></div>`);
    if (lists.length) h += `<div class="lp-ov-lists">${lists.join("")}</div>`;
  } else if (g) {
    h += `<h2 class="lp-ov-title">Resumo da aula</h2><div class="lp-ov-hook">${g.intuicao || ""}</div>`;
  } else if (t.opt_note) {
    h += `<h2 class="lp-ov-title">Sobre esta aula</h2><div class="lp-ov-hook">${LP_ESC(t.opt_note)}</div>`;
  }
  const acts = [];
  if (g) acts.push(`<button type="button" class="lp-ov-btn is-main" onclick="lessonTab('guide')">Abrir a aula visual →</button>`);
  if (document.querySelector('#lp-treino .tr-aula')) acts.push(`<button type="button" class="lp-ov-btn" onclick="lessonTab('treino')">Treinar</button>`);
  if (acts.length) h += `<div class="lp-ov-acts">${acts.join("")}</div>`;
  box.innerHTML = h;
  if (h && typeof renderMathInElement === "function") {
    try { renderMathInElement(box, { delimiters: [{ left: "$$", right: "$$", display: true }, { left: "$", right: "$", display: false }], throwOnError: false }); } catch (e) {}
  }
}

// Recursos: vídeos, material oficial e versão em português
function renderLessonResources(topicId) {
  const box = document.getElementById("lp-resources");
  if (!box) return 0;
  const t = (TOPICS_MAP && TOPICS_MAP[topicId]) || {};
  const items = [];
  if (t.url) items.push({ ico: "▶", name: formatCleanVideoOptLabel(t.label, "Vídeo principal"), sub: "Vídeo principal", href: t.url, play: 1 });
  if (t.url2) items.push({ ico: "▶", name: formatCleanVideoOptLabel(t.label2, "Vídeo complementar"), sub: "Vídeo complementar", href: t.url2, play: 2 });
  if (t.doc_url) items.push({ ico: "↗", name: (t.doc_label || "Material oficial").replace(/^[^\wÀ-ú]+/, ""), sub: "Material oficial", href: t.doc_url });
  if (t.yt_pt_url) items.push({ ico: "↗", name: "Explicação em português", sub: "YouTube", href: t.yt_pt_url });
  box.innerHTML = items.length
    ? `<ul class="lp-res">${items.map(it => `<li><span class="lp-res-ico" aria-hidden="true">${it.ico}</span><span class="lp-res-txt"><b>${LP_ESC(it.name)}</b><small>${it.sub}</small></span>` +
        (it.play ? `<button type="button" class="m-text-btn" onclick="switchModalVideoOption(${it.play});window.scrollTo({top:0,behavior:'smooth'})">Assistir aqui</button>` : "") +
        `<a class="m-text-btn" href="${LP_ESC(it.href)}" target="_blank" rel="noopener">Abrir ↗</a></li>`).join("")}</ul>`
    : `<p class="lp-empty">Esta aula não tem materiais extras.</p>`;
  return items.length;
}

// O treino nasce no fim da Aula Visual (lesson_v2_assets.py): na página ele ganha uma aba própria
function placeLessonTreino() {
  const dest = document.getElementById("lp-treino");
  if (!dest) return false;
  dest.innerHTML = "";
  const el = document.querySelector("#modal-pt-guide-container .tr-aula");
  if (el) dest.appendChild(el);
  const go = document.querySelector("#modal-pt-guide-container [data-tr-go]");
  if (go) go.onclick = () => lessonTab("treino");
  const n = (el && typeof TR_INDEX !== "undefined") ? (TR_INDEX[el.dataset.tr] || 0) : 0;
  const cnt = document.getElementById("lp-treino-count");
  if (cnt) cnt.textContent = n ? String(n) : "";
  return Boolean(el);
}

function getOrderedTopicIds() {
  const rows = Array.from(document.querySelectorAll(".topic-row[data-id]")).map(r => r.dataset.id).filter(id => TOPICS_MAP[id]);
  return rows.length ? rows : Object.keys(TOPICS_MAP || {});
}

function updateNextLessonBtn(topicId) {
  const btn = document.getElementById("modal-next-btn");
  if (!btn) return;
  const ids = getOrderedTopicIds(), i = ids.indexOf(topicId), next = i >= 0 ? ids[i + 1] : null;
  btn.disabled = !next;
  btn.textContent = next ? "Próxima aula ➔" : "Última aula ✓";
  btn.title = next ? "Salvar e abrir: " + ((TOPICS_MAP[next] || {}).title || "próxima aula") : "Você chegou ao fim desta trilha";
}

function goToNextLesson() {
  const cur = CURRENT_MODAL_TOPIC_ID;
  if (!cur) return;
  const ids = getOrderedTopicIds(), next = ids[ids.indexOf(cur) + 1];
  if (!next) return;
  const hasGuide = Boolean((TOPICS_MAP[next] || {}).pt_guide);
  closeNoteModal({ keepPage: true }); // salva anotações, data, sessão e sincroniza
  openStudyModal(next, false, 1);
  if (typeof showToast === "function") showToast("➡️ " + ((TOPICS_MAP[next] || {}).title || "Próxima aula"));
}

function openStudyModal(topicId, focusGuide = false, videoOpt = 1, opts = {}) {
  const modal = document.getElementById("note-modal");
  if (!modal) return;
  if (CURRENT_MODAL_TOPIC_ID && CURRENT_MODAL_TOPIC_ID !== topicId) closeNoteModal({ keepPage: true });
  if (!document.body.classList.contains("lesson-open")) LESSON_LIST_SCROLL = window.scrollY || 0;
  CURRENT_MODAL_TOPIC_ID = topicId;
  // Endereço próprio: dá para voltar com o navegador, salvar nos favoritos e abrir em outra aba
  if (!opts.fromUrl) {
    const hash = "#aula/" + encodeURIComponent(topicId);
    try { if (location.hash !== hash) history.pushState({ lp: 1 }, "", location.pathname + location.search + hash); } catch (e) {}
  }

  const topicInfo = (typeof TOPICS_MAP !== "undefined" && TOPICS_MAP[topicId]) || {};
  arrangeStudyColumns(Boolean(topicInfo.pt_guide));
  updateNextLessonBtn(topicId);
  const row = document.getElementById("top-" + topicId);
  const title = topicInfo.title || (row ? row.querySelector(".topic-title-text").textContent : "Tópico de Estudo");
  
  document.getElementById("modal-topic-title").textContent = title;
  const crumbTitle = document.getElementById("lp-crumb-title");
  if (crumbTitle) crumbTitle.textContent = title;
  const crumbPhase = document.getElementById("lp-crumb-phase");
  const ph = topicInfo.ph || "";
  if (crumbPhase) { crumbPhase.textContent = ph; crumbPhase.hidden = !ph; }
  const crumbSep = document.getElementById("lp-crumb-sep");
  if (crumbSep) crumbSep.hidden = !ph;
  const tag = document.getElementById("modal-breadcrumb");
  if (tag) {
    if (!tag.dataset.track) tag.dataset.track = tag.textContent.trim();
    tag.textContent = [tag.dataset.track, ph, topicInfo.grp].filter(Boolean).join(" · ");
  }
  document.title = title + " · " + (tag && tag.dataset.track ? tag.dataset.track : "Roteiro");

  const v = PR[topicId] || {};
  const s = v.s || "z";
  if (typeof lessonPointsNewVisit === "function") lessonPointsNewVisit();   // frase de pontos nova a cada abertura
  updateModalStatusBtn(s);
  if (typeof updateModalReviewBtn === "function") updateModalReviewBtn();

  const dateInput = document.getElementById("modal-date-input");
  if (dateInput) dateInput.value = v.d || "";

  // Auto-progresso checkbox
  const autoCheck = document.getElementById("modal-auto-prog-check");
  if (autoCheck) autoCheck.checked = autoProgressEnabled;

  // Player de Vídeo e Material
  const playerSect = document.getElementById("study-player-sect");
  const iframe = document.getElementById("modal-video-iframe");
  const extLink = document.getElementById("modal-external-link");
  const docLink = document.getElementById("modal-doc-link");
  const playerTag = document.getElementById("modal-player-tag");
  const playerTitle = document.getElementById("modal-player-title");

  const videoUrl = topicInfo.url || "";
  const video2Url = topicInfo.url2 || "";
  const docUrl = topicInfo.doc_url || "";
  const videoLabel = topicInfo.label || "▶ Vídeo Aula";
  const video2Label = topicInfo.label2 || "🎬 2ª Opção";
  const docLabel = topicInfo.doc_label || "📖 Material Oficial";
  const ytPtUrl = topicInfo.yt_pt_url || "";
  const ptGuide = topicInfo.pt_guide || null;

  if (videoUrl || video2Url) {
    if (playerSect) { playerSect.style.display = ""; playerSect.classList.remove("lp-novideo"); }
    if (playerTitle) playerTitle.textContent = title;
    switchModalVideoOption(videoOpt, true);
  } else {
    if (iframe) iframe.src = "";
    if (extLink) extLink.style.display = "none";
    if (playerSect) playerSect.classList.add("lp-novideo");   // sem vídeo: fica só a barra da sessão
    if (playerTitle) playerTitle.textContent = "Material Teórico e Prático";
  }

  if (docUrl && docLink) {
    docLink.href = docUrl;
    docLink.textContent = ptGuide ? "Fonte Oficial ↗" : (docLabel || "Fonte ↗");
    docLink.style.display = "inline-flex";
  } else if (docLink) {
    docLink.style.display = "none";
  }

  // Renderizar Apostila Interativa (quando disponível no tópico)
  const guideContainer = document.getElementById("modal-pt-guide-container");
  const defaultTipCard = document.getElementById("modal-default-tip-card");
  if (guideContainer) {
    if (ptGuide) {
      if (defaultTipCard) defaultTipCard.style.display = "none";
      if (typeof isPtGuideV2 === "function" && isPtGuideV2(ptGuide)) {
        guideContainer.innerHTML = `
        <div class="guide-shell" id="pt-guide-box">
          <div class="guide-shell-head">
            <span class="guide-shell-title">Aula visual</span>
            <button type="button" onclick="copyPtGuideToNotebook('${topicId}')" class="m-text-btn" title="Copiar o resumo da aula para o caderno">Copiar resumo para o caderno</button>
          </div>
          ${renderPtGuideV2Body(ptGuide, topicId)}
        </div>
        `;
      } else {
        const fmtExemplo = (ptGuide.exemplo || "").replace(/\n/g, "<br>");
        const fmtFormula = (ptGuide.formula || "").replace(/\n/g, "<br>");
        guideContainer.innerHTML = `
        <div class="guide-shell" id="pt-guide-box">
          <div class="guide-shell-head">
            <span class="guide-shell-title">Aula visual</span>
            <button type="button" onclick="copyPtGuideToNotebook('${topicId}')" class="m-text-btn" title="Copiar o resumo da aula para o caderno">Copiar resumo para o caderno</button>
          </div>

          <div style="display:flex;flex-direction:column;gap:12px;font-size:.86rem;line-height:1.6;color:var(--tx)">
            <div id="pt-step-card-1" style="background:var(--card);border:1px solid var(--bd);border-radius:10px;padding:11px 14px;transition:border-color .2s">
              <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:4px">
                <div style="font-size:.76rem;font-weight:800;text-transform:uppercase;color:var(--ac)">🎯 1. O que é & Intuição Geométrica</div>
                <span id="pt-step-badge-1" style="font-size:.68rem;font-weight:750;padding:1px 7px;border-radius:99px;background:var(--bg);color:var(--mu);border:1px solid var(--bd)">1/4</span>
              </div>
              <div>${ptGuide.intuicao || ""}</div>
            </div>

            <div id="pt-step-card-2" style="background:var(--card);border:1px solid var(--bd);border-radius:10px;padding:11px 14px;transition:border-color .2s">
              <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:4px">
                <div style="font-size:.76rem;font-weight:800;text-transform:uppercase;color:#4A5C6A">📐 2. Fórmula Matemática & Significado dos Termos</div>
                <span id="pt-step-badge-2" style="font-size:.68rem;font-weight:750;padding:1px 7px;border-radius:99px;background:var(--bg);color:var(--mu);border:1px solid var(--bd)">2/4</span>
              </div>
              <div id="pt-guide-formula-render">${fmtFormula}</div>
            </div>

            <div id="pt-step-card-3" style="background:var(--card);border:1px solid var(--bd);border-radius:10px;padding:11px 14px;transition:border-color .2s">
              <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:4px">
                <div style="font-size:.76rem;font-weight:800;text-transform:uppercase;color:#253745">🔢 3. Exemplo Prático com Cálculos Passo a Passo</div>
                <span id="pt-step-badge-3" style="font-size:.68rem;font-weight:750;padding:1px 7px;border-radius:99px;background:var(--bg);color:var(--mu);border:1px solid var(--bd)">3/4</span>
              </div>
              <div id="pt-guide-example-render">${fmtExemplo}</div>
            </div>

            <div id="pt-step-card-4" style="background:var(--card);border:1px solid var(--bd);border-radius:10px;padding:11px 14px;transition:border-color .2s">
              <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:4px">
                <div style="font-size:.76rem;font-weight:800;text-transform:uppercase;color:#4A5C6A">🐍 4. Como a IA calcula isso em Python / NumPy</div>
                <span id="pt-step-badge-4" style="font-size:.68rem;font-weight:750;padding:1px 7px;border-radius:99px;background:var(--bg);color:var(--mu);border:1px solid var(--bd)">4/4</span>
              </div>
              <pre style="margin:6px 0 0;padding:10px 12px;background:#0d1017;color:#e5e7eb;border-radius:8px;overflow-x:auto;font-family:monospace;font-size:.8rem;line-height:1.45"><code>${(ptGuide.codigo || "").replace(/</g, "&lt;").replace(/>/g, "&gt;")}</code></pre>
            </div>
          </div>
        </div>
        `;
      }
      if (typeof renderMathInElement === "function") {
        try {
          renderMathInElement(guideContainer, {
            delimiters: [
              {left: "$$", right: "$$", display: true},
              {left: "$", right: "$", display: false}
            ],
            throwOnError: false
          });
        } catch(e) {}
      }
      if (typeof lv2Init === "function") { try { lv2Init(guideContainer); } catch (e) { console.warn("lv2Init", e); } }
    } else {
      guideContainer.innerHTML = "";
      if (defaultTipCard) defaultTipCard.style.display = "block";
    }
  }

  // Abas: treino, visão geral e recursos montados a partir da aula
  const hasTreino = placeLessonTreino();
  renderLessonOverview(topicId);
  const nRes = renderLessonResources(topicId);
  const setTab = (name, show) => { const b = modal.querySelector(`.lp-tab[data-tab="${name}"]`); if (b) b.hidden = !show; };
  setTab("guide", Boolean(ptGuide));
  setTab("treino", hasTreino);
  setTab("resources", nRes > 0);
  if (defaultTipCard) defaultTipCard.style.display = "";   // a dica fica sempre na visão geral

  // Iniciar Cronômetro da Sessão e Validador Duplo
  initStudySessionTimer(topicId);

  // Caderno de Anotações (abaixo do vídeo)
  const editor = document.getElementById("modal-note-editor");
  if (editor) {
    editor.value = v.n || "";
    initNoteHistory(editor.value);
    renderModalPreview(editor.value);
    updateNoteStats(editor.value);
  }

  setNoteViewMode(window.innerWidth < 768 ? "editor" : NOTE_VIEW_MODE);
  modal.hidden = false;
  modal.removeAttribute("hidden");
  modal.classList.add("active");
  document.body.classList.add("lesson-open");
  lessonTab(focusGuide && ptGuide ? "guide" : "overview", { noScroll: true });

  const vWrap = document.getElementById("video-wrapper");
  const cBtn = document.getElementById("modal-collapse-btn");
  if (vWrap && vWrap.classList.contains("collapsed")) {
    vWrap.classList.remove("collapsed");
    if (cBtn) cBtn.textContent = "▲ Ocultar Vídeo";
  }

  if (focusGuide && ptGuide) {
    setTimeout(() => {
      const tabs = modal.querySelector(".lp-tabs");
      if (tabs) tabs.scrollIntoView({ behavior: "smooth", block: "start" });
    }, 120);
  } else {
    window.scrollTo(0, 0);
  }
  const notesBody = document.getElementById("study-notes-col");
  if (notesBody) notesBody.scrollTop = 0;
}

function openNoteModal(topicId) {
  openStudyModal(topicId);
}

function closeNoteModal(opts = {}) {
  const modal = document.getElementById("note-modal");
  if (!modal) return;
  if (!CURRENT_MODAL_TOPIC_ID && modal.hidden) return;

  // Parar vídeo para não tocar áudio em background
  const iframe = document.getElementById("modal-video-iframe");
  if (iframe) iframe.src = "";

  // Registrar tempo da sessão de estudo
  try {
    if (CURRENT_MODAL_TOPIC_ID && sessionSeconds >= 20) {
      const l = JSON.parse(localStorage.getItem("roteiro-sessions-v1") || "[]");
      l.push({ t: Date.now(), id: CURRENT_MODAL_TOPIC_ID, sec: sessionSeconds });
      localStorage.setItem("roteiro-sessions-v1", JSON.stringify(l.slice(-2000)));
      if (typeof scheduleAwsRealtimeSync === "function") scheduleAwsRealtimeSync();
    }
  } catch(e) {}

  // Parar timer de sessão
  clearInterval(studySessionTimer);
  studySessionTimer = null;

  if (CURRENT_MODAL_TOPIC_ID) {
    const editor = document.getElementById("modal-note-editor");
    const dateInput = document.getElementById("modal-date-input");
    const text = editor ? editor.value : "";
    const date = dateInput ? dateInput.value : "";
    if (!PR[CURRENT_MODAL_TOPIC_ID]) PR[CURRENT_MODAL_TOPIC_ID] = { s: "z", n: "", d: "" };
    PR[CURRENT_MODAL_TOPIC_ID].n = text;
    PR[CURRENT_MODAL_TOPIC_ID].d = date;
    saveLocal();
    paint();
    syncTopicToServer(CURRENT_MODAL_TOPIC_ID);
  }

  CURRENT_MODAL_TOPIC_ID = null;
  if (opts.keepPage) return;   // trocando de aula: a página continua aberta
  modal.hidden = true;
  modal.setAttribute("hidden", "");
  modal.classList.remove("active");
  document.body.classList.remove("lesson-open");
  if (document.body.dataset.title) document.title = document.body.dataset.title;
  window.scrollTo(0, LESSON_LIST_SCROLL || 0);
}

// Recolher / Expandir Vídeo no Modal
function toggleVideoCollapse() {
  const wrapper = document.getElementById("video-wrapper");
  const btn = document.getElementById("modal-collapse-btn");
  if (!wrapper || !btn) return;

  const isCollapsed = wrapper.classList.toggle("collapsed");
  btn.textContent = isCollapsed ? "▼ Expandir Vídeo" : "▲ Recolher Vídeo";
  btn.title = isCollapsed ? "Expandir vídeo player" : "Recolher vídeo para focar nas anotações";
}

// Alternar Progresso Automático ON/OFF
function toggleAutoProgress(enabled) {
  autoProgressEnabled = enabled;
  try { localStorage.setItem("roteiro-auto-progress", enabled ? "true" : "false"); } catch(e) {}
  showToast(enabled ? "⚡ Progresso Automático ATIVADO: avança conforme seu estudo!" : "⚡ Progresso Automático DESATIVADO: controle 100% manual!");
}

// =========================================================================
// MOTOR DE VALIDAÇÃO REAL DE ESTUDO (50% VÍDEO YOUTUBE + 50% AULA VISUAL)
// =========================================================================
function resetSessionStudyProgress() {
  ytCurrentTime = 0;
  ytMaxTime = 0;
  ytVideoCompleted = false;
  guideReadSeconds = 0;
  guideCardsSeen = {};
  guideCompleted = false;
  notifiedVideoHalf = false;
  notifiedGuideHalf = false;

  const topicId = CURRENT_MODAL_TOPIC_ID;
  const topicInfo = (topicId && typeof TOPICS_MAP !== "undefined" && TOPICS_MAP[topicId]) || {};
  const totalCards = (typeof ptGuideCardCount === "function") ? ptGuideCardCount(topicInfo.pt_guide) : 4;

  for (let i = 1; i <= totalCards; i++) {
    guideCardsSeen[i] = false;
    const b = document.getElementById(`pt-step-badge-${i}`);
    const c = document.getElementById(`pt-step-card-${i}`);
    if (b) {
      b.textContent = `${i}/${totalCards}`;
      b.style.background = "var(--bg)";
      b.style.color = "var(--mu)";
      b.style.borderColor = "var(--bd)";
    }
    if (c) c.style.borderColor = "var(--bd)";
  }
  if (topicId && PR[topicId]) delete PR[topicId].gc;
  checkPtGuideScrollAndVisibility(false);
  syncSessionStudyProgressUI();
}

function checkPtGuideScrollAndVisibility(incrementReadSeconds = false) {
  const topicId = CURRENT_MODAL_TOPIC_ID;
  if (!topicId) return;
  const topicInfo = (typeof TOPICS_MAP !== "undefined" && TOPICS_MAP[topicId]) || {};
  if (!topicInfo.pt_guide) return;

  const gBox = document.getElementById("pt-guide-box");
  if (!gBox) return;

  const cRect = { top: 58, bottom: window.innerHeight };   // abaixo da barra do topo
  const gRect = gBox.getBoundingClientRect();
  const guideShown = Boolean(gBox.offsetParent);   // aba "Aula visual" aberta

  // Verifica se a Aula Visual está visível na tela da coluna esquerda
  const isGuideVisible = guideShown && (gRect.top < cRect.bottom - 35) && (gRect.bottom > cRect.top + 35);
  if (incrementReadSeconds && isGuideVisible && document.visibilityState !== "hidden") {
    guideReadSeconds++;
  }

  // O ✓ de cada etapa é só do aluno: rolar a tela não marca nada. Cada etapa ganha no fim um botão
  // "Marcar etapa como lida". O desenho segue o estado, porque ao reabrir a aula o HTML vem sem marca.
  const totalCards = (typeof ptGuideCardCount === "function") ? ptGuideCardCount(topicInfo.pt_guide) : 4;
  for (let i = 1; i <= totalCards; i++) {
    const card = document.getElementById(`pt-step-card-${i}`);
    if (!card) continue;
    let btn = card.querySelector(":scope > .pt-step-check");
    if (!btn) {
      btn = document.createElement("button");
      btn.type = "button";
      btn.className = "pt-step-check";
      btn.onclick = () => togglePtStepRead(i);
      card.appendChild(btn);
    }
    const done = Boolean(guideCardsSeen[i] || guideCompleted);
    const state = done ? (guideCompleted ? "lock" : "on") : "off";
    if (btn.dataset.state === state) continue;
    btn.dataset.state = state;
    btn.textContent = done ? "✓ Etapa lida" : "Marcar etapa como lida";
    btn.setAttribute("aria-pressed", String(done));
    btn.disabled = guideCompleted;
    btn.title = guideCompleted ? "Aula Visual concluída" : done ? "Toque para desmarcar" : "Marque quando terminar de ler esta etapa";
    card.classList.toggle("is-seen", done);
    const badge = document.getElementById(`pt-step-badge-${i}`);
    if (badge) {
      badge.textContent = done ? `✓ ${i}/${totalCards}` : `${i}/${totalCards}`;
      badge.classList.toggle("is-seen", done);
    }
  }
}

// Marca ou desmarca uma etapa. As etapas marcadas ficam salvas no progresso da aula (campo gc),
// então continuam marcadas ao reabrir a aula e em outro aparelho.
function togglePtStepRead(i) {
  const topicId = CURRENT_MODAL_TOPIC_ID;
  if (!topicId || guideCompleted) return;
  guideCardsSeen[i] = !guideCardsSeen[i];
  if (!PR[topicId]) PR[topicId] = { s: "z", n: "", d: "" };
  const marked = Object.keys(guideCardsSeen).filter(k => guideCardsSeen[k]).map(Number).sort((a, b) => a - b);
  if (marked.length) PR[topicId].gc = marked;
  else delete PR[topicId].gc;
  saveLocal();
  checkPtGuideScrollAndVisibility(false);
  syncSessionStudyProgressUI();
}

function getComputedVideoAndGuideProgress(topicId) {
  const topicInfo = (typeof TOPICS_MAP !== "undefined" && TOPICS_MAP[topicId]) || {};
  const hasVideo = Boolean(topicInfo.url);
  const hasGuide = Boolean(topicInfo.pt_guide);
  const saved = PR[topicId] || { s: "z", n: "", d: "" };

  // 1. Cálculo do Progresso do Vídeo (0 a 100%)
  let videoPct = saved.vp || 0;
  if (saved.s === "e") videoPct = 100;
  if (ytVideoCompleted) {
    videoPct = 100;
  } else if (ytDuration > 0) {
    const effectiveTarget = ytDuration * 0.90; // 90% da duração real do vídeo (desconta créditos finais)
    const curPct = Math.min(100, Math.round((Math.max(ytCurrentTime, ytMaxTime) / effectiveTarget) * 100));
    if (curPct > videoPct) videoPct = curPct;
    if (videoPct >= 100) ytVideoCompleted = true;
  }

  // 2. Cálculo do Progresso da Aula Visual (0 a 100%)
  let guidePct = saved.gp || 0;
  if (saved.s === "e") guidePct = 100;
  const totalCards = (typeof ptGuideCardCount === "function") ? ptGuideCardCount(topicInfo.pt_guide) : 4;
  let seenCount = 0;
  for (let i = 1; i <= totalCards; i++) {
    if (guideCardsSeen[i]) seenCount++;
  }
  if (guideCompleted) {
    guidePct = 100;
  } else if (hasGuide && totalCards > 0) {
    // 50% pela visualização dos cards na rolagem + 50% pelos 45s de leitura ativa na tela
    const cardsScore = (seenCount / totalCards) * 50;
    const timeScore = Math.min(50, (guideReadSeconds / GUIDE_READ_TARGET_SECONDS) * 50);
    const calcGuide = Math.min(100, Math.round(cardsScore + timeScore));
    if (calcGuide > guidePct) guidePct = calcGuide;
    if (seenCount === totalCards && guideReadSeconds >= GUIDE_READ_TARGET_SECONDS) {
      guidePct = 100;
      guideCompleted = true;
    }
  }

  // Salvar subprogresso no objeto PR
  if (!PR[topicId]) PR[topicId] = { s: "z", n: "", d: "" };
  if (videoPct > (PR[topicId].vp || 0)) PR[topicId].vp = videoPct;
  if (guidePct > (PR[topicId].gp || 0)) PR[topicId].gp = guidePct;

  // 3. Regra A — Estudo Completo (50% Vídeo + 50% Aula Visual quando ambos existem)
  let totalPct = 0;
  if (hasVideo && hasGuide) {
    totalPct = Math.round((videoPct * 0.5) + (guidePct * 0.5));
  } else if (hasVideo) {
    totalPct = videoPct;
  } else if (hasGuide) {
    totalPct = guidePct;
  }

  return { hasVideo, hasGuide, videoPct, guidePct, seenCount, totalPct };
}

function syncSessionStudyProgressUI() {
  const topicId = CURRENT_MODAL_TOPIC_ID;
  if (!topicId) return;

  const { hasVideo, hasGuide, videoPct, guidePct, seenCount, totalPct } = getComputedVideoAndGuideProgress(topicId);
  const topicInfo = (typeof TOPICS_MAP !== "undefined" && TOPICS_MAP[topicId]) || {};
  const totalCards = (typeof ptGuideCardCount === "function") ? ptGuideCardCount(topicInfo.pt_guide) : 4;

  const timerTxt = document.getElementById("session-progress-text");
  const videoPill = document.getElementById("session-video-pill");
  const guidePill = document.getElementById("session-guide-pill");
  const barFill = document.getElementById("session-bar-fill");
  const pctTxt = document.getElementById("session-progress-pct");

  const mins = String(Math.floor(sessionSeconds / 60)).padStart(2, "0");
  const secs = String(sessionSeconds % 60).padStart(2, "0");
  if (timerTxt) {
    timerTxt.textContent = `Sessão ${mins}:${secs}`;
  }

  if (videoPill) {
    videoPill.style.display = hasVideo ? "inline-flex" : "none";
    videoPill.classList.toggle("is-done", videoPct >= 100);
    if (videoPct >= 100) {
      videoPill.textContent = "Vídeo ✓";
    } else if (ytDuration > 0) {
      videoPill.textContent = `Vídeo ${videoPct}% · ${formatSeconds(ytCurrentTime)}/${formatSeconds(ytDuration)}`;
    } else {
      videoPill.textContent = `Vídeo ${videoPct}%`;
    }
  }

  if (guidePill) {
    guidePill.style.display = hasGuide ? "inline-flex" : "none";
    guidePill.classList.toggle("is-done", guidePct >= 100);
    if (guidePct >= 100) {
      guidePill.textContent = "Aula ✓";
    } else {
      guidePill.textContent = `Aula ${guidePct}% · ${seenCount}/${totalCards} etapas`;
    }
  }

  // Atualizar barra de validação no rodapé da Aula Visual
  const valBtn = document.getElementById("pt-guide-complete-btn");
  const valTitle = document.getElementById("pt-guide-val-title");
  const valSub = document.getElementById("pt-guide-val-sub");
  if (valBtn && hasGuide) {
    if (guidePct >= 100) {
      valBtn.textContent = "✓ Aula Visual Concluída";
      valBtn.className = "pt-guide-btn pt-btn-secondary";
      valBtn.style.background = "";
      valBtn.style.color = "";
      valBtn.style.borderColor = "";
      if (valTitle) valTitle.textContent = "✓ Leitura da Aula Visual Concluída (+50% garantidos)";
      if (valSub) valSub.textContent = videoPct >= 100
        ? "Você completou tanto a Aula Visual quanto o Vídeo (100% do Tópico)!"
        : "Agora conclua o vídeo acima para atingir 100% do estudo.";
    } else {
      const readSecCap = Math.min(GUIDE_READ_TARGET_SECONDS, guideReadSeconds);
      valBtn.textContent = `☑️ Marcar Leitura Concluída (${guidePct}%)`;
      valBtn.className = "pt-guide-btn pt-btn-primary";
      valBtn.style.background = "";
      valBtn.style.color = "";
      valBtn.style.borderColor = "";
      if (valTitle) valTitle.textContent = `📖 Leitura da Aula Visual: ${guidePct}% (${seenCount}/${totalCards} etapas lidas · ${readSecCap}s/${GUIDE_READ_TARGET_SECONDS}s)`;
    }
  }

  if (barFill) barFill.style.width = `${totalPct}%`;
  if (pctTxt) pctTxt.textContent = `${totalPct}%`;

  // Regras de Auto-Progresso (Regra A: 50% Vídeo + 50% Aula Visual)
  if (autoProgressEnabled) {
    const curStatus = (PR[topicId] && PR[topicId].s) ? PR[topicId].s : "z";

    // Mudar de "Do zero" para "Em andamento" ao iniciar estudo real
    if (curStatus === "z" && (totalPct >= 5 || ytPlayerState === 1 || guideReadSeconds >= 8)) {
      PR[topicId].s = "r";
      updateModalStatusBtn("r");
      saveLocal();
      paint();
      syncTopicToServer(topicId);
      showToast("🟡 Estudo iniciado! Status atualizado para: Em andamento");
    }

    // Avisos intermediários quando completa uma das metades (50%)
    if (hasVideo && hasGuide) {
      if (videoPct >= 100 && guidePct < 100 && !notifiedVideoHalf) {
        notifiedVideoHalf = true;
        saveLocal();
        showToast("🎬 Vídeo concluído (50%)! Agora leia a 📘 Aula Visual abaixo para completar 100%!");
      }
      if (guidePct >= 100 && videoPct < 100 && !notifiedGuideHalf) {
        notifiedGuideHalf = true;
        saveLocal();
        showToast("📘 Aula Visual concluída (50%)! Assista ao 🎬 Vídeo para completar os 100% do tópico!");
      }
    }

    // Só conclui o tópico automaticamente quando totalPct chega a 100%
    if (totalPct >= 100 && curStatus !== "e") {
      window.__evSrc = "auto";
      PR[topicId].s = "e";
      updateModalStatusBtn("e");
      saveLocal();
      paint();
      syncTopicToServer(topicId);
      showToast(hasGuide
        ? "🟢 Estudo Completo (Vídeo 50% + Aula Visual 50% = 100%)! Tópico Concluído!"
        : "🟢 Vídeo finalizado (100%)! Tópico concluído automaticamente!");
    }
  }

  // Pontos da aula no topo acompanham o estudo (crédito parcial sobe com o vídeo e a leitura)
  if (typeof renderLessonPoints === "function") renderLessonPoints();
}

function markPtGuideReadNow(silent = false) {
  const topicId = CURRENT_MODAL_TOPIC_ID;
  if (!topicId) return;
  const topicInfo = (typeof TOPICS_MAP !== "undefined" && TOPICS_MAP[topicId]) || {};
  const totalCards = (typeof ptGuideCardCount === "function") ? ptGuideCardCount(topicInfo.pt_guide) : 4;
  guideCompleted = true;
  guideReadSeconds = GUIDE_READ_TARGET_SECONDS;
  for (let i = 1; i <= totalCards; i++) {
    guideCardsSeen[i] = true;
    const badge = document.getElementById(`pt-step-badge-${i}`);
    if (badge) {
      badge.textContent = `✓ ${i}/${totalCards}`;
      badge.classList.add("is-seen");
    }
    const card = document.getElementById(`pt-step-card-${i}`);
    if (card) card.classList.add("is-seen");
  }
  if (!PR[topicId]) PR[topicId] = { s: "z", n: "", d: "" };
  PR[topicId].gp = 100;
  saveLocal();
  syncSessionStudyProgressUI();
  if (!silent) {
    showToast("📘 Aula Visual marcada como 100% Lida!");
  }
}

function scrollOrValidatePtGuide() {
  if (typeof lessonTab === "function") lessonTab("guide", { noScroll: true });
  const gBox = document.getElementById("pt-guide-box");
  if (gBox) {
    gBox.scrollIntoView({ behavior: "smooth", block: "start" });
    showToast("📘 Marque cada etapa ao terminar de ler, ou use o botão verde no fim da aula.");
  }
}

function toggleManualVideoValidated() {
  const topicId = CURRENT_MODAL_TOPIC_ID;
  if (!topicId) return;
  if (!PR[topicId]) PR[topicId] = { s: "z", n: "", d: "" };
  if (ytVideoCompleted || (PR[topicId].vp || 0) >= 100) {
    ytVideoCompleted = false;
    PR[topicId].vp = 0;
    showToast("🔄 Progresso do vídeo resetado para acompanhar o player.");
  } else {
    ytVideoCompleted = true;
    PR[topicId].vp = 100;
    showToast("🎬 Vídeo validado como 100% assistido!");
  }
  saveLocal();
  syncSessionStudyProgressUI();
}

function initStudySessionTimer(topicId) {
  clearInterval(studySessionTimer);
  sessionSeconds = 0;
  ytCurrentTime = 0;
  ytMaxTime = 0;
  ytDuration = 0;
  ytPlayerState = -1;

  const topicInfo = (topicId && typeof TOPICS_MAP !== "undefined" && TOPICS_MAP[topicId]) || {};
  const totalCards = (typeof ptGuideCardCount === "function") ? ptGuideCardCount(topicInfo.pt_guide) : 4;

  const saved = PR[topicId] || { s: "z", n: "", d: "" };
  ytVideoCompleted = (saved.s === "e" || (saved.vp || 0) >= 100);
  guideCompleted = (saved.s === "e" || (saved.gp || 0) >= 100);
  guideReadSeconds = guideCompleted ? GUIDE_READ_TARGET_SECONDS : 0;
  guideCardsSeen = {};
  const marked = Array.isArray(saved.gc) ? saved.gc : [];
  for (let i = 1; i <= totalCards; i++) {
    guideCardsSeen[i] = guideCompleted || marked.includes(i);
  }
  notifiedVideoHalf = ytVideoCompleted;
  notifiedGuideHalf = guideCompleted;

  checkPtGuideScrollAndVisibility(false);
  syncSessionStudyProgressUI();

  studySessionTimer = setInterval(() => {
    if (document.visibilityState === "visible") sessionSeconds++;
    if (ytDuration === 0) {
      sendYoutubeListeningHandshake();
    }
    checkPtGuideScrollAndVisibility(true);
    syncSessionStudyProgressUI();
  }, 1000);
}

// Botão rápido de concluir tópico agora (100% manual)
function markTopicCompleteNow() {
  if (!CURRENT_MODAL_TOPIC_ID) return;
  window.__evSrc = "manual";
  if (!PR[CURRENT_MODAL_TOPIC_ID]) PR[CURRENT_MODAL_TOPIC_ID] = { s: "z", n: "", d: "" };
  PR[CURRENT_MODAL_TOPIC_ID].s = "e";
  PR[CURRENT_MODAL_TOPIC_ID].vp = 100;
  PR[CURRENT_MODAL_TOPIC_ID].gp = 100;
  ytVideoCompleted = true;
  guideCompleted = true;
  updateModalStatusBtn("e");
  syncSessionStudyProgressUI();
  saveLocal();
  paint();
  syncTopicToServer(CURRENT_MODAL_TOPIC_ID);
  showToast("🟢 Tópico registrado manualmente como Concluído!");
}

// =========================================================================
// PALETA DE SÍMBOLOS MATEMÁTICOS & FÓRMULAS LATEX
// =========================================================================
function toggleMathPalette(force) {
  const p = document.getElementById("math-symbols-palette");
  if (!p) return;
  const isHidden = p.style.display === "none";
  p.style.display = (force !== undefined) ? (force ? "block" : "none") : (isHidden ? "block" : "none");
}

function insertSymbol(sym) {
  const editor = document.getElementById("modal-note-editor");
  if (!editor) return;
  editor.focus();
  const start = editor.selectionStart;
  const end = editor.selectionEnd;
  const val = editor.value;
  editor.value = val.substring(0, start) + sym + val.substring(end);
  editor.selectionStart = editor.selectionEnd = start + sym.length;
  pushNoteHistory(editor.value, true);
  onNoteEditorInput();
}

function insertLatexTemplate(name) {
  let tmpl = "";
  switch(name) {
    case "vec3d":
      tmpl = "\n$$\\vec{v} = \\begin{bmatrix} x \\\\ y \\\\ z \\end{bmatrix}$$\n";
      break;
    case "matrix2x2":
      tmpl = "\n$$A = \\begin{bmatrix} a & b \\\\ c & d \\end{bmatrix}$$\n";
      break;
    case "dotprod":
      tmpl = "\n$$\\vec{u} \\cdot \\vec{v} = u_1 v_1 + u_2 v_2 + u_3 v_3 = \\|\\vec{u}\\| \\|\\vec{v}\\| \\cos(\\theta)$$\n";
      break;
    case "norm":
      tmpl = "\n$$\\|\\vec{v}\\| = \\sqrt{x^2 + y^2 + z^2}$$\n";
      break;
    case "gradient":
      tmpl = "\n$$\\nabla f = \\begin{bmatrix} \\frac{\\partial f}{\\partial x} \\\\ \\frac{\\partial f}{\\partial y} \\\\ \\frac{\\partial f}{\\partial z} \\end{bmatrix}$$\n";
      break;
    case "softmax":
      tmpl = "\n$$\\text{Softmax}(z_i) = \\frac{e^{z_i}}{\\sum_{j=1}^{K} e^{z_j}}$$\n";
      break;
    case "attention":
      tmpl = "\n$$\\text{Attention}(Q, K, V) = \\text{softmax}\\left(\\frac{QK^T}{\\sqrt{d_k}}\\right)V$$\n";
      break;
  }
  if (!tmpl) return;
  const editor = document.getElementById("modal-note-editor");
  if (editor) {
    editor.focus();
    const start = editor.selectionStart;
    const end = editor.selectionEnd;
    const val = editor.value;
    editor.value = val.substring(0, start) + tmpl + val.substring(end);
    editor.selectionStart = editor.selectionEnd = start + tmpl.length;
    onNoteEditorInput();
  }
  toggleMathPalette(false);
}

// =========================================================================
// ESTÚDIO DE VETORES & GEOMETRIA 3D (EIXOS X, Y, Z INTERATIVO)
// =========================================================================
let rotX = 0.35, rotY = 0.55;
let zoom3D = 28;
let isDragging3D = false;
let lastMouseX = 0, lastMouseY = 0;
let scene3DInitialized = false;

function open3DVectorStudio() {
  const modal = document.getElementById("modal-3d-studio");
  if (!modal) return;
  modal.hidden = false;
  modal.removeAttribute("hidden");
  modal.classList.add("active");
  modal.style.display = "flex";

  if (!scene3DInitialized) {
    init3DCanvasEvents();
    scene3DInitialized = true;
  }
  update3DScene();
}

function close3DVectorStudio() {
  const modal = document.getElementById("modal-3d-studio");
  if (!modal) return;
  modal.hidden = true;
  modal.setAttribute("hidden", "");
  modal.classList.remove("active");
  modal.style.display = "none";
}

function reset3DCamera() {
  rotX = 0.35;
  rotY = 0.55;
  zoom3D = 28;
  update3DScene();
}

function project3D(x, y, z, cx, cy) {
  const cosY = Math.cos(rotY), sinY = Math.sin(rotY);
  const x1 = x * cosY + z * sinY;
  const z1 = -x * sinY + z * cosY;

  const cosX = Math.cos(rotX), sinX = Math.sin(rotX);
  const y2 = y * cosX - z1 * sinX;
  const z2 = y * sinX + z1 * cosX;

  const dist = 500;
  const fov = dist / (dist + z2 * zoom3D * 0.4);
  const px = cx + x1 * zoom3D * fov;
  const py = cy - y2 * zoom3D * fov;
  return { x: px, y: py, z: z2 };
}

function draw3DArrowHead(ctx, from, to, color, size = 6) {
  const dx = to.x - from.x;
  const dy = to.y - from.y;
  const angle = Math.atan2(dy, dx);
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.moveTo(to.x, to.y);
  ctx.lineTo(to.x - size * 2 * Math.cos(angle - Math.PI / 6), to.y - size * 2 * Math.sin(angle - Math.PI / 6));
  ctx.lineTo(to.x - size * 2 * Math.cos(angle + Math.PI / 6), to.y - size * 2 * Math.sin(angle + Math.PI / 6));
  ctx.closePath();
  ctx.fill();
}

function draw3DCube(ctx, cx, cy, s) {
  const v = [
    [-s, -s, -s], [s, -s, -s], [s, s, -s], [-s, s, -s],
    [-s, -s, s],  [s, -s, s],  [s, s, s],  [-s, s, s]
  ].map(pt => project3D(pt[0], pt[1], pt[2], cx, cy));

  ctx.strokeStyle = "rgba(139, 92, 246, 0.45)";
  ctx.lineWidth = 1.5;
  const edges = [
    [0,1],[1,2],[2,3],[3,0],
    [4,5],[5,6],[6,7],[7,4],
    [0,4],[1,5],[2,6],[3,7]
  ];
  edges.forEach(([i, j]) => {
    ctx.beginPath();
    ctx.moveTo(v[i].x, v[i].y);
    ctx.lineTo(v[j].x, v[j].y);
    ctx.stroke();
  });
}

function draw3DPlane(ctx, cx, cy, s) {
  const corners = [
    [-s, 0, -s], [s, 0, -s], [s, 0, s], [-s, 0, s]
  ].map(pt => project3D(pt[0], pt[1], pt[2], cx, cy));

  ctx.fillStyle = "rgba(6, 182, 212, 0.15)";
  ctx.strokeStyle = "rgba(6, 182, 212, 0.6)";
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.moveTo(corners[0].x, corners[0].y);
  corners.forEach(pt => ctx.lineTo(pt.x, pt.y));
  ctx.closePath();
  ctx.fill();
  ctx.stroke();
}

function draw3DPyramid(ctx, cx, cy, s) {
  const base = [
    [-s, 0, -s], [s, 0, -s], [s, 0, s], [-s, 0, s]
  ].map(pt => project3D(pt[0], pt[1], pt[2], cx, cy));
  const apex = project3D(0, s * 1.5, 0, cx, cy);

  ctx.strokeStyle = "rgba(232, 161, 0, 0.6)";
  ctx.lineWidth = 1.5;
  ctx.beginPath();
  ctx.moveTo(base[0].x, base[0].y);
  base.forEach(pt => ctx.lineTo(pt.x, pt.y));
  ctx.closePath();
  ctx.stroke();

  base.forEach(pt => {
    ctx.beginPath();
    ctx.moveTo(pt.x, pt.y);
    ctx.lineTo(apex.x, apex.y);
    ctx.stroke();
  });
}

function draw3DSphere(ctx, cx, cy, r) {
  const p0 = project3D(0, 0, 0, cx, cy);
  ctx.strokeStyle = "rgba(47, 163, 107, 0.5)";
  ctx.lineWidth = 1.5;
  ctx.beginPath();
  ctx.arc(p0.x, p0.y, r * zoom3D, 0, Math.PI * 2);
  ctx.stroke();
}

function update3DScene() {
  const canvas = document.getElementById("canvas-3d");
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  const w = canvas.width, h = canvas.height;
  const cx = w / 2, cy = h / 2;

  // Limpar fundo escuro
  ctx.fillStyle = "#06141B";
  ctx.fillRect(0, 0, w, h);

  // Grade no plano XZ
  const showGrid = document.getElementById("v3d-show-grid")?.checked ?? true;
  if (showGrid) {
    ctx.strokeStyle = "rgba(255,255,255,0.08)";
    ctx.lineWidth = 1;
    const gridRange = 6;
    for (let i = -gridRange; i <= gridRange; i++) {
      const p1 = project3D(i, 0, -gridRange, cx, cy);
      const p2 = project3D(i, 0, gridRange, cx, cy);
      ctx.beginPath();
      ctx.moveTo(p1.x, p1.y);
      ctx.lineTo(p2.x, p2.y);
      ctx.stroke();

      const p3 = project3D(-gridRange, 0, i, cx, cy);
      const p4 = project3D(gridRange, 0, i, cx, cy);
      ctx.beginPath();
      ctx.moveTo(p3.x, p3.y);
      ctx.lineTo(p4.x, p4.y);
      ctx.stroke();
    }
  }

  // Eixos X, Y, Z
  const axisLen = 6.5;
  const p0 = project3D(0, 0, 0, cx, cy);

  // Eixo X (Vermelho)
  const px = project3D(axisLen, 0, 0, cx, cy);
  const pnx = project3D(-axisLen, 0, 0, cx, cy);
  ctx.strokeStyle = "#ef4444";
  ctx.lineWidth = 2.5;
  ctx.beginPath();
  ctx.moveTo(pnx.x, pnx.y);
  ctx.lineTo(px.x, px.y);
  ctx.stroke();
  draw3DArrowHead(ctx, p0, px, "#ef4444");
  ctx.fillStyle = "#ef4444";
  ctx.font = "bold 13px system-ui";
  ctx.fillText("+X", px.x + 8, px.y);

  // Eixo Y (Verde)
  const py = project3D(0, axisLen, 0, cx, cy);
  const pny = project3D(0, -axisLen, 0, cx, cy);
  ctx.strokeStyle = "#10b981";
  ctx.lineWidth = 2.5;
  ctx.beginPath();
  ctx.moveTo(pny.x, pny.y);
  ctx.lineTo(py.x, py.y);
  ctx.stroke();
  draw3DArrowHead(ctx, p0, py, "#10b981");
  ctx.fillStyle = "#10b981";
  ctx.fillText("+Y", py.x + 8, py.y);

  // Eixo Z (Azul)
  const pz = project3D(0, 0, axisLen, cx, cy);
  const pnz = project3D(0, 0, -axisLen, cx, cy);
  ctx.strokeStyle = "#3b82f6";
  ctx.lineWidth = 2.5;
  ctx.beginPath();
  ctx.moveTo(pnz.x, pnz.y);
  ctx.lineTo(pz.x, pz.y);
  ctx.stroke();
  draw3DArrowHead(ctx, p0, pz, "#3b82f6");
  ctx.fillStyle = "#3b82f6";
  ctx.fillText("+Z", pz.x + 8, pz.y);

  // Formas Geométricas 3D Opcionais
  const shape = document.getElementById("v3d-shape-select")?.value || "cube";
  if (shape === "cube") draw3DCube(ctx, cx, cy, 3);
  else if (shape === "plane") draw3DPlane(ctx, cx, cy, 4);
  else if (shape === "pyramid") draw3DPyramid(ctx, cx, cy, 3);
  else if (shape === "sphere") draw3DSphere(ctx, cx, cy, 2.5);

  // Vetor 1 (Roxo)
  const x1 = parseFloat(document.getElementById("v3d-x1")?.value || 3);
  const y1 = parseFloat(document.getElementById("v3d-y1")?.value || 4);
  const z1 = parseFloat(document.getElementById("v3d-z1")?.value || 2);
  const pv1 = project3D(x1, y1, z1, cx, cy);

  ctx.strokeStyle = "#a855f7";
  ctx.lineWidth = 4;
  ctx.beginPath();
  ctx.moveTo(p0.x, p0.y);
  ctx.lineTo(pv1.x, pv1.y);
  ctx.stroke();
  draw3DArrowHead(ctx, p0, pv1, "#a855f7", 8);
  ctx.fillStyle = "#c084fc";
  ctx.font = "bold 13px system-ui";
  ctx.fillText(`v1 [${x1}, ${y1}, ${z1}]`, pv1.x + 10, pv1.y - 6);

  // Vetor 2 (Ciano)
  const x2 = parseFloat(document.getElementById("v3d-x2")?.value || 1);
  const y2 = parseFloat(document.getElementById("v3d-y2")?.value || 0);
  const z2 = parseFloat(document.getElementById("v3d-z2")?.value || 3);
  const pv2 = project3D(x2, y2, z2, cx, cy);

  ctx.strokeStyle = "#06b6d4";
  ctx.lineWidth = 4;
  ctx.beginPath();
  ctx.moveTo(p0.x, p0.y);
  ctx.lineTo(pv2.x, pv2.y);
  ctx.stroke();
  draw3DArrowHead(ctx, p0, pv2, "#06b6d4", 8);
  ctx.fillStyle = "#22d3ee";
  ctx.fillText(`v2 [${x2}, ${y2}, ${z2}]`, pv2.x + 10, pv2.y - 6);

  // Cálculos Vetoriais
  const norm1 = Math.sqrt(x1*x1 + y1*y1 + z1*z1);
  const norm2 = Math.sqrt(x2*x2 + y2*y2 + z2*z2);
  const dot = x1*x2 + y1*y2 + z1*z2;
  const cosTheta = Math.max(-1, Math.min(1, dot / ((norm1 * norm2) || 1)));
  const angleDeg = (Math.acos(cosTheta) * 180 / Math.PI).toFixed(1);

  const elNorm1 = document.getElementById("v3d-norm-1");
  if (elNorm1) elNorm1.textContent = `||v1|| = ${norm1.toFixed(2)}`;
  const elNorm2 = document.getElementById("v3d-norm-2");
  if (elNorm2) elNorm2.textContent = `||v2|| = ${norm2.toFixed(2)}`;
  const elDot = document.getElementById("v3d-dot-prod");
  if (elDot) elDot.textContent = dot.toFixed(2);
  const elAngle = document.getElementById("v3d-angle");
  if (elAngle) elAngle.textContent = `${angleDeg}° (${(dot > 0 ? "Ângulo Agudo" : dot < 0 ? "Ângulo Obtuso" : "Ortogonais / Perpendiculares")})`;
}

function init3DCanvasEvents() {
  const canvas = document.getElementById("canvas-3d");
  if (!canvas) return;

  canvas.addEventListener("mousedown", e => {
    isDragging3D = true;
    lastMouseX = e.clientX;
    lastMouseY = e.clientY;
  });

  window.addEventListener("mousemove", e => {
    if (!isDragging3D) return;
    const dx = e.clientX - lastMouseX;
    const dy = e.clientY - lastMouseY;
    rotY += dx * 0.01;
    rotX += dy * 0.01;
    rotX = Math.max(-Math.PI / 2 + 0.1, Math.min(Math.PI / 2 - 0.1, rotX));
    lastMouseX = e.clientX;
    lastMouseY = e.clientY;
    update3DScene();
  });

  window.addEventListener("mouseup", () => { isDragging3D = false; });

  canvas.addEventListener("wheel", e => {
    zoom3D = Math.max(12, Math.min(55, zoom3D - e.deltaY * 0.03));
    update3DScene();
    e.preventDefault();
  }, { passive: false });

  // Touch para dispositivos móveis
  canvas.addEventListener("touchstart", e => {
    if (e.touches.length === 1) {
      isDragging3D = true;
      lastMouseX = e.touches[0].clientX;
      lastMouseY = e.touches[0].clientY;
    }
  });

  canvas.addEventListener("touchmove", e => {
    if (!isDragging3D || e.touches.length !== 1) return;
    const dx = e.touches[0].clientX - lastMouseX;
    const dy = e.touches[0].clientY - lastMouseY;
    rotY += dx * 0.012;
    rotX += dy * 0.012;
    lastMouseX = e.touches[0].clientX;
    lastMouseY = e.touches[0].clientY;
    update3DScene();
    e.preventDefault();
  }, { passive: false });

  canvas.addEventListener("touchend", () => { isDragging3D = false; });
}

function insert3DSnapshotToNotes() {
  const canvas = document.getElementById("canvas-3d");
  if (!canvas) return;
  const dataUrl = canvas.toDataURL("image/png");

  const x1 = document.getElementById("v3d-x1")?.value || 3;
  const y1 = document.getElementById("v3d-y1")?.value || 4;
  const z1 = document.getElementById("v3d-z1")?.value || 2;
  const x2 = document.getElementById("v3d-x2")?.value || 1;
  const y2 = document.getElementById("v3d-y2")?.value || 0;
  const z2 = document.getElementById("v3d-z2")?.value || 3;
  const dot = document.getElementById("v3d-dot-prod")?.textContent || "";
  const angle = document.getElementById("v3d-angle")?.textContent || "";

  const snippet = `\n\n![Gráfico Vetorial 3D (Eixos X, Y, Z)](${dataUrl})\n\n> 📐 **Análise Geométrica 3D:**\n> - $\\vec{v}_1 = \\begin{bmatrix} ${x1} \\\\ ${y1} \\\\ ${z1} \\end{bmatrix}$, $\\vec{v}_2 = \\begin{bmatrix} ${x2} \\\\ ${y2} \\\\ ${z2} \\end{bmatrix}$\n> - **Produto Escalar $\\vec{v}_1 \\cdot \\vec{v}_2$:** ${dot} | **Ângulo $\\theta$:** ${angle}\n\n`;

  const editor = document.getElementById("modal-note-editor");
  if (editor) {
    editor.value += snippet;
    pushNoteHistory(editor.value, true);
    onNoteEditorInput();
  }
  close3DVectorStudio();
  showToast("📸 Gráfico 3D inserido nas suas anotações com sucesso!");
}

// =========================================================================
// LOUSA DE DESENHO GEOMÉTRICO 2D (WHITEBOARD CANVAS)
// =========================================================================
let currentDrawTool = "pen";
let currentDrawColor = "#8b5cf6";
let isDrawingWhiteboard = false;
let drawStartX = 0, drawStartY = 0;
let whiteboardSnapshot = null;
let whiteboardInitialized = false;

function openWhiteboardDrawer() {
  const modal = document.getElementById("modal-draw-studio");
  if (!modal) return;
  modal.hidden = false;
  modal.removeAttribute("hidden");
  modal.classList.add("active");
  modal.style.display = "flex";

  if (!whiteboardInitialized) {
    initWhiteboardEvents();
    clearWhiteboard();
    whiteboardInitialized = true;
  }
}

function closeWhiteboardDrawer() {
  const modal = document.getElementById("modal-draw-studio");
  if (!modal) return;
  modal.hidden = true;
  modal.setAttribute("hidden", "");
  modal.classList.remove("active");
  modal.style.display = "none";
}

function setDrawTool(tool) {
  currentDrawTool = tool;
  document.querySelectorAll(".draw-tool-btn").forEach(b => {
    b.classList.toggle("active", b.dataset.tool === tool);
  });
}

function setDrawColor(color) {
  currentDrawColor = color;
  document.querySelectorAll(".color-dot").forEach(d => {
    d.classList.toggle("active", d.style.background === color);
  });
}

function clearWhiteboard() {
  const canvas = document.getElementById("whiteboard-canvas");
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  ctx.fillStyle = "#11212D";
  ctx.fillRect(0, 0, canvas.width, canvas.height);
}

function initWhiteboardEvents() {
  const canvas = document.getElementById("whiteboard-canvas");
  if (!canvas) return;
  const ctx = canvas.getContext("2d");

  function getPos(e) {
    const rect = canvas.getBoundingClientRect();
    const clientX = e.touches ? e.touches[0].clientX : e.clientX;
    const clientY = e.touches ? e.touches[0].clientY : e.clientY;
    return {
      x: (clientX - rect.left) * (canvas.width / rect.width),
      y: (clientY - rect.top) * (canvas.height / rect.height)
    };
  }

  function start(e) {
    isDrawingWhiteboard = true;
    const pos = getPos(e);
    drawStartX = pos.x;
    drawStartY = pos.y;
    whiteboardSnapshot = ctx.getImageData(0, 0, canvas.width, canvas.height);

    ctx.strokeStyle = currentDrawColor;
    ctx.lineWidth = 3;
    ctx.lineCap = "round";

    if (currentDrawTool === "pen") {
      ctx.beginPath();
      ctx.moveTo(pos.x, pos.y);
    }
  }

  function move(e) {
    if (!isDrawingWhiteboard) return;
    const pos = getPos(e);

    if (currentDrawTool === "pen") {
      ctx.lineTo(pos.x, pos.y);
      ctx.stroke();
    } else {
      ctx.putImageData(whiteboardSnapshot, 0, 0);
      ctx.beginPath();
      ctx.strokeStyle = currentDrawColor;
      ctx.lineWidth = 3;

      if (currentDrawTool === "line") {
        ctx.moveTo(drawStartX, drawStartY);
        ctx.lineTo(pos.x, pos.y);
        ctx.stroke();
      } else if (currentDrawTool === "arrow") {
        ctx.moveTo(drawStartX, drawStartY);
        ctx.lineTo(pos.x, pos.y);
        ctx.stroke();
        draw3DArrowHead(ctx, { x: drawStartX, y: drawStartY }, { x: pos.x, y: pos.y }, currentDrawColor, 7);
      } else if (currentDrawTool === "rect") {
        ctx.strokeRect(drawStartX, drawStartY, pos.x - drawStartX, pos.y - drawStartY);
      } else if (currentDrawTool === "circle") {
        const rad = Math.hypot(pos.x - drawStartX, pos.y - drawStartY);
        ctx.arc(drawStartX, drawStartY, rad, 0, Math.PI * 2);
        ctx.stroke();
      } else if (currentDrawTool === "axes") {
        // Desenha eixos cartesianos X e Y a partir do ponto inicial
        ctx.moveTo(drawStartX - 100, drawStartY);
        ctx.lineTo(drawStartX + 100, drawStartY);
        ctx.stroke();
        draw3DArrowHead(ctx, {x: drawStartX, y: drawStartY}, {x: drawStartX + 100, y: drawStartY}, currentDrawColor, 6);

        ctx.moveTo(drawStartX, drawStartY + 100);
        ctx.lineTo(drawStartX, drawStartY - 100);
        ctx.stroke();
        draw3DArrowHead(ctx, {x: drawStartX, y: drawStartY}, {x: drawStartX, y: drawStartY - 100}, currentDrawColor, 6);
      }
    }
    if (e.cancelable) e.preventDefault();
  }

  function end() {
    isDrawingWhiteboard = false;
  }

  canvas.addEventListener("mousedown", start);
  canvas.addEventListener("mousemove", move);
  canvas.addEventListener("mouseup", end);
  canvas.addEventListener("mouseleave", end);

  canvas.addEventListener("touchstart", start, { passive: false });
  canvas.addEventListener("touchmove", move, { passive: false });
  canvas.addEventListener("touchend", end);
}

function insertWhiteboardToNotes() {
  const canvas = document.getElementById("whiteboard-canvas");
  if (!canvas) return;
  const dataUrl = canvas.toDataURL("image/png");
  const snippet = `\n\n![Esquema / Desenho Geométrico](${dataUrl})\n\n`;

  const editor = document.getElementById("modal-note-editor");
  if (editor) {
    editor.value += snippet;
    pushNoteHistory(editor.value, true);
    onNoteEditorInput();
  }
  closeWhiteboardDrawer();
  showToast("📥 Desenho inserido nas suas anotações com sucesso!");
}


// =========================================================================
// 1. GERENCIADOR DE HISTÓRICO UNDO / REDO (CTRL + Z / CTRL + Y)
// =========================================================================
let noteHistoryStack = [];
let noteHistoryIndex = -1;
let noteHistoryDebounce = null;
const MAX_HISTORY = 100;

function initNoteHistory(initialVal) {
  noteHistoryStack = [initialVal || ""];
  noteHistoryIndex = 0;
  updateUndoRedoButtons();

  const editor = document.getElementById("modal-note-editor");
  if (editor && !editor._hasHistoryListener) {
    editor._hasHistoryListener = true;
    editor.addEventListener("keydown", (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "z") {
        e.preventDefault();
        if (e.shiftKey) {
          redoNote();
        } else {
          undoNote();
        }
      } else if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "y") {
        e.preventDefault();
        redoNote();
      }
    });
  }
}

function pushNoteHistory(val, immediate) {
  if (noteHistoryIndex >= 0 && noteHistoryStack[noteHistoryIndex] === val) return;

  if (immediate) {
    clearTimeout(noteHistoryDebounce);
    _recordHistory(val);
  } else {
    clearTimeout(noteHistoryDebounce);
    noteHistoryDebounce = setTimeout(() => {
      _recordHistory(val);
    }, 350);
  }
}

function _recordHistory(val) {
  noteHistoryStack = noteHistoryStack.slice(0, noteHistoryIndex + 1);
  noteHistoryStack.push(val);
  if (noteHistoryStack.length > MAX_HISTORY) {
    noteHistoryStack.shift();
  }
  noteHistoryIndex = noteHistoryStack.length - 1;
  updateUndoRedoButtons();
}

function undoNote() {
  if (noteHistoryIndex > 0) {
    noteHistoryIndex--;
    applyHistoryToEditor(noteHistoryStack[noteHistoryIndex]);
    showToast("↩ Desfeito");
  }
}

function redoNote() {
  if (noteHistoryIndex < noteHistoryStack.length - 1) {
    noteHistoryIndex++;
    applyHistoryToEditor(noteHistoryStack[noteHistoryIndex]);
    showToast("↪ Refeito");
  }
}

function applyHistoryToEditor(val) {
  const editor = document.getElementById("modal-note-editor");
  if (!editor) return;
  editor.value = val;
  updateUndoRedoButtons();
  if (typeof renderModalPreview === "function") renderModalPreview(val);
  if (typeof updateNoteStats === "function") updateNoteStats(val);

  if (CURRENT_MODAL_TOPIC_ID) {
    if (!PR[CURRENT_MODAL_TOPIC_ID]) PR[CURRENT_MODAL_TOPIC_ID] = { s: "z", n: "", d: "" };
    PR[CURRENT_MODAL_TOPIC_ID].n = val;
    saveLocal();
    if (typeof syncTopicToServer === "function") syncTopicToServer(CURRENT_MODAL_TOPIC_ID);
  }
}

function updateUndoRedoButtons() {
  const uBtn = document.getElementById("tb-btn-undo");
  const rBtn = document.getElementById("tb-btn-redo");
  if (uBtn) {
    const canUndo = noteHistoryIndex > 0;
    uBtn.disabled = !canUndo;
    uBtn.style.opacity = canUndo ? "1" : "0.35";
  }
  if (rBtn) {
    const canRedo = noteHistoryIndex < noteHistoryStack.length - 1;
    rBtn.disabled = !canRedo;
    rBtn.style.opacity = canRedo ? "1" : "0.35";
  }
}

// =========================================================================
// 2. DIVISÓRIA ARRASTÁVEL ENTRE VÍDEO E ANOTAÇÕES (SPLIT RESIZER)
// =========================================================================
function initSplitResizer() {
  const resizer = document.getElementById("study-split-resizer");
  const container = document.getElementById("study-columns-layout");
  const leftCol = document.getElementById("study-player-sect");
  const rightCol = document.getElementById("study-notes-col");
  if (!resizer || !container || !leftCol || !rightCol) return;

  try {
    const savedRatio = localStorage.getItem("roteiro-split-ratio");
    if (savedRatio && window.innerWidth > 1040) {
      const r = parseFloat(savedRatio);
      if (r >= 20 && r <= 80) {
        leftCol.style.flex = `0 0 ${r}%`;
        leftCol.style.width = `${r}%`;
        leftCol.style.maxWidth = `${r}%`;
        rightCol.style.flex = `1 1 ${100 - r}%`;
        rightCol.style.width = `${100 - r}%`;
      }
    }
  } catch(e) {}

  let isDragging = false;

  resizer.addEventListener("mousedown", (e) => {
    if (window.innerWidth <= 1040) return;
    isDragging = true;
    document.body.style.cursor = "col-resize";
    document.body.style.userSelect = "none";
    resizer.classList.add("dragging");
    const iframe = document.getElementById("modal-video-iframe");
    if (iframe) iframe.style.pointerEvents = "none";
  });

  document.addEventListener("mousemove", (e) => {
    if (!isDragging) return;
    const rect = container.getBoundingClientRect();
    const offsetX = e.clientX - rect.left;
    let pct = (offsetX / rect.width) * 100;
    pct = Math.max(22, Math.min(78, pct));

    leftCol.style.flex = `0 0 ${pct}%`;
    leftCol.style.width = `${pct}%`;
    leftCol.style.maxWidth = `${pct}%`;
    rightCol.style.flex = `1 1 ${100 - pct}%`;
    rightCol.style.width = `${100 - pct}%`;
  });

  document.addEventListener("mouseup", () => {
    if (isDragging) {
      isDragging = false;
      document.body.style.cursor = "";
      document.body.style.userSelect = "";
      resizer.classList.remove("dragging");
      const iframe = document.getElementById("modal-video-iframe");
      if (iframe) iframe.style.pointerEvents = "auto";

      const rect = container.getBoundingClientRect();
      const leftRect = leftCol.getBoundingClientRect();
      const pct = Math.round((leftRect.width / rect.width) * 100);
      try { localStorage.setItem("roteiro-split-ratio", pct); } catch(e) {}
    }
  });

  resizer.addEventListener("dblclick", () => {
    leftCol.style.flex = "0 0 50%";
    leftCol.style.width = "50%";
    leftCol.style.maxWidth = "50%";
    rightCol.style.flex = "1 1 50%";
    rightCol.style.width = "50%";
    try { localStorage.setItem("roteiro-split-ratio", "50"); } catch(e) {}
    showToast("Divisão resetada para 50% / 50%");
  });
}

// =========================================================================
// 3. MARCADORES DE TEMPO INTERATIVOS NO VÍDEO (TIMESTAMPS & SEEK)
// =========================================================================
function formatSeconds(sec) {
  const m = Math.floor(sec / 60);
  const s = Math.floor(sec % 60);
  return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
}

function seekVideoToSeconds(sec) {
  const iframe = document.getElementById("modal-video-iframe");
  if (!iframe) return;

  let s = 0;
  if (typeof sec === "number") {
    s = sec;
  } else if (typeof sec === "string") {
    const parts = sec.trim().split(":").map(Number);
    if (parts.length === 2) s = parts[0] * 60 + parts[1];
    else if (parts.length === 3) s = parts[0] * 3600 + parts[1] * 60 + parts[2];
    else s = Number(sec) || 0;
  }

  try {
    iframe.contentWindow.postMessage(JSON.stringify({
      event: "command",
      func: "seekTo",
      args: [s, true]
    }), "*");
  } catch(e) {}

  showToast(`⏩ Vídeo avançado para ${formatSeconds(s)}`);
}

function insertTimestampToNotes() {
  const editor = document.getElementById("modal-note-editor");
  if (!editor) return;
  editor.focus();

  const cur = (typeof ytCurrentTime === "number" && ytCurrentTime > 0) ? ytCurrentTime : (sessionSeconds || 0);
  const stamp = `⏱️ [${formatSeconds(cur)}] `;

  const start = editor.selectionStart;
  const end = editor.selectionEnd;
  const text = editor.value;
  editor.value = text.substring(0, start) + stamp + text.substring(end);
  editor.selectionStart = editor.selectionEnd = start + stamp.length;
  pushNoteHistory(editor.value, true);
  onNoteEditorInput();
  showToast(`Marcador ${stamp.trim()} inserido!`);
}

// =========================================================================
// 4. PRONÚNCIA EM INGLÊS NATIVO (TEXT-TO-SPEECH)
// =========================================================================
function speakSelectedText(lang = "en-US") {
  if (!window.speechSynthesis) {
    showToast("⚠️ Navegador sem suporte a síntese de voz");
    return;
  }

  const editor = document.getElementById("modal-note-editor");
  let selected = "";
  if (editor && editor.selectionStart !== editor.selectionEnd) {
    selected = editor.value.substring(editor.selectionStart, editor.selectionEnd).trim();
  }
  if (!selected && window.getSelection) {
    selected = window.getSelection().toString().trim();
  }
  if (!selected) {
    const titleEl = document.getElementById("modal-topic-title");
    selected = titleEl ? titleEl.textContent : "";
  }

  if (!selected) {
    showToast("Selecione um texto para ouvir a pronúncia");
    return;
  }

  window.speechSynthesis.cancel();
  const u = new SpeechSynthesisUtterance(selected);
  u.lang = lang;
  u.rate = 0.95;
  window.speechSynthesis.speak(u);
  showToast(`🔊 Ouvindo pronúncia: "${selected.slice(0, 32)}${selected.length > 32 ? '...' : ''}"`);
}

// =========================================================================
// 7. CALCULADORA DE MATRIZES E VETORES (ÁLGEBRA LINEAR)
// =========================================================================
let lastCalculatedLatex = "";
let lastCalculatedVectorLatex = "";

function openMatrixCalculator() {
  const modal = document.getElementById("modal-matrix-calc");
  if (modal) {
    modal.hidden = false;
    modal.removeAttribute("hidden");
    modal.style.display = "flex";
  }
}

function closeMatrixCalculator() {
  const modal = document.getElementById("modal-matrix-calc");
  if (modal) modal.style.display = "none";
}

function setCalcTab(tab) {
  document.querySelectorAll(".calc-tab-btn").forEach(b => b.classList.toggle("active", b.dataset.tab === tab));
  document.querySelectorAll(".calc-tab-pane").forEach(p => p.classList.toggle("active", p.id === `calc-pane-${tab}`));
}

function calculateMatrix(op) {
  const a00 = parseFloat(document.getElementById("m-a00")?.value || 0);
  const a01 = parseFloat(document.getElementById("m-a01")?.value || 0);
  const a10 = parseFloat(document.getElementById("m-a10")?.value || 0);
  const a11 = parseFloat(document.getElementById("m-a11")?.value || 0);

  const b00 = parseFloat(document.getElementById("m-b00")?.value || 0);
  const b01 = parseFloat(document.getElementById("m-b01")?.value || 0);
  const b10 = parseFloat(document.getElementById("m-b10")?.value || 0);
  const b11 = parseFloat(document.getElementById("m-b11")?.value || 0);

  let resLatex = "";

  if (op === "detA") {
    const det = (a00 * a11) - (a01 * a10);
    resLatex = `\\det(A) = (${a00} \\times ${a11}) - (${a01} \\times ${a10}) = ${det.toFixed(2)}`;
  } else if (op === "add") {
    const r00 = a00 + b00, r01 = a01 + b01, r10 = a10 + b10, r11 = a11 + b11;
    resLatex = `A + B = \\begin{bmatrix} ${r00} & ${r01} \\\\ ${r10} & ${r11} \\end{bmatrix}`;
  } else if (op === "mul") {
    const r00 = (a00 * b00) + (a01 * b10);
    const r01 = (a00 * b01) + (a01 * b11);
    const r10 = (a10 * b00) + (a11 * b10);
    const r11 = (a10 * b01) + (a11 * b11);
    resLatex = `A \\times B = \\begin{bmatrix} ${r00} & ${r01} \\\\ ${r10} & ${r11} \\end{bmatrix}`;
  } else if (op === "invA") {
    const det = (a00 * a11) - (a01 * a10);
    if (Math.abs(det) < 1e-9) {
      resLatex = `\\text{Matriz A não possui inversa } (\\det(A) = 0)`;
    } else {
      const invDet = 1 / det;
      const i00 = (a11 * invDet).toFixed(2);
      const i01 = (-a01 * invDet).toFixed(2);
      const i10 = (-a10 * invDet).toFixed(2);
      const i11 = (a00 * invDet).toFixed(2);
      resLatex = `A^{-1} = \\frac{1}{${det.toFixed(2)}} \\begin{bmatrix} ${a11} & ${-a01} \\\\ ${-a10} & ${a00} \\end{bmatrix} = \\begin{bmatrix} ${i00} & ${i01} \\\\ ${i10} & ${i11} \\end{bmatrix}`;
    }
  } else if (op === "transA") {
    resLatex = `A^T = \\begin{bmatrix} ${a00} & ${a10} \\\\ ${a01} & ${a11} \\end{bmatrix}`;
  }

  lastCalculatedLatex = resLatex;
  const resBox = document.getElementById("calc-matrix-result");
  if (resBox) {
    resBox.innerHTML = `$$${resLatex}$$`;
    if (window.renderMathInElement) {
      window.renderMathInElement(resBox, { delimiters: [{ left: "$$", right: "$$", display: true }] });
    }
  }
}

function calculateVectorOp(op) {
  const u1 = parseFloat(document.getElementById("v-u1")?.value || 0);
  const u2 = parseFloat(document.getElementById("v-u2")?.value || 0);
  const u3 = parseFloat(document.getElementById("v-u3")?.value || 0);

  const v1 = parseFloat(document.getElementById("v-v1")?.value || 0);
  const v2 = parseFloat(document.getElementById("v-v2")?.value || 0);
  const v3 = parseFloat(document.getElementById("v-v3")?.value || 0);

  let resLatex = "";

  if (op === "dot") {
    const dot = (u1 * v1) + (u2 * v2) + (u3 * v3);
    resLatex = `\\vec{u} \\cdot \\vec{v} = (${u1} \\times ${v1}) + (${u2} \\times ${v2}) + (${u3} \\times ${v3}) = ${dot.toFixed(2)}`;
  } else if (op === "cross") {
    const c1 = (u2 * v3) - (u3 * v2);
    const c2 = (u3 * v1) - (u1 * v3);
    const c3 = (u1 * v2) - (u2 * v1);
    resLatex = `\\vec{u} \\times \\vec{v} = \\begin{bmatrix} ${c1.toFixed(2)} \\\\ ${c2.toFixed(2)} \\\\ ${c3.toFixed(2)} \\end{bmatrix}`;
  } else if (op === "angle") {
    const dot = (u1 * v1) + (u2 * v2) + (u3 * v3);
    const normU = Math.sqrt(u1*u1 + u2*u2 + u3*u3);
    const normV = Math.sqrt(v1*v1 + v2*v2 + v3*v3);
    if (normU === 0 || normV === 0) {
      resLatex = `\\text{Vetor nulo não possui ângulo definido}`;
    } else {
      const cosTheta = Math.max(-1, Math.min(1, dot / (normU * normV)));
      const deg = (Math.acos(cosTheta) * 180 / Math.PI).toFixed(1);
      resLatex = `\\cos(\\theta) = \\frac{${dot.toFixed(2)}}{${normU.toFixed(2)} \\times ${normV.toFixed(2)}} \\implies \\theta = ${deg}^\\circ`;
    }
  }

  lastCalculatedVectorLatex = resLatex;
  const resBox = document.getElementById("calc-vector-result");
  if (resBox) {
    resBox.innerHTML = `$$${resLatex}$$`;
    if (window.renderMathInElement) {
      window.renderMathInElement(resBox, { delimiters: [{ left: "$$", right: "$$", display: true }] });
    }
  }
}

function insertMatrixResultToNotes() {
  if (!lastCalculatedLatex) {
    showToast("Faça uma operação com matrizes primeiro!");
    return;
  }
  const editor = document.getElementById("modal-note-editor");
  if (!editor) return;
  editor.focus();
  const md = `\n$$${lastCalculatedLatex}$$\n`;
  const start = editor.selectionStart;
  editor.value = editor.value.substring(0, start) + md + editor.value.substring(start);
  editor.selectionStart = editor.selectionEnd = start + md.length;
  pushNoteHistory(editor.value, true);
  onNoteEditorInput();
  closeMatrixCalculator();
  showToast("📥 Solução LaTeX inserida na anotação!");
}

function insertVectorResultToNotes() {
  if (!lastCalculatedVectorLatex) {
    showToast("Faça uma operação com vetores primeiro!");
    return;
  }
  const editor = document.getElementById("modal-note-editor");
  if (!editor) return;
  editor.focus();
  const md = `\n$$${lastCalculatedVectorLatex}$$\n`;
  const start = editor.selectionStart;
  editor.value = editor.value.substring(0, start) + md + editor.value.substring(start);
  editor.selectionStart = editor.selectionEnd = start + md.length;
  pushNoteHistory(editor.value, true);
  onNoteEditorInput();
  closeMatrixCalculator();
  showToast("📥 Solução vetorial inserida na anotação!");
}

// =========================================================================
// 8. EXPORTAÇÃO DO CADERNO (MARKDOWN, PDF IMPRIMÍVEL E BACKUP JSON)
// =========================================================================
function openExportModal() {
  const modal = document.getElementById("modal-export-notebook");
  if (modal) {
    modal.hidden = false;
    modal.removeAttribute("hidden");
    modal.style.display = "flex";
  }
}

function closeExportModal() {
  const modal = document.getElementById("modal-export-notebook");
  if (modal) modal.style.display = "none";
}

function exportNotebookMarkdown() {
  let md = `# 📚 Caderno Completo de Estudos - ${document.title}\n`;
  md += `> Gerado em: ${new Date().toLocaleDateString("pt-BR")} | Ecossistema Roteiro de IA\n\n---\n\n`;

  let count = 0;
  for (const tid in PR) {
    const item = PR[tid];
    if (item && item.n && item.n.trim()) {
      count++;
      const info = (typeof TOPICS_MAP !== "undefined" && TOPICS_MAP[tid]) || {};
      const statusLabel = item.s === "e" ? "🟢 Concluído" : item.s === "r" ? "🟡 Em andamento" : "🔴 Do zero";
      md += `## 📌 ${info.title || tid}\n`;
      md += `**Status:** ${statusLabel} | **ID:** \`${tid}\`\n\n`;
      if (info.url) md += `* **Vídeo Aula:** ${info.url}\n`;
      if (info.doc_url) md += `* **Material / Docs:** ${info.doc_url}\n`;
      md += `\n### 📝 Anotações & Exercícios:\n\n${item.n.trim()}\n\n---\n\n`;
    }
  }

  if (count === 0) {
    alert("Você ainda não tem anotações registradas para exportar!");
    return;
  }

  const blob = new Blob([md], { type: "text/markdown;charset=utf-8" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = `caderno-estudos-${TRACK_ID || 'roteiro'}.md`;
  a.click();
  showToast(`📥 Caderno com ${count} tópicos exportado em Markdown!`);
  closeExportModal();
}

function exportNotebookPrint() {
  let html = `<!DOCTYPE html><html><head><meta charset="utf-8"><title>Caderno de Estudos - ${document.title}</title>`;
  html += `<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.css">`;
  html += `<style>body{font-family:system-ui,-apple-system,sans-serif;line-height:1.6;padding:40px;max-width:850px;margin:auto;color:#111}h1{border-bottom:2px solid #333;padding-bottom:10px}h2{color:#4f46e5;margin-top:30px}pre{background:#f3f4f6;padding:12px;border-radius:6px;overflow-x:auto}table{border-collapse:collapse;width:100%}th,td{border:1px solid #ddd;padding:8px}@media print{body{padding:0}}</style></head><body>`;
  html += `<h1>📚 Caderno de Estudos - ${document.title}</h1>`;

  let count = 0;
  for (const tid in PR) {
    const item = PR[tid];
    if (item && item.n && item.n.trim()) {
      count++;
      const info = (typeof TOPICS_MAP !== "undefined" && TOPICS_MAP[tid]) || {};
      html += `<h2>${count}. ${info.title || tid}</h2>`;
      html += `<div>${parseMarkdown(item.n)}</div><hr>`;
    }
  }

  if (count === 0) {
    alert("Você ainda não tem anotações registradas para exportar!");
    return;
  }

  html += "<scr" + "ipt src=\"https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.js\"></scr" + "ipt>";
  html += "<scr" + "ipt src=\"https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/contrib/auto-render.min.js\"></scr" + "ipt>";
  html += "<scr" + "ipt>renderMathInElement(document.body); setTimeout(()=>window.print(), 600);</scr" + "ipt></body></html>";

  const w = window.open("", "_blank");
  if (w) {
    w.document.write(html);
    w.document.close();
  }
  closeExportModal();
}

function exportBackupJson() {
  const data = {
    exportDate: new Date().toISOString(),
    track: TRACK_ID,
    progress: PR
  };
  const blob = new Blob([JSON.stringify(data, null, 2)], { type: "application/json" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = `backup-${TRACK_ID}-roteiro.json`;
  a.click();
  showToast("💾 Backup JSON baixado com sucesso!");
  closeExportModal();
}

"""

try:
    from lesson_v2_assets import LESSON_V2_JS
    STUDIO_JS = STUDIO_JS + "\n" + LESSON_V2_JS
except ImportError:
    pass

