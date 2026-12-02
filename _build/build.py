"""Gera o site estático a partir de _build/projects.py.

Uso:  python _build/build.py
"""
import html
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from projects import AI_KINDS, CATEGORIES, PROJECTS  # noqa: E402

SITE = "https://liltheu.github.io"
NAME = "Matheus Rocha"
LINKEDIN = "https://www.linkedin.com/in/matheus-rocha-6361a6174/"
CV = "https://drive.google.com/uc?export=download&id=1OzbgZKah6yYrmLvN4oDT7feVaOxeqaI1"
GITHUB = "https://github.com/liltheu"

e = html.escape


def page(path, title, desc, image, body, active=""):
    full_title = f"{title} · {NAME}" if title != NAME else f"{NAME} · Game Developer & Illustrator"
    nav = "".join(
        f'<a href="{href}"{" class=on" if key == active else ""}>{label}</a>'
        for key, href, label in [
            ("games", "/games/", "Games"),
            ("programs", "/programs/", "Programs"),
            ("art", "/art/", "Illustrations"),
            ("about", "/about/", "About"),
        ]
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITE}{path}">
<link rel="icon" href="/assets/img/pixel-anim.gif">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<header class="nav">
  <a class="brand" href="/">{NAME}</a>
  <nav>{nav}<a href="/about/#contact" class="nav-cta">Contact</a></nav>
</header>
<main>
{body}
</main>
<footer class="foot">© 2026 {NAME} · <a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a> · <a href="{GITHUB}" target="_blank" rel="noopener">GitHub</a></footer>
<div class="player" id="player" aria-hidden="true">
  <div class="player-box">
    <div class="player-bar"><b>Bait</b><a id="player-full" href="#" target="_blank" rel="noopener">Open full screen ↗</a><button class="x" data-close aria-label="Close">×</button></div>
    <div class="phone"><iframe id="player-frame" title="Game" allow="autoplay; fullscreen"></iframe></div>
    <p class="player-hint">On your phone, open it full screen and add it to your home screen. It plays like an app.</p>
  </div>
</div>
<script src="/main.js"></script>
</body>
</html>
"""


def media_el(m, cls=""):
    if m.get("flow"):
        return """<div class="flow"><span>iPhone<small>4K 60fps · HEVC</small></span><i></i><span>Wi‑Fi or USB<small>up to 120 Mbps</small></span><i></i><span>PC<small>GPU decoding</small></span><i></i><span>Webcam<small>Zoom · Meet · OBS</small></span></div>"""
    c = (cls + (" vertical" if m.get("vertical") else "")).strip()
    ca = f' class="{c}"' if c else ""
    if "img" in m:
        return f'<img src="{m["img"]}" alt=""{ca}>'
    poster = f' poster="{m["poster"]}"' if m.get("poster") else ""
    if m.get("controls"):
        return f'<video src="{m["video"]}"{poster} controls playsinline preload="metadata"{ca}></video>'
    return f'<video data-src="{m["video"]}"{poster} muted loop playsinline{ca}></video>'


def ai_badge(p):
    if not p["ai"]:
        return ""
    k = p["ai"]["kind"]
    return f'<span class="ai ai-{k}">{AI_KINDS[k]["label"]}</span>'


def card(p):
    cov = p["cover"]
    media = media_el(cov) if not cov.get("flow") else media_el(cov)
    tags = "".join(f"<li>{e(t)}</li>" for t in p["tags"][:4])
    status = f'<span class="status">{e(p["status"])}</span>' if p.get("status") else ""
    return f"""<a class="card" href="/{p['category']}/{p['slug']}/" data-ai="{p['ai']['kind'] if p['ai'] else 'none'}">
  <div class="card-media{' tall' if cov.get('vertical') else ''}{' diagram' if cov.get('flow') else ''}">{media}{status}</div>
  <div class="card-body">
    <div class="card-top"><h3>{e(p['title'])}</h3>{ai_badge(p)}</div>
    <p>{e(p['short'])}</p>
    <ul class="tags">{tags}</ul>
  </div>
</a>"""


def category_page(key):
    cat = CATEGORIES[key]
    items = [p for p in PROJECTS if p["category"] == key]
    with_ai = [p for p in items if p["ai"]]
    classic = [p for p in items if not p["ai"]]
    sections = ""
    if with_ai:
        legend = "".join(
            f'<span class="legend"><span class="ai ai-{k}">{v["label"]}</span>{e(v["title"] if k == "runs" else "AI-assisted development")}</span>'
            for k, v in AI_KINDS.items() if any(p["ai"]["kind"] == k for p in with_ai)
        )
        sections += f"""<section class="group" id="ai">
  <div class="group-head"><h2>With AI</h2><div class="legends">{legend}</div></div>
  <div class="grid">{''.join(card(p) for p in with_ai)}</div>
