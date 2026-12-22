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
for(let i=0;i<4;i++){fit(i);zoom(.8);zoom(1.25)}
for(const key in options){$(key).checked=!options[key];$(key).onchange({target:$(key)});assert.equal(options[key],$(key).checked)}
$('save').onclick()
`,ctx)
const json=JSON.parse(await output.text());assert.equal(json.layouts.length,3)
els.get('upload').files=[output];await els.get('upload').onchange();assert.equal(els.get('message').textContent,'Arrangements restored.')
els.get('export').onclick();assert((await output.text()).startsWith('<svg'))
console.log('Three presets validated. Furniture actions, undo, blocked positions, ruler, layers, zoom, file restore and SVG passed.')
