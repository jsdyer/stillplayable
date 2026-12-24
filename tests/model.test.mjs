import test from 'node:test'
import assert from 'node:assert/strict'
import * as m from '../web/model.mjs'

test('a specific feature and platform must both match',()=>{
 const r={name:'Example',kept:'Local LAN',platform:'PC',status:'Offline play'}
 assert.ok(m.match(r,'lan','PC',''))
 assert.ok(!m.match(r,'lan','Xbox 360',''))
 assert.ok(!m.match(r,'lan','PC','Delisted'))
})
test('month-only dates retain their precision',()=>assert.equal(m.formatDate('2024-01'),'January 2024'))

test('missing dates, duplicate editions, unmatched names and word boundaries',()=>{
 const rows=[{name:'Movie'},{name:'Movie 2'},{name:'Movie 2'},{name:'Imagine'}]
 const list=m.shelf('MOVIE 2\r\nmovie-2\nmag\n????\nMovie',rows)
 assert.deepEqual(list.map(r=>r.choices.length),[2,0,1])
 assert.equal(m.formatDate(null),'Undated index')
 assert.equal(m.shelf('new title',[...rows,{name:'A new title'}])[0].choices.length,1)
})
