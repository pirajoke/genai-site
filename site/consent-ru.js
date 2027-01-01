// Statistics for the Russian page only: Yandex Metrica, counter «GenMetrika RU» (116744548).
// Loads only after the visitor presses «Разрешить» in the banner (#cookie), only on genmetrika.com
// (never on previews or localhost), never with Do Not Track / Global Privacy Control.
// Webvisor (session recording) is off. EN/FR pages use consent.js (Google Analytics) instead.
// YM = 0 switches everything off (no banner).
(() => {
  const YM = 116744548, K = "ym-consent", box = document.getElementById("cookie");
  if (!YM || !box) return;
  if (!/(^|\.)genmetrika\.com$/.test(location.hostname)) return;
  if (navigator.doNotTrack === "1" || window.doNotTrack === "1" || navigator.globalPrivacyControl === true) return;
  let v = null; try { v = localStorage.getItem(K) } catch (e) {}
  let loaded = false;
  function load() {
    if (loaded) return; loaded = true;
    const r = "https://mc.yandex.ru/metrika/tag.js?id=" + YM;
    window.ym = window.ym || function () { (window.ym.a = window.ym.a || []).push(arguments) };
    window.ym.l = 1 * new Date();
    const s = document.createElement("script");
    s.async = true; s.src = r;
    document.head.appendChild(s);
    ym(YM, "init", { ssr: true, clickmap: true, trackLinks: true, accurateTrackBounce: true, webvisor: false, referrer: document.referrer, url: location.href });
  }
  box.querySelectorAll("button").forEach(b => b.onclick = () => {
    const y = b.dataset.c === "yes";
    try { localStorage.setItem(K, y ? "yes" : "no") } catch (e) {}
    box.hidden = true;
    if (location.hash === "#cookie") history.replaceState(null, "", location.pathname + location.search);
    if (y) load(); else if (v === "yes") location.reload();
  });
  if (v === "yes") load();
  if (v === null || location.hash === "#cookie") box.hidden = false;
  addEventListener("hashchange", () => { if (location.hash === "#cookie") box.hidden = false });
})();
