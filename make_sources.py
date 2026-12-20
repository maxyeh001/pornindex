#!/usr/bin/env python3
"""Build sources.html: all analgalore-listed sources, verified direct links only."""
import re, html
from urllib.parse import urlparse

SRC = '/home/hatch/workspace/your_files/analgalore-765-sources.txt'
CHECK = '/home/hatch/workspace/pornindex/sources-check.tsv'
OUT = '/home/hatch/workspace/pornindex/sources.html'
EXCLUDE = {'teen21', 'teentvx', 'teenmegaworld', 'teencoreclub'}  # teen-named, never list
# Bot-blocked from this VM but domain confirmed from analgalore tile sample / known site
KNOWN_GOOD = {'xhamster': 'xhamster.com', 'spankbang': 'spankbang.com',
              'sheer': 'sheer.com', 'analdin': 'analdin.xxx',
              'pornoxo': 'pornoxo.com', 'xgroovy': 'xgroovy.com',
              'xozilla': 'xozilla.xxx'}
PAYS = {'xhamster', 'faphouse', 'clips4sale', 'aebn', 'abxxx', 'abmilf',
        'vxxx', '01tube', 'boobse', 'manysex', 'ooxxx'}
PARKED = ('hugedomains.com', 'broker.xxx', 'dan.com', 'sedo.com', 'afternic.com')
# Gay sources kept in their own section, never mixed into the main list
GAY = {'429men','prideboysxhub','gaydesirexhub','gaylovexhub','gayplex','gayhub',
       'gayck','gaymoka','gaynetwork','yeswegays','queercrush','daddy4k',
       'purehomo','drdaddypov','drdaddyvip'}

slugs = []
for line in open(SRC):
    m = re.match(r'\d+\.\s+(\S+)\s+-', line)
    if m and m.group(1) not in EXCLUDE:
        slugs.append(m.group(1))

checked = {}
for line in open(CHECK):
    parts = line.split()
    if len(parts) >= 4:
        checked[parts[0]] = (parts[1], parts[2], parts[3])

def verified_domain(slug):
    if slug in KNOWN_GOOD:
        return KNOWN_GOOD[slug]
    if slug not in checked:
        return None
    domain, code, final = checked[slug]
    if code != '200':
        return None
    host = urlparse(final).netloc.lower().removeprefix('www.').split(':')[0]
    if any(p in host for p in PARKED):
        return None
    base = slug.replace('-', '')
    if base not in host.replace('-', '').replace('.', ''):
        return None  # redirected somewhere else (network/parked)
    return domain

rows, gay_rows, linked = [], [], 0
for i, slug in enumerate(slugs, 1):
    dom = verified_domain(slug)
    badge = ' <span class="pay">pays</span>' if slug in PAYS else ''
    name = html.escape(slug)
    if dom:
        linked += 1
        chip = f'<a class="chip" href="https://{dom}/" target="_blank" rel="nofollow noopener" data-name="{name}">{name}{badge}</a>'
    else:
        chip = f'<span class="chip dead" data-name="{name}" title="Domain not verified yet">{name}{badge}</span>'
    (gay_rows if slug in GAY else rows).append(chip)

page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>All Sources ({len(slugs)}) — Pornindex</title>
<meta name="description" content="Every source site in the Pornindex index. Click a source to visit it directly. Nothing is hosted here. Adults only.">
<link rel="canonical" href="https://pornindex.example/sources.html">
<meta name="rating" content="adult"><meta name="RATING" content="RTA-5042-1996-1400-1577-RTA">
<style>
  *{{box-sizing:border-box}} body{{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#0b0b10;color:#f5f5f7}}
  header{{position:sticky;top:0;background:rgba(11,11,16,.92);backdrop-filter:blur(10px);padding:14px 16px;border-bottom:1px solid #262633;z-index:5}}
  .logo{{font-size:28px;font-weight:900;letter-spacing:-.5px}}.logo span{{background:linear-gradient(90deg,#ff2e88,#ff8a00);-webkit-background-clip:text;background-clip:text;color:transparent}}
  .logo a{{color:inherit;text-decoration:none}}
  .tag{{color:#a7a7b3;font-size:13px;margin-top:2px}}
  input{{font:inherit;border-radius:12px;border:1px solid #333344;background:#171722;color:#fff;padding:12px;width:100%;max-width:900px;margin-top:12px}}
  main{{max-width:1280px;margin:0 auto;padding:16px}}
  .chips{{display:flex;gap:8px;flex-wrap:wrap}}
  .chip{{text-decoration:none;background:#1c1c28;border:1px solid #333344;color:#ddd;padding:7px 11px;border-radius:999px;font-size:13px}}
  a.chip:hover{{border-color:#ff2e88;color:#fff}}
  .chip.dead{{opacity:.45}}
  .pay{{background:#1d7a3a;color:#fff;border-radius:999px;padding:1px 7px;font-size:10px;font-weight:800;margin-left:4px}}
  #gate{{position:fixed;inset:0;background:#0b0b10;z-index:20;display:flex;align-items:center;justify-content:center;padding:20px;text-align:center}}
  #gate .box{{max-width:420px}}.big{{font-size:42px;font-weight:900}}
  button{{font:inherit;border-radius:12px;border:0;background:linear-gradient(90deg,#ff2e88,#ff8a00);color:#fff;font-weight:800;cursor:pointer;padding:12px 18px}}
  footer{{color:#777786;font-size:12px;padding:24px 16px;text-align:center}}
</style>
</head>
<body>
<div id="gate"><div class="box">
  <div class="big">Porn<span style="color:#ff2e88">index</span></div>
  <p>Adults only. You must be 18+ to enter.</p>
  <button id="enter">I am 18+ — Enter</button>
</div></div>
<header>
  <div class="logo"><a href="index.html">Porn<span>index</span></a></div>
  <div class="tag">All {len(slugs)} source sites · {linked} verified live links · green “pays” = affiliate program · grey = domain not verified yet</div>
  <input id="filter" placeholder="Filter sources…" autocomplete="off">
</header>
<main>
  <h2>Main sources ({len(rows)})</h2>
  <div class="chips" id="list">
{chr(10).join(rows)}
  </div>
  <h2 id="gay" style="margin-top:32px">Gay sources ({len(gay_rows)})</h2>
  <p style="color:#a7a7b3;font-size:13px">Kept separate from the main list.</p>
  <div class="chips" id="gaylist">
{chr(10).join(gay_rows)}
  </div>
</main>
<footer>Pornindex test build · Link-out index, hosts nothing · DMCA / 2257 pages needed before public launch</footer>
<script>
const gate=document.getElementById('gate');
if(sessionStorage.getItem('pi18'))gate.remove();
document.getElementById('enter').onclick=()=>{{sessionStorage.setItem('pi18','1');gate.remove();}};
const chips=[...document.querySelectorAll('.chip[data-name]')];
document.getElementById('filter').addEventListener('input',e=>{{
  const q=e.target.value.trim().toLowerCase();
  chips.forEach(c=>c.style.display=c.dataset.name.includes(q)?'':'none');
}});
</script>
</body>
</html>
"""
open(OUT, 'w').write(page)
print(f'sources listed: {len(slugs)}  verified linked: {linked}  unlinked: {len(slugs)-linked}')
