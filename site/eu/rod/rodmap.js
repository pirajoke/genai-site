// Карта рода (европейская копия для /en/ и /fr/, русская — site/rod/): одно время на все ветви, стеклянные панели поверх карты.
// Разметка: <div class="rm" data-map="ru">. Данные (geo.json, map-<язык>.json) грузятся, когда блок рядом с экраном.
(() => {
const BASE = document.currentScript.src.replace(/[^/]*$/, ''), calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
const ru3 = (n, a, b, c) => n % 10 === 1 && n % 100 !== 11 ? a : n % 10 > 1 && n % 10 < 5 && (n % 100 < 10 || n % 100 > 20) ? b : c;
const WORDS = {
  ru: { gen: n => ru3(n, 'поколение', 'поколения', 'поколений'), ppl: n => ru3(n, 'человек', 'человека', 'человек'), plc: n => ru3(n, 'место', 'места', 'мест'), small: ' чел.', leaves: y => `Уйдёт из деревни в ${y} году.`, play: 'Пустить время', pause: 'Пауза', again: 'Сначала', year: 'Год', son: 'Включить музыку', soff: 'Выключить музыку' },
  fr: { gen: n => n === 1 ? 'génération' : 'générations', ppl: n => n === 1 ? 'personne' : 'personnes', plc: n => n === 1 ? 'lieu' : 'lieux', small: ' pers.', leaves: y => `Quittera le village en ${y}.`, play: 'Lancer le temps', pause: 'Pause', again: 'Recommencer', year: 'Année', son: 'Activer la musique', soff: 'Couper la musique' },
  en: { gen: n => n === 1 ? 'generation' : 'generations', ppl: n => n === 1 ? 'person' : 'people', plc: n => n === 1 ? 'place' : 'places', small: ' people', leaves: y => `Will leave the village in ${y}.`, play: 'Start the clock', pause: 'Pause', again: 'Start again', year: 'Year', son: 'Turn music on', soff: 'Turn music off' },
};
let geo;
const load = f => fetch(BASE + f).then(r => { if (!r.ok) throw Error(f + ' ' + r.status); return r.json(); });
document.querySelectorAll('.rm').forEach(root => {
  const still = root.querySelector('noscript').textContent; // the same picture serves browsers without JS and failed loads
  const near = new IntersectionObserver(es => { if (!es.some(e => e.isIntersecting)) return; near.disconnect();
    Promise.all([geo ||= load('geo.json'), load(`map-${root.dataset.map}.json`)]).then(([g, d]) => boot(root, { ...d, geo: g })).catch(() => { root.classList.add('off'); root.innerHTML = still; }); }, { rootMargin: '900px 0px' });
  near.observe(root);
});
function boot(root, D) {
  const L10 = WORDS[root.dataset.map], lane = n => `<div class="rm-ln gl" data-b="${n}"><i class="rm-bar"></i><div class="crd"></div></div>`;
  root.innerHTML = `<canvas aria-hidden="true"></canvas><div class="rm-o"></div><div class="rm-ui"><div class="rm-yr gl"><b>1684</b><div><p></p><div class="rm-n"></div></div></div><div class="rm-ls">${lane(0) + lane(1) + lane(2)}</div><div class="rm-t gl"><button type="button" class="rm-play"></button><div class="rm-tl"><div class="rm-sg"></div><div class="rm-sg on"></div><input class="rm-r" type="range" min="0" max="1000" step="1" value="0" aria-label="${L10.year}"><div class="rm-ys">${[1684, 1811, 1854, 1890, 1910, 2026].map(y => `<button type="button" tabindex="-1">${y}</button>`).join('')}</div></div><button type="button" class="rm-snd"></button></div></div>`;
  D.legs.forEach(l => { if (l.img) l.img = BASE + l.img; });
  const $ = s => root.querySelector(s), cv = $('canvas'), g = cv.getContext('2d'), ov = $('.rm-o'), rg = $('.rm-r'), ui = $('.rm-ui');
  const DUR = 34;
  const C = { c: ['#ff5a3c', '#0b9a94', '#2b5fb8'], land: '#f4fbff', land2: '#c3e4fb', sea: '#6fbdf0', ring: 'rgba(214,239,255,.55)', ring2: '#d8effe', coast: '#10243a', soft: 'rgba(16,36,58,.24)', river: '#4fa9e2', deco: 'rgba(16,36,58,.4)', case: 'rgba(255,255,255,.95)', dot: '#fff', dotl: '#10243a' };
  const cl = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), ss = p => { p = cl(p); return p * p * p * (p * (6 * p - 15) + 10); }, ez = p => .5 - .5 * Math.cos(Math.PI * cl(p)), mix = (a, b, p) => a + (b - a) * p;
  // years ↔ progress: calm years pass fast, busy years slowly, the speed itself changes smoothly (monotone cubic)
  const K = D.knots, dl = K.slice(1).map((k, i) => (k[1] - K[i][1]) / (k[0] - K[i][0])), sl = K.map((k, i) => i && i < K.length - 1 ? 2 * dl[i - 1] * dl[i] / (dl[i - 1] + dl[i]) : dl[Math.min(i, dl.length - 1)]);
  const year = u => { let i = 0; while (i < K.length - 2 && u > K[i + 1][0]) i++; const h = K[i + 1][0] - K[i][0], t = cl((u - K[i][0]) / h), a = K[i][1], b = K[i + 1][1]; return (2 * t ** 3 - 3 * t * t + 1) * a + (t ** 3 - 2 * t * t + t) * h * sl[i] + (3 * t * t - 2 * t ** 3) * b + (t ** 3 - t * t) * h * sl[i + 1]; };
  const U = y => { let a = 0, b = 1; for (let i = 0; i < 40; i++) { const m = (a + b) / 2; year(m) < y ? a = m : b = m; } return (a + b) / 2; };
  const P = D.places, PV = Object.values(P), legs = D.legs.map((l, i) => { const a = P[l.from], b = P[l.at], dx = b.x - a.x, dy = b.y - a.y; return { ...l, i, a, b, ua: U(l.y0), ub: U(l.y1), uf: l.till ? U(l.till) : 2, cx: (a.x + b.x) / 2 - dy * l.bend, cy: (a.y + b.y) / 2 + dx * l.bend }; });
  PV.forEach(p => { p.in = legs.filter(l => l.b === p); p.u = p.in.length ? Math.min(...p.in.map(l => l.ub)) : 0; p.ua = p.in.length ? Math.min(...p.in.map(l => l.ua)) : 0; p.br = p.in.length ? p.in.reduce((m, l) => l.ub < m.ub ? l : m).br : -1; });
  const bl = (l, a, b) => { const q = (1 - a) * (1 - b), r = (1 - a) * b + a * (1 - b), s = a * b; return [q * l.a.x + r * l.cx + s * l.b.x, q * l.a.y + r * l.cy + s * l.b.y]; };
  const folk = (p, u) => u < p.u ? 0 : p.n0 + (p.n - p.n0) * Math.pow(cl((u - p.u) / (1 - p.u)), 1.25);
  const path = d => new Path2D(d), land = path(D.geo.land), lakes = path(D.geo.lakes), rivers = path(D.geo.rivers), deco = path(D.geo.deco);
  const vig = D.vig.map(v => { const o = { a: v.slice(1), m: null }, m = new Image(); m.onload = () => { o.m = m; wake(); }; m.src = BASE + v[0]; return o; });
  let W = 0, H = 0, dpr = 1, wide = true, safe = { l: 0, r: 0, t: 0, b: 0 }, cam = null, vel = { x: 0, y: 0, w: 0 }, u = 0, play = false, speed = 0, seek = null, raf = 0, last = 0, vis = calm, most = false;
  const labs = Object.values(P).map(p => { const e = document.createElement('span'); e.className = 'rm-l'; e.innerHTML = p.name + '<small></small>'; ov.append(e); return { p, e, s: e.lastChild }; });
  const pic = l => l.img ? `<img src="${l.img}" alt="">` : `<i>${l.name[0]}</i>`;
  const sks = legs.map(l => { const e = document.createElement('button'); e.type = 'button'; e.className = 'rm-sk'; e.dataset.b = l.br; e.setAttribute('aria-label', l.name + ', ' + l.y); e.innerHTML = pic(l); e.onclick = () => go(l.ub); ov.append(e); return e; });
  const lanes = [...root.querySelectorAll('.rm-ln')].map((e, br) => ({ e, bar: e.querySelector('.rm-bar'), box: e.querySelector('.crd'), cur: null, legs: legs.filter(l => l.br === br) }));
  const card = (l, idle) => `<div class="cd"><span class="rm-ph">${pic(l)}</span><span class="rm-tx"><small>${idle ? D.places[D.legs[0].from].name : `${l.y} · ${l.a.name} ${('→ ' + l.b.name).replace(/ /g, '\u00a0')}`}</small><b>${l.name}</b><span>${idle ? L10.leaves(l.y) : l.t}</span></span></div>`;
  function setLane(L, l, idle) { const key = l.i + (idle ? 'i' : ''); if (L.cur === key) return; const old = L.box.lastElementChild; [...L.box.children].slice(0, -1).forEach(x => x.remove()); L.box.insertAdjacentHTML('beforeend', card(l, idle)); L.e.classList.toggle('idle', idle); if (old) { if (calm) old.remove(); else { old.classList.add('out'); setTimeout(() => old.remove(), 700); } } L.cur = key; }
  function target(u) { // frame the places in play inside the part of the map the glass leaves free
    const Ws = W - safe.l - safe.r, Hs = H - safe.t - safe.b, ml = wide ? 134 : 64, mr = wide ? 120 : 78, mt = wide ? 100 : 88, mb = wide ? 70 : 50, S = D.start; let w = S[2] - S[0], x0, x1, y0, y1;
    for (let i = 0; i < 9; i++) { const k = w / Ws; [x0, y0, x1, y1] = S; for (const p of PV) { if (!p.in.length) continue; const s = ss((u - p.ua + .06) / Math.max(.17, (p.u - p.ua) * 1.25)); if (!s) continue; x0 = Math.min(x0, mix(S[0], p.x - ml * k, s)); x1 = Math.max(x1, mix(S[2], p.x + mr * k, s)); y0 = Math.min(y0, mix(S[1], p.y - mt * k, s)); y1 = Math.max(y1, mix(S[3], p.y + mb * k, s)); } w = Math.max(x1 - x0, (y1 - y0) * Ws / Hs); }
    w = Math.min(w, 3000, 3160 * Ws / W); const k = w / Ws, at = (v, lo, hi) => lo > hi ? (lo + hi) / 2 : cl(v, lo, hi); // the drawn map is 3200 wide from -900: never show its edge
    return { x: at((x0 + x1) / 2, -900 + (safe.l + Ws / 2) * k, 2300 - (safe.r + Ws / 2) * k), y: Math.max((y0 + y1) / 2, -900 + (safe.t + Hs / 2) * k), w: Math.log(w) };
  }
  function draw() {
    const Ws = W - safe.l - safe.r, Hs = H - safe.t - safe.b, s = Ws / Math.exp(cam.w), ox = safe.l + Ws / 2 - cam.x * s, oy = safe.t + Hs / 2 - cam.y * s, X = x => x * s + ox, Y = y => y * s + oy, set = () => g.setTransform(dpr, 0, 0, dpr, 0, 0);
    set(); g.fillStyle = C.sea; g.fillRect(0, 0, W, H); g.setTransform(dpr * s, 0, 0, dpr * s, dpr * ox, dpr * oy); g.lineJoin = g.lineCap = 'round'; const st = (p, c, w) => { g.strokeStyle = c; g.lineWidth = w / s; g.stroke(p); };
    st(land, C.ring, 22); st(land, C.soft, 9); st(land, C.ring2, 6.5); { const G = g.createRadialGradient(330, 330, 60, 420, 330, 1100); G.addColorStop(0, C.land); G.addColorStop(1, C.land2); g.fillStyle = G; } g.fill(land); st(land, C.coast, 1.2); st(rivers, C.river, 1.4); g.fillStyle = C.sea; g.fill(lakes); st(lakes, C.coast, .8); g.strokeStyle = C.deco; g.lineWidth = .8; g.stroke(deco);
    if (Y(1488) < H) { g.fillStyle = C.land2; g.fillRect(-900, 1488, 3200, (H - oy) / s - 1488); } // the drawn map ends here: tall phones see plain land below it
    vig.forEach((v, i) => { const m = v.m, [x, y, w, r] = v.a, k = i ? ss((1.5 - s) / .5) : ss((s - (wide ? 1.05 : .74)) / (wide ? .55 : .3)); if (!m || !k) return; g.globalAlpha = k; g.drawImage(m, x, y, w, w * r); g.globalAlpha = 1; });
    set(); const col = p => p.br < 0 ? C.dotl : C.c[p.br];
    // family bubbles: a drop of coloured glass that grows with the number of people
    PV.forEach(p => { const n = folk(p, u); if (!n) return; const x = X(p.x), y = Y(p.y), r = (wide ? 8 : 6) + Math.sqrt(n) * (wide ? 3.1 : 2.2), a = p.in.length ? ss((u - p.u) / .035) : 1, G = g.createRadialGradient(x - r * .35, y - r * .4, r * .1, x, y, r); G.addColorStop(0, 'rgba(255,255,255,.75)'); G.addColorStop(.45, 'rgba(255,255,255,.12)'); G.addColorStop(1, col(p)); g.globalAlpha = .34 * a; g.fillStyle = G; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.globalAlpha = .8 * a; g.lineWidth = 1.1; g.strokeStyle = col(p); g.stroke(); g.globalAlpha = 1; });
    const seg = (l, a, b, c, w, dy = 0) => { const p = bl(l, a, a), q = bl(l, a, b), e = bl(l, b, b); g.strokeStyle = c; g.lineWidth = w; g.beginPath(); g.moveTo(X(p[0]), Y(p[1]) + dy); g.quadraticCurveTo(X(q[0]), Y(q[1]) + dy, X(e[0]), Y(e[1]) + dy); g.stroke(); };
    const on = legs.map(l => ez((u - l.ua) / (l.ub - l.ua))), live = legs.map((l, i) => on[i] > 0);
    legs.forEach((l, i) => { if (!live[i]) return; l.w = mix(wide ? 5.4 : 4.6, wide ? 4 : 3.2, ss((u - l.ub) / .08)); seg(l, 0, on[i], C.case, l.w + 3.4); });
    legs.forEach((l, i) => { if (!live[i]) return; const c = C.c[l.br], m = 1 - ss((u - l.ub) / .05); if (m > 0) { g.globalAlpha = .16 * m; seg(l, Math.max(0, on[i] - .34), on[i], c, l.w + 13); g.globalAlpha = .24 * m; seg(l, Math.max(0, on[i] - .18), on[i], c, l.w + 7); g.globalAlpha = 1; } seg(l, 0, on[i], c, l.w); g.globalAlpha = .5; seg(l, 0, on[i], '#fff', l.w * .26, -l.w * .2); g.globalAlpha = 1; });
    legs.forEach(l => { for (const d of [0, .022]) { const q = (u - l.ub - d) / .06; if (q > 0 && q < 1) { g.globalAlpha = .7 * (1 - q) ** 2; g.strokeStyle = C.c[l.br]; g.lineWidth = 2.4 * (1 - q) + .4; g.beginPath(); g.arc(X(l.b.x), Y(l.b.y), 8 + 40 * (1 - (1 - q) ** 3), 0, 7); g.stroke(); g.globalAlpha = 1; } } });
    const dot = (x, y, r, c) => { g.beginPath(); g.arc(x, y, r, 0, 7); g.fillStyle = c; g.fill(); g.lineWidth = wide ? 2.6 : 2.2; g.strokeStyle = C.dotl; g.stroke(); };
    PV.forEach(p => { const a = p.in.length ? ss((u - p.u + .006) / .025) : 1; if (a > .02) dot(X(p.x), Y(p.y), (wide ? 5.2 : 4.3) * a, C.dot); });
    legs.forEach((l, i) => { if (on[i] > 0 && on[i] < 1) { const e = bl(l, on[i], on[i]), r = (wide ? 6.4 : 5.4) * ss((u - l.ua) / .02); g.beginPath(); g.arc(X(e[0]), Y(e[1]), r, 0, 7); g.fillStyle = C.c[l.br]; g.fill(); g.lineWidth = 2.4; g.strokeStyle = '#fff'; g.stroke(); } });
    labs.forEach(({ p, e, s: sm }) => { let o = p.in.length ? ss((u - p.u + .03) / .05) : 1; if (!wide && s < p.min - .06) o = 0; e.style.opacity = o.toFixed(3); const [dx, dy, a] = p.labn && W <= p.labn[3] ? p.labn : p.lab; e.style.transform = `translate3d(${(X(p.x) + dx).toFixed(2)}px,${(Y(p.y) + dy).toFixed(2)}px,0) translate(${a}%,-50%)`; const nn = u > .92 ? Math.round(folk(p, u)) : 0; sm.style.opacity = wide ? ss((u - .925) / .05) : 0; if (nn) sm.textContent = nn + L10.small; });
    legs.forEach((l, i) => { const e = sks[i], p = on[i], q = (u - l.ua) / (l.ub - l.ua); if (q <= 0 || u > l.uf + .07) { e.style.visibility = 'hidden'; return; } const inn = ss(q / .22), out = 1 - ss((u - l.uf) / .06), end = wide ? 1 : 1 - ss((u - .9) / .06), xy = bl(l, p, p), k = ss((q - .6) / .5), z = wide ? 1 : .8, o = wide ? l.off : l.offn || l.off, mv = Math.sin(cl(q) * Math.PI); if (out * end < .01) { e.style.visibility = 'hidden'; return; }
      e.style.visibility = 'visible'; e.style.opacity = (inn * out * end).toFixed(3); e.style.zIndex = q < 1 ? 5 : 2; e.style.transform = `translate3d(${(X(xy[0]) + mix(0, o[0] * z, k)).toFixed(2)}px,${Math.max(safe.t + 40 * z, Y(xy[1]) + mix(-54 * z, o[1] * z, k)).toFixed(2)}px,0) translate(-50%,-50%) rotate(${(Math.sin(q * 5 + i) * 3.4 * mv + o[2] * .6 * (1 - mv)).toFixed(2)}deg) scale(${(z * mix(.5, 1, inn) * mix(.75, 1, out) * (1 + .08 * mv)).toFixed(4)})`; });
  }
  const yr = $('.rm-yr b'), cp = $('.rm-yr p'), nn = $('.rm-n'); let cap = -1, yy = 0, tt = '';
  function hud() {
    const y = Math.round(year(u)); if (y !== yy) { yy = y; yr.textContent = y; rg.setAttribute('aria-valuetext', y); } rg.value = u * 1000; root.style.setProperty('--f', (u * 100).toFixed(3) + '%');
    const c = D.caps.reduce((m, k, i) => u >= k[0] ? i : m, 0); if (c !== cap) { cap = c; cp.innerHTML = `<span>${D.caps[c][1]}</span>`; }
    const n = Math.round(PV.reduce((m, p) => m + folk(p, u), 0)), pl = PV.filter(p => u >= p.u).length, gn = Math.round(mix(1, 11, cl((y - 1684) / 342))), t = `<span><b>${gn}</b>${L10.gen(gn)}</span><span><b>${n}</b>${L10.ppl(n)}</span><span><b>${pl}</b>${L10.plc(pl)}</span>`; if (t !== tt) { tt = t; nn.innerHTML = t; }
    lanes.forEach(L => { const l = L.legs.filter(l => u >= l.ua - .003).pop(); setLane(L, l || L.legs[0], !l); L.bar.style.transform = `scaleX(${l ? ez((u - l.ua) / (l.ub - l.ua)).toFixed(4) : 0})`; });
  }
  // the camera is a damped spring: it never starts or stops abruptly
  function follow(dt) { const t = target(cl(u + (play ? .012 : 0))); if (!cam || calm) { cam = t; vel = { x: 0, y: 0, w: 0 }; return 0; } let m = 0; const w = 4.2, n = Math.max(1, Math.ceil(dt / .008)), h = dt / n; for (const k of ['x', 'y', 'w']) { for (let i = 0; i < n; i++) { vel[k] += (w * w * (t[k] - cam[k]) - 2 * w * vel[k]) * h; cam[k] += vel[k] * h; } const sc = k === 'w' ? 400 : 1; m += Math.abs(t[k] - cam[k]) * sc + Math.abs(vel[k]) * sc * .2; } return m; }
  function tick(t) {
    raf = 0; const dt = Math.min(.05, (t - last) / 1000 || 0); last = t; speed += ((play ? 1 : 0) - speed) * (1 - Math.exp(-dt * 5)); if (!play && speed < .01) speed = 0; // play and pause ease in and out
    if (seek) { const p = cl((seek.t += dt) / seek.d); u = mix(seek.a, seek.b, ss(p)); if (p >= 1) { seek = null; icon(); } } else if (speed) { u += dt / DUR * speed; if (u >= 1) { u = 1; speed = 0; stop(); } else music.sync(); }
    const m = follow(dt); draw(); hud(); if (play || speed || seek || m > .05) wake();
  }
  function wake() { if (!raf && W) raf = requestAnimationFrame(tick); }
  const icon = () => { $('.rm-play').innerHTML = play ? '<svg viewBox="0 0 24 24"><path d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg>' : u >= 1 ? '<svg viewBox="0 0 24 24"><path d="M12 5V1L6 6l6 5V7a5 5 0 1 1-5 5H5a7 7 0 1 0 7-7z"/></svg>' : '<svg viewBox="0 0 24 24"><path d="M7 4v16l13-8z"/></svg>'; $('.rm-play').setAttribute('aria-label', play ? L10.pause : u >= 1 ? L10.again : L10.play); };
  // Music box (rod-music.mp3, 34 s like the clock, made by shot/music.py). It sounds only after a press of ▶ or of the speaker, never by itself; the file loads at that moment.
  // The melody follows the clock: start, pause, another year. At the end the last chord rings out.
  const music = (() => {
    const btn = $('.rm-snd'), A = window.AudioContext || window.webkitAudioContext; let ac = null, buf = null, src = null, on = false, off = false, turn = 0, t0 = 0;
    const face = () => { btn.innerHTML = `<svg viewBox="0 0 24 24"><path d="M3 9v6h4l6 5V4L7 9z"/>${on ? '<path class="w" d="M16 8.6a5 5 0 0 1 0 6.8M18.6 5.8a9 9 0 0 1 0 12.4"/>' : '<path class="w" d="m16.5 9.5 5 5m0-5-5 5"/>'}</svg>`; btn.title = on ? L10.soff : L10.son; btn.setAttribute('aria-label', btn.title); btn.classList.toggle('on', on); btn.classList.toggle('ask', play && !on && !off); };
    const file = () => buf ||= fetch(new URL('../../rod-music.mp3', BASE)).then(r => { if (!r.ok) throw Error(r.status); return r.arrayBuffer(); }).then(b => new Promise((y, n) => ac.decodeAudioData(b, y, n)));
    const hush = (d = .35) => { turn++; if (!src) return; const { n, g } = src, t = ac.currentTime; src = null; g.gain.cancelScheduledValues(t); g.gain.setValueAtTime(g.gain.value, t); g.gain.linearRampToValueAtTime(0, t + d); n.stop(t + d + .05); };
    const begin = () => { hush(.12); face(); if (!on || !play || document.hidden) return; if (ac.state !== 'running') ac.resume(); const my = turn;
      file().then(b => { if (my !== turn || !play) return; const n = ac.createBufferSource(), g = ac.createGain(), t = ac.currentTime, a = u * DUR; n.buffer = b; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.5, t + (a < .5 ? .03 : .5)); n.connect(g).connect(ac.destination); n.start(t, a); t0 = t - a; src = { n, g }; }).catch(() => { buf = null; on = false; face(); }); };
    const allow = () => { if (!A) return; ac ||= new A(); if (ac.state !== 'running') ac.resume(); on = true; off = false; face(); }; // inside a press: browsers let sound start only there
    btn.hidden = !A; face(); btn.onclick = () => { if (on) { on = false; off = true; hush(); face(); } else { allow(); play ? begin() : start(); } };
    document.addEventListener('visibilitychange', () => document.hidden ? hush() : begin());
    return { begin, hush, press: () => { if (!off) allow(); }, sync: () => { if (src && ac.state === 'running' && Math.abs(ac.currentTime - t0 - u * DUR) > .7) begin(); } }; // a slow device falls behind: catch up
  })();
  function stop() { if (u < 1) music.hush(); play = false; icon(); }
  function start() { if (u >= 1) return go(0, true); play = true; seek = null; last = performance.now(); icon(); wake(); music.begin(); }
  function go(v, then) { stop(); music.hush(); speed = 0; seek = { a: u, b: v, t: 0, d: calm ? .01 : cl(Math.abs(v - u) * 8, 1.2, 4) }; last = performance.now(); if (then) setTimeout(() => { if (vis && !play && u < .02) start(); }, seek.d * 1000 + 500); wake(); }
  const paint = () => { ['a', 'b', 'c'].forEach((k, i) => root.style.setProperty('--c' + i, C.c[i])); };
  root.rmSet = v => { stop(); speed = 0; u = v; seek = null; cam = target(u); vel = { x: 0, y: 0, w: 0 }; draw(); hud(); icon(); }; root.rmPlay = start; root.rmDraw = draw;
  $('.rm-play').onclick = () => { if (play) return stop(); music.press(); start(); }; rg.oninput = () => { stop(); music.hush(); speed = 0; seek = null; u = rg.value / 1000; icon(); last = performance.now(); wake(); };
  root.querySelectorAll('.rm-ys button').forEach(b => { const v = U(+b.textContent); b.style.left = v * 100 + '%'; b.onclick = () => go(v); });
  root.querySelectorAll('.rm-sg').forEach(e => e.innerHTML = legs.map(l => `<i data-b="${l.br}" style="left:${l.ua * 100}%;width:${(l.ub - l.ua) * 100}%;top:${3 + l.br * 6}px"></i>`).join(''));
  const fit = () => { const b = root.getBoundingClientRect(); if (!b.width || !cv.isConnected) return; W = b.width; H = b.height; dpr = Math.min(2, devicePixelRatio || 1); cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); wide = W > 1080; const y = $('.rm-yr').getBoundingClientRect(), l = $('.rm-ls').getBoundingClientRect(); safe = wide ? { l: 0, r: b.right - l.left, t: 0, b: b.bottom - $('.rm-t').getBoundingClientRect().top } : { l: 0, r: 0, t: y.bottom - b.top, b: b.bottom - l.top }; cam = target(u); vel = { x: 0, y: 0, w: 0 }; draw(); hud(); };
  fit(); new ResizeObserver(fit).observe(root); // the first size is needed at once: with reduced motion the map is drawn right away
  paint(); icon(); if (calm) root.rmSet(1); { let seen = calm; new IntersectionObserver(es => es.forEach(e => { vis = e.isIntersecting; most = e.intersectionRatio >= .4; if (!vis) { if (play) stop(); music.hush(); } else if (most && !seen) setTimeout(() => { if (!most || seen) return; seen = true; if (u === 0 && !play) start(); }, 500); }), { threshold: [0, .4] }).observe(root); }
}
})();
