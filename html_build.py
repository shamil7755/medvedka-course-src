# -*- coding: utf-8 -*-
import html as htmlmod

def esc(s):
    return htmlmod.escape(s, quote=True)

def slug(s):
    return "".join(c if c.isalnum() else "-" for c in s.lower())[:40].strip("-")

def video_card(title, vid, meta=""):
    url = embed_url(vid)
    return f"""<article class="card" data-id="{esc(vid)}" data-title="{esc(title.lower())}">
  <div class="video-wrap"><iframe src="{esc(url)}" allow="autoplay; fullscreen; picture-in-picture; clipboard-write; encrypted-media;" allowfullscreen loading="lazy" title="{esc(title)}"></iframe></div>
  <div class="card-body">
    <div class="card-title">{esc(title)}</div>
    <div class="card-foot">{f'<span class="card-meta">{esc(meta)}</span>' if meta else '<span></span>'}<button class="done" type="button" aria-pressed="false"><span class="tick"></span>Просмотрено</button></div>
  </div>
</article>"""

def grid(cards):
    return '<div class="grid">' + "".join(cards) + '</div>'

nav = []
secs = []
num = 0

def add_section(sec_id, title, subtitle, groups, count):
    """groups: list of (sub_title or None, cards)"""
    global num
    num += 1
    subs = [(f"{sec_id}-{i+1}", g) for i, (g, _) in enumerate(groups) if g]
    n = f"{num:02d}"
    if subs:
        items = "".join(f'<a href="#{sid}" class="nav-sub">{esc(g)}</a>' for sid, g in subs)
        nav.append(f'''<div class="nav-group">
  <div class="nav-row"><a href="#{sec_id}" class="nav-link" data-sec="{sec_id}"><span class="nav-num">{n}</span><span class="nav-txt">{esc(title)}</span></a><button class="nav-toggle" type="button" aria-label="Раскрыть"></button></div>
  <div class="nav-subs"><div>{items}</div></div>
</div>''')
    else:
        nav.append(f'<div class="nav-group"><div class="nav-row"><a href="#{sec_id}" class="nav-link" data-sec="{sec_id}"><span class="nav-num">{n}</span><span class="nav-txt">{esc(title)}</span></a></div></div>')
    body = [f'<section id="{sec_id}" class="sec"><div class="sec-head"><span class="sec-num">{n}</span><div><h2>{esc(title)}</h2>'
            + (f'<p class="sec-sub">{esc(subtitle)}</p>' if subtitle else '')
            + f'</div><span class="sec-count" data-sec="{sec_id}">{count} видео</span></div>']
    i = 0
    for g, cards in groups:
        i += 1
        if g:
            body.append(f'<h3 id="{sec_id}-{i}">{esc(g)}</h3>')
        body.append(grid(cards))
    body.append('</section>')
    secs.append("".join(body))

# Основной курс
groups = [(week, [video_card(t, v, d) for d, t, v in items]) for week, items in COURSE.items()]
add_section("course", "Основной курс", "Питание и тренировки · 4 недели по дням", groups, sum(len(c) for _, c in groups))

for name, val in MINI_COURSES.items():
    if isinstance(val, dict):
        groups = [(sub, [video_card(t, v) for t, v in items]) for sub, items in val.items()]
    else:
        groups = [(None, [video_card(t, v) for t, v in val])]
    add_section("mc-" + slug(name), name, "Мини-курс", groups, sum(len(c) for _, c in groups))

add_section("mfr", "МФР", "Миофасциальный релиз", [(None, [video_card(t, v) for t, v in MFR])], len(MFR))
add_section("instructions", "Обязательно к просмотру", "Обучающие видео по курсу", [(None, [video_card(t, v) for t, v in INSTRUCTIONS])], len(INSTRUCTIONS))

num += 1
nav.append(f'<div class="nav-group"><div class="nav-row"><a href="#inventory" class="nav-link" data-sec="inventory"><span class="nav-num">{num:02d}</span><span class="nav-txt">Оборудование и инвентарь</span></a></div></div>')
inv = esc(INVENTORY_TEXT).replace("\n\n", "</p><p>").replace("\n", "<br>")
secs.append(f'<section id="inventory" class="sec"><div class="sec-head"><span class="sec-num">{num:02d}</span><div><h2>Оборудование и инвентарь</h2><p class="sec-sub">Что понадобится для тренировок</p></div></div><div class="text-block"><p>{inv}</p></div></section>')

