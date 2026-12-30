/* Faixa da Vesa Web para prévias de clientes.
   Uso, antes do </body> da prévia:
   <script src="https://vesaweb.com.br/faixa.js" data-plano="Profissional" defer></script>
   data-plano: Essencial, Profissional, Completo, Casal ou CasalPremium. */
(() => {
  const PLANOS = {
    Essencial:    { nome: "Site Essencial",        preco: 397, link: "https://www.asaas.com/000/c/ad1sdo2nzny6kjl8" },
    Profissional: { nome: "Site Profissional",     preco: 597, link: "https://www.asaas.com/000/c/mzu8zgqt0uzyh15l" },
    Completo:     { nome: "Site Completo",         preco: 897, link: "https://www.asaas.com/000/c/cs5fmbd65uis2vsf" },
    Casal:        { nome: "Site do Casal",         preco: 297, link: "https://www.asaas.com/000/c/5hogzj68ufqaorab", casal: true },
    CasalPremium: { nome: "Site do Casal Premium", preco: 497, link: "https://www.asaas.com/000/c/p9fsgo9mnyis6cdv", casal: true }
  };
  const tag = document.currentScript;
  const chave = (tag && tag.dataset.plano) in PLANOS ? tag.dataset.plano : "Profissional";
  const p = PLANOS[chave];
  const parcela = (p.preco / 12).toFixed(2).replace(".", ",");
  const extra = p.casal ? "pagamento único, sem mensalidade." : "à vista ou 12x de R$ " + parcela + ". 1º mês de manutenção grátis.";
  const bar = document.createElement("div");
  bar.setAttribute("role", "note");
  bar.style.cssText = "position:sticky;top:0;z-index:2147483000;display:flex;flex-wrap:wrap;align-items:center;gap:6px 14px;padding:8px max(4vw,14px);background:#111418;color:#fff;font:14px/1.4 Figtree,system-ui,sans-serif";
  bar.innerHTML = '<span><b style="color:#ffc93c">Prévia Vesa Web</b> Gostou? ' + p.nome + ': R$ ' + p.preco + ', ' + extra + '</span>' +
    '<a href="' + p.link + '" target="_blank" rel="noopener" style="margin-left:auto;background:#ffc93c;color:#111418;font-weight:800;border-radius:999px;padding:6px 16px;text-decoration:none">Aprovar e pagar</a>';
  document.body.prepend(bar);
})();

/* Contador de visitas sem cookies (mostra se o cliente abriu a prévia). */
(() => { if (!document.querySelector('script[src$="/m.js"]')) { const s = document.createElement("script"); s.src = "/m.js"; s.defer = true; document.head.appendChild(s); } })();
