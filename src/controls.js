const $=key=>document.getElementById(key), drawing=$('drawing');
const copy=x=>JSON.parse(JSON.stringify(x)), clamp=(v,a,b)=>Math.max(a,Math.min(v,b));
let layouts=[0,1,2].map(makePreset),index=1,current='',stack=[],drag=null,measuring=false,marks=[],timer;
const options={dims:true,labels:true,grid:true,route:false};
function info(text){clearTimeout(timer);$('message').textContent=text;if(text)timer=setTimeout(()=>{$('message').textContent=''},4900)}
const loc=()=>layouts[index];
const active=()=>({...options,preset:index,selected:current,loc:loc()});
function bbox(id,p){
 let {w,d}=items[id];
 if(Math.abs(p[2]%180)===90)[w,d]=[d,w];
 return [p[0]-w/2,p[1]-d/2,p[0]+w/2,p[1]+d/2]
}
function crosses(a,b,gap=0){return a[0]<b[2]+gap&&a[2]>b[0]-gap&&a[1]<b[3]+gap&&a[3]>b[1]-gap}
const fittings=structure().fixtures;
const fixed=Object.values(fittings).map(([x,y,w,d])=>[x,y,x+w,y+d]);
const access=[[W-DL-3,D-DL-SL,W,D+2],[W-42,-K1,W,-K2],[-B,84,-B+33,T-80],[-112,-P,-22,-P+96],[-C-93,-431,-C,-335],[-115,-M-96,-19,-M],[-71,-788,-9,-704],[0,-L,54,-P]];
function inside(id,p){
 const b=bbox(id,p),[x,y,u,v]=b;
 const room=(i,j,k,l)=>x>=i&&y>=j&&u<=k&&v<=l;
 return (room(0,-L,W,T)||room(-B,0,W,T)||room(-B3,-P+10,-10,-10)||room(-B2,-M+5,-C-5,-P)||room(-B2,-N,-10,-M-5))&&!fixed.some(r=>crosses(r,b))
}
function hit(id,p,layout=loc()){
 if(id==='rug')return '';
 return ids.find(j=>j!==id&&j!=='rug'&&layout[j]&&!(id==='table'&&j.startsWith('chair')||j==='table'&&id.startsWith('chair'))&&crosses(bbox(id,p),bbox(j,layout[j]),-1))||''
}
function problem(){
 for(const k of ids){
  const p=loc()[k];if(!p)continue;
  if(!inside(k,p))return items[k].name+' crosses a wall or fixed item.';
  const other=hit(k,p);if(other)return items[k].name+' overlaps '+items[other].name.toLowerCase()+'.';
  if(k!=='rug'&&access.some(a=>crosses(a,bbox(k,p))))return items[k].name+' may restrict an opening. Check the clearance.'
 }
 return ''
}
function remember(){stack.push({layouts:copy(layouts),index,current});if(stack.length>80)stack.shift()}
const dirty=i=>JSON.stringify(layouts[i])!==JSON.stringify(makePreset(i));
function paint(){
 let s=render({...active(),interactive:!measuring});
 if(measuring&&marks.length){
   const [a,b]=marks;
   if(b){
     let distance=Math.hypot(b[0]-a[0],b[1]-a[1]);
     s+=seg(...a,...b,paper,7)+seg(...a,...b,accent,3.2)+tag((a[0]+b[0])/2,(a[1]+b[1])/2,metres(distance),19,99,0,accent);
     $('measureNote').textContent='≈ '+metres(distance)+'   ·   Select a new start point'
   }
   for(const pt of marks)s+=dot(...pt,6,accent,paper,2)
 }
 drawing.innerHTML=s;
 if(typeof syncScene==='function')syncScene();
}
function panel(){
 document.querySelectorAll('[data-index]').forEach((b,i)=>{b.setAttribute('aria-pressed',i===index);b.textContent=['Fixed only','Current','Proposed'][i]+(dirty(i)?' *':'')});
 $('headline').textContent=dirty(index)?'Your arrangement':titles[index];
 $('intro').textContent=dirty(index)?'Your edits are kept in this view. Save the layout before closing the page.':[
 'From dining, Bedroom 3 with the twin beds is on the left. Bedroom 2 with the single bed is straight ahead. Turn right for the shared bathroom and main bedroom.',
 'The entrance cabinets are on your right as you walk in. Bedroom 2 has one bed and a curved desk. Bedroom 3 has two single beds. The bath is in the en suite.',
 'The long sofa faces the TV. A bench takes its old spot. One bed in Bedroom 3 is set aside to make more room beside the desk.'][index];
 $('piece').innerHTML='<option value="">Select a piece…</option>'+ids.map(id=>'<option value="'+id+'">'+items[id].name+(loc()[id]?'':' · set aside')+'</option>').join('');
 $('piece').value=current;
 const item=items[current],p=loc()[current];
 $('readout').textContent=item?item.w+' × '+item.d+' cm  ·  '+(p?((p[2]+360)%360)+'°':'set aside'):'Floor, ceiling and built-ins retained';
 $('rotate').disabled=!p;$('remove').disabled=!item;$('remove').textContent=p?'Set aside':'Add to plan';
 $('undo').disabled=!stack.length;$('reset').disabled=!dirty(index);
 $('warning').textContent=problem();
 for(const k in options)$(k).checked=options[k];
}
function refresh(){paint();panel()}
function alter(next){
 if(!current)return;
 if(next&&!inside(current,next)){info('Move clear of walls and built-in furniture.');return}
 remember();loc()[current]=next;refresh()
}
function add(){
 const id=current,base=items[id].b||items[id].a;
 for(let i=0;i<=75;i++){
   for(let n=0;n<(i===0?1:32);n++){
    let a=2*Math.PI*n/32,p=[base[0]+Math.round(8*i*Math.cos(a)),base[1]+Math.round(8*i*Math.sin(a)),base[2]];
    if(inside(id,p)&&!hit(id,p)&&!access.some(b=>crosses(bbox(id,p),b))){alter(p);return}
   }
 }
 info('Make space in the plan first.')
}
$('remove').onclick=()=>{if(!current)return;if(loc()[current])alter(null);else add()};
$('rotate').onclick=()=>{
 const p=loc()[current];if(!p)return;
 for(let i=0;i<=24;i++)for(let n=0;n<20;n++){
  const a=n*Math.PI/10,q=[p[0]+Math.round(i*5*Math.cos(a)),p[1]+Math.round(i*5*Math.sin(a)),(p[2]+90)%360];
  if(inside(current,q)&&!hit(current,q)){alter(q);return}
 }
 info('Try moving this piece away from the wall before turning it.')
};
$('undo').onclick=()=>{if(stack.length){({layouts,index,current}=stack.pop());refresh()}};
$('reset').onclick=()=>{remember();layouts[index]=makePreset(index);current='';refresh()};
$('piece').onchange=e=>{current=e.target.value;measure(false);refresh()};
document.querySelectorAll('[data-index]').forEach((b,i)=>b.onclick=()=>{index=i;current='';options.route=i===0;measure(false);info('');refresh()});
for(const k in options)$(k).onchange=e=>{options[k]=e.target.checked;paint()};
$('metrics').innerHTML=[['Picture wall to sofa wall',W],['TV wall to teal wall',T],['Balcony doors to sofa wall',W+B],['TV wall to dining window',L+T],['Kitchen slider',K1-K2],['Main bed to wardrobe',bbox('mainBed',items.mainBed.a)[1]-fittings.closetMain[1]-fittings.closetMain[3]],['Twin room centre aisle',bbox('twin',items.twin.a)[1]-bbox('second',items.second.a)[3]]].map(([k,n])=>'<div><span>'+k+'</span><b>'+metres(n)+'</b></div>').join('');
$('reference').textContent='The living area uses '+home.pitch*10+' mm between grout lines. Estimated lower ceiling height is '+metres(home.lowerCeiling)+'. Bedroom gaps refer to the original furniture positions.';
function measure(enabled){
 measuring=enabled;marks=[];$('measure').setAttribute('aria-pressed',enabled);drawing.classList.toggle('measuring',enabled);
 $('measureNote').hidden=!enabled;$('measureNote').textContent='Select a start point';paint()
}
$('measure').onclick=()=>measure(!measuring);
let view=bounds.slice();
function show(){
 view[0]=clamp(view[0],bounds[0]-view[2]*.4,bounds[0]+bounds[2]-view[2]*.6);
 view[1]=clamp(view[1],bounds[1]-view[3]*.4,bounds[1]+bounds[3]-view[3]*.6);
 drawing.setAttribute('viewBox',view.join(' '));drawing.classList.toggle('overview',view[3]>900);$('percent').textContent=Math.round(Math.max(bounds[2]/view[2],bounds[3]/view[3])*100)+'%'
}
const focusAreas=[bounds,[-445,-126,1090,545],[-159,-517,800,580],[-505,-980,732,1012],[145,-97,486,507],[-501,-974,701,391],[-502,-645,539,368],[-395,-358,459,382],[-159,-907,379,504]];
function fit(n=0){view=focusAreas[n].slice();$('focus').value=n;show()}
$('focus').onchange=e=>fit(+e.target.value);$('fit').onclick=()=>fit();
function zoom(f,a){
 const [x,y,w,h]=view;const next=clamp(f,Math.max(155/w,175/h),Math.min(bounds[2]/w,bounds[3]/h));
 if(f>1&&(next*w>=bounds[2]-.1||next*h>=bounds[3]-.1)){fit();return}
 const [px,py]=a||[x+w/2,y+h/2];view=[px+(x-px)*next,py+(y-py)*next,w*next,h*next];show()
}
$('plus').onclick=()=>zoom(.77);$('minus').onclick=()=>zoom(1.3);
function point(e,matrix){
 const q=drawing.createSVGPoint();q.x=e.clientX;q.y=e.clientY;
 const r=q.matrixTransform(matrix||drawing.getScreenCTM().inverse());return [r.x,r.y]
}
drawing.addEventListener('wheel',e=>{e.preventDefault();zoom(Math.exp(clamp(e.deltaY*.002,-.25,.25)),point(e))},{passive:false});
const touches2=new Map();
let pinch2=null;
function twoPoint(){
 const [a,b]=Array.from(touches2.values());
 return {clientX:(a.x+b.x)*.5,clientY:(a.y+b.y)*.5,d:Math.hypot(a.x-b.x,a.y-b.y)}
}
drawing.addEventListener('pointerdown',e=>{
 if(e.pointerType==='touch'&&!measuring){
  touches2.set(e.pointerId,{x:e.clientX,y:e.clientY});
  drawing.setPointerCapture(e.pointerId);
  if(touches2.size>1){
   drag=null;drawing.classList.remove('dragging');pinch2=twoPoint();panel();return
  }
 }
 if(e.button!==0||!e.isPrimary||drag)return;
 const a=point(e);
 if(measuring){if(marks.length===2)marks=[];marks.push(a);$('measureNote').textContent='Select the end point';paint();return}
 const label=e.target.closest('[data-room-focus]');
 const id=e.target.closest('[data-piece]')?.dataset.piece||'';
 drawing.setPointerCapture(e.pointerId);current=id;
 drag={pid:e.pointerId,id,a,label:label?.dataset.roomFocus,client:[e.clientX,e.clientY],p:loc()[id]?.slice(),view:view.slice(),matrix:drawing.getScreenCTM().inverse(),moved:false};
 drawing.classList.add('dragging');refresh()
});
drawing.addEventListener('pointermove',e=>{
 if(touches2.has(e.pointerId)){
  touches2.set(e.pointerId,{x:e.clientX,y:e.clientY});
  if(pinch2&&touches2.size>=2){
   const q=twoPoint(),prev=point(pinch2);
   if(q.d>2&&pinch2.d>2)zoom(pinch2.d/q.d,prev);
   const after=point(q);view[0]+=prev[0]-after[0];view[1]+=prev[1]-after[1];show();pinch2=q;
   return
  }
 }
 if(!drag||e.pointerId!==drag.pid)return;
 const pt=point(e,drag.matrix),x=pt[0]-drag.a[0],y=pt[1]-drag.a[1];
 if(drag.id){
  const p=drag.p,q=[Math.round(p[0]+x),Math.round(p[1]+y),p[2]];
  if(!inside(drag.id,q))return;
  if(!drag.moved){if(Math.hypot(x,y)<2)return;remember();drag.moved=true}
  loc()[drag.id]=q;paint();$('warning').textContent=problem()
 }else{if(Math.hypot(e.clientX-drag.client[0],e.clientY-drag.client[1])>=5)drag.moved=true;view[0]=drag.view[0]-x;view[1]=drag.view[1]-y;show()}
});
function stop(e){
 touches2.delete(e.pointerId);
 if(touches2.size<2)pinch2=null;
 if(!drag||drag.pid!==e.pointerId)return;
 if(e.type==='pointerup'&&drag.label&&!drag.moved)fit(+drag.label);
 drag=null;drawing.classList.remove('dragging');panel()}
