// Size each screen in its original artwork coordinates. Only the inner device
// moves, so pointer coordinates and the Telegram caption have a stable frame.
(() => {
  const section = document.getElementById('sys');
  const svg = document.getElementById('ties');
  const screens = [...section.querySelectorAll('[data-ref]')];
  const wide = matchMedia('(min-width:1280px)');
  const reduced = matchMedia('(prefers-reduced-motion:reduce)');
  const ties = [...section.querySelectorAll('[data-tie]')].map(tag => {
    const path = document.createElementNS(svg.namespaceURI, 'path');
    svg.append(path);
    return {path, eye: tag.querySelector('.eye'), pin: document.getElementById(tag.dataset.tie)};
  });

  function drawTies() {
    if (!wide.matches) return;
    const origin = section.getBoundingClientRect();
    const curves = ties.map(({eye, pin}) => {
      const a = eye.getBoundingClientRect(), b = pin.getBoundingClientRect();
      const x = a.left + a.width / 2 - origin.left, y = a.top + a.height / 2 - origin.top;
      const u = b.left + b.width / 2 - origin.left, v = b.top + b.height / 2 - origin.top;
      return `M${x} ${y}Q${(x + u) / 2} ${Math.max(y, v) + 26} ${u} ${v}`;
    });
    ties.forEach(({path}, i) => path.setAttribute('d', curves[i]));
  }

  function fit() {
    for (const screen of screens) {
      screen.style.setProperty('--fit', screen.parentElement.clientWidth / Number(screen.dataset.ref));
    }
    const rect = section.getBoundingClientRect();
    svg.setAttribute('viewBox', `0 0 ${rect.width} ${rect.height}`);
    drawTies();
  }
  const observer = new ResizeObserver(fit);
  observer.observe(section);
  screens.forEach(screen => observer.observe(screen.parentElement));
  wide.addEventListener('change', fit);
  document.fonts.ready.then(fit);
  fit();

  function motion(selector, phone) {
    const device = section.querySelector(selector);
    const frame = device.parentElement;
    const state = [0, 0, 0], speed = [0, 0, 0];
    let x = 0, y = 0, pressed = false, pointer = null, started = 0, timer, raf;

    function tick() {
      const target = [x, y, pressed ? 1 : 0];
      let moving = false;
      for (let i = 0; i < state.length; i++) {
        const delta = target[i] - state[i];
        speed[i] = (speed[i] + delta * 0.13) * 0.76;
        if (Math.abs(delta) + Math.abs(speed[i]) < 0.001) {
          state[i] = target[i];
          speed[i] = 0;
        } else {
          state[i] += speed[i];
          moving = true;
        }
      }
      const [u, v, depth] = state;
      const shift = phone ? 0 : u * 6;
      const tilt = phone ? 8 + depth * 3 : 1.6 + depth;
      const pitch = phone ? 5 + depth * 2 : 0.6;
      const z = -depth * (phone ? 18 : 6);
      device.style.transform = u || v || depth
        ? `perspective(950px) translate3d(${shift}px,0,${z}px) rotateY(${tilt*u}deg) rotateX(${-pitch*v}deg)`
        : '';
      drawTies();
      raf = moving ? requestAnimationFrame(tick) : 0;
    }
    function animate() {
      if (!raf) raf = requestAnimationFrame(tick);
    }
    function aim(event) {
      const box = frame.getBoundingClientRect();
      const clamp = n => Math.max(-1, Math.min(1, n));
      x = clamp(2 * (event.clientX - box.left) / box.width - 1);
      y = clamp(2 * (event.clientY - box.top) / box.height - 1);
      animate();
    }
    function reset() {
      clearTimeout(timer);
      pressed = false;
      pointer = null;
      x = y = 0;
      if (reduced.matches || document.hidden) {
        cancelAnimationFrame(raf);
        raf = 0;
        state.fill(0);
        speed.fill(0);
        device.style.transform = '';
        drawTies();
      } else animate();
    }
    frame.addEventListener('pointermove', e => {
      if (reduced.matches || !e.isPrimary) return;
      if (pointer === e.pointerId || (pointer === null && e.pointerType === 'mouse')) aim(e);
    });
    frame.addEventListener('pointerdown', e => {
      if (reduced.matches || e.button !== 0 || !e.isPrimary || pointer !== null) return;
      clearTimeout(timer);
      pointer = e.pointerId;
      frame.setPointerCapture(pointer);
      started = performance.now();
      pressed = true;
      aim(e);
    });
    frame.addEventListener('pointerup', e => {
      if (pointer !== e.pointerId) return;
      pointer = null;
      // Give a quick tap time to register before the spring returns.
      timer = setTimeout(() => {
        pressed = false;
        if (e.pointerType !== 'mouse' || !frame.matches(':hover')) x = y = 0;
        animate();
      }, Math.max(0, 170 - (performance.now() - started)));
    });
    frame.addEventListener('pointerleave', e => {
      if (pointer === null && e.pointerType === 'mouse') reset();
    });
    for (const type of ['pointercancel', 'lostpointercapture']) {
      frame.addEventListener(type, e => { if (pointer === e.pointerId) reset(); });
    }
    window.addEventListener('blur', reset);
    document.addEventListener('visibilitychange', reset);
    reduced.addEventListener('change', reset);
  }
  motion('.ph-dev', true);
  motion('.lap-dev', false);
})();
