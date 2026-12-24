import {comparison} from './compare.mjs'
import {$,el,explorer,link} from './ui.mjs'
import {match,formatDate,shelf} from './model.mjs'
const data=await fetch('./data/games.json').then(r=>r.json())
const menu=(field,label)=>[['',label],...[...new Set(data.map(d=>d[field]))].sort().map(s=>[s,s])]
function render(box,r){
 const slot=el("div")
 box.append(el('div',r.platform+' / '+formatDate(r.date),'eyebrow'),el('h2',r.name),el('span',r.status,'outcome'))
 for(const [heading,body,css] of [[r.section?'Offline status':r.status==='Unplayable'?'Offline fallback':'What remained',r.kept,'feature'],['What changed',r.lost,'feature removed']]){
  const item=el('div',null,css)
  item.append(el('strong',heading),el('p',body));box.append(item)
 }
 comparison(slot,r,data,(card,a)=>{
   card.append(el('strong',a.name),el('span',a.platform+' · '+(a.date||'Undated index')),el('b',a.status),el('p',a.kept),el('p',a.lost),link('Source',a.url))
 },a=>a.name+' · '+a.platform)
 box.append(slot)
 if(r.limit)box.append(el('p',r.limit))
 box.append(link('Read the '+r.publisher+' notice',r.url))
 const other=data.filter(a=>a!==r&&a.name===r.name)
 if(other.length){
  box.append(el('h3','Check the edition'))
  for(const a of other)box.append(openRecord(a,a.platform+' · '+formatDate(a.date)))
 }
}
const columns=['name','platform','date','status','kept','lost','limit','publisher','url','section']
explorer({data,filters:menu('platform','Every edition'),extra:menu('status','All effects'),match,render,
 defaultId:'forza-horizon-4-xbox-pc',describe:r=>[r.name,r.platform+' · '+r.status],
 summary:rows=>rows.length+' of '+data.length+' records',file:'game-service-notices',columns,values:r=>columns.map(k=>r[k])})

const dated=data.filter(r=>r.date).length
$('coverage').textContent=dated+' dated records and '+(data.length-dated)+' undated entries from PlayStation’s archive.'
function openRecord(r,label){
 const btn=el('button',label,'shelf-link')
 btn.onclick=()=>{
  document.dispatchEvent(new CustomEvent('showrecord',{detail:r.id}))
  $('detail').focus({preventScroll:true})
  $('detail').scrollIntoView({block:'start'})
 }
 return btn
}
function clearResults(){
 $('batch').replaceChildren()
 $('summary').textContent='Exact titles come first. Check the edition before relying on a match.'
}
function look(){
 const result=shelf($('bulk').value,data)
 const matches=result.filter(r=>r.choices.length)
 clearResults()
 $('summary').textContent=result.length
   ? matches.length+' of '+result.length+' different titles have possible matches. Review each edition.'
   : 'Enter at least one title, or try the sample list.'
 for(const entry of result){
  const row=el('div',null,'shelf-row')
  row.append(el('strong',entry.label))
  if(!entry.choices.length)row.append(el('span','No record here. Availability unknown.'))
  if(entry.choices.length&&!entry.exact)row.append(el('small','Partial matches'))
  for(const r of entry.choices)row.append(openRecord(r,r.name+' · '+r.platform+' · '+r.status))
  $('batch').append(row)
 }
}
$('lookup').onclick=look
$('bulk').oninput=clearResults
$('example').onclick=()=>{
 $('bulk').value=['MAG','LittleBigPlanet 3','Halo 3','Unreal Tournament 2004'].join('\n')
 look()
}
$('clear').onclick=()=>{$('bulk').value='';clearResults();$('bulk').focus()}
