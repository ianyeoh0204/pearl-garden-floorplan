group('Curtains')
def drape(n,axis,v,a,b,z1,z2,amp,peaks,ma,seed=1):
    N=peaks*9+1;M=14;vs=[]
    for j in range(M):
        t=j/(M-1)
        for i in range(N):
            u=i/(N-1);phase=peaks*tau*u+.27*sin(4*u+seed+3*t)+.21*sin(16*u+t+seed)
            depth=v+amp*(.65+.35*t)*(sin(phase)+.09*sin(phase*3+.7))+.015*sin(6*u+2*t)
            along=a+(b-a)*u+.012*sin(15*u+t*2)+.014*sin(5*u+t*6)
            z=z2+(z1-z2)*t+.014*sin(u*29+seed)*t**5
            vs.append((depth,along,z) if axis=='X' else (along,depth,z))
    return grid(n,vs,M,N,ma,cyclic=False)
drape('Left curtain','X',-2.215,-3.213,-2.633,.026,2.475,.078,6,linen)
drape('Right curtain','X',-2.228,-.781,.002,.032,2.475,.078,9,linen,4)
drape('Dining curtain','Y',L-.103,W-.28,W-.005,.66,2.426,.04,5,sheer)
drape('Laundry curtain','Y',L-.145,E-.64,E-.27,1.02,2.382,.035,6,sheer)
rod('Curtain rail',(1.563,L-.076,2.402),(W,L-.076,2.402),.012,blk)
for xxx,a,b in [(-3.371,.879,2.823),(-4.47,3.385,5.527),(-4.459,6.525,9.187)]:
    rod('Curtain rail',(xxx,a,2.343),(xxx,b,2.343),.012,metal)
    for end in [a,b-.285]:drape('Linen','X',xxx,end,end+.285,.056,2.346,.054,5,sheer if a<6 else linen)
group('Decor')
for y in [-1.475,-1.115,.98]:
    box('Switch plate',(W-.008,y,1.33),(.021,.098,.098),ceramic,.004)
    box('Switch',(W-.024,y,1.33),(.014,.03,.048),white,.003)
box('Double socket',(W-.011,-1.113,.242),(.018,.157,.079),ceramic,.004)
box('TV bracket',(-.465,-T+.022,1.21),(.45,.025,.16),graph,.008)
box('Mount',(-.465,-T+.037,1.21),(.413,.01,.122),wall)
box('TV power',(-.375,-T+.01,.783),(.41,.019,.085),white,.006)
for x in [-.53,-.44,-.35,-.26]:
    for dx,dz in [(0,.016),(-.012,-.01),(.012,-.01)]:
        box('Outlet',(x+dx,-T+.021,.783+dz),(.006,.005,.008),blk)
# Wall-mounted units
def ac(x,y,side):
    box('Split AC',(x,y,2.19),(.78,.169,.293),white,.036)
    box('Deflector slot',(x,y+side*.098,2.126),(.709,.018,.058),graph,.008)
    for z in [2.107,2.123,2.139]:
        box('Vent',(x,y+side*.109,z),(.702,.026,.009),kfront,.003,(side*.21,0,0))
    for j in range(3):box('AC trim',(x,y+side*.103,2.245+j*.008),(.711,.003,.003),kfront)
    box('IR sensor',(x+.319,y+side*.104,2.194),(.025,.004,.01),metal,.001)

ac(-.5,-T+.086,1)
ac(.44+home['acWidth']/200,L-.086,-1)
ac(-1.179,N-.091,-1)
ac(-2.043,.189,1)
group('Media console')
# console is treated as fixed until its fixings are confirmed
span('Media unit',-1.644,.636,-3.217,-2.77,.055,.497,walnut,.01)
span('Foot recessed',-1.585,.57,-3.198,-2.822,.016,.1,blk,.008)
span('Open media shelf',-1.536,.525,-2.78,-2.757,.271,.48,graph,.003)
for j in range(3):
    x=-1.637+j*.758
    span('Push latch',x,x+.751,-2.788,-2.739,.066,.257,walnut,.004)
for x in [-1.63,-.884,.532]:box('Shelf divider',(x+.037,-2.745,.37),(.074,.06,.217),walnut,.003)
span('TV bench top',-1.65,.65,-3.23,-2.722,.483,.518,walnut,.007)
fit_group('Media console','tv')
# kitchen details
group('Kitchen')

