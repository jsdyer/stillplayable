export function match(r,q,p,s){
 const norm=t=>t.toLowerCase().replace(/[’']/g,'')
 return (!p||r.platform===p)&&(!s||r.status===s)&&
 norm([r.name,r.platform,r.kept,r.lost,r.publisher,r.status,r.name.startsWith("Unreal Tournament")?"ut "+r.name.slice(18):""].join(' ')).includes(norm(q))
}
export const formatDate=d=>new Date((d.length===7?d+'-01':d)+'T12:00:00Z').toLocaleDateString('en-CA',{timeZone:'UTC',year:'numeric',month:'long',...(d.length>7?{day:'numeric'}:{})})
