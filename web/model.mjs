export function match(r,q,p,s){
 const norm=t=>t.toLowerCase().replace(/[’']/g,'')
 return (!p||r.platform===p)&&(!s||r.status===s)&&
 norm([r.name,r.platform,r.kept,r.lost,r.publisher,r.status,r.name.startsWith("Unreal Tournament")?"ut "+r.name.slice(18):""].join(' ')).includes(norm(q))
}
export const formatDate=d=>!d?'Undated index':new Date((d.length===7?d+'-01':d)+'T12:00:00Z').toLocaleDateString('en-CA',{timeZone:'UTC',year:'numeric',month:'long',...(d.length>7?{day:'numeric'}:{})})

// Look up one title per line. Prefer exact title matches and preserve platform choices.
const titleKey=s=>s.normalize('NFKD').toLowerCase().replace(/[’']/g,'')
 .replace(/[^a-z0-9]+/g,' ').trim()
export function shelf(input,records){
 const byTitle=records.map(r=>[titleKey(r.name),r])
 const unique=new Map()
 for(const line of input.split(/\r?\n/)){
   const key=titleKey(line)
   if(key&&!unique.has(key))unique.set(key,line.trim())
 }
 return [...unique].map(([key,label])=>{
   const exact=byTitle.filter(([name])=>name===key)
   const matches=exact.length ? exact : byTitle.filter(([name])=>(' '+name+' ').includes(' '+key+' '))
   return {label,exact:!!exact.length,choices:matches.map(([,r])=>r)}
 })
}
