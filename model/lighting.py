group('Ceiling')
# A plaster tray with stepped cornice, mitred faces and indented corner blocks
def contour(xa,xb,ya,yb,rd,step):
    path=[]
    for ix,iy in [(1,1),(-1,1),(-1,-1),(1,-1)]:
        arc=[(rd+.085,0),(rd+.085,step),(rd+.037,step),(rd+.037,step*2),(rd,step*2)]
        for a in np.linspace(.001,R-.001,11):
            arc.append((step*2+(rd-step*2)*(1-sin(a)),step*2+(rd-step*2)*(1-cos(a))))
        arc+= [(step*2,rd),(step*2,rd+.037),(step,rd+.037),(step,rd+.085),(0,rd+.085)]
        if ix*iy==1:arc.reverse()
        path.extend([((xb if ix==1 else xa)-ix*a,(yb if iy==1 else ya)-iy*b) for a,b in arc])
    return path
def tray(x0,x1,y0,y1,a,b,c,d):
    # rectangular surround underside
    for xx,xx2,yy,yy2 in [(x0,x1,y0,c),(x0,x1,d,y1),(x0,a,c,d),(b,x1,c,d)]:
        span('Drop ceiling',xx,xx2,yy,yy2,H,H+.08,ceil)
    path=contour(a,b,c,d,.35,.04);N=len(path)//4
    for j,xy in enumerate([(b,d),(a,d),(a,c),(b,c)]):
        vs=[(x,y,H) for x,y in path[j*N:(j+1)*N]]+[(xy[0],xy[1],H)]
        quad('Ornamental return',vs,ceil)
    views=[(0,0),(.002,.014),(.031,.014),(.045,.036),(.068,.036),(.072,.047),(.09,.047),(.102,.065),(.123,.075),(.151,.076),(.154,.095),(.168,.101),(.17,.113)]
    verts=[(x,y,H+z) for offset,z in views for x,y in contour(a+offset,b-offset,c+offset,d-offset,.35,.04)]
    grid('Stepped plaster moulding',verts,len(views),4*N,white,smooth=False)
    for x in [a+.11,b-.11]:
        for y in [c+.11,d-.11]:
            for i in range(7):
                ang=i*tau/7;ball('Plaster leaf',(x+.036*cos(ang),y+.036*sin(ang),H),(.059,.024,.017),white,10,(0,0,ang))
            ball('Flower',(x,y,H),(.041,.041,.022),white)

tray(-B-.1,W+.01,-T-.1,0,-1.975,1.23,-2.816,-.398)
tray(0,W+.01,0,L+.1,.497,W-.415,.72,3.717)
span('Ceiling sheet',-B-.10,W+.10,-T-.10,L+.10,H+.11,H+.17,ceil)
span('Kitchen lid',W,E+.1,KE-.05,L+.1,H,H+.14,ceil)
span('Bedroom lid',-B3-.1,0,0,P,H,H+.14,ceil)
span('Wing lid',-B2-.1,0,P-.1,N+.1,H,H+.14,ceil)
span('Bathroom lid',-.01,F+.1,L,EN+.1,H,H+.14,ceil)
span('Balcony canopy',-B-A-.07,-B,-T-.1,.1,2.46,H+.06,ceil)
def crown(x1,y1,x2,y2,nx,ny):
    for i,(th,dz,ht) in enumerate([(.019,.11,.116),(.027,.095,.071),(.034,.071,.046),(.047,.045,.041),(.064,.031,.027),(.084,.018,.019),(.115,.008,.012)]):
        span('Coving',x1,y1*0+x2+nx*th,y1,y2+ny*th,H-dz,H-dz+ht,white,.004)
for v in [(-B,-T,W,-T,0,1),(-B,0,.005,0,0,-1),(0,0,0,P,1,0),(0,L,W,L,0,-1),(W,-T,W,L,-1,0),(-B,-T,-B,0,1,0)]:crown(*v)
def can(x,y):
    cyl('Downlight trim',(x,y,H-.006),.057,.014,chrome,24,b=.003)
    cyl('Recess',(x,y,H-.014),.044,.006,graph)
    cyl('LED',(x,y,H-.018),.037,.005,led)
