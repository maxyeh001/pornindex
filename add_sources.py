#!/usr/bin/env python3
"""Add more source sites to Pornindex (Dec 19, 2026).
Search link-out row on home/category/model pages: Eporner, Pornhub,
XVideos, xHamster, RedTube, YouPorn, Tube8 (all search URLs verified
200 on Dec 19, 2026). RedTube tiles hook via redtube-proxy-worker.js
(RedTube API has no CORS, so tiles need the worker deployed first;
REDTUBE_PROXY='' keeps it off and clean until then)."""
import re, urllib.parse
from pathlib import Path

ROOT = Path(__file__).parent

SOURCES = [
    ("Eporner",  "https://www.eporner.com/search/{q}/"),
    ("Pornhub",  "https://www.pornhub.com/video/search?search={q}"),
    ("XVideos",  "https://www.xvideos.com/?k={q}"),
    ("xHamster", "https://xhamster.com/search/{q}"),
    ("RedTube",  "https://www.redtube.com/?search={q}"),
    ("YouPorn",  "https://www.youporn.com/search/?query={q}"),
    ("Tube8",    "https://www.tube8.com/searches.html?q={q}"),
]

def source_links(query, prefix):
    q = urllib.parse.quote_plus(query)
    items = "".join(
        f'<li><a href="{prefix}out.html?l={urllib.parse.quote(tpl.format(q=q), safe="")}" '
        f'target="_blank" rel="nofollow noopener">{name} search: {query}</a></li>'
        for name, tpl in SOURCES)
    return f"<ul>{items}</ul>"

# ---- out.html allowlist ----
out = (ROOT / "out.html").read_text()
old = "const ALLOWED = new Set(['eporner.com','www.eporner.com','pornhub.com','www.pornhub.com','xvideos.com','www.xvideos.com']);"
new = ("const ALLOWED = new Set(['eporner.com','www.eporner.com','pornhub.com','www.pornhub.com',"
       "'xvideos.com','www.xvideos.com','xhamster.com','www.xhamster.com','redtube.com','www.redtube.com',"
       "'youporn.com','www.youporn.com','tube8.com','www.tube8.com']);")
assert old in out
(ROOT / "out.html").write_text(out.replace(old, new))
print("out.html allowlist: 7 source sites")

# ---- model pages: 3 search links -> 7 ----
changed = 0
for p in sorted((ROOT / "models").glob("*.html")):
    s = p.read_text()
    m = re.search(r"<h1>(.*) Videos</h1>", s)
    assert m, p
    name = m.group(1)
    s2, n = re.subn(r"<ul>\s*<li><a href=\"https://www\.eporner\.com/search/.*?</ul>",
                    source_links(name, "../"), s, flags=re.S)
    assert n == 1, (p, n)
    s2 = s2.replace("model index page with Eporner, Pornhub and XVideos search links",
                    "model index page with search links to 7 source sites")
    p.write_text(s2)
    changed += 1
print("model pages:", changed)

# ---- category pages: source row + RedTube tile hook ----
changed = 0
for p in sorted((ROOT / "categories").glob("*.html")):
    s = p.read_text()
    m = re.search(r"<h1>(.*) Videos</h1>", s)
    assert m, p
    name = m.group(1)
    row = (f"<h2>Search {name} on more sites</h2>"
           + source_links(name.lower(), "../"))
    anchor = '<p id="status">Loading videos…</p>'
    assert anchor in s and "Search " + name + " on more sites" not in s, p
    s = s.replace(anchor, row + anchor)
    # RedTube tiles (off until REDTUBE_PROXY is set to the deployed worker)
    s = s.replace("const QUERY=", "const REDTUBE_PROXY='';\nconst QUERY=")
    old_tail = "  if(!vids.length)next.style.visibility='hidden';"
    new_tail = """  if(REDTUBE_PROXY){try{
   const rd=await (await fetch(REDTUBE_PROXY+'?search='+encodeURIComponent(QUERY)+'&page='+page)).json();
   const rv=(rd.videos||[]).map(x=>x.video).filter(v=>v&&!bad.test(v.title||''));
   document.getElementById('grid').insertAdjacentHTML('beforeend',rv.map(v=>
    '<a class="card" href="../out.html?l='+encodeURIComponent(v.url)+'" target="_blank" rel="nofollow noopener">'
    +'<div class="thumb"><img loading="lazy" src="'+esc(v.default_thumb)+'" alt=""><span class="src" style="background:#e50914">RedTube</span><span class="dur">'+esc(v.duration||'')+'</span></div>'
    +'<div class="meta"><div class="title">'+esc(v.title)+'</div><div class="sub">'+Number(v.views||0).toLocaleString()+' views · ★ '+esc(v.rating||'')+'</div></div></a>').join(''));
  }catch(e){}}
  if(!vids.length)next.style.visibility='hidden';"""
    assert old_tail in s, p
    s = s.replace(old_tail, new_tail)
    p.write_text(s)
    changed += 1
