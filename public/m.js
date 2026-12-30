/* Contador da Vesa Web: sem cookies, não guarda IP nem identifica ninguém.
   Conta visitas, cliques no WhatsApp, envios do formulário e cliques em pagar. */
(() => {
  const p = location.pathname;
  const ev = t => { try { navigator.sendBeacon("/api/e", JSON.stringify({ p, t })); } catch {} };
  if (location.protocol === "https:") ev("v");
  document.addEventListener("click", e => {
    const a = e.target.closest && e.target.closest("a[href]");
    if (!a) return;
    if (/wa\.me|whatsapp\.com/.test(a.href)) ev("wa");
    else if (/asaas\.com/.test(a.href)) ev("pay");
  }, true);
  document.addEventListener("submit", () => ev("form"), true);
})();
