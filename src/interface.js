// This interface owns camera state only. All arrangements and edits belong to controls.js.
function installViews(){
 let mode='2d',camera='Overview',preview=false,unavailable=false,viewer,pending=false,timer3;
 const canvas=$('webgl'), selector=$('cameraList'), savedHelp=$('help').textContent;
 const display=(id,on)=>$(id).toggleAttribute('hidden',!on), press=(id,on)=>$(id).setAttribute('aria-pressed',String(!!on));
 const angle=$('renderList');
 const show3=()=>mode==='3d'&&!preview;
 const setMenu=show=>{$('files').classList.toggle('open',show);$('actions').setAttribute('aria-expanded',String(show))};
 $('actions').onclick=()=>setMenu(!$('files').classList.contains('open'));
 document.addEventListener('click',ev=>{if(!ev.target.closest('#actions'))setMenu(false)});
 function expand(on){
  document.body.classList.toggle('full',on);press('expand',on);
  const name=on?'Exit expanded view':'Expand view';
  $('expand').setAttribute('aria-label',name);$('expand').title=name;
  $('expand').querySelector('path').setAttribute('d',on?'M9 3v6H3M15 3v6h6M3 15h6v6M15 21v-6h6':'M3 9V3h6M15 3h6v6M21 15v6h-6M9 21H3v-6');
 }
 $('expand').onclick=()=>expand(!document.body.classList.contains('full'));
 function tip(text){
  $('tip3').textContent=text;display('tip3',true);clearTimeout(timer3);timer3=setTimeout(()=>display('tip3',false),2600)
 }
 function updatePreview(){
  const shared=['04','09','10','18'].includes(angle.value);
  const k=shared||index===2&&['06','15'].includes(angle.value)?'current':['fixed','current','proposed'][index];
  const file=k+'-'+angle.value+'.webp',img=$('preview');
  if(img.dataset.key!==file){
   img.dataset.key=file;
   img.alt=titles[index]+' · '+angle.selectedOptions[0].textContent+' · 3D render';
   img.src=renderAsset(file)
  }
  $('stillNote').textContent=(shared?'All layouts':titles[index])+'  ·  '+(angle.selectedIndex+1)+' / '+angle.options.length;
  $('hint3').textContent=unavailable?'Live 3D is unavailable in this browser. These stills show the original arrangements. Try opening in Safari or Chrome.':'Blender render of the starting layout. Switch to Live 3D to see furniture edits.'
 }
 function cycle(delta){
  angle.selectedIndex=(angle.options.length+angle.selectedIndex+delta)%angle.options.length;
  updatePreview()
 }
 angle.onchange=updatePreview;
 $('previous').onclick=()=>cycle(-1);$('next').onclick=()=>cycle(1);
 let swipe;
 $('preview').addEventListener('pointerdown',e=>{swipe=e.clientX});
 $('preview').addEventListener('pointerup',e=>{if(Math.abs(e.clientX-swipe)>40)cycle(e.clientX>swipe?-1:1);swipe=undefined});
 $('preview').draggable=false;
 function selectCamera(name){
  camera=name;selector.value=name;
  press('move3',false);viewer?.setMoving(false);
  viewer?.camera(name);controls()
 }
 function controls(){
  const plan=mode==='2d',real=show3(),overview=camera==='Overview',edit=viewer?.moving();
  for(const id of ['tools2','zoom2','drawing','switch2'])display(id,plan);
  for(const id of ['tools3','switch3'])display(id,!plan);
  display('furniture',plan||real);
  display('live',real);display('still',!plan&&preview);
  display('walk',real&&!overview);display('viewOptions',real&&overview);
  display('cameraList',!preview);display('renderList',preview);
  display('roomPins',real&&overview&&$('pins').checked&&!edit);
  display('legend',plan||real&&overview);
  $('export').textContent=plan?'Export SVG':'Export 2D SVG';
  press('to2d',plan);press('to3d',!plan);press('renders',preview);
  $('renders').textContent=preview?'Live 3D':'Renders';

  $('help').textContent=plan?savedHelp:'Use Move furniture in the 3D overview to drag pieces. Changes appear in the 2D plan too. You can also use the arrow keys to move a selected piece by 5 cm.';
  if(real){
   $('hint3').textContent=overview?(edit?'Drag furniture to reposition it. Drag empty space to orbit.':'Drag to orbit. Pinch to zoom. Use two fingers to pan. '+($('pins').checked?'Tap a room to enter.':'Choose a room above.')):camera==='TwinDesk'?'Drag to look around. The desk and wardrobe may be on the other side of the door.':'Drag to look around. Use the arrows or W A S D to walk. Doors and room details are approximate.';
  }else if(!plan)updatePreview();
  if(real&&viewer){viewer.resize();viewer.sync()}
 }
 function failure(err){
  console.warn('3D viewer unavailable',err);
  unavailable=true;preview=true;
  if(viewer)viewer.dispose();
  viewer=null;pending=false;display('loading',false);controls()
 }
 async function load(){
  if(viewer||pending||!show3())return;
  pending=true;
  display('loading',true);
  try{
   const [library,bytes]=await Promise.all([threeLibrary(),loadGeometry()]);
   viewer=makeViewer(library,bytes,{canvas,selectCamera,show3,tip,failure});
   viewer.camera(camera);
   pending=false;display('loading',false);controls()
  }catch(e){failure(e)}
 }
 function choose(next,link=true){
  const two=next==='2d';
  if(measuring)measure(false);
  mode=next;preview=unavailable;
  if(link&&location.hash!=='#'+next){
   try{history.replaceState(null,'','#'+next)}catch{}
  }
  controls();if(!two)load()
 }
 $('to3d').onclick=()=>choose('3d');
 $('to2d').onclick=()=>choose('2d');
 window.addEventListener('hashchange',()=>choose(location.hash.toLowerCase()==='#3d'?'3d':'2d',false));
 $('renders').onclick=()=>{
  if(preview){
   unavailable=false;preview=false;controls();load()
  }else{
   angle.value=({Overview:'plan',Main:'01',Teal:'01',Door:'01',Dining:'02',Reverse:'02',Kitchen:'04',Landing:'13',
    MainBed:'06',Bed2:'07',Bed3:'08',Shared:'09',Ensuite:'10',Headboard:'15',Shower:'18',TwinDesk:'07',SingleDesk:'08'})[camera]||'plan';
   preview=true;controls()
  }
 };
 $('pins').onchange=controls;
 $('move3').onclick=()=>{
  if(!viewer)return;
  viewer.setMoving(!viewer.moving());press('move3',viewer.moving());controls()
 };
 selector.onchange=()=>selectCamera(selector.value);
 $('backAll').onclick=()=>selectCamera('Overview');
 $('home3').onclick=()=>selectCamera(camera);
 $('in3').onclick=()=>viewer?.zoom(1.22);$('out3').onclick=()=>viewer?.zoom(1/1.22);
 document.querySelectorAll('[data-step]').forEach(el=>{
  let delay,repeat;
  const stop=()=>{clearTimeout(delay);clearInterval(repeat)};
  el.addEventListener('pointerdown',e=>{
   stop();el.setPointerCapture(e.pointerId);
   viewer?.walk(el.dataset.step);
   delay=setTimeout(()=>repeat=setInterval(()=>viewer?.walk(el.dataset.step),130),390)
  });
  for(const name of ['pointerup','pointercancel','lostpointercapture'])el.addEventListener(name,stop);
  el.onclick=e=>{if(!e.detail)viewer?.walk(el.dataset.step)}
 });
 document.addEventListener('keydown',e=>{
  if(e.key==='Escape'){expand(false);setMenu(false)}
  if(e.metaKey||e.altKey||e.ctrlKey||['INPUT','SELECT','TEXTAREA'].includes(e.target.tagName))return;
  const key=e.key.toLowerCase();
  if(show3()&&camera!=='Overview'&&['w','a','s','d'].includes(key)){e.preventDefault();viewer?.walk(key)}
 });
 syncScene=()=>{
  if(mode==='2d')return;
  if(preview)updatePreview();else viewer?.sync()
 };
 if(location.hash.toLowerCase()==='#3d')choose('3d',false)
}
if(typeof window!=='undefined')installViews()
