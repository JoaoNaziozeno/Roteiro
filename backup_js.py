# -*- coding: utf-8 -*-
"""
Backup do progresso (BK): junta tudo o que o Roteiro guarda neste navegador num arquivo .json e,
no sentido contrário, confere e carrega um arquivo desses.

Fica de fora só o que é de login e de controle da nuvem (token, e-mail lembrado, endereço da Lambda,
marcas de sincronização): o backup leva o estudo, não a sessão.
"""

BACKUP_JS = r"""
// =========================================================================
// BACKUP DO PROGRESSO (exportar e importar um arquivo .json)
// =========================================================================
var BK = (function () {
  var APP = "roteiro", TIPO = "backup", VERSAO = 1;
  var LAST_KEY = "roteiro-ultimo-backup";
  var SKIP = {
    "roteiro_auth_user": 1, "roteiro_aws_config": 1, "roteiro_data_owner": 1, "roteiro_saved_email": 1,
    "roteiro_redirect_after_login": 1, "roteiro_password_hash": 1, "roteiro_aws_last_sync": 1,
    "roteiro-sync-base": 1, "roteiro-admin-rev": 1, "roteiro_admin_session": 1, "roteiro-ultimo-backup": 1
  };
  function keep(k) { return !!k && /^roteiro[-_]/.test(k) && !SKIP[k]; }
  function pad(n) { return (n < 10 ? "0" : "") + n; }
  function ymd(d) { return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate()); }
  function json(dados, k, def) {
    try { var v = JSON.parse(dados[k]); return v == null ? def : v; } catch (e) { return def; }
  }

  // Tudo o que é do estudo, como texto (do jeito que está no localStorage).
  function collect() {
    var out = {};
    for (var i = 0; i < localStorage.length; i++) {
      var k = localStorage.key(i);
      if (keep(k)) out[k] = localStorage.getItem(k);
    }
    return out;
  }

  function build(nome, now) {
    var d = new Date(now || Date.now());
    return {
      arquivo: "roteiro-backup-" + ymd(d) + ".json",
      pacote: { app: APP, tipo: TIPO, versao: VERSAO, exportado_em: d.toISOString(), nome: nome || "", dados: collect() }
    };
  }

  // Confere um arquivo lido. Retorna { ok, pacote } ou { ok: false, erro }.
  function parse(texto) {
    var p;
    try { p = JSON.parse(texto); } catch (e) { return { ok: false, erro: "O arquivo não é um JSON válido." }; }
    if (!p || p.app !== APP || p.tipo !== TIPO || typeof p.dados !== "object" || !p.dados)
      return { ok: false, erro: "Este arquivo não é um backup do Roteiro." };
    if ((p.versao | 0) > VERSAO) return { ok: false, erro: "Este backup é de uma versão mais nova do Roteiro." };
    var dados = {}, n = 0;
    for (var k in p.dados) if (keep(k) && typeof p.dados[k] === "string") { dados[k] = p.dados[k]; n++; }
    if (!n) return { ok: false, erro: "O backup está vazio." };
    return { ok: true, pacote: { exportado_em: p.exportado_em || "", nome: p.nome || "", dados: dados } };
  }

  // Números para mostrar antes de importar.
  function summary(dados) {
    var prog = json(dados, "roteiro-ia-v1", {}), rev = json(dados, "roteiro-review-v1", {});
    var ans = json(dados, "roteiro-answers-v1", {}), ses = json(dados, "roteiro-sessions-v1", []);
    var feitas = 0, notas = 0;
    for (var id in prog) if (prog[id] && prog[id].s === "e") feitas++;
    for (var k in dados) if (k.indexOf("roteiro-note-") === 0) notas++;
    return {
      aulas: feitas,
      revisoes: Object.keys(rev || {}).length,
      notas: notas + Object.keys(ans || {}).length,
      sessoes: Array.isArray(ses) ? ses.length : 0
    };
  }

  // Troca o estudo deste navegador pelo do backup (o que não é estudo, como o tema, fica).
  function apply(dados) {
    var velhas = [];
    for (var i = 0; i < localStorage.length; i++) {
      var k = localStorage.key(i);
      if (keep(k) && k !== "roteiro-theme") velhas.push(k);
    }
    velhas.forEach(function (k) { localStorage.removeItem(k); });
    for (var k2 in dados) localStorage.setItem(k2, dados[k2]);
  }

  function download(arquivo, pacote) {
    var blob = new Blob([JSON.stringify(pacote)], { type: "application/json" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = arquivo;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 2000);
    try { localStorage.setItem(LAST_KEY, String(Date.now())); } catch (e) {}
  }

  function lastAt() { return parseInt(localStorage.getItem(LAST_KEY) || "", 10) || 0; }

  return { collect: collect, build: build, parse: parse, summary: summary, apply: apply, download: download, lastAt: lastAt, ymd: ymd };
})();
"""