# White tiled splashback above the grey worktop
for zz in np.arange(.859,1.724,.219):
    for y in np.arange(.704,4.371,.234):
        span('Wall ceramic',5.538,5.55,y,min(4.399,y+.232),zz,zz+.217,splash,.001)
    for x in np.arange(3.84,5.491,.239):
        span('Return ceramic',x,min(5.546,x+.237),.695,.705,zz,zz+.217,splash,.001)
span('Kitchen plinth',5.02,5.54,.71,3.53,0,.132,graph,.004)
span('Cabinet carcass',4.99,5.54,.713,3.54,.096,.700,kedge,.005)
span('Return plinth',3.892,5.08,.713,1.193,0,.13,graph)
span('Return carcass',3.861,5.154,.716,1.244,.093,.828,kedge,.005)
def handle(x,y,z,horiz=True,w=.125,v=False):
    if not v:
        pts=[(x-.032*sin(t*pi),y+(t-.5)*w if horiz else y,z if horiz else z+(t-.5)*w) for t in np.linspace(0,1,12)]
    else:pts=[(x+(t-.5)*w if horiz else x,y+.032*sin(t*pi),z if horiz else z+(t-.5)*w) for t in np.linspace(0,1,12)]
    wire('Arched pull',pts,.007,chrome,8)
def panel(y1,y2,z1,z2,xx=4.972,up=False,gl=False):
    wid=y2-y1;cy=(y1+y2)/2
    if not gl:span('Cabinet front',xx-.012,xx+.012,y1+.006,y2-.006,z1+.004,z2-.004,kfront,.005)
    else:
        for y in [y1+.029,y2-.029]:box('Frame',(xx,y,(z1+z2)/2),(.028,.05,z2-z1-.012),kedge,.002)
        for z in [z1+.043,z2-.04]:box('Frame',(xx,cy,z),(.026,wid-.108,.075),kedge,.002)
        box('Glazed door',(xx,cy,(z1+z2)/2),(.007,wid-.083,z2-z1-.15),glass)
        for z in [z1+.015,z1+.237,z1+.493,z2-.015]:box('Display shelf',(xx+.155,cy,z),(.29,wid,.02),kfront,.002)
        for y in [y1+.012,y2-.012]:box('Reveal',(xx+.15,y,(z1+z2)/2),(.267,.02,z2-z1),kedge)
        for i in range(3):cyl('Storage tins',(xx+.166,cy-.114+i*.105,z1+.314),.038,.126,ceramic,16,b=.006)
    handle(xx-.016,cy,z1+.065 if up else z2-.052)
for j in range(4):panel(1.267,1.652,.102+j*.181,.102+(j+1)*.181)
for a,b in [(1.667,2.033),(2.033,2.398),(2.416,2.789),(2.79,3.166),(3.167,3.537)]:panel(a,b,.101,.825)
for x0 in [3.871,4.417]:
    box('Return door',(x0+.263,1.257,.464),(.519,.023,.718),kfront,.004)
    handle(x0+.27,1.272,.751,v=True)
span('End stanchion',4.911,5.551,3.511,3.56,.024,.848,top,.006)
# cut the worktop around a genuine double sink opening
for a,b,ya,yb in [(4.916,5.545,.703,2.47),(4.916,5.545,3.35,3.562),(4.916,5.006,2.47,3.35),(5.413,5.545,2.47,3.35),(3.823,4.916,.705,1.313)]:
    span('Stone worktop',a,b,ya,yb,.814,.87,top,.003)
for a,b in [(2.465,2.989),(2.994,3.355)]:
    for xx in [5.006,5.410]:box('Sink rim',(xx,(a+b)/2,.874),(.038,b-a,.012),chrome,.005)
    for y in [a,b]:box('Sink rim',(5.209,y,.874),(.427,.028,.012),chrome,.004)
    for x in [5.018,5.395]:box('Basin',(x,(a+b)/2,.802),(.014,b-a,.159),metal,.004)
    for y in [a+.014,b-.014]:box('Basin',(5.206,y,.798),(.39,.012,.161),metal,.004)
    box('Drainer',(5.207,(a+b)/2,.722),(.382,b-a,.02),metal,.005)
    cyl('Waste',(5.21,(a+b)/2,.736),.041,.013,graph,16)
