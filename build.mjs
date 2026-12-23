import {readFileSync as read,writeFileSync as write,mkdirSync} from 'node:fs';
import {runInNewContext} from 'node:vm';
const source=name=>read('src/'+name,'utf8');
const layout=JSON.parse(source('layout.json'));
const renderCode='const home='+JSON.stringify(layout)+';\n'+source('draw.js');
const ctx={};
runInNewContext(renderCode+'\nthis.structure=structure();this.plans=titles.map((title,preset)=>svg({preset,grid:true,labels:true,dims:true,route:preset===0,loc:makePreset(preset)}));',ctx);
const sourceData=JSON.stringify({layout,structure:ctx.structure});
if(process.argv.includes('--geometry')){
 write('model/structure.json',sourceData+'\n');
 console.log('Prepared 3D construction data');
 process.exit(0)
}
if (read('model/structure.json','utf8').trim()!==sourceData) throw Error('Layout changed. Regenerate the model before publishing.');
mkdirSync('plans',{recursive:true});
for(const [i,k] of ['fixed','current','proposed'].entries())write('plans/'+k+'.svg',ctx.plans[i]);
import {createHash} from 'node:crypto';
const sha=buf=>createHash('sha256').update(buf).digest('hex');
const model=JSON.parse(read('assets/scene.json','utf8')),packed=read('assets/apartment.bin');
if(sha(sourceData+'\n')!==model.source||sha(packed)!==model.geometry)throw Error('Out-of-date 3D scene. Run model/scene.py in Blender.');
const version=model.geometry.slice(0,12);
const page=source('page.html').replace('<!--MOBILE-->',()=>source('view.css'));
function bundle(loaders){
 const code=['"use strict";','let syncScene=null;',renderCode,source('controls.js'),'const model='+JSON.stringify(model)+';',loaders,source('viewer.js'),source('interface.js')].join('\n');
 if(/<\/script>/i.test(code))throw Error('Invalid inline program');
 const documentPage=loaders.includes('const previews=')?page.replace('href="plans/floor-plans.pdf"','href="https://ianyeoh0204.github.io/pearl-garden-floorplan/plans/floor-plans.pdf"'):page;
 return documentPage.replace('<!--PROGRAM-->',()=>'<script>\n'+code+'\n</script>')
}
const online=bundle(
 "const threeLibrary=()=>import('./vendor/three.module.min.js');\n"+
 "const renderAsset=file=>'./assets/'+file+'?v="+version+"';\n"+
 "async function compressedModel(){const r=await fetch('./assets/apartment.bin?v="+version+"');if(!r.ok)throw Error('Cannot open model');return r.arrayBuffer()}"
);
write('index.html',online);
const offline=process.argv.indexOf('--offline');
if(offline>0){
 const vendor=read('vendor/three.module.min.js','utf8');
 const pos=vendor.lastIndexOf('export{');
 if(pos<0||!process.argv[offline+1])throw Error('Check three.js module and output path');
 const exports=vendor.slice(pos+7).split('}')[0].split(',').map(x=>{
  const parts=x.trim().split(' as ');return parts.at(-1)+':'+parts[0]
 });
 const images={};
 for(const group of ['fixed','current','proposed'])for(const picture of ['plan','01','02','07','08','13',...(group==='current'?['04','09','10','18']:[]),...(group!=='proposed'?['06','15']:[])]){
  const file=group+'-'+picture+'.webp';
  images[file]='data:image/webp;base64,'+read('assets/'+file).toString('base64')
 }
 write(process.argv[offline+1],bundle('/*\n'+read('vendor/THREE-LICENSE.txt','utf8')+'*/\nfunction threeLibrary(){'+vendor.slice(0,pos)+'\nreturn {'+exports.join(',')+'}}\nconst previews='+JSON.stringify(images)+';\nconst renderAsset=file=>previews[file];\nfunction compressedModel(){return Uint8Array.from(atob("'+packed.toString('base64')+'"),c=>c.charCodeAt(0))}'));
}
console.log('Built the 2D/3D planner and three SVGs. Scene '+version);
