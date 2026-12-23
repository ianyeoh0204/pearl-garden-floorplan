"""Bedroom and entrance joinery, security grille and the two wet rooms."""
maple=mat('Maple veneer','d8b898',.39,0,.28,scale=3,wood=(28,25,1))
edgewood=mat('Honey trim','b89572',.42)
dove=mat('Pebble lacquer','bbb9b5',.37)
shoe=mat('Dark shoe cabinet','302828',.37,0,.16,scale=8)
whiteMetal=mat('White enamel bars','e2e1d3',.38,.23)
ivory=mat('Ivory damask','f1e3ce',.61,0,.25,scale=152)
ocean=mat('Teal leather','17616b',.45,.03,.22,scale=92)
slate=mat('Blue leather','45657e',.48)
mirror=mat('Silvered glass','ababaa',.093,.89)
def limits(key):
    x,y,w,d=plan['fixtures'][key]
    return x/100,(x+w)/100,-(y+d)/100,-y/100
def wardrobe(g,key,n,m,r=0,niche=False,louvres=False):
    # Front faces west before rotation. The fit target includes the pull depth.
    group(g)
    for j in range(n):
        y=j*.46
        for lo,hi in [(.075,1.82),(1.831,2.484)]:
            if niche and j==0 and lo<.1:
                span('Niche back',.528,.552,y,y+.46,lo,hi,kedge)
                for v in [y,y+.436]:span('Gable',.025,.56,v,v+.023,lo,hi,m)
                for z in [.074,.762,1.116,1.46,1.814]:
                    span('Niche shelf',-.004,.555,y,y+.46,z,z+.023,m,.003)
                span('Low door',-.004,.029,y+.005,y+.455,.08,.735,m,.003)
                continue
            span('Carcass',.032,.55,y,y+.46,lo-.004,hi+.005,kedge if m!=shoe else shoe)
            span('Leaf',.0,.033,y+.004,y+.456,lo,hi,m,.005)
            pull=.047 if j%2 or j==n-1 else .413
            if niche:pull=.413 if j%2==0 else .047
            handle(-.001,y+pull,1.008 if lo<1 else lo+.132,False,.139)
            if louvres and lo<1:
                for z0,z1 in [(.176,.641),(.815,1.64)]:
                    span('Louvre inset',-.009,.00,y+.085,y+.375,z0,z1,graph,.003)
                    for z in np.arange(z0+.024,z1,.052):
                        box('Vent',(-.015,y+.23,z),(.021,.285,.048),m,.003,(0,-.22,0))
    for z,h in [(.04,.08),(2.5,.04)]:
        span('Scribe trim',-.01,.55,0,.46*n,z-h/2,z+h/2,m,.003)
    if r:
        for o in objects[g]:
            o.data.transform(Matrix.Rotation(r,4,'Z')@o.matrix_basis)
            o.matrix_basis=Matrix.Identity(4)
    fit_group(g,key)
    group('Cut')
    span('Cabinet top',*limits(key),1.089,1.103,m,.003)
wardrobe('Closet','closet2',4,dove)
wardrobe('Twin closet','closet3',4,oat,niche=True)
wardrobe('Main closet','closetMain',5,maple,R)
wardrobe('Entry storage','entryCab',5,shoe,R)
wardrobe('Shoe cabinet','shoes',2,shoe,pi,louvres=True)
group('Decor')
for z in [1.36,1.73]:span('Wall cubby',3.033,3.266,-1.46,-.798,z,z+.032,shoe,.004)
for y in [-1.46,-.835]:span('Shelf end',3.033,3.265,y,y+.03,1.36,1.76,shoe,.004)
span('Shelf back',3.033,3.05,-1.455,-.812,1.36,1.76,shoe)
# Landing screen and sliding panel. The public corridor lies beyond it.
group('Grilles')
def grille(a,b,axis,turn=False,offset=0):
    def p(t,z):return (t,axis+offset,z) if turn else (axis+offset,t,z)
    def bar(t,z,w,h,d=.022):box('Security grille',p(t,z),(w,d,h) if turn else (d,w,h),whiteMetal,.002)
    for z in [.018,.47,.887,1.021,1.555,2.087]:
        bar((a+b)/2,z,b-a,.026 if z in [.018,2.087] else .017)
    n=max(4,round((b-a)/.114))
    for i in range(n+1):
        t=a+i*(b-a)/n;w=.039 if i in (0,n) else .016
        for z,h in [(.45,.87),(1.549,1.053)]:bar(t,z,w,h)
        if i<n:
            wire('Circular scroll',[p(t+(b-a)/n*(.5+.478*cos(q)),.956+.060*sin(q)) for q in np.linspace(0,tau,19)],.005,whiteMetal,5)
    if not offset:
        group('Cut')
        bar((a+b)/2,cut,b-a,.014,.035)
        group('Grilles')