for y in [2.739,3.213]:
    wire('Gooseneck',[(5.476,y,.878),(5.476,y,1.039)]+[(5.359+.117*cos(a),y,1.044+.144*sin(a)) for a in np.linspace(0,pi,22)]+[(5.242,y,1.015)],.0115,chrome,12)
    cyl('Faucet',(5.476,y,.916),.025,.09,chrome)
    rod('Mixer',(5.477,y,.93),(5.402,y+.066,.97),.008,chrome)
rr('Gas hob',(5.219,2.022,.888),.46,.757,.035,.042,kblack,6,.006)
for yy,r in [(1.809,.112),(2.215,.104)]:
    for z,rrr,m in [(.919,r,blk),(.94,r*.58,metal),(.955,r*.51,graph)]:
        cyl('Gas ring',(5.231,yy,z),rrr,.027,m,26,b=.003)
    for k in range(5):
        an=k*tau/5;box('Trivet',(5.231+.093*cos(an),yy+.093*sin(an),.967),(.087,.015,.04),blk,.004,(0,0,an))
for yy in [1.969,2.052]:cyl('Control',(5.054,yy,.93),.025,.04,blk,18,b=.003)
for a,b,z1,z2,g in [(.994,1.258,1.497,2.315,0),(1.26,1.617,1.497,2.315,0),(1.619,2.02,1.724,2.437,0),(2.021,2.434,1.724,2.437,0),(2.443,2.806,1.51,2.3,0),(2.807,3.163,1.51,2.30,0),(3.164,3.53,1.51,2.30,1),(3.551,3.944,1.397,2.117,1),(3.946,4.33,1.559,2.117,0)]:
    if not g:span('Cabinet frame',5.196,5.54,a,b,z1-.013,z2+.013,kedge,.003)
    panel(a,b,z1,z2,5.186,True,g)
    span('Crown trim',5.162,5.545,a,b,z2,z2+.024,kedge,.003)
span('Shelf',5.13,5.525,3.54,4.334,1.353,1.39,kedge,.004)
span('Range hood',4.982,5.54,1.61,2.433,1.569,1.728,metal,.03)
box('Hood lip',(4.983,2.017,1.587),(.033,.816,.035),blk,.006)
for yy in np.linspace(1.635,1.761,5):box('Mode',(4.963,yy,1.586),(.006,.017,.01),chrome,.002)
for i in range(3):
    x=3.849+i*.44
    if i:
        span('Cupboard',x,x+.438,.71,1.039,1.474,2.312,kedge,.003)
        span('Laminate',x+.012,x+.428,1.033,1.056,1.49,2.296,kfront,.005)
        handle(x+.214,1.058,1.554,v=True)
    else:
        for xx in [x+.027,x+.411]:box('Display stile',(xx,.884,1.711),(.05,.347,1.194),kedge,.004)
        for z in [1.128,1.526,1.923,2.29]:box('Shelf',(x+.218,.888,z),(.438,.354,.049),kfront,.004)
        box('Glass',(x+.22,1.063,1.71),(.413,.01,1.13),glass)
        for xx in [x+.104,x+.235,x+.328]:cyl('Cup',(xx,.933,2.004),.037,.106,ceramic,16)
        handle(x+.21,1.078,1.168,v=True)
# Refrigerator and washer remain at their existing service points

# Align the detailed stone, built-ins and appliances to the two plan runs.
# Control points preserve the edges of the cut-outs as the counter changes.
run=plan['fixtures']['run']
ret=plan['fixtures']['return']
sink=plan['fixtures']['sink']
hob=plan['fixtures']['hob']
def deform(assembly):
    for ob in objects[assembly]:
        me=ob.data
        me.transform(ob.matrix_basis)
        ob.matrix_basis=Matrix.Identity(4)
        xyz=np.empty(len(me.vertices)*3,dtype=np.float32)
        me.vertices.foreach_get('co',xyz)
        xyz=xyz.reshape((-1,3))
        xyz[:,0]=np.interp(xyz[:,0],[3.823,4.916,5.545,5.555],[ret[0]/100,run[0]/100,(run[0]+run[2])/100,E])
        xyz[:,1]=np.interp(xyz[:,1],[.695,.703,1.313,1.6435,2.4005,2.47,3.35,3.562,4.4],[KE+.05,-(run[1]+run[3])/100,-ret[1]/100,-(hob[1]+hob[3])/100,-hob[1]/100,-(sink[1]+sink[3])/100,-sink[1]/100,-run[1]/100,L])
        me.vertices.foreach_set('co',xyz.ravel())
        me.update()