for(const k of ['pointerup','pointercancel','lostpointercapture'])drawing.addEventListener(k,stop);
document.addEventListener('keydown',e=>{
 if(['Enter',' '].includes(e.key)&&e.target.dataset?.roomFocus){e.preventDefault();fit(+e.target.dataset.roomFocus);return}
 if(e.key==='Escape'){measure(false);current='';refresh();return}
 if(['INPUT','SELECT','TEXTAREA'].includes(e.target.tagName))return;
 if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='z'){e.preventDefault();$('undo').click();return}
 const p=loc()[current];if(!p||measuring)return;
 if(e.key.toLowerCase()==='r')$('rotate').click();
 const d={ArrowDown:[0,5],ArrowUp:[0,-5],ArrowLeft:[-5,0],ArrowRight:[5,0]}[e.key];
 if(d){e.preventDefault();alter([p[0]+d[0],p[1]+d[1],p[2]])}
});
function download(name,type,payload){
 const a=document.createElement('a'),url=URL.createObjectURL(new Blob([payload],{type}));a.href=url;a.download=name;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),4000)
}
function documentData(){return {project:'pearl-garden-plan',revision:home.revision,index,layouts}}
function readDocument(j){
 if(!j||j.project!=='pearl-garden-plan'||![2,3,home.revision].includes(j.revision)||![0,1,2].includes(j.index)||!Array.isArray(j.layouts)||j.layouts.length!==3)throw Error('version');
 return j.layouts.map((row,i)=>Object.fromEntries(ids.map(k=>{
  let p=row[k];
  if(j.revision===2){
   if(k==='second')return [k,makePreset(i)[k]];
   // Keep old edits where possible. Reset incompatible bed footprints to the new arrangement.
   if(['twin','mainBed','single','side'].includes(k)&&(!p||Array.isArray(p)&&p.length===3&&p.every(Number.isFinite)&&!inside(k,p)))return [k,makePreset(i)[k]];
  }
  // In revision 03 the single and twin furnishings occupied opposite rooms.
  // Preserve offsets for edited beds and tables, and leave set-aside pieces alone.
  if(j.revision===3&&Array.isArray(p)&&p.length===3&&p.every(Number.isFinite)){
   const twinRoom=k==='twin'||k==='second';
   const wasInWing=twinRoom?p[0]<-C&&p[1]<-P&&p[1]>-M:p[0]<0&&p[1]>-P&&p[1]<0;
   if(wasInWing&&(twinRoom||k==='single'||k==='side')){
    const q=[p[0]+(twinRoom?125:-126),p[1]+(twinRoom?304:k==='side'?-292:-298),p[2]];
    p=inside(k,q)?q:(items[k].a||items[k].b).slice();
   }
  }
  if(p!==null&&(!Array.isArray(p)||p.length!==3||!p.every(Number.isFinite)||p[2]%90||Math.abs(p[2])>360||!inside(k,p)))throw Error('invalid furniture position');
  return [k,p]
 })))
}
$('save').onclick=()=>{download('pearl-garden-layouts.json','application/json',JSON.stringify(documentData(),null,2));info('Saved all three arrangements. Use Open to restore them.')};
$('export').onclick=()=>{const content=svg(active());download('pearl-garden-'+['fixed','current','proposed'][index]+'.svg','image/svg+xml',dirty(index)?content.replaceAll(titles[index],'Custom layout'):content);info('Exported the full drawing with the visible layers.')};
$('open').onclick=()=>$('upload').click();
$('upload').onchange=async()=>{
 const file=$('upload').files[0];if(!file)return;
 try{if(file.size>120000)throw Error('size');const j=JSON.parse(await file.text());const loaded=readDocument(j);remember();layouts=loaded;index=j.index;current='';options.route=index===0;fit();measure(false);refresh();info(j.revision!==home.revision?'Earlier layout restored. Check the beds against the updated built-ins.':'Arrangements restored.')}
 catch{info('Choose a valid Pearl Garden layout saved by revision 02, 03 or 04.')}
 finally{$('upload').value=''}
};
fit();refresh();