NAV = "\n".join(nav)
SECTIONS = "\n".join(secs)

CSS = """
:root{--bg:#fbf7f4;--card:#fff;--accent:#e8746a;--accent2:#f2a65a;--deep:#3b2a2f;--text:#2a2022;--muted:#8a7c7e;--border:#efe6e1;--side:300px;--hdr:64px}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:calc(var(--hdr) + 16px)}
body{margin:0;font-family:'Manrope',-apple-system,'Segoe UI',Roboto,Arial,sans-serif;background:var(--bg);color:var(--text)}
body:before{content:"";position:fixed;inset:-20% -10% auto auto;width:60vw;height:60vw;background:radial-gradient(circle,rgba(242,166,90,.18),transparent 60%);pointer-events:none;z-index:0}
header.top{position:fixed;top:0;left:0;right:0;height:var(--hdr);z-index:60;display:flex;align-items:center;gap:14px;padding:0 20px;background:rgba(255,255,255,.82);backdrop-filter:blur(14px);border-bottom:1px solid var(--border)}
.brand{font-family:'Unbounded','Manrope',sans-serif;font-weight:700;font-size:19px;letter-spacing:.5px;background:linear-gradient(90deg,var(--accent),var(--accent2));-webkit-background-clip:text;background-clip:text;color:transparent}
.brand-sub{color:var(--muted);font-size:12px}
.search{margin-left:auto;position:relative}
.search input{width:240px;padding:9px 14px 9px 36px;border:1px solid var(--border);border-radius:999px;background:#fff;font:inherit;font-size:14px;outline:none;transition:border-color .2s,width .3s}
.search input:focus{border-color:var(--accent);width:300px}
.search svg{position:absolute;left:12px;top:50%;transform:translateY(-50%);width:16px;height:16px;stroke:var(--muted)}
.icon-btn{width:42px;height:42px;border:1px solid var(--border);background:#fff;border-radius:12px;display:grid;place-items:center;cursor:pointer;flex-shrink:0;transition:background .2s}
.icon-btn:hover{background:#fdf0ec}
.burger span{display:block;width:18px;height:2px;background:var(--deep);border-radius:2px;transition:transform .3s,opacity .3s}
.burger span+span{margin-top:4px}
body.menu-open .burger span:nth-child(1){transform:translateY(6px) rotate(45deg)}
body.menu-open .burger span:nth-child(2){opacity:0}
body.menu-open .burger span:nth-child(3){transform:translateY(-6px) rotate(-45deg)}
#mobileBurger{display:none}
.collapse-btn svg{width:18px;height:18px;stroke:var(--deep);transition:transform .3s}
body.side-collapsed .collapse-btn svg{transform:rotate(180deg)}
.progress-pill{font-size:12px;color:var(--deep);background:#fff;border:1px solid var(--border);border-radius:999px;padding:7px 12px;white-space:nowrap}
.progress-pill b{color:var(--accent)}
nav.sidebar{position:fixed;top:var(--hdr);left:0;bottom:0;width:var(--side);background:#fff;border-right:1px solid var(--border);padding:18px 12px 30px;overflow-y:auto;z-index:50;transition:transform .35s cubic-bezier(.4,0,.2,1)}
body.side-collapsed nav.sidebar{transform:translateX(-100%)}
.nav-title{font-size:11px;letter-spacing:1.5px;text-transform:uppercase;color:var(--muted);padding:0 12px 10px}
.nav-row{display:flex;align-items:center}
.nav-link{flex:1;display:flex;align-items:center;gap:10px;padding:9px 10px;border-radius:10px;color:var(--text);text-decoration:none;font-size:14px;line-height:1.3;transition:background .2s,color .2s}
.nav-link:hover{background:#fdf0ec;color:var(--accent)}
.nav-link.active{background:linear-gradient(90deg,#fde3dc,#fff);color:var(--accent);font-weight:600}
.nav-num{font-size:11px;font-weight:700;color:var(--accent);background:#fdf0ec;border-radius:6px;padding:3px 6px;flex-shrink:0}
.nav-toggle{width:30px;height:30px;border:0;background:none;cursor:pointer;border-radius:8px;position:relative;flex-shrink:0}
.nav-toggle:hover{background:#fdf0ec}
.nav-toggle:after{content:"";position:absolute;left:11px;top:10px;width:7px;height:7px;border-right:2px solid var(--muted);border-bottom:2px solid var(--muted);transform:rotate(45deg);transition:transform .25s}
.nav-group.open .nav-toggle:after{transform:rotate(225deg);top:13px}
.nav-subs{display:grid;grid-template-rows:0fr;transition:grid-template-rows .3s ease}
.nav-subs>*{overflow:hidden}
.nav-group.open .nav-subs{grid-template-rows:1fr}
.nav-subs-inner{overflow:hidden}
.nav-sub{display:block;margin-left:26px;padding:7px 12px;border-left:2px solid var(--border);color:var(--muted);text-decoration:none;font-size:13px;transition:color .2s,border-color .2s}
.nav-sub:hover,.nav-sub.active{color:var(--accent);border-left-color:var(--accent)}
.overlay{position:fixed;inset:0;background:rgba(40,25,28,.35);backdrop-filter:blur(2px);z-index:45;opacity:0;pointer-events:none;transition:opacity .3s}
main.content{position:relative;z-index:1;margin-left:var(--side);padding:calc(var(--hdr) + 24px) 36px 40px;transition:margin-left .35s cubic-bezier(.4,0,.2,1)}
body.side-collapsed main.content{margin-left:0}
.hero{position:relative;overflow:hidden;border-radius:24px;padding:40px 40px 36px;margin-bottom:44px;color:#fff;background:linear-gradient(125deg,#e8746a 0%,#f2a65a 55%,#f6c48a 100%);box-shadow:0 20px 50px -20px rgba(232,116,106,.55)}
.hero:after{content:"";position:absolute;right:-60px;top:-60px;width:260px;height:260px;border-radius:50%;border:40px solid rgba(255,255,255,.14)}
.hero h1{font-family:'Unbounded','Manrope',sans-serif;font-size:34px;margin:0 0 8px;line-height:1.15}
.hero p{margin:0;opacity:.92;max-width:560px}
.stats{display:flex;gap:12px;flex-wrap:wrap;margin-top:22px}
.stat{background:rgba(255,255,255,.2);border:1px solid rgba(255,255,255,.35);border-radius:14px;padding:10px 16px;backdrop-filter:blur(6px)}
.stat b{display:block;font-size:22px}
.stat span{font-size:12px;opacity:.9}
.sec{margin-bottom:60px}
.sec-head{display:flex;align-items:center;gap:16px;margin-bottom:8px}
.sec-num{font-family:'Unbounded',sans-serif;font-size:30px;font-weight:700;color:transparent;-webkit-text-stroke:1.5px var(--accent);flex-shrink:0}
.sec h2{font-family:'Unbounded','Manrope',sans-serif;font-size:22px;margin:0;font-weight:600}
.sec-sub{color:var(--muted);margin:4px 0 0;font-size:13px}
.sec-count{margin-left:auto;font-size:12px;background:#fff;border:1px solid var(--border);border-radius:999px;padding:6px 12px;color:var(--muted);white-space:nowrap}
.sec h3{display:inline-block;font-size:13px;text-transform:uppercase;letter-spacing:1px;color:var(--deep);background:#fde3dc;border-radius:999px;padding:6px 14px;margin:26px 0 14px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:20px;margin-top:14px}
.card{background:var(--card);border:1px solid var(--border);border-radius:16px;overflow:hidden;transition:transform .25s,box-shadow .25s;opacity:0;transform:translateY(16px)}
.card.in{opacity:1;transform:none;transition:opacity .5s,transform .5s,box-shadow .25s}
.card.in:hover{transform:translateY(-4px);box-shadow:0 14px 30px -12px rgba(59,42,47,.25)}
.card.is-done{border-color:#bfe3c9}
.card.is-done .card-title{color:var(--muted)}
.video-wrap{position:relative;padding-top:56.25%;background:#1d1517}
.video-wrap iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.card-body{padding:12px 14px 14px}
.card-title{font-size:14px;font-weight:600;line-height:1.35}
.card-foot{display:flex;align-items:center;justify-content:space-between;margin-top:10px;gap:8px}
.card-meta{font-size:12px;color:var(--accent);font-weight:600}
.done{display:flex;align-items:center;gap:6px;border:1px solid var(--border);background:#fff;border-radius:999px;padding:5px 10px;font:inherit;font-size:12px;color:var(--muted);cursor:pointer;transition:all .2s}
.done:hover{border-color:#8fcca0}
.tick{width:14px;height:14px;border-radius:50%;border:1.5px solid currentColor;display:inline-block;position:relative}
.card.is-done .done{background:#e7f6eb;border-color:#8fcca0;color:#2f8a4a}
.card.is-done .tick{background:#2f8a4a;border-color:#2f8a4a}
.card.is-done .tick:after{content:"";position:absolute;left:4px;top:1px;width:3px;height:7px;border:solid #fff;border-width:0 2px 2px 0;transform:rotate(45deg)}
.text-block{background:#fff;border:1px solid var(--border);border-radius:16px;padding:22px 26px;font-size:14px;line-height:1.7;margin-top:14px}
.text-block a{color:var(--accent);word-break:break-all}
.empty{display:none;text-align:center;color:var(--muted);padding:60px 0}
.hidden{display:none!important}
#toTop{position:fixed;right:22px;bottom:22px;width:46px;height:46px;border-radius:50%;border:0;background:linear-gradient(135deg,var(--accent),var(--accent2));color:#fff;font-size:20px;cursor:pointer;box-shadow:0 10px 24px -8px rgba(232,116,106,.7);opacity:0;transform:translateY(20px);transition:all .3s;z-index:40}
#toTop.show{opacity:1;transform:none}
footer.bottom{margin-left:var(--side);text-align:center;color:var(--muted);font-size:12px;padding:20px 20px 40px;transition:margin-left .35s}
body.side-collapsed footer.bottom{margin-left:0}
@media (max-width:900px){
  #mobileBurger{display:grid;margin-left:auto}
  .collapse-btn,.progress-pill{display:none}
  .search{position:fixed;top:var(--hdr);left:0;right:0;padding:10px 14px;background:rgba(251,247,244,.95);backdrop-filter:blur(10px);z-index:44;border-bottom:1px solid var(--border)}
  .search input,.search input:focus{width:100%}
  .search svg{left:26px}
  nav.sidebar{left:auto;right:0;width:min(86vw,340px);transform:translateX(100%);border-right:0;border-left:1px solid var(--border);box-shadow:-20px 0 40px -20px rgba(0,0,0,.25)}
  nav.sidebar{z-index:70}
  .overlay{z-index:65;top:var(--hdr)}
  body.menu-open nav.sidebar{transform:none}
  body.menu-open .overlay{opacity:1;pointer-events:auto}
  main.content{margin-left:0;padding:calc(var(--hdr) + 76px) 16px 30px}
  footer.bottom{margin-left:0}
  .hero{padding:28px 22px;border-radius:20px}
  .hero h1{font-size:24px}
  .sec-head{flex-wrap:wrap}
  .sec-count{margin-left:0}
  .sec-num{font-size:24px}
  .sec h2{font-size:18px}
  .brand-sub{display:none}
}
"""

