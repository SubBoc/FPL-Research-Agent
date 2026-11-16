// Run with Node.js: node demo/test_frontend.cjs. No third-party packages.
const assert = require('node:assert/strict');
const L = require('./web/logic.js');
const player = (id, team, price, points, extra={}) => ({id:String(id), name:`Player ${id}`,
  position:'MID', team, price, recent_points:points, minutes:300, low_evidence:false, ...extra});
const current = {element:'1', position:'MID', team:'A', selling_price_millions:5.3};
const squad = [current,
  ...[10,11].map(id => ({element:String(id), team:'A'})),
  ...[50,51,52].map(id => ({element:String(id), team:'B'}))];
const players = [player(1,'A',5.3,9), player(2,'A',5.5,16), player(3,'C',5,15),
  player(4,'C',5.6,30), player(5,'C',5,30,{low_evidence:true,minutes:90}),
  player(50,'B',4.5,40), player(7,'C',4.5,40,{position:'DEF'}), player(8,'B',4.5,40)];
assert.deepEqual(L.candidates(players,squad,current,.2,false,'value').map(p=>p.id), ['3','2'],
  'Value ranking, exact-budget boundary, outgoing club release, ownership and full-club exclusions');
assert.deepEqual(L.candidates(players,squad,current,.2,false,'points').map(p=>p.id), ['2','3'],
  'Total-points mode should give a different ordering');
assert.equal(L.candidates(players,squad,current,.2,true,'value')[0].id, '5',
  'Low-evidence option must deliberately include a previously hidden candidate');
assert.equal(L.candidates(players,squad,current,-1,false,'value').length,0);
assert.equal(L.candidates(players,squad,null,2,false,'value').length,0);
const header = 'element,name,position,team,selling_price_millions';
assert.equal(L.parseCSV('\uFEFF'+header+'\r\n1,"Name, with comma",MID,A,5.3\r\n')[0].name, 'Name, with comma');
assert.throws(()=>L.parseCSV(header+'\n1,"Unclosed,MID,A,5.3'), /unclosed/);
assert.throws(()=>L.parseCSV('wrong,header\n1,2'), /format/);
const byId = new Map(players.map(p=>[p.id,p]));
assert(L.issues([current,current],byId,false).some(s=>s.includes('more than once')));
assert(L.issues([{...current,selling_price_millions:NaN}],byId,false).some(s=>s.includes('Selling prices')));
assert(L.issues([{...current,position:'GK'}],byId,false).some(s=>s.includes('wrong position')));
console.log('PASS: affordability, club replacement limits, ownership, position, ranking modes, low evidence, CSV and invalid inputs');
