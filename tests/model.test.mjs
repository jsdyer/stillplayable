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
