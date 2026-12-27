module.exports=async(req,res)=>{
 try{const id=(req.query.id||'').replace(/[^A-Za-z0-9]/g,'');
 const html=await (await fetch('https://www.eporner.com/video-'+id+'/',{headers:{'User-Agent':'Mozilla/5.0'}})).text();
 const ids=[...new Set([...html.matchAll(/video-([A-Za-z0-9]{11})/g)].map(m=>m[1]))].filter(x=>x!==id).slice(0,18);
 const vs=await Promise.all(ids.map(async i=>{try{return await (await fetch('https://www.eporner.com/api/v2/video/id/?id='+i+'&format=json')).json()}catch(e){return null}}));
 res.json({videos:vs.filter(v=>v&&v.title)})}catch(e){res.status(500).json({videos:[]})}
};