</section>"""
    if classic:
        sections += f"""<section class="group" id="classic">
  <div class="group-head"><h2>Classic</h2><p>Made the traditional way, before I started bringing AI into my workflow.</p></div>
  <div class="grid">{''.join(card(p) for p in classic)}</div>
</section>"""
    chips = ""
    if with_ai and classic:
        chips = """<div class="chips" role="tablist">
  <button data-filter="all" class="on">All</button><button data-filter="ai">With AI</button><button data-filter="classic">Classic</button>
</div>"""
    body = f"""<section class="page-head">
  <p class="crumb"><a href="/">Home</a> / {cat['title']}</p>
  <h1>{cat['title']}</h1>
  <p class="lead">{e(cat['intro'])}</p>
  {chips}
</section>
{sections}"""
    first = items[0]["cover"]
    img = first.get("poster") or first.get("img") or "/assets/img/projeto01-poster.jpg"
    return page(f"/{key}/", cat["title"], cat["intro"], img, body, active=key)


def project_page(p):
    cat = CATEGORIES[p["category"]]
    media = p["media"]
    layout = ""
    if len(media) == 2:
        layout = "side" if any(m.get("vertical") for m in media) else "two"
    elif len(media) == 1 and media[0].get("vertical"):
        layout = "single-vertical"
    tags = "".join(f"<li>{e(t)}</li>" for t in p["tags"])
    play = ""
    if p.get("play"):
        play = f"""<div class="actions"><button class="btn primary" data-play="{p['play']}">▶ Play {e(p['title'])}</button><a class="btn" href="{p['play']}" target="_blank" rel="noopener">Open in a new tab ↗</a></div>"""
    ai_box = ""
    if p["ai"]:
        k = p["ai"]["kind"]
        ai_box = f"""<aside class="ai-box ai-box-{k}"><span class="ai ai-{k}">{AI_KINDS[k]['label']}</span><p>{e(p['ai']['how'])}</p></aside>"""
    same = [q for q in PROJECTS if q["category"] == p["category"]]
    i = same.index(p)
    nxt = same[(i + 1) % len(same)]
    status = f' · {e(p["status"])}' if p.get("status") else ""
    body = f"""<article class="project">
  <p class="crumb"><a href="/">Home</a> / <a href="/{p['category']}/">{cat['title']}</a> / {e(p['title'])}</p>
  <h1>{e(p['title'])}</h1>
  <p class="lead">{e(p['short'])}<span class="muted">{status}</span></p>
  <ul class="tags big">{tags}</ul>
  {play}
  <div class="p-media {layout}">{''.join(media_el(m) for m in media)}</div>
  <div class="p-cols">
    <div class="p-text">{p['body']}</div>
    {ai_box}
  </div>
  <nav class="p-next"><a href="/{p['category']}/">← All {cat['title'].lower()}</a><a href="/{nxt['category']}/{nxt['slug']}/">Next: {e(nxt['title'])} →</a></nav>
</article>"""
    cov = p["cover"]
    img = cov.get("poster") or cov.get("img") or "/assets/img/projeto01-poster.jpg"
    return page(f"/{p['category']}/{p['slug']}/", p["title"], p["short"], img, body, active=p["category"])


def home():
    def cat_card(key):
        cat = CATEGORIES[key]
        items = [p for p in PROJECTS if p["category"] == key]
        n_ai = sum(1 for p in items if p["ai"])
        names = " · ".join(p["title"] for p in items[:4])
        return f"""<a class="cat" href="/{key}/">
  <div class="cat-media">{media_el(cat['cover'])}</div>
  <div class="cat-body">
    <h2>{cat['title']} <span class="arrow">→</span></h2>
    <p>{e(cat['intro'])}</p>
    <p class="count">{len(items)} projects{f' · <span class="ai ai-built">{n_ai} with AI</span>' if n_ai else ''}</p>
    <p class="names">{e(names)}</p>
  </div>
