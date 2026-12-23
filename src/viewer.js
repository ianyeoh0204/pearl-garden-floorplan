// The model is z-up in metres. The 2D plan uses centimetres and has y increasing downwards.
async function loadGeometry(){
 const packed=await compressedModel();
 const stream=new Blob([packed]).stream().pipeThrough(new DecompressionStream('deflate'));
 const bytes=await new Response(stream).arrayBuffer();
 if(bytes.byteLength!==model.bytes)throw Error('Incomplete model');
 return bytes
}
function makeViewer(three,bytes,{canvas,selectCamera,show3,tip,failure}){
 const V=three.Vector3,rad=Math.PI/180,stage=$('stage');
 const stopController=new AbortController();
 const listen=(el,ev,fn,opts={})=>el.addEventListener(ev,fn,{...opts,signal:stopController.signal});
 const renderer=new three.WebGLRenderer({canvas,antialias:true,alpha:true,powerPreference:'low-power'});
 renderer.outputColorSpace=three.SRGBColorSpace;
 renderer.localClippingEnabled=true;
 const scene=new three.Scene(),parts={},materials={},placed=[],targets=[];
 const above=new three.OrthographicCamera(-6,6,6,-6,.03,110),eye=new three.PerspectiveCamera(67,1,.026,100);
 above.up.set(0,0,1);eye.up.set(0,0,1);
 const plane=new three.Plane(new V(0,0,1),0),ray=new three.Raycaster();
 const cut=new three.Plane(new V(0,0,-1),model.cut-.003),fittedCut=new three.Plane(new V(0,0,-1),1.093);
 const hiddenAbove=new Set(['Ceiling','Sky','Glazing','Curtains','Decor','Upper joinery','Main air']);
 const moveWith={'Sofa styling':'sofa','Table styling':'table'};
 const clipping=g=>['Walls','Doors','Grilles'].includes(g)?cut:['Closet','Fridge','Kitchen','Bathrooms','Main closet','Twin closet','Shoe cabinet','Entry storage','Headwall'].includes(g)?fittedCut:null;
 let lens=above,room='Overview',aspect=1,width=0,height=0,scale=1,heading=.34,elevation=1.034,panX=0,panY=0,yaw=0,pitch=0,move=false,prevMode,queued=false,disposed=false;
 const orbit=()=>lens===above;
 const studio=new three.HemisphereLight(0xfffbf4,0xfff3e8,1.69);
 studio.position.set(0,0,1);scene.add(studio);
 function sun(color,energy,location){
  const lamp=new three.DirectionalLight(color,energy);lamp.position.set(...location);
  scene.add(lamp);return lamp
 }
 const key=sun(0xfff3df,1.53,[-4.8,-3,8.6]),fill=sun(0xe7f5ff,.93,[4.7,5,3.7]);
 sun(0xffedd9,.45,[1,-3,1.8]);
 const pendant=new three.PointLight(0xffd49b,2.4,3.2,1.8);pendant.position.set(1.55,2.58,2.05);scene.add(pendant);
 const daylight=new three.PointLight(0xeef9ff,2.6,4.7,1.8);daylight.position.set(-2.46,-1.7,1.92);scene.add(daylight);
 // Small tiled and fabric noise textures supply surface grain on closer views.
 function grain(tone){
  const c=document.createElement('canvas');c.width=c.height=128;
  const ctx=c.getContext('2d'),img=ctx.createImageData(128,128);
  let seed=217;
  for(let i=0;i<128*128;i++){
   seed=seed*16807%2147483647;
   const line=tone==='wood'?14*Math.sin((i%128)*.31+.2*Math.sin(i/128*.1)):0;
   const value=255-(tone==='wood'?25:32)*(seed/2147483647)-Math.abs(line);
   img.data.set([value,value,value,255],i*4)
  }
  ctx.putImageData(img,0,0);
  const tex=new three.CanvasTexture(c);tex.wrapT=tex.wrapS=three.RepeatWrapping;
  return tex
 }
 const wood=grain('wood'),cloth=grain('cloth');
 function material(group,name){
  const clip=clipping(group),token=name+(clip===cut?':wall':clip?':joinery':'');
  if(materials[token])return materials[token];
  const [hex,r,metal,illuminated,opacity]=model.mats[name];
  const emission=(name==='Service well daylight'||name==='Sky wash')?1.1:(illuminated ? .64 : 0);
  const m=new three.MeshStandardMaterial({color:'#'+hex,roughness:Math.max(.4,r),metalness:metal*.23,side:three.DoubleSide,vertexColors:true});
  if(opacity!==undefined){m.transparent=true;m.opacity=opacity;m.depthWrite=false}
  if(emission){m.emissive.copy(m.color);m.emissiveIntensity=emission}
  if(name==='Ceiling white'||name==='Plaster crown'){
   m.emissive.set('#fff8f0');m.emissiveIntensity=.155
  }
  if(name==='Silvered glass'){m.color.set('#b6c4c3');m.metalness=.17}
  m.userData.clip=clip;
  if(/oak|veneer|wood/i.test(name))m.map=wood;
  else if(/linen|leather|cotton|percale|pile|jute|boucle|sand/i.test(name))m.map=cloth;
  materials[token]=m;return m
 }
 // Mesh buffers are shared by material. Only one chair is transferred to the browser.
 let pos=0;
 const align=n=>Math.ceil(n/4)*4;
 for(const [g,m,n,ni] of model.groups){
  const xyz=new Int16Array(bytes,pos,3*n);pos+=6*n;
  const norm=new Int8Array(bytes,pos,3*n);pos+=3*n;
  const ao=new Uint8Array(bytes,pos,n);pos=align(pos+n);
  const ids=n<65536?new Uint16Array(bytes,pos,ni):new Uint32Array(bytes,pos,ni);
  pos=align(pos+ids.byteLength);
  const mat=material(g,m),verts=new Float32Array(3*n),colors=new Uint8Array(3*n),uv=mat.map?new Float32Array(2*n):null;
  for(let j=0;j<n;j++){
   const k=j*3,x=verts[k]=xyz[k]/1000,y=verts[k+1]=xyz[k+1]/1000,z=verts[k+2]=xyz[k+2]/1000;
   const tone=g==='Floor'?1:(.992-.16*Math.exp(-Math.abs(z)*5));
   const brightness=Math.min(255,Math.round(ao[j]*tone));
   colors[k]=brightness;colors[k+1]=brightness;colors[k+2]=brightness;
   if(uv){
    const factor=mat.map===cloth?3.4:1.45;
    uv[j*2]=(x+y*.6+z*.14)*factor;
    uv[j*2+1]=(z+y*.81)*factor
   }
  }
  const geo=new three.BufferGeometry();
  geo.setAttribute('position',new three.BufferAttribute(verts,3));
  geo.setAttribute('normal',new three.BufferAttribute(norm,3,true));
  geo.setAttribute('color',new three.BufferAttribute(colors,3,true));
  if(uv)geo.setAttribute('uv',new three.BufferAttribute(uv,2));
  geo.setIndex(new three.BufferAttribute(ids,1));
  const mesh=new three.Mesh(geo,mat);
  if(!parts[g]){parts[g]=new three.Group();parts[g].name=g;scene.add(parts[g])}
  parts[g].add(mesh)
 }
 if(pos!==model.bytes)throw Error('Wrong scene version');
 for(const id of ['chair2','chair3','chair4','chair5','chair6']){
  const copy=parts.chair1.clone();copy.name=id;parts[id]=copy;scene.add(copy)
 }
 for(const [g,obj] of Object.entries(parts)){
  const id=moveWith[g]||g;
  if(items[id]){
   placed.push({id,g,obj});
   for(const sub of obj.children){sub.userData.key=id;targets.push(sub)}
  }
 }
 // Contact shadows use the exact same footprint as the plan. Paint them once per change.
 const {fixtures:faces,walls}=structure();
 function shadowLayer(width,height){
  const c=document.createElement('canvas');c.width=width;c.height=height;
  const tex=new three.CanvasTexture(c);
  const mat=new three.MeshBasicMaterial({map:tex,transparent:true,depthWrite:false,side:three.DoubleSide});
  const mesh=new three.Mesh(new three.PlaneGeometry(15.36,17.92),mat);
  mesh.position.set(.4,3,.003);mesh.renderOrder=2;scene.add(mesh);
  return {mesh,tex,ctx:c.getContext('2d'),ratio:c.width/1536}
 }
 const base=shadowLayer(576,672),contacts=shadowLayer(960,1120);
 base.mesh.position.z=-.18;
 function shaded(layer,rects,layers){
  const {ctx,ratio,tex}=layer;ctx.clearRect(0,0,ctx.canvas.width,ctx.canvas.height);
  ctx.save();ctx.scale(ratio,ratio);ctx.translate(728,1196);
  // Layered silhouettes also work on browsers that disable canvas shadow filters.
  for(const [blur,alpha,x,y] of layers){
   const count=9;
   for(let i=count;i>0;i--){
    const t=i/count,pad=blur*t*.82;
    ctx.fillStyle='rgba(44,32,20,'+alpha*(1.74-1.44*t)/count+')';
    ctx.beginPath();
    for(const [x0,y0,w,h] of rects){
     const l=x0-pad+x,r=y0-pad+y,d=pad*2;
     if(ctx.roundRect)ctx.roundRect(l,r,w+d,h+d,Math.min(w/2+pad,h/2+pad,pad+2));
     else ctx.rect(l,r,w+d,h+d)
    }
    ctx.fill()
   }
  }
  ctx.restore();tex.needsUpdate=true
 }
 shaded(base,[[-B-A,0,B+A+W,T],[0,-L,W,L],[W,-L,E-W,L-KE],[W+10,5-KE,G-W-10,T+KE-5],[-B3,-P,B3,P],[-B2,-N,B2,N-P],[0,-EN,F,EN-L],...walls.map(([x,y,a,b,w])=>[Math.min(x,a)-w/2,Math.min(y,b)-w/2,Math.abs(x-a)+w,Math.abs(y-b)+w])],[[52,.23,6,11],[19,.19,1,5]]);
 const permanent=walls.map(([x,y,a,b,w])=>[Math.min(x,a)-w/2,Math.min(y,b)-w/2,Math.abs(x-a)+w,Math.abs(y-b)+w]);
 permanent.push(...Object.values(faces));
 // Clip the contact layer to the room outline to avoid dark rings outside the model.
 let last='';
 function shadows(){
  const signature=JSON.stringify(loc());if(signature===last)return;last=signature;
  const shapes=permanent.slice();
  for(const k of ids)if(loc()[k]&&k!=='rug'){
   const [x,y,a,b]=bbox(k,loc()[k]);
   const inset=['table','plant','lamp'].includes(k)?9:k.startsWith('chair')?7:3;
   shapes.push([x+inset,y+inset,a-x-2*inset,b-y-2*inset])
  }
  shaded(contacts,shapes,[[28,.20,1,3],[10,.27,0,0]]);
  const {ctx,ratio}=contacts;
  ctx.save();ctx.scale(ratio,ratio);ctx.translate(728,1196);
  ctx.globalCompositeOperation='destination-in';
  ctx.beginPath();
  for(const s of [[-B-A,0,B+A+W,T],[0,-L,W,L],[W,-L,E-W,L-KE],[W+10,5-KE,G-W-10,T+KE-5],[-B3,-P,B3,P],[-B2,-N,B2,N-P],[0,-EN,F,EN-L]])ctx.rect(...s);
  ctx.fill();ctx.restore()
 }
 const lid=new three.Group();scene.add(lid);
 for(const f of ['fridge']){
  const [x,y,w,h]=faces[f];
  const a=new three.Mesh(new three.BoxGeometry(w/100,h/100,.022),new three.MeshStandardMaterial({color:f==='fridge'?0xe3d9ca:0xd6c4a6}));
  a.position.set((x+w*.5)/100,-(y+h*.5)/100,1.089);lid.add(a)
 }
 const selected=new three.Group();scene.add(selected);
 for(const [clr,z,w] of [[0xd96529,.034,.023],[0xfffaf3,.033,.042]]){
  const mat=new three.MeshBasicMaterial({color:clr});
  for(const [x,y,a,b] of [[-.5,0,w,1],[.5,0,w,1],[0,-.5,1,w],[0,.5,1,w]]){
   const bar=new three.Mesh(new three.PlaneGeometry(a,b),mat);
   bar.position.set(x,y,z);selected.add(bar)
  }
 }

 // A low-resolution mirrored pass gives the polished hall tiles their window reflections.
 // No additional rendering work is done when the camera is still or in the cutaway.
 const reflection=new three.WebGLRenderTarget(320,240);
 const mirrored=eye.clone();
 const groundReflections=new three.Group();scene.add(groundReflections);
 const uniforms={tFloor:{value:reflection.texture},pixel:{value:new three.Vector2()}};
 const gloss=new three.ShaderMaterial({
  uniforms,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-1,
  vertexShader:'varying vec4 projected; void main(){projected=projectionMatrix*modelViewMatrix*vec4(position,1.0);gl_Position=projected;}',
  fragmentShader:[
   'varying vec4 projected; uniform sampler2D tFloor; uniform vec2 pixel;',
   'void main(){ vec2 uv=.5+.5*projected.xy/projected.w; uv.x=1.-uv.x;',
   'vec2 x=vec2(pixel.x,0.),y=vec2(0.,pixel.y*1.5);',
   'vec3 c=.28*texture2D(tFloor,uv).rgb+ .18*(texture2D(tFloor,uv+x).rgb+texture2D(tFloor,uv-x).rgb+texture2D(tFloor,uv+y).rgb+texture2D(tFloor,uv-y).rgb);',
   'gl_FragColor=vec4(c,.115+.105*uv.y);',
   '#include <colorspace_fragment>',
   '}'
  ].join('\n')
 });
 for(const [x0,y0,x1,y1] of [[-B,-T,W,0],[0,0,W,L],[-B3,0,0,P],[-B2,P,0,N]]){
  const surface=new three.Mesh(new three.PlaneGeometry((x1-x0)/100,(y1-y0)/100),gloss);
  surface.position.set((x0+x1)/200,(y0+y1)/200,.001);surface.renderOrder=1;
  groundReflections.add(surface)
 }
 function reflect(){
  groundReflections.visible=false;
  if(orbit()||room==='Kitchen'||room==='Shared'||room==='Ensuite'||room==='Shower'||room==='Landing')return;
  const h=Math.max(160,Math.min(450,Math.round(530/aspect))),w=Math.max(140,Math.min(920,Math.round(h*aspect)));
  reflection.setSize(w,h);uniforms.pixel.value.set(1/w,1/h);
  mirrored.copy(eye);mirrored.position.z*=-1;mirrored.up.set(0,0,-1);
  const dir=eye.getWorldDirection(new V());dir.z*=-1;
  mirrored.lookAt(mirrored.position.clone().add(dir));mirrored.updateMatrixWorld();
  parts.Floor.visible=contacts.mesh.visible=false;
  renderer.setRenderTarget(reflection);renderer.render(scene,mirrored);renderer.setRenderTarget(null);
  parts.Floor.visible=contacts.mesh.visible=groundReflections.visible=true
 }

 const roomPins=$('roomPins');roomPins.replaceChildren();
 const pins=[
  ['Main','Living',.67,-1.62],['Landing','Entrance',4.26,-1.77],['Dining','Dining',1.42,3.24],['Kitchen','Kitchen',4.19,2.08],
  ['MainBed','Main bedroom',-2.17,7.62],['Bed2','Bedroom 2',-2.76,4.26],['Bed3','Bedroom 3',-1.86,2.02],
  ['Shared','Shared bath',.76,5.32],['Ensuite','En suite',.77,7.47],['Balcony','Balcony',-2.89,-1.4]
 ].map(([id,label,x,y],i)=>{
  const btn=document.createElement('button');btn.textContent=label;btn.dataset.room=id;
  btn.setAttribute('aria-label','Enter '+label);btn.classList.toggle('pending',i>=4&&i<9);
  btn.onclick=()=>selectCamera(id);roomPins.appendChild(btn);return {btn,p:new V(x,y,.63)}
 });
 function labels(){
  if(!orbit()||roomPins.hidden)return;
  const occupied=[];
  for(const {btn,p} of pins){
   const v=p.clone().project(above);
   const x=width*(v.x+1)*.5,y=height*(1-v.y)*.5;
   const w=(.5*btn.textContent.length*(width<530?5.6:6.1))+9;
   const box=[x-w,y-13,x+w,y+17];
   const visible=x>w&&x<width-w&&y>14&&y<height-13&&!occupied.some(b=>crosses(b,box));
   btn.hidden=!visible;
   if(visible){occupied.push(box);btn.style.left=x+'px';btn.style.top=y+'px'}
  }
 }
 function request(){
  if(queued||!show3()||!width||!height||disposed)return;
  queued=true;requestAnimationFrame(()=>{
   queued=false;if(!show3()||disposed)return;
   try{reflect();renderer.render(scene,lens);labels()}catch(err){failure(err)}
  })
 }
 function sync(){
  const top=orbit();
  if(top!==prevMode){
   for(const [g,obj] of Object.entries(parts)){
    if(hiddenAbove.has(g))obj.visible=!top;
    if(g==='Cut')obj.visible=top
   }
   for(const m of Object.values(materials)){
    if(!m.userData.clip)continue;
    m.clippingPlanes=top?[m.userData.clip]:null;m.needsUpdate=true
   }
   lid.visible=top;base.mesh.visible=top;
   studio.intensity=top?1.66:1.78;key.intensity=top?1.53:1.24;
   daylight.visible=pendant.visible=!top;
   renderer.setClearColor(top?0xffffff:0xf1ece2,top?0:1);
   prevMode=top
  }
  parts['Media styling'].visible=index===2;
  for(const {id,g,obj} of placed){
   const a=loc()[id];obj.visible=Boolean(a)&&(g===id||index===2);
   if(!a)continue;
   obj.position.set(a[0]/100,-a[1]/100,0);
   obj.rotation.z=-a[2]*rad
  }
  const p=loc()[current];
  selected.visible=top&&!!p;
  if(p){
   selected.position.set(p[0]/100,-p[1]/100,0);
   selected.rotation.z=-p[2]*rad;
   selected.scale.set(items[current].w/100+.08,items[current].d/100+.08,1)
  }
  shadows();scene.updateMatrixWorld();request()
 }
 const outline=[[-B2-10,N+10],[0,N+10],[F+10,EN+10],[F+10,L+10],[E+10,L+10],[E+10,KE-5],[G,-T],[W+10,-T-10],[-B-A-6,-T-10],[-B3-10,0],[-B3-10,P-10],[-B2-10,P-10]].map(v=>v.map(n=>n/100));
 let viewHeight=14;
 function project(){
  if(!width||!height)return;
  if(orbit()){
   const focus=new V(.4+panX,3+panY,.43),sin=Math.sin(heading),cos=Math.cos(heading);
   above.position.set(focus.x+28*sin*Math.cos(elevation),focus.y-28*cos*Math.cos(elevation),focus.z+28*Math.sin(elevation));
   above.lookAt(focus);above.updateMatrixWorld();
   const corners=outline.flatMap(([x,y])=>[-.165,1.08].map(z=>new V(x+panX,y+panY,z).applyMatrix4(above.matrixWorldInverse)));
   const xs=corners.map(p=>p.x),ys=corners.map(p=>p.y);
   const l=Math.min(...xs),r=Math.max(...xs),b=Math.min(...ys),t=Math.max(...ys);
   const midX=.5*(r+l),midY=.5*(b+t);
   viewHeight=Math.max((r-l)/aspect,t-b)*(width<520?1.09:1.105)/scale;
   above.top=midY+.5*viewHeight;above.bottom=midY-.5*viewHeight;
   above.left=midX-.5*viewHeight*aspect;above.right=midX+.5*viewHeight*aspect
  }else{
   eye.aspect=aspect;
   const focal=model.cams[room].lens,half=18/(focal*Math.max(1.05,aspect));
   eye.fov=clamp(Math.atan(half/scale)*2/rad,30,104);
   eye.lookAt(eye.position.clone().add(new V(Math.sin(yaw)*Math.cos(pitch),Math.cos(yaw)*Math.cos(pitch),Math.sin(pitch))))
  }
  lens.updateProjectionMatrix();lens.updateMatrixWorld();request()
 }
 function resize(){
  if(disposed||!show3())return;
  const w=stage.clientWidth,h=stage.clientHeight;if(w<2||h<2)return;
  if(w!==width||h!==height){
   width=w;height=h;aspect=w/h;
   renderer.setPixelRatio(Math.min(Math.max(devicePixelRatio||1,1.45),2,Math.sqrt(2100000/(w*h))));
   renderer.setSize(w,h,false)
  }
  project()
 }
 function camera(name){
  room=name;scale=1;panX=panY=0;
  if(name==='Overview'){
   lens=above;heading=.34;elevation=1.034
  }else{
   const {pos,direction}=model.cams[name];
   lens=eye;eye.position.set(...pos);
   yaw=Math.atan2(direction[0],direction[1]);pitch=Math.asin(direction[2])
  }
  project();sync()
 }
 function zoom(f){
  scale=clamp(scale*f,orbit() ? .72 : .74,orbit()?5:2.35);project()
 }
 function groundPoint(x,y,depth=0){
  const box=canvas.getBoundingClientRect();
  ray.setFromCamera({x:2*(x-box.left)/width-1,y:1-2*(y-box.top)/height},lens);
  plane.constant=-depth;
  return ray.ray.intersectPlane(plane,new V())
 }
 function pick(x,y){
  groundPoint(x,y);
  const hits=ray.intersectObjects(targets.filter(o=>o.parent.visible),false);
  return hits.find(h=>h.object.userData.key!=='rug')||hits[0]
 }
 function pan(dx,dy){
  const x=dx*viewHeight/height,y=dy*viewHeight/height/Math.sin(elevation);
  panX=clamp(panX-x*Math.cos(heading)-y*Math.sin(heading),-5,5);
  panY=clamp(panY-x*Math.sin(heading)+y*Math.cos(heading),-6.4,6.4)
 }
 const fingers=new Map();
 let action=null;
 function pair(){
  const [a,b]=[...fingers.values()];
  return {x:(a.x+b.x)*.5,y:(a.y+b.y)*.5,d:Math.hypot(a.x-b.x,a.y-b.y)}
 }
 function end(){
  if(action?.moved&&action.id){refresh();const warning=problem();if(warning)tip(warning)}
  action=null
 }
 listen(canvas,'pointerdown',ev=>{
  if(ev.button>1)return;ev.preventDefault();
  canvas.setPointerCapture(ev.pointerId);
  const x=ev.clientX,y=ev.clientY;fingers.set(ev.pointerId,{x,y});
  if(fingers.size>1){
   end();action={pair:pair()};return
  }
  const panMode=ev.shiftKey||ev.button===1;
  const h=orbit()&&!panMode?pick(x,y):null,chosen=h?.object.userData.key;
  const id=move?chosen:null;
  action={x,y,sx:x,sy:y,pan:panMode,id,chosen,p:loc()[id]?.slice(),z:h?.point.z||0,moved:false};
  if(id){action.start=groundPoint(x,y,action.z);current=id;refresh()}
 });
 listen(canvas,'pointermove',ev=>{
  const x=ev.clientX,y=ev.clientY,a=action;
  if(!fingers.has(ev.pointerId)||!a)return;
  fingers.set(ev.pointerId,{x,y});
  if(fingers.size>1){
   const n=pair(),last=a.pair;
   if(orbit())pan(n.x-last.x,n.y-last.y);
   if(last.d>2&&n.d>2)zoom(n.d/last.d);a.pair=n;return
  }
  if(a.pair||!a.moved&&Math.hypot(x-a.sx,y-a.sy)<4)return;
  const dx=x-a.x,dy=y-a.y;
  if(a.id){
   const pt=groundPoint(x,y,a.z);
   if(!pt||!a.start||!loc()[a.id])return;
   const next=[Math.round(a.p[0]+(pt.x-a.start.x)*100),Math.round(a.p[1]-(pt.y-a.start.y)*100),a.p[2]];
   if(!inside(a.id,next)){
    const old=loc()[a.id];
    if(inside(a.id,[old[0],next[1],next[2]]))next[0]=old[0];
    else if(inside(a.id,[next[0],old[1],next[2]]))next[1]=old[1];
    else return
   }
   if(!a.moved)remember();
   loc()[a.id]=next;sync();$('warning').textContent=problem()
  }else{
   if(!orbit()){yaw-=dx*.0049;pitch=clamp(pitch+dy*.0049,-1.435,1.435)}
   else if(a.pan)pan(dx,dy);
   else{heading-=dx*.008;elevation=clamp(elevation+dy*.006,.31,1.557)}
   project()
  }
  a.x=x;a.y=y;a.moved=true
 });
 for(const name of ['pointerup','pointercancel','lostpointercapture']){
  listen(canvas,name,ev=>{
   if(!fingers.has(ev.pointerId))return;
   if(name==='pointerup'&&orbit()&&action&&!action.pair&&!action.moved){
    current=action.chosen||'';refresh();
    if(current&&!move)tip(items[current].name+' selected. Use Move furniture to drag it.')
   }
   fingers.delete(ev.pointerId);
   if(fingers.size<2)end()
  })
 }
 listen(canvas,'wheel',ev=>{ev.preventDefault();zoom(Math.exp(-clamp(ev.deltaY,-130,130)*.002))},{passive:false});

 // Connected walk areas are in Blender metres. Include the doorways between them.
 const paths=[
  [.10,-3.00,2.82,4.32],[-2.14,-3.00,.48,-.13],
  [-3.22,-3.09,-2.55,-.13],[-2.72,-2.51,-1.95,-1.29],
  [3.17,1.47,4.71,4.27],[2.64,1.16,3.35,1.78],
  [-1.03,3.28,.31,4.28],[-.97,3.36,-.24,5.98],
  [-B2/100+.18,3.31,-1.33,5.95],[-1.66,3.57,-.87,4.13],
  [-3.22,.21,-.81,2.91],[-1.02,2.67,-.38,3.45],
  [-1.02,5.77,-.39,6.48],[-B2/100+.18,6.35,-.23,9.19],
  [-.44,5.28,.36,5.74],[.12,4.76,1.48,6.17],
  [-.47,7.17,.42,7.63],[.12,6.81,1.48,7.78],
  [2.6,-2.86,3.49,-2.32],[3.16,-3.11,G/100-.14,-.11]
 ];
 function walk(k){
  if(orbit()||!show3())return;
  const angle=yaw+({w:0,s:Math.PI,a:-Math.PI/2,d:Math.PI/2})[k];
  const x=eye.position.x+.125*Math.sin(angle),y=eye.position.y+.125*Math.cos(angle);
  const within=paths.some(([x0,y0,x1,y1])=>x>x0&&x<x1&&y>y0&&y<y1);
  const blocked=Object.keys(faces).some(key=>{
   const [u,v,w,d]=faces[key];return 100*x>u-5&&100*x<u+w+5&&-100*y>v-5&&-100*y<v+d+5
  });
  if(within&&!blocked){eye.position.set(x,y,eye.position.z);project()}
  else tip('Room edge. Turn or choose another view.')
 }
 function setMoving(active){
  move=active;canvas.classList.toggle('editing',active)
 }
 const observer=new ResizeObserver(resize);observer.observe(stage);
 listen(canvas,'webglcontextlost',ev=>{ev.preventDefault();failure(new Error('WebGL context lost'))});
 function dispose(){
  disposed=true;stopController.abort();observer.disconnect();
  scene.traverse(o=>{o.geometry?.dispose();o.material?.dispose()});
  for(const texture of [base.tex,contacts.tex,cloth,wood])texture.dispose();
  reflection.dispose();renderer.dispose()
 }
 return {resize,sync,camera,zoom,walk,setMoving,moving:()=>move,dispose}
}