JS = """
const B=document.body,K='medvediva-done';
let done=new Set(JSON.parse(localStorage.getItem(K)||'[]'));
const cards=[...document.querySelectorAll('.card')];
const isMobile=()=>matchMedia('(max-width:900px)').matches;
function stats(){
  document.getElementById('doneCount').textContent=done.size;
  document.getElementById('heroDone').textContent=done.size;
}
cards.forEach(c=>{
  if(done.has(c.dataset.id))c.classList.add('is-done');
  c.querySelector('.done').addEventListener('click',()=>{
    const id=c.dataset.id;
    done.has(id)?done.delete(id):done.add(id);
    c.classList.toggle('is-done');
    localStorage.setItem(K,JSON.stringify([...done]));stats();
  });
});
stats();
document.getElementById('collapseBtn').onclick=()=>B.classList.toggle('side-collapsed');
document.getElementById('mobileBurger').onclick=()=>B.classList.toggle('menu-open');
document.querySelector('.overlay').onclick=()=>B.classList.remove('menu-open');
document.querySelectorAll('.nav-toggle').forEach(t=>t.onclick=()=>t.closest('.nav-group').classList.toggle('open'));
document.querySelectorAll('.nav-link,.nav-sub').forEach(a=>a.addEventListener('click',()=>{
  const g=a.closest('.nav-group');if(a.classList.contains('nav-link')&&g.querySelector('.nav-subs'))g.classList.add('open');
  if(isMobile())B.classList.remove('menu-open');
}));
document.querySelector('.nav-group .nav-subs')?.closest('.nav-group').classList.add('open');
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -40px 0px'});
cards.forEach(c=>io.observe(c));
const targets=[...document.querySelectorAll('section.sec, .sec h3[id]')];
const links={};document.querySelectorAll('.nav-link,.nav-sub').forEach(a=>links[a.getAttribute('href').slice(1)]=a);
function spy(){
  let cur=null,curSec=null;
  for(const t of targets){if(t.getBoundingClientRect().top<140){if(t.tagName==='SECTION'){curSec=t.id;cur=null}else cur=t.id}}
  document.querySelectorAll('.nav-link.active,.nav-sub.active').forEach(a=>a.classList.remove('active'));
  if(curSec&&links[curSec])links[curSec].classList.add('active');
  if(cur&&links[cur])links[cur].classList.add('active');
  document.getElementById('toTop').classList.toggle('show',scrollY>800);
}
addEventListener('scroll',spy,{passive:true});spy();
document.getElementById('toTop').onclick=()=>scrollTo({top:0});
const q=document.getElementById('q');
q.addEventListener('input',()=>{
  const v=q.value.trim().toLowerCase();let any=false;
  cards.forEach(c=>{const m=!v||c.dataset.title.includes(v);c.classList.toggle('hidden',!m);if(m){c.classList.add('in');any=true}});
  document.querySelectorAll('.grid').forEach(g=>g.classList.toggle('hidden',![...g.children].some(c=>!c.classList.contains('hidden'))));
  document.querySelectorAll('.sec h3').forEach(h=>h.classList.toggle('hidden',h.nextElementSibling.classList.contains('hidden')));
  document.querySelectorAll('section.sec').forEach(s=>{if(s.id!=='inventory')s.classList.toggle('hidden',!s.querySelector('.card:not(.hidden)'))});
  document.getElementById('inventory').classList.toggle('hidden',!!v);
  document.querySelector('.hero').classList.toggle('hidden',!!v);
  document.querySelector('.empty').style.display=any?'none':'block';
});
"""