deform('Kitchen')
group('Fridge')
fridge=mat('Fridge ivory enamel','e4d8c6',.335,.09)
box('Fridge',(3.511,1.014,.827),(.599,.556,1.623),fridge,.028)
for z,h in [(.571,1.073),(1.381,.534)]:
    box('Refrigerator door',(3.511,1.327,z),(.584,.084,h),fridge,.023)
    wire('Door grip',[(3.757,1.357,z-h*.35),(3.757,1.396,z-h*.258),(3.757,1.396,z+h*.26),(3.757,1.357,z+h*.36)],.015,kedge,12)
box('Fridge badge',(3.329,1.373,1.535),(.10,.004,.017),metal,.003)
fit_group('Fridge','fridge')
group('Washer')
box('Top loader',(5.166,3.955,.47),(.635,.61,.906),metal,.04)
rr('Top loader lid',(5.19,3.959,.934),.56,.569,.048,.066,graph,7,.009)
rr('Washer glass',(5.223,3.95,.96),.419,.49,.016,.068,kblack)
for y in np.linspace(3.82,4.121,5):cyl('Cycle button',(4.968,y,.961),.014,.007,chrome,10)
fit_group('Washer','washer')
oat=mat('Ivory wardrobe','ddd6c1',.39,0,.1,scale=8)
def wardrobe(x,y0,width,amt,sz,m,edge,cut=False):
    # front at x, opens to west
    span('Wardrobe case',x+.04,x+.55,y0,y0+width,.04,2.514,edge,.003)
    for i in range(amt):
        a=y0+width/amt*i;b=a+width/amt
        for z0,z1 in [(.083,1.838),(1.844,2.491)]:
            if cut and i==0 and z0<.1:
                for zz in [.806,1.132,1.473,1.824]:box('Niche shelf',(x-.08,(a+b)/2,zz),(.273,b-a,.024),oat,.005)
                continue
            span('Wardrobe leaf',x,x+.039,a+.004,b-.004,z0,z1,m,.004)
            handle(x-.003,a+.049 if i%2 else b-.049,1.02 if z0<.15 else z0+.094,False,.141)
    for z in [.049,2.513]:box('Scribe trim',(x+.265,y0+width/2,z),(.567,width+.024,.041),m,.004)

