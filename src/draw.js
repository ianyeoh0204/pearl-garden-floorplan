// SVG, plan scale in cm. The PDF is built from these same shapes.
const {width:W,extension:B,tvToTeal:T,tealToDining:L,passage:P,sliderTop:K1,sliderBottom:K2,doorHinge:D,doorLeaf:DL}=home.hall;
const {kitchenEdge:E,kitchenEnd:KE,balconyDepth:A,bedroom3Edge:B3,bedroom2Edge:B2,passageEdge:C,bathEdge:F,mainPartition:M,mainEnd:N,ensuiteEnd:EN}=home.inferred;
const items=Object.fromEntries(home.furniture.map(([id,name,kind,w,d,a,b])=>[id,{id,name,kind,w,d,a,b}]));
const ids=Object.keys(items);
const titles=['Fixed features','Current furniture','Proposed furniture'];
const bounds=[-505,-979,1160,1390];
const ink='#203d3b',light='#728987',accent='#a34e27',teal='#087366',paper='#fffdf8',rule='#9cafaa',soft='#f1eddf';
const cm=v=>String(Math.round(v*100)/100), metres=v=>(v/100).toFixed(2)+' m';
const box=(x,y,w,h,f,s='none',t=1,rad=0)=>'<rect x="'+cm(x)+'" y="'+cm(y)+'" width="'+cm(w)+'" height="'+cm(h)+'" rx="'+rad+'" fill="'+f+'" stroke="'+s+'" stroke-width="'+t+'"/>';
const oval=(x,y,a,b,f,s='none',t=1)=>'<ellipse cx="'+x+'" cy="'+y+'" rx="'+a+'" ry="'+b+'" fill="'+f+'" stroke="'+s+'" stroke-width="'+t+'"/>';
const dot=(x,y,a,f,s='none',t=1)=>oval(x,y,a,a,f,s,t);
const line=(p,s=ink,t=2,dash='',f='none')=>'<polyline points="'+p.map(a=>a.map(cm).join(',')).join(' ')+'" stroke="'+s+'" stroke-width="'+t+'" fill="'+f+'" stroke-linecap="round" stroke-linejoin="round"'+(dash?' stroke-dasharray="'+dash+'"':'')+'/>';
const seg=(x,y,u,v,s,t,d)=>line([[x,y],[u,v]],s,t,d);
const group=(x,y,a,body,attr='')=>'<g transform="translate('+cm(x)+' '+cm(y)+') rotate('+a+')" '+attr+'>'+body+'</g>';
const txt=(x,y,s,size=18,col=ink,b=600)=>'<text font-family="Arial, sans-serif" font-weight="'+b+'" font-size="'+size+'" x="'+x+'" y="'+y+'" text-anchor="middle" fill="'+col+'">'+s+'</text>';
function tag(x,y,s,size=18,w=s.length*size*.56+17,angle=0,col=ink){
 return group(x,y,angle, box(-w/2,-size*.77,w,size*1.52,paper,'none',0,5)+txt(0,size*.35,s,size,col,600));
}
function dimension(x,y,length,rot,caption){
 const a=length/2;
 return group(x,y,rot,seg(0,0,length,0,accent,1.7)+seg(0,-10,0,10,accent,1.7)+seg(length,-10,length,10,accent,1.7)+
 seg(-5,5,5,-5,accent,2.4)+seg(length-5,5,length+5,-5,accent,2.4)+tag(a,0,caption,19,caption.length*11+18,0,accent));
}
// With a collector, also emit the exact wall centres, openings and fixed footprints
// to the model builder. Both projections share a single coordinate system.
function structure(){
 const model={walls:[],openings:[],doors:[],fixtures:{}};
 buildBase(false,model);
 return model
}
function buildBase(grid=true,model=null){
 function fixture(key,x,y,w,d,...style){
  if(model)model.fixtures[key]=[x,y,w,d];
  return box(x,y,w,d,...style)
 }
 const w=ink,h=light, floor='#f7f3ea',bed='#eef2ee',wet='#dcece9',rim='#7d9993',fitted='#c6b9a5',edge='#80725f';
 let s=box(-B,0,B+W,T,floor)+box(0,-L,W,L,floor)+box(-C,-M,C,M-P,bed)+box(-B3,-P,B3,P,bed)+box(-B2,-M,B2-C,M-P,bed)+box(-B2,-N,B2,N-M,bed)+box(0,-EN,F,EN-L,wet)+box(-B-A,0,A,T,'#e3ebe7')+box(W+5,-L,E-W-5,L-KE,'#eee8dc');
 if(grid){
  const spacing=home.pitch;
  for(let x=home.pitch*.52-6*spacing;x<W;x+=spacing)if(x>-B)s+=seg(x,x<0?0:-L,x,T,'#dbd7cc',.9);
  for(let y=-home.pitch*.10-10*spacing;y<T;y+=spacing)if(y>-L)s+=seg(y<0?0:-B,y,W,y,'#dbd7cc',.9);
  for(let x=W+39;x<E;x+=34)s+=seg(x,-L,x,-KE,'#ded9cb',.85);
  for(let y=-KE-34;y>-L;y-=34)s+=seg(W+5,y,E,y,'#ded9cb',.85);
  for(let y=30;y<T;y+=30)s+=seg(-B-A,y,-B,y,'#c7d6d0',1);
  for(let x=30;x<A;x+=30)s+=seg(-B-x,0,-B-x,T,'#c7d6d0',1);
 }
 const wall=(x,y,a,b,c=h,d=10)=>{if(model)model.walls.push([x,y,a,b,d,c===ink?'observed':'inferred']);s+=box(Math.min(x,a)-d/2,Math.min(y,b)-d/2,Math.abs(a-x)+d,Math.abs(b-y)+d,c)};
 // Connections from the dining area are known. The wing envelope is still estimated.
 wall(-B2-5,-N-5,-5,-N-5);wall(-5,-N-5,-5,-EN-5);wall(-5,-EN-5,F+5,-EN-5);
 wall(F+5,-EN-5,F+5,-L-5);wall(-B2-5,-N-5,-B2-5,-P+5);
 wall(-B2-5,-M,-116,-M);wall(-18,-M,F+5,-M);
 wall(-C,-M,-C,-434);wall(-C,-335,-C,-P+5);
 wall(-B2-5,-P+5,-117,-P+5);wall(-18,-P+5,-5,-P+5);
 wall(-B3-5,-P+5,-B3-5,-5);
 wall(-5,-EN-5,-5,-793);wall(-5,-699,-5,-599);wall(-5,-510,-5,-L-5);
 wall(-5,-L-5,157,-L-5);wall(W+5,-L-5,320,-L-5,w);wall(E-13,-L-5,E+5,-L-5,w);
 wall(E+5,-L-5,E+5,-KE,w);wall(W+5,-KE,E+5,-KE,w);
 wall(-B3-5,-5,-5,-5,w);wall(-5,-P+5,-5,-5,w);
 wall(W+5,-L-5,W+5,-K1-5,w);wall(W+5,-K2+5,W+5,D-DL-5,w);wall(W+5,D+5,W+5,T+5,w);
 wall(-B-5,T+5,W+5,T+5,w);wall(-B-A-3,T+4,-B-5,T+4,rim,6);
 wall(-B-A-3,0,-B-5,0,rim,6);
 // Windows, grilles and sliding tracks
 function glazing(x,y,len,rot,nd=3,depth=10){
  if(model)model.openings.push([x,y,len,rot,nd,depth]);
  let g=box(0,-depth/2,len,depth,'#f9fffe',rim,1.9)+seg(0,0,len,0,rim,1.6);
  for(let i=1;i<nd;i++)g+=seg(len*i/nd,-depth/2,len*i/nd,depth/2,rim,2.4);
  s+=group(x,y,rot,g)
 }
 glazing(157,-L-5,W-157,0);glazing(320,-L-5,E-333,0,4);
 glazing(-B3-5,-274,170,90);glazing(-B2-5,-530,174,90);glazing(-B2-5,-892,205,90,4);
 glazing(F+5,-590,83,90,2);glazing(F+5,-790,103,90,2);
 glazing(-B-4,0,T,90,4,8);
 s+=seg(-B-A,0,-B-A,T,rim,4)+seg(-B-A+6,0,-B-A+6,T,rim,1.5);
 for(let i=0;i<5;i++)s+=dot(-B-A+3,T*i/4,4,rim);
 s+=box(W,-K1,10,K1-K2,'#f9fffe')+box(W+1,-K1,3,(K1-K2)*.52,ink)+box(W+6,-K1,3,(K1-K2)*.52,rim);
 s+=seg(W+5,-K1,W+5,-K2,rim,1,'5 4')+seg(W-6,-K1,W+16,-K1,w,2)+seg(W-6,-K2,W+16,-K2,w,2);
 // A dashed swing is a working assumption. Hinge, closed leaf end and swung leaf end.
 function door(x,y,u,v,a,b,col=rim){
  if(model)model.doors.push([x,y,u,v,a,b]);
  let p=[];
  for(let i=0;i<=28;i++){let ang=i*Math.PI/56;p.push([x+Math.cos(ang)*(u-x)+Math.sin(ang)*(a-x),y+Math.cos(ang)*(v-y)+Math.sin(ang)*(b-y)])}
  s+=line(p,col,1.6,'5 5')+seg(x,y,a,b,col,3.8)+dot(x,y,3,col);
 }
 door(-23,-P+5,-112,-P+5,-23,-P+94);
 door(-C,-340,-C,-429,-C-89,-340);
 door(-23,-M,-111,-M,-23,-M-88);
 door(-5,-594,-5,-515,74,-594);
 door(-5,-788,-5,-704,79,-788);
 door(W+5,D,W+5,D-DL,W+5-DL,D,ink);
 // The opening is located. Do not close the missing perimeter or assign a wardrobe.
 s+=seg(W+14,D-DL,W+53,D-DL,accent,1.9,'6 6')+seg(W+14,D,W+53,D,accent,1.9,'6 6');
 s+=line([[W+126,D-52],[W+28,D-52]],accent,3)+line([[W+42,D-61],[W+28,D-52],[W+42,D-43]],accent,3);
 s+=txt(W+132,D-98,'Entrance',21,accent)+txt(W+132,D-73,'Outer edges unknown',16,accent,400);
 s+=txt(W+80,D-21,'Front door',16,ink,600);
 // Fixed features, including the painted and art walls
 s+=seg(-B,2,-5,2,'#086064',5)+seg(1,-266,1,-73,'#af603d',3);
 // High-level air conditioners sit above the furniture.
 s+=box(44,-L,home.acWidth,17,'#fffefa','#607976',1.25,3)+seg(48,-L+14,44+home.acWidth-4,-L+14,'#607976',1);
 s+=txt(44+home.acWidth/2,-L+11,'AC',10,ink);
 s+=fixture('tv',-165,T-47,230,47,'#584e45','#493e38',1.7,3);
 for(let j=0;j<3;j++)s+=box(-158+73*j,T-42,70,34,'#706358','#50443b',1,1);
 s+=txt(-50,T-22,'TV console',17,'#fffbf0');
 s+=box(-89,T-15,78,14,'#fffefa','#607976',1.25,3)+txt(-50,T-4,'AC',10,ink);
 s+=fixture('desk2',-344,-P-57,123,53,'#cbc5b6',edge,1.4,11)+box(-311,-P-24,50,6,'#546161','none',0,2);
 s+=fixture('desk3',-176,-60,106,47,'#736559',edge,1.4,3)+fixture('wardrobe',-69,-208,57,195,fitted,edge,1.4);
 for(let k=0;k<4;k++)s+=seg(-63,-205+49*k,-63,-165+49*k,'#987c5c',2.5)+seg(-68,-160+49*k,-13,-160+49*k,edge,1.4);
 // Kitchen, washer, double-bowl sink, hob, counter return and fridge
 s+=fixture('run',E-63,-L+87,62,L-KE-93,'#9facac','#748486',1.4)+fixture('return',W+83,-KE-64,E-W-146,58,'#9facac','#748486',1.4);
 s+=fixture('fridge',W+17,-KE-70,61,63,'#fcfaf4',edge,1.8,5)+seg(W+20,-KE-63,W+75,-KE-63,edge,2);
 s+=fixture('washer',E-70,-L+12,67,66,'#c3cac8','#808e89',1.5,5)+dot(E-36,-L+45,22,'#829792','#dce7e4',3);
 s+=fixture('sink',E-57,-339,47,90,'#c7d1d0','#647977',1.5,4);
 for(const y of [-334,-291])s+=box(E-53,y,38,36,'#dce4e2','#849393',1,4)+dot(E-31,y+17,3,'#7f9492');
 s+=fixture('hob',E-55,-232,45,80,'#313e3e','none',0,5)+dot(E-32,-211,13,'#475859','#829090',1.2)+dot(E-32,-172,12,'#475859','#829090',1.2);
 // Indicative wet room fixtures
 s+=fixture('vanity',4,-L-57,F-8,49,'#b9cec8','#8eaba9',1.6,3)+box(26,-L-51,58,36,'#fafdfa','#869e99',1.6,13)+dot(55,-L-34,2.6,rim);
 s+=fixture('tub',5,-EN+6,F-10,62,'#f5f8f6',rim,1.6,6)+box(13,-EN+12,F-26,49,'#d5e6e3',rim,1.2,19)+dot(27,-EN+36,3,rim);
 s+=fixture('basin',10,-669,58,43,'#b9cec8',rim,1.4,4)+oval(39,-647,22,14,paper,rim);
 for(let j of [-600,-625]){const a=j===-600?1:-1;s+=group(124,j, a===1?0:180,box(-20,0,40,18,paper,rim,1.5,3)+box(-18,18,36,46,paper,rim,1.4,16))}
 return s
}

