import json,os,re,sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 200
stars=json.load(open('pornstars-cache.json'))
have={f[:-5] for f in os.listdir('models')}
cand=[]
for s,v in stars.items():
    if s in have: continue
    name=v.get('name','')
    if not re.fullmatch(r"[A-Za-z][A-Za-z .'-]{2,40}",name): continue
    if re.search(r'teen|underage|school',name,re.I): continue
    vid=v.get('videos',0)
    if vid<5: continue
    cand.append((vid,s,name,v))
pass # cache order is top-rank order
pick=cand[:N]
tpl=open('models/eva-henger.html').read()
added=[]
for vid,s,name,v in pick:
    h=tpl.replace('Éva Henger',name).replace('Eva Henger',name).replace('eva-henger',s)
    h=h.replace('https://pornindex.org/','https://www.pornindex.org/')
    open(f'models/{s}.html','w').write(h); added.append((s,name,vid))
# models.html cards: insert before </div> grid end marker - append cards before <script
mh=open('models.html').read()
cards=''.join(f'<a class="mcard" href="models/{s}.html" data-name="{name.lower()}" data-videos="{vid}"><span class="mn">{name}</span><span class="mv">{vid:,} videos</span></a>\n' for s,name,vid in added)
if 'mcard' in mh and added[0][0] not in mh:
    i=mh.rfind('</a>'); mh=mh[:i+4]+'\n'+cards+mh[i+4:]
    total=len(have)-1+len(added)
    mh=re.sub(r'[\d,]+ porn stars indexed',f'{total:,} porn stars indexed',mh)
    mh=re.sub(r'— [\d,]+ Models',f'— {total:,} Models',mh)
    open('models.html','w').write(mh)
# sitemap add
sm=open('sitemap.xml').read()
add=''.join(f'<url><loc>https://www.pornindex.org/models/{s}.html</loc></url>\n' for s,_,_ in added if s not in sm)
open('sitemap.xml','w').write(sm.replace('</urlset>',add+'</urlset>'))
print(len(added)); print(', '.join(n for _,n,_ in added[:20]))
open('/tmp/added_models.txt','w').write('\n'.join(f'models/{s}.html' for s,_,_ in added))
