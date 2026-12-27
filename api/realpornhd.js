let cache=null,at=0;
function parseCSV(t){const rows=[];let r=[],c='',q=false;for(let i=0;i<t.length;i++){const ch=t[i];if(q){if(ch=='"'){if(t[i+1]=='"'){c+='"';i++}else q=false}else c+=ch}else if(ch=='"')q=true;else if(ch==','){r.push(c);c=''}else if(ch=='\n'){r.push(c);rows.push(r);r=[];c=''}else if(ch!='\r')c+=ch}return rows}
module.exports=async(req,res)=>{
 try{
  if(!cache||Date.now()-at>3600000){const t=await (await fetch('https://realpornhd.com/feeds/feed_insert.csv')).text();const rows=parseCSV(t);const h=rows[0];cache=rows.slice(1).map(r=>Object.fromEntries(h.map((k,i)=>[k,r[i]]))).filter(v=>v.id);at=Date.now()}
  const q=(req.query.search||'').toLowerCase();const words=q.split(/\s+/).filter(Boolean);
  let vs=cache.filter(v=>!words.length||words.every(w=>((v.title||'')+' '+(v.categories||'')+' '+(v.models||'')).toLowerCase().includes(w)));
  if(!vs.length&&words.length)vs=cache.filter(v=>words.some(w=>((v.title||'')+' '+(v.categories||'')).toLowerCase().includes(w)));
  vs.sort((a,b)=>{const s=v=>words.reduce((x,w)=>x+((v.title||'').toLowerCase().includes(w)?10:0),0);return s(b)-s(a)});res.json({videos:vs.slice(((+req.query.page||1)-1)*20,((+req.query.page||1)-1)*20+100).map(v=>({id:v.id,slug:(v.video_url||'').split('/').pop(),title:v.title,thumb:v.thumbnail_url,duration:v.duration,hd:v.hd,models:v.models}))});
 }catch(e){res.status(500).json({videos:[]})}
};