</a>"""

    featured = [p for p in PROJECTS if p["slug"] in ("bait", "project-01", "ia-clips", "segunda-tela")]
    body = f"""<section class="hero">
  <p class="eyebrow">Game developer &amp; illustrator</p>
  <h1>{NAME}</h1>
  <p class="lead">I build games, characters and worlds in Unity and bring them to life with illustration and pixel art. I also build small programs for my own day to day, and lately I've been using AI a lot in how I work.</p>
</section>
<section class="cats">
  {cat_card('games')}
  {cat_card('programs')}
</section>
<section class="mini-cats">
  <a class="mini" href="/art/"><img src="/assets/img/pixel-anim.gif" alt="" class="pixel"><div><h3>Illustrations &amp; pixel art →</h3><p>Characters, speed draws and small worlds.</p></div></a>
  <a class="mini" href="/about/"><img src="/assets/img/about.png" alt="" class="face"><div><h3>About me →</h3><p>Who I am and how to reach me.</p></div></a>
</section>
<section class="group">
  <div class="group-head"><h2>Featured</h2></div>
  <div class="grid">{''.join(card(p) for p in featured)}</div>
</section>"""
    return page("/", NAME, "Games, programs and illustrations by Matheus Rocha. Unity, C#, Python, pixel art and projects built with AI.", "/assets/img/projeto01-poster.jpg", body)


def art():
    body = """<section class="page-head">
  <p class="crumb"><a href="/">Home</a> / Illustrations</p>
  <h1>Illustrations &amp; Pixel Art</h1>
  <p class="lead">Characters, visual stories and small worlds, one pixel at a time.</p>
</section>
<div class="art-grid">
  <figure class="art tall"><img src="/assets/img/pixel-art.png" alt="Pixel art goblin character" class="pixel"></figure>
  <figure class="art"><video data-src="/assets/video/illustration-1.mp4" poster="/assets/img/poster-illustration-1.jpg" muted loop playsinline></video></figure>
  <figure class="art"><img src="/assets/img/pixel-anim.gif" alt="Animated pixel art" class="pixel"></figure>
  <figure class="art wide"><video data-src="/assets/video/illustration-2.mp4" poster="/assets/img/poster-illustration-2.jpg" muted loop playsinline></video></figure>
  <figure class="art wide"><video src="/assets/video/speed-draw.mp4" poster="/assets/img/poster-speed-draw.jpg" controls playsinline preload="metadata"></video><figcaption>Speed draw</figcaption></figure>
</div>"""
    return page("/art/", "Illustrations", "Illustrations and pixel art by Matheus Rocha.", "/assets/img/poster-illustration-2.jpg", body, active="art")


def about():
    body = f"""<section class="about">
  <div class="about-photo"><img src="/assets/img/about.png" alt="{NAME}"></div>
  <div class="about-text">
    <p class="crumb"><a href="/">Home</a> / About</p>
    <h1>I'm {NAME}</h1>
    <p>I'm a full stack developer with experience building websites, software, games and automation tools. Alongside programming I have a strong background in design and visual creation: illustration, flyers, image editing, 3D architecture and UI/UX.</p>
    <p>That mix lets me look at a project both as a developer and as a designer. Lately I've been bringing AI into everything I do, both inside the programs I build and in the way I build them.</p>
    <div class="stats">
      <div><b>4+</b><span>years in game development</span></div>
      <div><b>200+</b><span>games made for an educational games company</span></div>
    </div>
  </div>
</section>
<section class="contact" id="contact">
  <h2>Let's build something together</h2>
  <p>Have a game, a character, a tool or a world in mind? Let's talk.</p>
  <div class="actions center">
    <a class="btn primary" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
    <a class="btn" href="{e(CV)}" target="_blank" rel="noopener">Download my CV</a>
    <a class="btn" href="{GITHUB}" target="_blank" rel="noopener">GitHub</a>
  </div>
</section>"""
    return page("/about/", "About", "About Matheus Rocha, game developer and illustrator.", "/assets/img/about.png", body, active="about")


def write(rel, text):
    f = ROOT / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8", newline="\n")


def main():
    for d in ("games", "programs", "art", "about"):
        shutil.rmtree(ROOT / d, ignore_errors=True)
    write("index.html", home())
    for key in CATEGORIES:
        write(f"{key}/index.html", category_page(key))
    for p in PROJECTS:
        write(f"{p['category']}/{p['slug']}/index.html", project_page(p))
    write("art/index.html", art())
    write("about/index.html", about())
    print(f"ok: {len(PROJECTS)} projetos, {len(PROJECTS) + 5} páginas")


if __name__ == "__main__":
    main()