group('Closet')
wardrobe(-.685,.166,1.979,4,0,oat,kedge,True)
fit_group('Closet','wardrobe')
group('Writing desk')
span('Built-in writing surface',-1.761,-.675,.132,.624,.726,.769,kblack,.009)
span('Drawers',-1.747,-.687,.142,.614,.615,.724,oat,.005)
span('Desk cheek',-1.754,-1.72,.144,.613,0,.728,oat,.005)
for x in [-1.45,-.94]:handle(x,.62,.689,True,.129,True)
fit_group('Writing desk','desk3')
group('Study')
# Rounded desk visible opposite dining room in the original photo.
rr('Writing desk',(-2.812,3.614,.751),1.23,.554,.042,.18,kfront,10,.006)
for z in [.095,.329,.551]:rr('Shelf',(-2.425,3.612,z),.416,.508,.032,.164,kfront,9,.005)
for xx in [-3.36,-2.618]:box('Desk cheek',(xx,3.58,.392),(.037,.507,.723),oat,.004)
box('Monitor',(-2.89,3.525,1.063),(.478,.055,.301),graph,.007)
box('Monitor arm',(-2.89,3.52,.842),(.068,.048,.18),metal,.004)
box('Monitor foot',(-2.89,3.573,.788),(.218,.205,.019),metal,.003)
fit_group('Study','desk2')
group('Bathrooms')
basin=mat('Bone china','f4efe2',.212,.024)
enamel=mat('Glazed bath','fffdf5',.191,.055)
mirror=mat('Silvered glass','ababaa',.093,.89)
def bath(y0,y1,main=False):
    for y,sg in [(y0,1),(y1,-1)]:
        box('Tile joint',(.814,y+sg*.003,1.268),(1.627,.004,2.536),grout)
        for zi in range(9):
            for xi in range(7):
                box('Wet area ceramic',((xi+.5)*1.63/7,y+sg*.009,.143+zi*.285),(1.63/7-.002,.012,.283),splash,.0009)
    for zz in np.arange(.14,1.405,.277):
        for y in np.arange(y0,y1-.01,.213):
            span('Wall tile',1.616,1.63,y+.001,min(y+.212,y1),zz-.139,zz+.136,splash,.001)
    # WC against side wall
    sg=1 if main else -1
    y=y0+.038 if main else y1-.038
    x=1.24
    yy=y+sg*.492
    box('Cistern',(x,y+.12*sg,.643),(.402,.184,.493),basin,.044)
    box('Cistern cover',(x,y+.12*sg,.888),(.413,.21,.052),basin,.024)
    cyl('Flush button',(x,y+.12*sg,.916),.031,.006,chrome,24)
    puff('Trap',(x,y+sg*.362,.177),(.284,.422,.376),basin,.625,.537)
    puff('WC pan',(x,yy,.313),(.412,.521,.21),basin,.836,.652)
    puff('Lid',(x,yy,.44),(.413,.527,.047),basin,.814,.48)
    wire('Hose',[(1.53,y+.086*sg,.62),(1.523,y+.093*sg,.325),(1.495,y+.173*sg,.248),(1.488,y+.295*sg,.313),(1.489,y+.116*sg,.738)],.012,metal)
    # Basin and mirror
    x=.39 if main else .55
    ys=y0+.30
    if not main:
        box('Wall shelf',(.825,y0+.269,.772),(1.538,.494,.064),wet,.009)
        for i in range(6):box('Joint',(.213+.23*i,y0+.269,.805),(.002,.481,.0016),grout)
    else:
        cyl('Pedestal',(x,ys,.405),.104,.813,basin,32)
        puff('Pedestal rim',(x,ys,.759),(.621,.465,.19),basin,.47,.72)
    puff('Sink',(x,ys,.821),(.551,.377,.066),enamel,.72,.47)
    puff('Bowl',(x,ys+.003,.841),(.463,.282,.045),basin,.85,.53)
    cyl('Basin drain',(x,ys,.865),.022,.005,metal)
    wire('Basin tap',[(x,ys-.187,.839),(x,ys-.187,.953),(x,ys-.179,.984),(x,ys-.111,.983),(x,ys-.079,.967),(x,ys-.078,.952)],.015,chrome,16)
    box('Mirror frame',(x,y0+.049,1.478),(.652,.035,.811),metal,.015)
    box('Silvered mirror',(x,y0+.069,1.478),(.624,.007,.783),mirror,.003)
    box('Mirror light',(x,y0+.065,2.008),(.683,.067,.049),led,.012)
    box('Waste',(1.354,y0+.665,.002),(.112,.109,.004),metal,.001)
    cyl('Drain',(1.354,y0+.665,.007),.039,.007,graph)
    if main:
        box('Bath panel',(.815,y1-.37,.241),(1.51,.59,.482),wet,.012)
        box('Bath rim',(.815,y1-.37,.493),(1.53,.62,.063),enamel,.029)
        puff('Bath well',(.82,y1-.37,.518),(1.37,.5,.028),wet,.39,.68)
        for dx in [-.104,.104]:rod('Bath tap',(1.289+dx,y1-.022,.696),(1.289+dx,y1-.112,.696),.033,chrome)
    else:
        rod('Riser',(1.576,4.936,.99),(1.576,4.936,2.076),.011,chrome)
        wire('Shower neck',[(1.575,4.936,2.031),(1.552,4.936,2.098),(1.338,4.936,2.098),(1.321,4.936,2.042)],.013,chrome)
        cyl('Shower rose',(1.321,4.936,2.018),.087,.037,chrome,32,b=.006)
        rod('Mixer',(1.591,4.936,.997),(1.487,4.936,.997),.046,chrome)
bath(L+.1,M-.05)
bath(M+.05,EN,True)
