import {el,explorer,link} from './ui.mjs'
import {match,formatDate} from './model.mjs'
const data=await fetch('./data/games.json').then(r=>r.json())
const menu=(field,label)=>[['',label],...[...new Set(data.map(d=>d[field]))].sort().map(s=>[s,s])]
function render(box,r){
 box.append(el('div',r.platform+' / '+formatDate(r.date),'eyebrow'),el('h2',r.name),el('span',r.status,'outcome'))
 for(const [heading,body,css] of [[r.status==='Unplayable'?'Offline fallback':'What remained',r.kept,'feature'],['What changed',r.lost,'feature removed']]){
  const item=el('div',null,css)
  item.append(el('strong',heading),el('p',body));box.append(item)
 }
 if(r.limit)box.append(el('p',r.limit))
 box.append(link('Read the '+r.publisher+' notice',r.url))
}
const columns=['name','platform','date','status','kept','lost','limit','publisher','url']
explorer({data,filters:menu('platform','Every edition'),extra:menu('status','All effects'),match,render,
 defaultId:'forza-horizon-4-xbox-pc',describe:r=>[r.name,r.platform+' · '+r.status],
 summary:rows=>rows.length+' of '+data.length+' records',file:'game-service-notices',columns,values:r=>columns.map(k=>r[k])})
