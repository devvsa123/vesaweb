/* Faixa da Vesa Web para prévias de clientes.
   Uso, antes do </body> da prévia:
   <script src="https://vesaweb.com.br/faixa.js" data-plano="Profissional" defer></script>
   data-plano: Essencial, Profissional ou Completo. */
(() => {
  const PLANOS = {
    Essencial:    { preco: 39,  link: "https://www.asaas.com/000/c/u5etpmp18n5b3yr7" },
    Profissional: { preco: 69,  link: "https://www.asaas.com/000/c/x2y4wfv92mqysihe" },
    Completo:     { preco: 119, link: "https://www.asaas.com/000/c/t4brzmhhgxh71g7s" }
  };
  const tag = document.currentScript;
  const nome = (tag && tag.dataset.plano) in PLANOS ? tag.dataset.plano : "Profissional";
  const p = PLANOS[nome];
  const bar = document.createElement("div");
  bar.setAttribute("role", "note");
  bar.style.cssText = "position:sticky;top:0;z-index:2147483000;display:flex;flex-wrap:wrap;align-items:center;gap:6px 14px;padding:8px max(4vw,14px);background:#111418;color:#fff;font:14px/1.4 Figtree,system-ui,sans-serif";
  bar.innerHTML = '<span><b style="color:#ffc93c">Prévia Vesa Web</b> Gostou? Plano ' + nome + ': R$ ' + p.preco + '/mês, sem fidelidade.</span>' +
    '<a href="' + p.link + '" target="_blank" rel="noopener" style="margin-left:auto;background:#ffc93c;color:#111418;font-weight:800;border-radius:999px;padding:6px 16px;text-decoration:none">Aprovar e assinar</a>';
  document.body.prepend(bar);
})();