SEARCH_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'
COLLAPSE_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="3"/><path d="M9 4v16M15 10l-2 2 2 2"/></svg>'

n_sections = num
html_doc = f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Medve.Diva — Питание и тренировки</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700&family=Unbounded:wght@600;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<header class="top">
  <button class="icon-btn collapse-btn" id="collapseBtn" type="button" aria-label="Свернуть меню">{COLLAPSE_SVG}</button>
  <div><div class="brand">MEDVE.DIVA</div><div class="brand-sub">Питание и тренировки</div></div>
  <label class="search">{SEARCH_SVG}<input id="q" type="search" placeholder="Поиск по {total} видео…" autocomplete="off"></label>
  <span class="progress-pill">Просмотрено <b id="doneCount">0</b> / {total}</span>
  <button class="icon-btn burger" id="mobileBurger" type="button" aria-label="Меню"><div><span></span><span></span><span></span></div></button>
</header>
<nav class="sidebar">
  <div class="nav-title">Разделы</div>
  {NAV}
</nav>
<div class="overlay"></div>
<main class="content">
  <div class="hero">
    <h1>Твоя видеотека<br>тренировок</h1>
    <p>Все видео курса в одном месте: основной курс по неделям, мини-курсы, МФР и инструкции. Отмечай просмотренное — прогресс сохранится.</p>
    <div class="stats">
      <div class="stat"><b>{total}</b><span>видео</span></div>
      <div class="stat"><b>{n_sections}</b><span>разделов</span></div>
      <div class="stat"><b>4</b><span>недели курса</span></div>
      <div class="stat"><b id="heroDone">0</b><span>просмотрено</span></div>
    </div>
  </div>
  {SECTIONS}
  <div class="empty">Ничего не найдено</div>
</main>
<footer class="bottom">Личная подборка видео курса Medve.Diva · для собственного использования</footer>
<button id="toTop" type="button" aria-label="Наверх">↑</button>
<script>{JS}</script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_doc)

print("index.html written, bytes:", len(html_doc.encode("utf-8")))