function piece(id,p,chosen=false){
 const {name,kind,w,d}=items[id],x=-w/2,y=-d/2;
 const textile='#f9f6ee',elm='#bc9062',edge='#776753';
 const base=(f,ed=edge,rr=5)=>box(x,y,w,d,f,ed,1.6,rr);
 let s='';
 if(['sofa','love'].includes(kind)){
   const small=kind==='love';
   s+=base(small?'#75594d':'#383d40','#353837',9)+box(x+10,y+6,w-20,19,small?'#977461':'#555759','#333636',1.5,6);
   for(const k of [0,1])s+=box(x+13+k*(w-25)/2,y+26,(w-28)/2,d-30,small?'#be9f81':'#646668','#393b3a',1.3,5);
   if(p[2]===0&&!small)s+=group(x+38,y+30,12,box(-15,-12,30,24,'#dfc7a6','none',0,5))+group(x+132,y+30,-12,box(-17,-12,34,24,'#adc5b8','none',0,5));
 }else if(kind==='bed'){
   s+=base(textile,'#8a8782',6)+box(x,y,w,10,elm,edge,1.4,2)+box(x+3,y+60,w-6,d-65,id==='single'?'#c4b39c':'#96aea6','none',0,6)+box(x+3,y+59,w-6,16,'#e6ddd0','none',0,3);
   const n=w>125?2:1;for(let j=0;j<n;j++)s+=box(x+9+j*(w-12)/n,y+16,(w-12)/n-6,36,'#ffffff','#cfcbc1',1.5,6);
 }else if(kind==='chair')s+=base('#5a544d','#403b37',8)+box(x+3,y+2,w-6,8,'#353532','none',0,4);
 else if(kind==='table')s+=base('#514c45','#373734',20)+box(x+4,y+4,w-8,d-8,'none','#887d6e',1.4,19)+box(x+11,-23,29,45,'#b79b72','none',0,3);
 else if(kind==='bench')s+=base(elm)+box(-32,y+1,54,d-2,'#899f8d','none',0,3)+dot(37,0,11,'#f2dec9');
 else if(kind==='coffee')s+=oval(0,0,w/2,d/2,elm,edge,1.6)+dot(11,2,10,'#eee2d2')+box(-24,-11,18,23,paper);
 else if(kind==='rug')s+=base('#ded1b9','#c4ae90',4)+box(x+7,y+7,w-14,d-14,'none','#b9a88f',1.6,4);
 else if(kind==='plant'){
   s+=dot(0,0,17,'#d9c7b1',edge);for(let i=0;i<9;i++)s+=group(0,0,i*137,oval(0,-9,5,11,['#628163','#89a080','#436b57'][i%3]));
 }else if(kind==='side')s+=base(elm)+dot(0,0,10,'#fff8da');
 else s+=dot(0,0,14,'#f4ebd2',edge,1.8)+dot(0,0,6,'#cfb990');
 if(chosen)s+=box(x-4,y-4,w+8,d+8,'none','#ba5429',3.9,7)+dot(-x+3,y-3,5,'#ba5429','#fffefa',1.5);
 return group(...p,'<title>'+name+'</title>'+s,'data-piece="'+id+'"');
}
function route(){
 let s='';
 const arrow=(x,y,ang)=>group(x,y,ang,line([[-11,-8],[0,0],[-11,8]],teal,3.8));
 const fork=(xy,angle)=>{s+=line(xy,teal,3.3,'6 7')+arrow(...xy[xy.length-1],angle)};
 fork([[50,-357],[15,-378],[-157,-378]],180);
 fork([[-70,-378],[-70,-271]],90);
 fork([[-70,-378],[-70,-655]],-90);
 fork([[-70,-558],[28,-558]],0);
 s+=dot(-70,-378,5.5,teal)+dot(-70,-558,5.5,teal);
 return s
}
function names(){
 return tag(-119,-838,'Main bedroom',19,162)+tag(-263,-412,'Bedroom 2',19,129)+tag(-196,-266,'Bedroom 3',19,130)+tag(80,-733,'En suite',17,91)+tag(49,-529,'Shared bath',15,103)+
 tag(417,-283,'Kitchen',19,95)+tag(85,-350,'Dining',18,83)+tag(111,169,'Living',21,88)+tag(-B-A/2,165,'Balcony',18,96,-90)+
 txt(-39,-466,'Hall',15,'#476a60')
}
function dimensions(){
 let s=dimension(0,-L+38,W,0,metres(W))+dimension(-B,T+52,W+B,0,metres(W+B))+dimension(-B-A-55,T,T,-90,metres(T))+dimension(E+55,T,T+L,-90,metres(T+L));
 for(const x of [-B,W])s+=seg(x,T+16,x,T+57,accent,1.15);
 for(const y of [0,T])s+=seg(-B-A-12,y,-B-A-60,y,accent,1.15);
 for(const y of [-L,T])s+=seg(E+16,y,E+61,y,accent,1.15,'4 4');
 s+=group(W+27,-(K1+K2)/2,-90,tag(0,0,metres(K1-K2)+' slider',14,124,0,accent));
 return s
}
function makePreset(index){
 return Object.fromEntries(ids.map(id=>[id,index===0?null:(items[id][index===1?'a':'b']?.slice()||null)]))
}
function render(v){
 let s=buildBase(v.grid);
 for(const id of ['rug',...ids.filter(id=>id!=='rug')])if(v.loc[id])s+=piece(id,v.loc[id],v.selected===id);
 let labels=(v.labels?names():'')+(v.route?route():'')+(v.dims?dimensions():'');
 return s+'<g pointer-events="none">'+labels+'</g>'
}
function svg(v){
 const body=render({...v,selected:''});
 return '<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="1390" viewBox="'+bounds.join(' ')+'"><title>Pearl Garden · '+titles[v.preset]+' · Estimated dimensions</title>'+
 box(...bounds,paper)+body+
 group(223,-809,0,txt(168,0,'PEARL GARDEN',27,ink)+txt(168,38,titles[v.preset],24,teal)+seg(23,64,314,64,rule,1.8)+txt(168,108,'Revision 02   /   Estimates',18,accent)+txt(168,147,'Pale walls are provisional',17,light,500)+txt(168,180,v.route?'Arrows show the route':'Verify before ordering',17,light,500))+
 group(-468,374,0,seg(0,0,100,0,ink,4)+seg(0,-7,0,7,ink,2)+seg(100,-7,100,7,ink,2)+txt(50,-16,'1 m',17,ink))+'</svg>'
}