grille(-T,-landingEnd,gateX)
grille(gap-landingEnd,-landingStart,gateX)
grille(gap-landingEnd,2*gap-landingEnd,gateX,False,-.047)
grille(W+.10,gateX,-T,True)
for z in [2.113,H-.02]:
    box('Grille runner',(gateX,-(T+landingStart)/2,z),(.071,T-landingStart,.042),whiteMetal,.003)
    box('Grille top',((gateX+W+.1)/2,-T,z),(gateX-W-.1,.055,.037),whiteMetal,.002)
for x in np.arange(W+.139,gateX,.117):box('Fanlight',(x,-T,2.311),(.016,.022,.392),whiteMetal,.002)
for y in np.arange(-T,-landingStart,.117):box('Fanlight',(gateX,y,2.311),(.023,.016,.392),whiteMetal,.002)
group('Ceiling')
span('Landing soffit',W+.1,gateX,-T,KE-.05,H,H+.11,ceil)
box('Tube light',(4.22,-.84,H-.039),(.087,1.19,.066),whiteMetal,.006)
rod('Fluorescent tube',(4.22,-1.42,H-.073),(4.22,-.26,H-.073),.021,led)
group('Sky')
span('Return wall',W+.048,W+.101,-5.9,-T,-.2,H,wall)
span('Passage return',W+.1,gateX,-5.9,-T,-.16,-.013,wet)
span('Return soffit',W+.1,gateX,-5.9,-T,H,H+.11,ceil)
span('Hallway wall',W+.1,gateX+1.66,-5.96,-5.9,-.16,H,wall)
span('Corridor wall',gateX+1.65,gateX+1.71,-5.9,1.95,-.2,H+.12,wall)
span('Common hallway',gateX,gateX+1.65,-5.9,1.95,-.096,-.013,wet)
span('Corridor ceiling',gateX,gateX+1.65,-5.9,1.95,H,H+.06,ceil)
group('Light')
light('Landing fluorescent',(4.055,-1.154,2.38),96,1.11,'fff9ef')
light('Common corridor',(6.226,-2,2.29),88,1.42,'f9f6ff')
# Bedroom 3. The writing surface runs from the ivory niche towards the left bed.
group('Writing desk')
x0,x1,y0,y1=limits('desk3')
span('Writing surface',x0,x1,y0,y1,.727,.771,kblack,.008)
span('Gable',x0,x0+.035,y0,y1-.01,.005,.727,oat,.005)
for x in [x0+.25*(x1-x0),x0+.75*(x1-x0)]:
    box('Drawer',(x,(y0+y1)/2,.668),((x1-x0)/2-.007,y1-y0-.042,.119),oat,.004)
    rod('Pull',(x-.065,y1-.008,.662),(x+.065,y1-.008,.662),.008,chrome)
fit_group('Writing desk','desk3')
group('Centre table')
span('Top',-4.72,-4.21,4.19,5.02,.723,.764,kblack,.006)
for y in [4.19,4.988]:span('Side',-4.72,-4.23,y,y+.032,.015,.724,oat,.005)
for y in [4.20,4.61]:
    box('Drawer',(-4.473,y+.199,.661),(.476,.397,.121),oat,.006)
    rod('Pull',(-4.212,y+.137,.662),(-4.212,y+.26,.662),.008,chrome)
fit_group('Centre table','centreDesk')
group('Decor')
for label in ['twin','second']:
    y=-specs[label][5][1]/100
    box('Small shelf',(-B3+.13,y,1.036),(.24,.48,.038),oat,.009)
    box('Shelf bracket',(-B3+.07,y,.968),(.099,.071,.113),oat,.005)