print("category pages:", changed)

# ---- homepage: dynamic source row + RedTube tile hook ----
idx = (ROOT / "index.html").read_text()
assert 'id="sources"' not in idx
idx = idx.replace('<div id="status">Type a model name and press Search.</div>',
                  '<div id="status">Type a model name and press Search.</div>\n  <div id="sources" class="chips" style="margin-bottom:14px"></div>')
js_sources = """
const REDTUBE_PROXY=''; // set to deployed redtube-proxy-worker.js URL to add RedTube tiles
const SOURCES=[['Eporner','https://www.eporner.com/search/{q}/'],['Pornhub','https://www.pornhub.com/video/search?search={q}'],['XVideos','https://www.xvideos.com/?k={q}'],['xHamster','https://xhamster.com/search/{q}'],['RedTube','https://www.redtube.com/?search={q}'],['YouPorn','https://www.youporn.com/search/?query={q}'],['Tube8','https://www.tube8.com/searches.html?q={q}']];
function renderSources(query){
  const q=encodeURIComponent(query).replace(/%20/g,'+');
  $('#sources').innerHTML='<span style="color:#a7a7b3;font-size:13px">Search “'+esc(query)+'” on:</span>'
    +SOURCES.map(([n,t])=>`<a class="chip" href="out.html?l=${encodeURIComponent(t.replace('{q}',q))}" target="_blank" rel="nofollow noopener">${n}</a>`).join('');
}
"""
idx = idx.replace("function esc(s)", js_sources + "function esc(s)")
idx = idx.replace("  currentQuery=query;page=p;",
                  "  currentQuery=query;page=p;renderSources(query);")
old_more = "    $('#more').style.display=videos.length?'inline-block':'none';"
new_more = """    if(REDTUBE_PROXY){try{
      const rd=await (await fetch(REDTUBE_PROXY+'?search='+encodeURIComponent(query)+'&page='+p)).json();
      const rv=(rd.videos||[]).map(x=>x.video).filter(v=>v&&!banned.test(v.title||''));
      $('#grid').insertAdjacentHTML('beforeend',rv.map(v=>`<a class="card" href="out.html?l=${encodeURIComponent(v.url)}" target="_blank" rel="nofollow noopener">
        <div class="thumb"><img loading="lazy" src="${esc(v.default_thumb)}" alt=""><span class="src" style="background:#e50914">RedTube</span><span class="dur">${esc(v.duration||'')}</span></div>
        <div class="meta"><div class="title">${esc(v.title)}</div><div class="sub">${Number(v.views||0).toLocaleString()} views · ★ ${esc(v.rating||'')}</div></div>
      </a>`).join(''));
    }catch(e){}}
    $('#more').style.display=videos.length?'inline-block':'none';"""
assert old_more in idx
idx = idx.replace(old_more, new_more)
idx = idx.replace("Source: Eporner API", "Sources: Eporner API tiles + search links to 7 sites")
(ROOT / "index.html").write_text(idx)
print("index.html done")
print("DONE")
