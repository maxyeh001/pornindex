#!/usr/bin/env python3
"""Convert Pornindex to analgalore-style link-out: no player, no embeds,
tiles click through /out to the source site. Adds category pages."""
import html, os, re, zipfile
from pathlib import Path

ROOT = Path(__file__).parent

CATEGORIES = [
    ("amateur", "Amateur"), ("anal", "Anal"), ("asian", "Asian"),
    ("bbw", "BBW"), ("big-ass", "Big Ass"), ("big-tits", "Big Tits"),
    ("blonde", "Blonde"), ("blowjob", "Blowjob"), ("brunette", "Brunette"),
    ("creampie", "Creampie"), ("ebony", "Ebony"), ("fetish", "Fetish"),
    ("hardcore", "Hardcore"), ("latina", "Latina"), ("lesbian", "Lesbian"),
    ("massage", "Massage"), ("masturbation", "Masturbation"), ("milf", "MILF"),
    ("pawg", "PAWG"), ("pov", "POV"), ("public", "Public"),
    ("redhead", "Redhead"), ("speculum", "Speculum"), ("squirt", "Squirt"),
    ("threesome", "Threesome"),
]

# ---------- backup ----------
backup_dir = ROOT.parent / "pornindex-backups"
backup_dir.mkdir(exist_ok=True)
backup = backup_dir / "pornindex-before-linkout.zip"
if not backup.exists():
    with zipfile.ZipFile(backup, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(ROOT / "index.html", "index.html")
        for p in sorted((ROOT / "models").glob("*.html")):
            z.write(p, f"models/{p.name}")
    print("backup:", backup)

# ---------- out.html redirector (allowlisted hosts only) ----------
(ROOT / "out.html").write_text("""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<meta name="rating" content="adult"><meta name="RATING" content="RTA-5042-1996-1400-1577-RTA">
<title>Leaving Pornindex…</title>
<style>body{font-family:system-ui,sans-serif;background:#0b0b10;color:#f5f5f7;text-align:center;padding:60px 20px}a{color:#ff7ab0}</style>
</head><body>
<p id="msg">Taking you to the source site…</p>
<script>
// Link-out redirector, like analgalore's /out/?l=... but allowlisted so
// nobody can use this domain as an open redirect to phishing sites.
const ALLOWED = new Set(['eporner.com','www.eporner.com','pornhub.com','www.pornhub.com','xvideos.com','www.xvideos.com']);
const target = new URLSearchParams(location.search).get('l') || '';
try {
  const u = new URL(target);
  if (u.protocol === 'https:' && ALLOWED.has(u.hostname)) {
    location.replace(u.href);
  } else { throw new Error('blocked'); }
} catch (e) {
  document.getElementById('msg').innerHTML =
    'That link is not allowed. <a href="index.html">Back to Pornindex</a>';
}
</script>
</body></html>
""")

# ---------- category pages ----------
cat_dir = ROOT / "categories"
cat_dir.mkdir(exist_ok=True)
cat_links = " · ".join(f'<a href="{s}.html">{n}</a>' for s, n in CATEGORIES)
for slug, name in CATEGORIES:
    query = name.lower()
    page = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name} Videos — Pornindex</title>