# Bedroom 2. The curved writing desk faces the single bed across the room.
group('Study')
rr('Curved desk',(-2.305,.384,.76),2.23,.544,.047,.203,dove,10,.006)
for z in [.07,.292,.505]:
    rr('Open shelf',(-1.468,.384,z),.524,.533,.034,.192,dove,10,.004)
for x in [-3.316,-1.732]:box('Pedestal side',(x,.384,.386),(.032,.489,.708),dove,.004)
span('Rear apron',-3.325,-1.335,.142,.172,.262,.734,dove,.003)
fit_group('Study','desk2')
group('Decor')
for z in [.90,1.196,1.486]:
    span('Corner shelf',-B2+.012,-B2+.30,M-.354,M-.074,z,z+.026,dove,.003)
for y in [M-.354,M-.096]:span('Shelf gable',-B2+.015,-B2+.297,y,y+.022,.909,1.507,dove,.004)
box('Wall plate',(-2.226,M-.082,1.725),(.084,.061,.135),blk,.005)
cyl('Bedside sconce',(-2.226,M-.144,1.728),.061,.228,blk,24,b=.005)
# Master fitted surround. The movable bed sits within the two nightstands.
group('Headwall')
span('Timber headwall',*limits('headwall'),.011,H,maple,.008)
span('Quilted panel',-3.866,-2.214,6.272,6.298,.344,2.192,ivory,.009)
for j in range(6):
    for i in range(5):
        xx,zz=-3.694+i*.327,.513+j*.301
        for scale in [.094,.142]:
            wire('Diamond piping',[(xx+dx*scale,6.303,zz+dz*scale) for dx,dz in [(-1,0),(0,1),(1,0),(0,-1),(-1,0)]],.0038,white,5)
for x in [-3.894,-2.186]:
    box('Panel frame',(x,6.294,1.315),(.07,.061,2.178),edgewood,.012)
for x in [-4.124,-1.956]:
    for xx in [x-.179,x+.179]:box('Stile',(xx,6.289,1.446),(.021,.025,1.819),edgewood,.004)
    for z in [.551,2.355]:box('Rail',(x,6.289,z),(.365,.025,.019),edgewood,.004)
    box('Light base',(x,6.311,1.418),(.097,.065,.086),blk,.005)
    cyl('Reading sconce',(x,6.384,1.425),.057,.269,blk,28,b=.004)
    for z in [1.29,1.561]:cyl('Reflector',(x,6.384,z),.048,.004,led)
def arch(n,half,low,high,rise,dep,thick,m):
    v=[];fs=[]
    for j in range(33):
        u=j/16-1;x=-3.04+u*half;z=high+rise*(1-u*u)
        v.extend([(x,dep,low),(x,dep,z),(x,dep+thick,z),(x,dep+thick,low)])
        if j>0:
            k=(j-1)*4
            for i in range(4):
                a=k+i;b=k+(i+1)%4;fs.append([a,b,b+4,a+4])
    fs.extend([[0,1,2,3],[131,130,129,128]])
    mesh(n,v,fs,m,bevel=.008)
arch('Crowned pelmet',.902,2.144,2.231,.161,6.29,.067,maple)
arch('Arch trim',.814,.334,.714,.265,6.295,.036,edgewood)
arch('Padded headrest',.794,.364,.687,.248,6.33,.088,sand)
for key in ['drawerA','drawerB']:
    x0,x1,v0,v1=limits(key)
    span('Fitted nightstand',x0,x1,v0,v1,0,.523,maple,.006)
    span('Cap',x0,x1,v0,v1,.523,.548,edgewood,.006)
    for z in [.167,.394]:
        box('Drawer',((x0+x1)/2,v1+.003,z),(.491,.018,.216),maple,.005)
        ball('Knob',((x0+x1)/2,v1+.024,z),.015,chrome)
group('Decor')
box('Dressing frame',(-1.401,6.208,1.338),(.49,.046,.802),maple,.016)
box('Glass',(-1.401,6.236,1.324),(.418,.014,.712),mirror,.009)
# Pipe return at the laundry window
wire('Drain pipe',[(5.308,4.318,2.517),(5.308,4.318,2.211),(5.232,4.318,2.152),(5.052,4.318,2.152),(4.993,4.318,2.23),(4.993,4.318,2.517)],.032,white)