for x,y in [(-1.72,-.23),(-.52,-.232),(.57,-.22),(1.88,-.216),(-1.82,-3),(-.6,-2.99),(.59,-3),(2.15,-2.98),(2.75,-1.77),(2.75,-.576),(.58,.459),(1.68,.336),(2.62,.476),(.59,3.989),(1.69,3.997),(2.72,3.984)]:can(x,y)
def spot(x,y,z,aim):
    start=Vector((x,y,z));direction=Vector(aim).normalized()
    rod('Spot base',start,start-Vector((0,0,.049)),.025,blk)
    mid=start-Vector((0,0,.085));rod('Lamp yoke',start,mid,.01,blk)
    rod('Spot',mid-direction*.045,mid+direction*.086,.035,blk,20);rod('Bulb',mid+direction*.086,mid+direction*.089,.026,led,16)
for x,y in [(.291,1.386),(2.796,.614)]:
    box('Track',(x,y,H-.018),(.045,.602,.037),blk,.004)
    for dd in [-.209,.209]:spot(x,y+dd,H-.032,(-.78 if x<1.2 else .77,dd*1.8,-1))
for x in [-1.249,-1.159]:rod('Picture light',(x,-.034,2.139),(x,-.075,2.088),.038,blk,16)
box('Wall sconce',(-1.2,-.025,2.148),(.204,.048,.038),blk,.005)
# pendant runs along the dining table
cx,cy=1.55,2.58
box('Ceiling rose',(cx,cy,H+.087),(.095,.63,.045),blk,.007)
for y in [cy-.243,cy+.243]:rod('Suspension',(cx,y,2.211),(cx,y,H+.09),.005,blk)
rod('Pendant bar',(cx,cy-.47,2.217),(cx,cy+.47,2.217),.022,bronze,20)
for i in range(6):
    y=cy-.395+.158*i;sg=1 if i%2 else -1
    rod('Bulb socket',(cx,y,2.215),(cx+.073*sg,y,2.232),.022,blk,16)
    ball('Opal bulb',(cx+.11*sg,y,2.236),.047,amber,20)
for x,y in [(4.17,2.44),(-1.75,1.57),(-.66,3.83)]:
    cyl('Flush light',(x,y,H-.021),.123,.05,led,32,b=.012)
group('Ceiling')
for i,(th,dz,ht) in enumerate([(.019,.11,.116),(.027,.095,.071),(.034,.071,.046),(.047,.045,.041),(.064,.031,.027),(.084,.018,.019),(.115,.008,.012)]):
    span('Mitred return',-.002,th,-th,.002,H-dz,H-dz+ht,white,.003)
for x,y in [(-.55,5.46),(.8,5.28),(.82,7.46)]:can(x,y)
for x,y in [(-3.96,4.58),(-3.74,7.758),(-2.864,1.617)]:
    box('Flush square light',(x,y,H-.03),(.23,.23,.059),led,.01)
for x0,x1,y0,y1 in [(-B2,-C-.05,P,M-.05),(-B3,-.1,.1,P-.1),(-B2,-.1,M+.05,N)]:
    for a,b,c,d,u,v in [(x0,y0,x1,y0,0,1),(x0,y1,x1,y1,0,-1),(x0,y0,x0,y1,1,0),(x1,y0,x1,y1,-1,0)]:
        crown(a,b,c,d,u,v)
group('Ceiling')
for cx,cy in [(-1.964,1.58),(-3.057,4.695),(-2.18,7.861)]:
    cyl('Fan stem',(cx,cy,2.43),.021,.244,white)
    cyl('Fan hub',(cx,cy,2.302),.127,.108,white,32,b=.018)
    for i in range(3):
        a=i*tau/3
        box('Fan blade',(cx+.384*cos(a),cy+.384*sin(a),2.303),(.56,.13,.025),white,.01,(.127,0,a))
group('Light')
for x,y,powr in [(-3.23,4.66,48),(-2.552,7.92,87),(-.61,5.24,16),(.703,5.259,24),(.762,7.446,31),(-2.614,1.55,26)]:
    light('Reflected daylight',(x,y,2.449),powr,.905,'fff5e7')
group('Light')
light('Balcony daylight',(-2.669,-1.58,1.48),323,2.7,'ecf4ff',(2,-1.4,.73),2.05)
light('Open shade',(-2.376,-1.84,2.24),86,1.52,'f5f6ff',(1.63,-1.14,1.69),.34)
light('Dining daylight',(2.27,4.37,1.828),88,1.16,'fff6e9',(1.65,.5,1.11),1.04)
light('Kitchen window',(4.43,4.366,1.827),154,1.69,'f3f7ff',(4.42,1.8,1),1)
for i,(x1,y1,en,sz) in enumerate([(-.36,-1.49,43,2),(2,-.943,39,1.123),(1.43,1.183,33,1.154),(4.27,2.38,50,1.15),(-1.27,1.548,39,1.12),(-1,3.845,13,.768)]):
    light('Ceiling wash',(x1,y1,H-.1),en,sz,'fff3e3' if x1<3 else 'fffbf4')
