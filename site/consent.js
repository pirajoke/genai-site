// Statistics: Google Analytics 4, property «GenMetrika» (G-3XTYQETTL9).
// Loads only after the visitor presses «Allow» in the banner (#cookie), only on genmetrika.com
// (never on previews or localhost), never with Do Not Track / Global Privacy Control.
// Google signals and ad personalisation are off. GA_ID = "" switches everything off (no banner).
(() => {
  const GA_ID = "G-3XTYQETTL9", K = "genai-consent", box = document.getElementById("cookie");
  if (!GA_ID || !box) return;
  if (!/(^|\.)genmetrika\.com$/.test(location.hostname)) return;
  if (navigator.doNotTrack === "1" || window.doNotTrack === "1" || navigator.globalPrivacyControl === true) return;
  let v = null; try { v = localStorage.getItem(K) } catch (e) {}
  let loaded = false;
  function load() {
    if (loaded) return; loaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { dataLayer.push(arguments) };
    gtag("js", new Date());
    gtag("config", GA_ID, { allow_google_signals: false, allow_ad_personalization_signals: false });
    const s = document.createElement("script");
    s.async = true; s.src = "https://www.googletagmanager.com/gtag/js?id=" + GA_ID;
    document.head.appendChild(s);
  }
  box.querySelectorAll("button").forEach(b => b.onclick = () => {
    const y = b.dataset.c === "yes";
    try { localStorage.setItem(K, y ? "yes" : "no") } catch (e) {}
    box.hidden = true;
    if (location.hash === "#cookie") history.replaceState(null, "", location.pathname + location.search);
    if (y) load(); else if (loaded) location.reload();
  });
  if (v === "yes") load();
  if (v === null || location.hash === "#cookie") box.hidden = false;
  addEventListener("hashchange", () => { if (location.hash === "#cookie") box.hidden = false });
})();
