(() => {
  // links antigos (site de uma página só) -> páginas novas
  const OLD = {
    bait: '/games/bait/', p01: '/games/project-01/', lowpoly2: '/games/low-poly-2/', custom: '/games/player-customization/',
    lowpoly: '/games/low-poly/', '25d': '/games/2-5d/', iaclips: '/programs/ia-clips/', isaac: '/programs/isaac/',
    tela: '/programs/segunda-tela/', ponte: '/programs/ponte-spinning/', hqcam: '/programs/hq-cam/',
    games: '/games/', lab: '/programs/', art: '/art/', about: '/about/', contact: '/about/#contact', speed: '/art/'
  };
  if (location.pathname === '/' && OLD[location.hash.slice(1)]) { location.replace(OLD[location.hash.slice(1)]); return; }

  // vídeos em loop: carregam quando aparecem e pausam fora da tela
  const io = new IntersectionObserver((entries) => {
    for (const en of entries) {
      const v = en.target;
      if (en.isIntersecting) {
        if (!v.src && v.dataset.src) v.src = v.dataset.src;
        v.play().catch(() => {});
      } else if (!v.paused) v.pause();
    }
  }, { rootMargin: '150px' });
  document.querySelectorAll('video[data-src]').forEach((v) => io.observe(v));

  // filtro All / With AI / Classic  (link direto: /games/?ai  ou  /games/?classic)
  const chips = document.querySelector('.chips');
  if (chips) {
    const groups = { ai: document.getElementById('ai'), classic: document.getElementById('classic') };
    const set = (f) => {
      chips.querySelectorAll('button').forEach((b) => b.classList.toggle('on', b.dataset.filter === f));
      for (const [k, el] of Object.entries(groups)) if (el) el.hidden = f !== 'all' && f !== k;
      const q = f === 'all' ? location.pathname : location.pathname + '?' + f;
      history.replaceState(null, '', q);
    };
    chips.addEventListener('click', (ev) => { const b = ev.target.closest('button'); if (b) set(b.dataset.filter); });
    const q = location.search.slice(1);
    if (q === 'ai' || q === 'classic') set(q);
  }

  // jogo jogável numa moldura de celular
  const player = document.getElementById('player');
  const frame = document.getElementById('player-frame');
  const full = document.getElementById('player-full');
  const open = (url) => {
    if (matchMedia('(max-width: 600px)').matches) { window.open(url, '_blank'); return; }
    frame.src = url; full.href = url;
    player.classList.add('open'); player.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
  };
  const close = () => {
    player.classList.remove('open'); player.setAttribute('aria-hidden', 'true');
    frame.src = 'about:blank'; document.body.style.overflow = '';
  };
  document.addEventListener('click', (ev) => {
    const p = ev.target.closest('[data-play]');
    if (p) { ev.preventDefault(); open(p.dataset.play); return; }
    if (ev.target.closest('[data-close]') || ev.target === player) close();
  });
  document.addEventListener('keydown', (ev) => { if (ev.key === 'Escape' && player.classList.contains('open')) close(); });
})();
