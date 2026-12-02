(() => {
  const BAIT_URL = 'https://liltheu.github.io/bait_web/';

  // vídeos dos cards só carregam quando aparecem e tocam quando estão na tela
  const io = new IntersectionObserver((entries) => {
    for (const e of entries) {
      const v = e.target;
      if (e.isIntersecting) {
        if (!v.src && v.dataset.src) v.src = v.dataset.src;
        v.play().catch(() => {});
      } else if (!v.paused) v.pause();
    }
  }, { rootMargin: '120px' });
  document.querySelectorAll('video[data-src]').forEach((v) => io.observe(v));

  // ---------- abas de projeto ----------
  const modal = document.getElementById('modal');
  const content = document.getElementById('modal-content');

  function mediaHtml(m) {
    if (m.type === 'flow') {
      return `<div class="flow big">
        <span>iPhone<small>4K 60fps · HEVC</small></span><i></i>
        <span>Wi‑Fi or USB<small>up to 120 Mbps</small></span><i></i>
        <span>PC<small>GPU decoding</small></span><i></i>
        <span>Webcam<small>Zoom · Meet · OBS</small></span></div>`;
    }
    const cls = m.vertical ? ' class="vertical"' : '';
    if (m.type === 'img') return `<img src="${m.src}" alt=""${cls} loading="lazy">`;
    const ctrl = m.controls ? 'controls' : 'autoplay muted loop';
    return `<video src="${m.src}"${m.poster ? ` poster="${m.poster}"` : ''} ${ctrl} playsinline${cls}></video>`;
  }

  async function exists(url) {
    try { return (await fetch(url, { method: 'HEAD' })).ok; } catch { return false; }
  }

  async function openProject(id) {
    const p = window.PROJECTS[id];
    if (!p) return;
    let media = p.media;
    if (media.some((m) => m.optional)) {
      const ok = await Promise.all(media.map((m) => (m.optional ? exists(m.src) : true)));
      media = media.filter((_, i) => ok[i]);
    }
    const layout = media.length === 2 ? (media.some((m) => m.vertical) ? 'side' : 'two') : '';
    content.innerHTML = `
      <h2>${p.title}</h2>
      <ul class="tags">${p.meta.map((t) => `<li>${t}</li>`).join('')}</ul>
      ${p.play ? `<div class="hero-actions" style="margin-bottom:22px"><button class="btn primary" data-play>▶ Play Bait</button><a class="btn" href="${BAIT_URL}" target="_blank" rel="noopener">Open in a new tab ↗</a></div>` : ''}
      <div class="m-media ${layout}">${media.map(mediaHtml).join('')}</div>
      <div class="m-text">${p.body}</div>`;
    modal.classList.add('open');
    modal.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
    history.replaceState(null, '', '#' + id);
  }

  function closeModal() {
    modal.classList.remove('open');
    modal.setAttribute('aria-hidden', 'true');
    content.innerHTML = '';
    document.body.style.overflow = '';
    history.replaceState(null, '', location.pathname);
  }

  // ---------- jogo ----------
  const player = document.getElementById('player');
  const frame = document.getElementById('bait-frame');
  function openGame() {
    if (window.matchMedia('(max-width: 560px)').matches) { window.open(BAIT_URL, '_blank'); return; }
    if (modal.classList.contains('open')) closeModal();
    frame.src = BAIT_URL;
    player.classList.add('open');
    player.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
  }
  function closeGame() {
    player.classList.remove('open');
    player.setAttribute('aria-hidden', 'true');
    frame.src = 'about:blank';
    document.body.style.overflow = '';
  }

  document.addEventListener('click', (e) => {
    const play = e.target.closest('[data-play]');
    if (play) { e.stopPropagation(); openGame(); return; }
    if (e.target.closest('[data-close-player]') || e.target === player) { closeGame(); return; }
    if (e.target.closest('.modal-x') || e.target === modal) { closeModal(); return; }
    const o = e.target.closest('[data-open]');
    if (o && !modal.contains(o)) openProject(o.dataset.open);
  });
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return;
    if (player.classList.contains('open')) closeGame(); else if (modal.classList.contains('open')) closeModal();
  });

  // link direto para uma aba: site/#bait
  const start = location.hash.slice(1);
  if (start && window.PROJECTS[start]) openProject(start);
})();