cx,cy=1.55,2.58
for j in [-1,1]:light('Amber light',(cx,cy+j*.351,2.217),8.6,.133,'ffd28a',typ='POINT')
light('Picture light',(.492,1.656,2.395),9,1.249,'ffebcd',(0,1.67,1.384),.23)
def camera(n,p,tar=None,f=22,angles=None,shift=0):
    data=bpy.data.cameras.new(n);data.lens=f;data.clip_start=.035;data.clip_end=100;data.shift_y=shift
    o=bpy.data.objects.new(n,data);o.location=p
    if tar:o.rotation_euler=(Vector(tar)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    else:
        ya,pii,rrr=angles
        o.rotation_euler=(Matrix.Rotation(-radians(ya),4,'Z')@Matrix.Rotation(R+radians(pii),4,'X')@Matrix.Rotation(radians(rrr),4,'Z')).to_euler()
    return add_obj(o)
group('Cameras')
cams={}
cams['Main']=camera('01    Entrance',(2.71,-2.83,1.447),None,14.6,(-45,-3.7,0))
cams['Dining']=camera('02    Dining',(.433,-2.46,1.421),None,17.6,(46,-4,0))
cams['Reverse']=camera('03    From dining',(2.742,4.206,1.48),None,16.7,(-134,-4,0))
cams['Kitchen']=camera('04    Kitchen',(3.45,4.169,1.518),None,15.15,(145,-8,0))
cams['Teal']=camera('05    Lounge',(2.735,-2.72,1.365),None,21.0,(-66,-2,0))
cams['MainBed']=camera('06    Main bedroom',(-.713,7.145,1.509),(-3.447,7.70,1.183),15.7)
cams['Bed2']=camera('07    Bedroom 2 - single',(-1.624,4.136,1.434),(-4.024,4.529,1.029),15.55)
cams['Bed3']=camera('08    Bedroom 3 - twins',(-.855,1.752,1.421),(-3.071,1.584,1.034),15.2)
cams['Shared']=camera('09    Common bathroom',(.037,5.42,1.454),(1.202,5.478,1.146),11.5)
cams['Ensuite']=camera('10    En suite',(.038,7.384,1.463),(1.222,7.523,1.12),11.6)
cams['Balcony']=camera('11    Balcony',(-2.94,-.33,1.46),(-1.76,-2.42,1.24),16)
cams['Passage']=camera('12    Passage   (estimate)',(1.194,3.982,1.423),(-1.183,3.92,1.12),15.)
cams['Landing']=camera('13    Gated entrance',(5.161,-2.949,1.49),(3.635,-.712,1.26),15.7)
cams['Door']=camera('14    Front door',(4.092,-2.637,1.47),(1.26,-2.392,1.329),17.4)
cams['Headboard']=camera('15    Bed surround',(-1.075,8.589,1.48),(-3.107,6.550,1.193),16.7)
cams['TwinDesk']=camera('16    Bedroom 3 storage',(-2.781,1.545,1.45),(-.524,1.425,1.177),16.1)
cams['SingleDesk']=camera('17    Bedroom 2 storage',(-4.32,4.364,1.466),(-1.579,4.572,1.155),17.1)
cams['Shower']=camera('18    Shared shower',(1.38,5.604,1.481),(.60,4.695,1.243),12.1)
sc.camera=cams['Main']
world=bpy.data.worlds.new('Window light');world.use_nodes=True;world.node_tree.nodes['Background'].inputs[0].default_value=(.68,.8,1,1);world.node_tree.nodes['Background'].inputs[1].default_value=.51;sc.world=world
sc.render.engine='CYCLES'
sc.cycles.max_bounces=8;sc.cycles.diffuse_bounces=5;sc.cycles.glossy_bounces=3;sc.cycles.transparent_max_bounces=12
sc.cycles.use_denoising=True;sc.cycles.samples=40;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.066
sc.cycles.sample_clamp_indirect=4;sc.cycles.blur_glossy=.62
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=-.68
sc.render.resolution_x=1600;sc.render.resolution_y=1000;sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG';sc.render.film_transparent=False
print('Done creating',len(bpy.data.objects),'objects',flush=True)
