import {readFileSync as read,writeFileSync as write} from 'node:fs'
import {runInNewContext} from 'node:vm'
import assert from 'node:assert/strict'
const html=read('index.html','utf8'),program=html.split('<script>')[1].split('</script>')[0]
const node=()=>({setAttribute(){},classList:{add(){},remove(){},toggle(){}},addEventListener(){},click(){if(this.onclick)this.onclick()},remove(){}})
const els=new Map([...html.matchAll(/ id="([^"]+)"/g)].map(x=>[x[1],node()]))
const buttons=[node(),node(),node()];
const document={getElementById:k=>{assert(els.has(k),k);return els.get(k)},addEventListener(){},querySelectorAll:()=>buttons,createElement:node,body:{appendChild(){}}}
let output
const ctx={document,console,assert,setTimeout(){},clearTimeout(){},Blob,URL:{createObjectURL(o){output=o;return 'blob:local'}}}
runInNewContext(program+String.raw`
for(let i=0;i<3;i++){
 index=i;
 assert.equal(problem(),'');
 const v=svg(active());assert(!v.includes('NaN')&&!v.includes('undefined'));
 for(const k of ['2.93 m','3.25 m','5.27 m','7.70 m','1.93 m slider','Shared bath','En suite','Main bedroom','Bedroom 2','Bedroom 3'])assert(v.includes(k),k);
}
index=1;current='sofa';
let snap=JSON.stringify(layouts);
alter([200,10,90]);assert.equal(loc().sofa[0],200);
$('undo').onclick();assert.equal(JSON.stringify(layouts),snap);
$('rotate').onclick();assert(loc().sofa[2]!==90);$('undo').onclick();
$('remove').onclick();assert.equal(loc().sofa,null);$('remove').onclick();assert(loc().sofa);
assert.equal(JSON.stringify(readDocument(documentData())),JSON.stringify(layouts));
assert(!inside('sofa',[0,-790,0]));
assert(!inside('sofa',[300,210,0]));
assert(!inside('lamp',[-50,T-30,0]));
assert(!inside('lamp',[-35,-80,0]));
const doc=copy(documentData());doc.layouts[0].sofa=['x',90,0];assert.throws(()=>readDocument(doc));
measure(true);marks=[[0,0],[300,400]];paint();assert($('measureNote').textContent.includes('5.00 m'));measure(false);
for(let i=0;i<focusAreas.length;i++){fit(i);zoom(.8);zoom(1.25)}
assert(!inside('lamp',[-160,-507,0]));
assert(!inside('lamp',[-325,-916,0]));
// The centre table moved with both teal beds into the left room.
assert(inside('lamp',[-437,-460,0]));
assert(!inside('lamp',[-322,-157,0]));
assert(!inside('lamp',[-371,-345,0]));
assert(!inside('lamp',[-91,-39,0]));
for(const i of [1,2]){
 const bedrooms=makePreset(i);
 for(const id of ['twin','second','single','side']){
  if(!bedrooms[id])continue;
  const [u,y,w,v]=bbox(id,bedrooms[id]);
  if(['single','side'].includes(id))assert(v<=-P&&y>=-M&&w<=-C&&u>=-B2,id);
  else assert(y>=-P&&v<=0&&u>=-B3&&w<0,id)
 }
}
assert(!inside('lamp',[440,0,0]));
assert.equal(makePreset(1).second[2],-90);
assert.equal(makePreset(1).mainBed[2],180);
assert.equal(makePreset(2).second,null);
assert.equal(ids.filter(k=>items[k].kind==='bed'&&makePreset(1)[k]).length,4);
const oldSave=copy(documentData());oldSave.revision=2;
for(const row of oldSave.layouts)delete row.second;
assert.deepEqual(readDocument(oldSave)[1].second,makePreset(1).second);
const v3=copy(documentData());v3.revision=3;
for(const ix of [1,2]){
 v3.layouts[ix].twin=[-369,-365,-90];
 v3.layouts[ix].single=[-243,-252,-90]
}
v3.layouts[1].second=[-369,-557,-90];v3.layouts[2].side=[-318,-179,0];
assert.equal(JSON.stringify(readDocument(v3)),JSON.stringify(layouts));
v3.layouts[1].twin=null;v3.layouts[2].single[0]+=4;
assert.equal(readDocument(v3)[1].twin,null);
assert.equal(readDocument(v3)[2].single[0],makePreset(2).single[0]+4);
for(const key in options){$(key).checked=!options[key];$(key).onchange({target:$(key)});assert.equal(options[key],$(key).checked)}
$('save').onclick()
`,ctx)
const json=JSON.parse(await output.text());assert.equal(json.layouts.length,3)
els.get('upload').files=[output];await els.get('upload').onchange();assert.equal(els.get('message').textContent,'Arrangements restored.')
els.get('export').onclick();assert((await output.text()).startsWith('<svg'))
console.log('Three presets validated. Furniture actions, undo, blocked positions, ruler, layers, zoom, file restore and SVG passed.')

import {inflateSync} from 'node:zlib'
import {createHash} from 'node:crypto'
const digest=data=>createHash('sha256').update(data).digest('hex')
const pkg=JSON.parse(read('assets/scene.json','utf8')),src=read('model/structure.json')
const {layout,structure}=JSON.parse(src)
assert.equal(digest(src),pkg.source)
assert.deepEqual(layout,JSON.parse(read('src/layout.json','utf8')))
const binary=read('assets/apartment.bin')
assert.equal(digest(binary),pkg.geometry)
const unpacked=inflateSync(binary)
assert.equal(unpacked.length,pkg.bytes)
let cursor=0
const extent={},align=n=>Math.ceil(n/4)*4
for(const [assembly,material,n,ni] of pkg.groups){
 assert(pkg.mats[material]&&ni%3===0)
 const e=extent[assembly]??=[Infinity,Infinity,Infinity,-Infinity,-Infinity,-Infinity]
 for(let i=0;i<n;i++)for(let axis=0;axis<3;axis++){
  const pos=unpacked.readInt16LE(cursor+(i*3+axis)*2)
  e[axis]=Math.min(e[axis],pos);e[axis+3]=Math.max(e[axis+3],pos)
 }
 cursor=align(cursor+n*10)
 const bytes=n<65536?2:4
 for(let i=0;i<ni;i++)assert(unpacked.readUIntLE(cursor+i*bytes,bytes)<n,'vertex outside its assembly')
 cursor=align(cursor+bytes*ni)
}
assert.equal(cursor,pkg.bytes)
assert.equal(extent.Walls[5],layout.lowerCeiling*10)
for(const [id,name,kind,w,d] of layout.furniture){
 const e=extent[kind==='chair'?'chair1':id];assert(e,name)
 for(const [axis,size] of [[0,w],[1,d]]){
  assert(Math.abs(e[axis]+size*5)<12&&Math.abs(e[axis+3]-size*5)<12,name+' size')
 }
}
for(const [group,key] of Object.entries({'Media console':'tv',Closet:'closet2',Study:'desk2','Writing desk':'desk3','Centre table':'centreDesk','Entry storage':'entryCab','Shoe cabinet':'shoes','Main closet':'closetMain','Twin closet':'closet3',Washer:'washer',Fridge:'fridge'})){
 const [x,y,w,d]=structure.fixtures[key],e=extent[group]
 for(const [i,val] of [[0,x],[1,-y-d],[3,x+w],[4,-y]])assert(Math.abs(e[i]-val*10)<8,group)
}
assert.equal(layout.revision,pkg.revision)
for(const key of ['Bed2','SingleDesk'])assert(pkg.cams[key].pos[1]>layout.hall.passage/100)
for(const key of ['Bed3','TwinDesk'])assert(pkg.cams[key].pos[1]<layout.hall.passage/100)
assert(html.includes('value="Bed2">Bedroom 2 · Single')&&html.includes('value="Bed3">Bedroom 3 · Twin'))
assert.equal(structure.doors.length,6)
assert.equal(structure.openings.length,8)
assert.equal(Object.keys(pkg.cams).length,18)
for(const key of Object.keys(pkg.cams))assert(html.includes('value="'+key+'"'))
for(const name of ['fixed','current','proposed'])for(const k of ['01','02','plan','07','08','13',...(name==='current'?['04','09','10','18']:[]),...(name!=='proposed'?['06','15']:[])]){
 assert(html.includes('value="'+k+'"'));
 const f=read('assets/'+name+'-'+k+'.webp')
 assert.equal(f.toString('ascii',8,12),'WEBP')
}
console.log('3D mesh indices, heights, 19 pieces, fitted footprints, openings, 18 cameras and 26 renders passed.')
