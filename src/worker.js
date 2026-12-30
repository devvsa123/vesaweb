// Worker da Vesa Web. Os arquivos de public/ são servidos direto pelo Cloudflare;
// este código só roda em /api/* (veja run_worker_first no wrangler.jsonc).
//
// Contador de visitas sem cookies: guarda só (dia, página, tipo, quantidade).
// Não guarda IP, navegador nem nada que identifique a pessoa.
//   POST /api/e        {p: "/caminho/", t: "v"|"wa"|"form"|"pay"}  (enviado por /m.js)
//   GET  /api/painel?k=CHAVE        painel em HTML
//   GET  /api/stats?k=CHAVE&d=30    mesmos números em JSON
import { DurableObject } from "cloudflare:workers";

const CHAVE = "vw-painel-7q4m2x"; // chave do painel (o repositório é privado)
const TIPOS = { v: "visita", wa: "clique no WhatsApp", form: "formulário enviado", pay: "clique em pagar" };

export class Contador extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env);
    this.sql = ctx.storage.sql;
    this.sql.exec("CREATE TABLE IF NOT EXISTS c (dia TEXT, p TEXT, t TEXT, n INTEGER, PRIMARY KEY (dia, p, t))");
  }
  conta(dia, p, t) {
    this.sql.exec("INSERT INTO c VALUES (?, ?, ?, 1) ON CONFLICT (dia, p, t) DO UPDATE SET n = n + 1", dia, p, t);
  }
  dados(desde) {
    return this.sql.exec("SELECT dia, p, t, n FROM c WHERE dia >= ? ORDER BY dia DESC, n DESC", desde).toArray();
  }
}

const hoje = (off = 0) => new Date(Date.now() - 3 * 3600e3 - off * 864e5).toISOString().slice(0, 10); // horário de Brasília
const json = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" } });
const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    const obj = env.CONTADOR.get(env.CONTADOR.idFromName("vesaweb"));

    if (url.pathname === "/api/e" && req.method === "POST") {
      let b = {};
      try { b = JSON.parse(await req.text()); } catch {}
      const t = TIPOS[b.t] ? b.t : null;
      const p = typeof b.p === "string" ? b.p.slice(0, 120).replace(/[^\w\-\/.]/g, "") : "";
      const ua = req.headers.get("user-agent") || "";
      if (t && p.startsWith("/") && !/bot|crawl|spider|preview|headless/i.test(ua)) await obj.conta(hoje(), p, t);
      return new Response(null, { status: 204 });
    }

    if (url.pathname === "/api/stats" || url.pathname === "/api/painel") {
      if (url.searchParams.get("k") !== CHAVE) return new Response("Não autorizado", { status: 401 });
      const d = Math.min(365, Math.max(1, +url.searchParams.get("d") || 30));
      const linhas = await obj.dados(hoje(d - 1));
      if (url.pathname === "/api/stats") return json({ desde: hoje(d - 1), linhas });
      const tot = {}, porPag = {};
      for (const { p, t, n } of linhas) { tot[t] = (tot[t] || 0) + n; (porPag[p] ||= {})[t] = (porPag[p][t] || 0) + n; }
      const pags = Object.entries(porPag).sort((a, b) => (b[1].v || 0) - (a[1].v || 0));
      const cols = Object.keys(TIPOS);
      const html = `<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Painel Vesa Web</title>
<style>body{font:15px/1.5 system-ui,sans-serif;margin:0;padding:20px;max-width:960px;margin:auto}h1{font-size:24px}.k{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0}.k div{background:#e8eefc;border-radius:12px;padding:12px 16px}.k b{display:block;font-size:26px}table{border-collapse:collapse;width:100%}td,th{padding:6px 8px;border-bottom:1px solid #ddd;text-align:left}td:not(:first-child),th:not(:first-child){text-align:right}a{color:#1747d1}</style>
<h1>Vesa Web · últimos ${d} dias</h1><p>Desde ${hoje(d - 1)}. Ver <a href="?k=${CHAVE}&d=1">hoje</a> · <a href="?k=${CHAVE}&d=7">7 dias</a> · <a href="?k=${CHAVE}&d=30">30 dias</a>. Contagem sem cookies: cada abertura de página conta uma visita (inclui as suas).</p>
<div class="k">${cols.map(t => `<div>${TIPOS[t]}<b>${tot[t] || 0}</b></div>`).join("")}</div>
<table><tr><th>Página</th>${cols.map(t => `<th>${TIPOS[t]}</th>`).join("")}</tr>
${pags.map(([p, o]) => `<tr><td>${esc(p)}</td>${cols.map(t => `<td>${o[t] || ""}</td>`).join("")}</tr>`).join("")}</table>`;
      return new Response(html, { headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store" } });
    }

    return env.ASSETS.fetch(req);
  }
};