# Separate shower room and bath. Recessed lights, fans and heaters are fixed.
flax=mat('Bone china','f0ddc1',.264,.016)
pearl=mat('Pale rose ceramic','e4d6cc',.37,0,.19,scale=5)
smoke=pane('Frosted glass','a59a99',.7)
pipe=mat('Copper pipe','574337',.49,.55)
heater=mat('Cream shower heater','d6b785',.39)
def washroom(main):
    group('Bathrooms')
    tile=pearl if main else splash
    ya,yb=(J+.05,EN) if main else (L+.10,J-.05)
    za=.251
    for y,sg in [(ya,1),(yb,-1)]:
        span('Joint bed',0,F,y,y+.006*sg,0,H,grout)
        for zi in range(10):
            for xi in range(7):
                box('Square wall tile',((xi+.5)*F/7,y+sg*.01,.126+zi*za),(F/7-.002,.012,.249),tile,.001)
    for y0 in np.arange(ya,yb-.004,.223):
        for z0 in np.arange(.001,1.65,.237):
            span('Window wall ceramic',F-.013,F,y0,min(y0+.221,yb),z0,z0+.235,tile,.001)
    x0,x1,y0,y1=limits('mainWC' if main else 'commonWC')
    x=(x0+x1)/2
    wallY,sg=(y0,1) if main else (y1,-1)
    cy=wallY+sg*.441
    box('Cistern',(x,wallY+.1*sg,.608),(.396,.182,.432),flax,.035)
    box('Lid',(x,wallY+.1*sg,.827),(.41,.199,.041),flax,.016)
    cyl('Flush control',(x,wallY+.10*sg,.854),.026,.019,chrome)
    puff('Trap',(x,wallY+sg*.349,.182),(.254,.478,.376),flax,.648,.552)
    puff('Pan',(x,cy,.318),(.393,.493,.197),flax,.849,.632)
    puff('Seat',(x,cy,.432),(.397,.484,.049),kfront,.8,.497)
    wire('Hose',[(x+.17,wallY+.10*sg,.651),(x+.25,wallY+.13*sg,.286),(x+.29,wallY+.26*sg,.232),(x+.31,wallY+.124*sg,.462)],.009,metal)
    a,b,u,v=limits('basin' if main else 'vanity')
    mid=(a+b)*.5;yy=(u+v)*.5+.021
    if main:
        cyl('Pedestal',(mid,yy,.396),.1,.792,flax,26)
        puff('Pedestal basin',(mid,yy,.749),(.612,.433,.191),flax,.52,.74)
    else:
        span('Vanity cupboard',a,b,u,v-.03,.02,.768,shoe,.009)
        for x0 in [a,a+.483]:
            span('Door',x0+.006,x0+.476,v-.03,v,.037,.762,walnut,.006)
        for i in range(4):
            for j in range(2):
                span('Tiled vanity',a+.24*i,a+.24*i+.238,u+.235*j,u+.235*j+.233,.765,.814,splash,.001)
    puff('Basin rim',(mid,yy,.823),(.549,.373,.056),flax,.76,.48)
    puff('Bowl',(mid,yy+.003,.844),(.472,.296,.023),ceramic,.92,.44)
    cyl('Drain',(mid,yy,.857),.022,.005,metal)
    wire('Mixer',[(mid,yy-.193,.833),(mid,yy-.193,.927),(mid,yy-.162,.951),(mid,yy-.086,.949),(mid,yy-.068,.919)],.013,chrome)
    box('Mirror',(mid,ya+.04,1.398),(.672,.041,.86),mirror,.02)
    box('Tube fixture',(mid,ya+.052,2.083),(.74,.072,.061),whiteMetal,.006)
    rod('Mirror light',(mid-.353,ya+.091,2.084),(mid+.353,ya+.091,2.084),.021,led)
    w=plan['openings'][6 if main else 5];a,b=-(w[1]+w[2])*.01,-w[1]*.01
    box('Privacy glass',(F+.008,(a+b)/2,1.946),(.011,b-a,.551),smoke)
    for y in [a,(a+b)/2,b]:
        box('Vent stile',(F-.019,y,1.945),(.047,.028,.576),blk,.001)
    for z in [1.66,2.228]:box('Vent frame',(F-.022,(a+b)/2,z),(.034,b-a,.026),blk,.001)
    y0=a+.158
    box('Fan casing',(F-.045,y0,1.823),(.093,.287,.29),oat,.012)
    cyl('Vent',(F-.094,y0,1.824),.123,.017,graph,28,(0,R,0))
    for i in range(5):
        q=i*tau/5
        puff('Extractor blade',(F-.111,y0+.074*cos(q),1.824+.074*sin(q)),(.016,.086,.056),kfront,.82,.62,(q+.25,0,0),16,8)
    cyl('Fan motor',(F-.121,y0,1.824),.048,.039,oat,24,(0,R,0),.004)
    rod('Rail',(F-.074,a,1.441),(F-.074,b,1.441),.012,chrome)
    for y in [a,b]:rod('Bracket',(F-.074,y,1.441),(F-.016,y,1.441),.018,chrome)
    if main:
        x0,x1,y0,y1=limits('tub')
        cx,cy=(x0+x1)/2,(y0+y1)/2
        # A rounded rim with a sloping inner waste well.
        profiles=[(.74,.294,0),(.764,.319,.442),(.773,.323,.478),(.762,.314,.50),(.698,.264,.50),(.683,.25,.482),(.552,.209,.116),(.518,.199,.103)]
        pts=[(cx+rx*sp(cos(q),.389),cy+ry*sp(sin(q),.414),z) for rx,ry,z in profiles for q in np.arange(64)*tau/64]
        grid('Enamel bathtub',pts,len(profiles),64,flax,end=True)
        cyl('Waste',(1.293,cy,.109),.027,.009,metal,28)
        cyl('Hot water tank',(.815,yb-.259,2.194),.211,1.015,kfront,40,(0,R,0),.022)
        for xx in [.354,1.275]:
            cyl('Tank collar',(xx,yb-.259,2.194),.216,.021,metal,36,(0,R,0))
        for dx in [0,.138]:
            wire('Copper line',[(1.239,yb-.259+dx*.4,2.123-dx),(1.467,yb-.259+dx*.4,2.123-dx),(1.583,yb-.259+dx*.4,2.123-dx),(1.583,yb-.259+dx*.4,.606),(1.537,yb-.259+dx*.4,.586),(1.537,yb-.262,.573)],.012,pipe)
        y=yb-.317
        rod('Mixer',(1.536,y-.111,.573),(1.536,y+.111,.573),.029,chrome)
        rod('Spout',(1.535,y,.573),(1.367,y,.569),.019,chrome)
        wire('Hose',[(1.513,y,.572),(1.403,y-.05,.454),(1.425,y-.105,.409),(1.472,y-.133,.554),(1.524,y-.064,1.39)],.011,metal)
        rod('Shower handle',(1.524,y-.064,1.373),(1.454,y-.07,1.591),.019,chrome)
        rod('Shower head',(1.454,y-.07,1.59),(1.424,y-.07,1.57),.062,chrome)
    else:
        box('Instant heater',(.306,ya+.083,1.65),(.252,.124,.399),heater,.038)
        box('Black fascia',(.306,ya+.152,1.652),(.097,.019,.363),blk,.009)
        for z in [1.539,1.635]:cyl('Control',(.305,ya+.177,z),.025,.028,heater,20,(R,0,0))
        rod('Riser',(.543,ya+.086,.91),(.543,ya+.086,1.88),.011,chrome)
        wire('Handshower hose',[(.278,ya+.11,1.461),(.249,ya+.106,.925),(.346,ya+.163,.765),(.483,ya+.206,.783),(.548,ya+.18,.853),(.55,ya+.115,1.471)],.011,metal)
        rod('Handset',(.55,ya+.115,1.447),(.551,ya+.174,1.682),.019,chrome)
        rod('Hand shower',(.551,ya+.174,1.68),(.551,ya+.204,1.666),.058,chrome)
        wire('Soil pipe',[(.11,ya+.168,H),(.11,ya+.168,2.29),(.17,ya+.168,2.235),(.26,ya+.168,2.232),(.326,ya+.168,2.32),(.326,ya+.168,2.419),(1.629,ya+.168,2.419)],.038,white)
        box('Floor drain',(.257,ya+.317,-.003),(.103,.103,.008),metal)
        cyl('Grate',(.257,ya+.317,.002),.036,.004,graph)
washroom(False)
washroom(True)