<meta name="description" content="Browse {name} videos on Pornindex and click through to watch on the source site. Pornindex hosts no videos — every tile links out. Adults only.">
<link rel="canonical" href="https://pornindex.example/categories/{slug}.html">
<meta name="rating" content="adult"><meta name="RATING" content="RTA-5042-1996-1400-1577-RTA">
<meta property="og:type" content="website"><meta property="og:title" content="{name} Videos — Pornindex">
<meta property="og:description" content="Browse {name} videos and click through to watch on the source site. Adults only.">
<meta property="og:url" content="https://pornindex.example/categories/{slug}.html">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"CollectionPage","name":"{name} Videos — Pornindex","url":"https://pornindex.example/categories/{slug}.html"}}</script>
<style>body{{font-family:system-ui,sans-serif;background:#0b0b10;color:#f5f5f7;max-width:1280px;margin:0 auto;padding:20px;line-height:1.6}}a{{color:#ff7ab0}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:14px}}
.card{{background:#15151f;border:1px solid #262633;border-radius:14px;overflow:hidden;color:inherit;text-decoration:none;display:block}}
.thumb{{position:relative;aspect-ratio:16/9;background:#222}}.thumb img{{width:100%;height:100%;object-fit:cover;display:block}}
.dur{{position:absolute;right:8px;bottom:8px;background:rgba(0,0,0,.8);padding:2px 7px;border-radius:6px;font-size:12px}}
.src{{position:absolute;left:8px;top:8px;background:#ff2e88;color:#fff;padding:2px 8px;border-radius:999px;font-size:11px;font-weight:800}}
.meta{{padding:10px}}.title{{font-size:14px;line-height:1.35}}.sub{{color:#9a9aa8;font-size:12px;margin-top:6px}}
.pager{{display:flex;gap:14px;justify-content:center;margin:24px 0;font-weight:700}}
@media(max-width:640px){{.grid{{grid-template-columns:repeat(auto-fill,minmax(160px,1fr))}}}}</style>
</head><body>
<nav><a href="../index.html">Pornindex</a> &rsaquo; Categories &rsaquo; {name}</nav>
<h1>{name} Videos</h1>
<p>Browse {name} videos below. Click a tile to watch it on the source site — Pornindex hosts no video files and has no player, it only indexes and links out.</p>
<p id="status">Loading videos…</p>
<div class="grid" id="grid"></div>
<nav class="pager"><a id="prev" href="#">&larr; Prev page</a><span id="pageno"></span><a id="next" href="#">Next page &rarr;</a></nav>
<h2>More categories</h2><p>{cat_links}</p>
<footer><p>Adults only (18+). Pornindex is an index and link-out site; all videos belong to their source sites.</p></footer>
<script>
const QUERY={query!r};
const page=Math.max(1,parseInt(new URLSearchParams(location.search).get('page')||'1',10)||1);
const bad=/\\b(teen|underage|schoolgirl|leaked)\\b/i;
document.getElementById('pageno').textContent='Page '+page;
const prev=document.getElementById('prev'),next=document.getElementById('next');
prev.href='?page='+(page-1); if(page<=1)prev.style.visibility='hidden';
next.href='?page='+(page+1);
function esc(s){{return String(s||'').replace(/[&<>"']/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c]))}}
(async()=>{{
 const u='https://www.eporner.com/api/v2/video/search/?query='+encodeURIComponent(QUERY)+'&per_page=24&page='+page+'&thumbsize=big&order=top-rated&gay=0&lq=1&format=json';
 try{{const d=await (await fetch(u)).json();
  const vids=(d.videos||[]).filter(v=>!bad.test((v.title||'')+' '+(v.keywords||'')));
  document.getElementById('status').textContent=vids.length?('Page '+page+' · source: Eporner · click a tile to watch there'):'No videos on this page.';
  document.getElementById('grid').innerHTML=vids.map(v=>
   '<a class="card" href="../out.html?l='+encodeURIComponent(v.url)+'" target="_blank" rel="nofollow noopener">'
   +'<div class="thumb"><img loading="lazy" src="'+esc(v.default_thumb&&v.default_thumb.src)+'" alt=""><span class="src">Eporner</span><span class="dur">'+esc(v.length_min||'')+'</span></div>'
   +'<div class="meta"><div class="title">'+esc(v.title)+'</div><div class="sub">'+Number(v.views||0).toLocaleString()+' views · ★ '+esc(v.rate||'')+'</div></div></a>').join('');
  if(!vids.length)next.style.visibility='hidden';
 }}catch(e){{document.getElementById('status').textContent='Could not load videos right now.'}}
}})();
</script>
</body></html>
"""
    (cat_dir / f"{slug}.html").write_text(page)
print("categories:", len(CATEGORIES))

# ---------- homepage ----------
idx = (ROOT / "index.html").read_text()
repls = [
    ("Find models A-Z and watch videos streaming from the source site.",
     "Find models A-Z, browse categories, and click through to watch on the source site. Nothing is hosted here."),
    ("Find porn stars A-Z and watch videos streaming from the source site.",
     "Find porn stars A-Z and click through to watch on the source site."),
    ("Search models &amp; videos. Streams play from the source site — nothing is hosted here.",
     "Search models &amp; categories. Click a video to watch it on the source site — nothing is hosted here, no player here."),
    ("Pornindex test build · Embed-only · Source: Eporner API",
     "Pornindex test build · Link-out index, hosts nothing · Source: Eporner API"),
]
for a, b in repls:
    assert a in idx, a
    idx = idx.replace(a, b)

# remove player section + css
idx = re.sub(r'\s*<section id="player">.*?</section>', '', idx, flags=re.S)
idx = re.sub(r'\s*#player\{[^}]*\}\s*#player iframe\{[^}]*\}\s*#player \.bar\{[^}]*\}', '', idx)
assert 'id="player"' not in idx and '<iframe' not in idx

# categories section before model index
cat_chips = "".join(f'<a class="chip" href="categories/{s}.html">{n}</a>' for s, n in CATEGORIES)
idx = idx.replace(
    '<h2 style="margin:4px 0 10px">Model index',
    '<h2 style="margin:4px 0 10px">Categories</h2>\n'
    f'  <div class="chips" style="margin-bottom:18px">{cat_chips}</div>\n'
    '  <h2 style="margin:4px 0 10px">Model index')
idx = idx.replace(".chip{background:", ".chip{text-decoration:none;background:")

# model chips now go to their model page (real links, like a category tile)
old = "document.querySelectorAll('.model').forEach(c=>c.onclick=e=>{if(e.metaKey||e.ctrlKey)return;e.preventDefault();$('#q').value=c.textContent;run(c.textContent,1,true)});"
assert old in idx
idx = idx.replace(old, "// model chips are real links to models/<slug>.html")

# search results: cards link out through out.html, no embed player
old_card = """      const embed=(v.embed&&v.embed.startsWith('https://www.eporner.com/embed/'))?v.embed:('https://www.eporner.com/embed/'+encodeURIComponent(v.id)+'/');
      return `<article class="card" data-embed="${esc(embed)}" data-title="${esc(v.title)}" data-url="${esc(v.url)}">
        <div class="thumb"><img loading="lazy" src="${esc(thumb)}" alt=""><span class="src">Eporner</span><span class="dur">${esc(v.length_min||'')}</span></div>
        <div class="meta"><div class="title">${esc(v.title)}</div><div class="sub">${Number(v.views||0).toLocaleString()} views · ★ ${esc(v.rate||'')}</div></div>
      </article>`}).join(''));
    document.querySelectorAll('.card:not([data-bound])').forEach(card=>{card.dataset.bound=1;card.onclick=()=>{
      $('#frame').src=card.dataset.embed;$('#ptitle').textContent=card.dataset.title;$('#plink').href=card.dataset.url;
      $('#player').style.display='block';window.scrollTo({top:0,behavior:'smooth'});
    }});"""
new_card = """      return `<a class="card" href="out.html?l=${encodeURIComponent(v.url)}" target="_blank" rel="nofollow noopener">
        <div class="thumb"><img loading="lazy" src="${esc(thumb)}" alt=""><span class="src">Eporner</span><span class="dur">${esc(v.length_min||'')}</span></div>
        <div class="meta"><div class="title">${esc(v.title)}</div><div class="sub">${Number(v.views||0).toLocaleString()} views · ★ ${esc(v.rate||'')}</div></div>
      </a>`}).join(''));"""
assert old_card in idx
idx = idx.replace(old_card, new_card)
idx = idx.replace(".card{background:", ".card{color:inherit;text-decoration:none;display:block;background:")
idx = idx.replace("if(reset){$('#grid').innerHTML='';$('#player').style.display='none';$('#frame').src=''}",
                  "if(reset){$('#grid').innerHTML=''}")
idx = idx.replace("$('#close').onclick=e=>{e.preventDefault();$('#player').style.display='none';$('#frame').src=''};\n", "")
idx = idx.replace("'Results for “'+query+'” — page '+p+' · source: Eporner'",
                  "'Results for “'+query+'” — page '+p+' · source: Eporner · click a tile to watch there'")
assert 'embed' not in idx.lower(), [l for l in idx.splitlines() if 'embed' in l.lower()]
(ROOT / "index.html").write_text(idx)
print("index.html done")

# ---------- model pages ----------
changed = 0
for p in sorted((ROOT / "models").glob("*.html")):
    s = p.read_text()
    orig = s
    s = s.replace("videos streaming from the source. ", "videos — click through to watch on the source site. ")
    s = s.replace("Videos stream from the source site through embeds and search links — Pornindex hosts no video files.",
                  "Every video tile links out to the source site — Pornindex hosts no video files and has no player.")
    s = re.sub(r"top rated, streaming from Eporner\. Click a video to play it here\.",
               "top rated on Eporner. Click a tile to watch it on Eporner.", s)
    s = re.sub(r'\s*<div id="player".*?</div>', '', s, flags=re.S)
    s = s.replace("const c=document.createElement('div');c.style.cursor='pointer';",
                  "const c=document.createElement('a');c.href='../out.html?l='+encodeURIComponent(v.url);"
                  "c.target='_blank';c.rel='nofollow noopener';"
                  "c.style.cssText='color:inherit;text-decoration:none;display:block';")
    s = re.sub(r"\s*c\.onclick=\(\)=>\{document\.getElementById\('player'\).*?\};", "", s, flags=re.S)
    # widen grid container a touch for tiles
    s = s.replace("max-width:860px", "max-width:1100px")
    assert '<iframe' not in s and 'v.embed' not in s and 'id="player"' not in s, p
    assert "out.html?l=" in s, p
    if s != orig:
        p.write_text(s)
        changed += 1
print("model pages changed:", changed)

# ---------- sitemap: add categories after home ----------
sm = (ROOT / "sitemap.xml").read_text()
if "/categories/" not in sm:
    cat_urls = "".join(
        f"<url><loc>https://pornindex.example/categories/{s}.html</loc></url>\n"
        for s, _ in CATEGORIES)
    sm = sm.replace("<url><loc>https://pornindex.example/</loc></url>\n",
                    "<url><loc>https://pornindex.example/</loc></url>\n" + cat_urls)
    (ROOT / "sitemap.xml").write_text(sm)
print("sitemap urls:", sm.count("<url>"))
print("DONE")
