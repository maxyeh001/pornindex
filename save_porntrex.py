import json,urllib.request,os
d=json.load(urllib.request.urlopen('https://www.pornindex.org/api/porntrex'))
vids=d.get('videos',[])
old=json.load(open('porntrex-index.json')) if os.path.exists('porntrex-index.json') else []
seen={v.get('id') or v.get('url') for v in old}
new=[v for v in vids if (v.get('id') or v.get('url')) not in seen]
json.dump(new+old,open('porntrex-index.json','w'))
print(len(new),len(new+old))
