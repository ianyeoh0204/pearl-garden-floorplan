"""Wall centres follow draw.js, including its half-width end caps."""
group('Floor')
tint=mat('Satin sage ceramic','c4d0ca',.36)
skirt=mat('Floor edge','b1a798',.58)
def tiled(n,x0,x1,y0,y1,p,materials,z=0,org=None):
    ox,oy=org or (x0,y0)
    def cuts(a,b,o):
        return [a]+[i*p+o for i in range(math.floor((a-o)/p),math.ceil((b-o)/p)) if a+.006<i*p+o<b-.006]+[b]
    xs,ys=cuts(x0,x1,ox),cuts(y0,y1,oy)
    span(n+' subfloor',x0,x1,y0,y1,-.165,z-.014,skirt)
    span(n+' joints',x0,x1,y0,y1,z-.014,z-.006,grout)
    for x,u in zip(xs,xs[1:]):
        for y,v in zip(ys,ys[1:]):
            tile=random.choice(materials) if isinstance(materials,list) else materials
            span(n,x+.0016,u-.0016,y+.0016,v-.0016,z-.007,z,tile)
# Keep the hall grout aligned across the teal return.
for limits in [(-B,W,-T,0),(0,W,0,L),(-B3,0,0,P),(-B2,0,P,N)]:
    tiled('Porcelain',*limits,pitch,tiles,org=(.52*pitch,.1*pitch))
tiled('Kitchen tile',W,E,KE,L,.34,wet,org=(W+.05,KE))
tiled('Shared bathroom',0,F,L,J,.20,mat('Grey mosaic','a3a29b',.52),-.009)
tiled('En suite',0,F,J,EN,.25,mat('Sandstone mosaic','c19f7f',.61,0,.25,scale=8),-.009)
tiled('Entry tile',W+.10,gateX,-T,KE-.05,.20,mat('Landing ceramic','c3b39f',.61),-.013,(W+.1,-landingStart))
tiled('Balcony',-B-A,-B,-T,0,.20,wet,-.047,(-B,0))
# Rocker trim and secure threshold at the only confirmed opening.
span('Entry threshold',W,W+.105,-D,DL+SL-D,-.15,.014,ash,.002)
section=mat('Section line','234d4b',.8)
faint=mat('Estimated partition','789592',.75)
sash=mat('Window line','c5dedc',.47)
cut=.955
def partition(x0,x1,y0,y1,cap=section,sill=None,head=None):
    group('Walls')
    # Small offsets at intersections keep the rendered joints clean.
    jitter=.0001*(1+len(objects['Walls'])%23)
    if sill is None:
        span('Plaster',x0+jitter*.15,x1-jitter*.15,y0+jitter*.15,y1-jitter*.15,-.164,H,wall)
    else:
        if sill>0:span('Sill wall',x0,x1,y0,y1,-.164,sill,wall)
        span('Head',x0,x1,y0,y1,head,H,wall)
    if sill is None or sill>0:
        group('Cut')
        span('Section cap',x0-.001,x1+.001,y0-.001,y1+.001,cut-.012,cut+jitter,sash if sill else cap)
        if sill:
            if x1-x0<y1-y0:span('Sash line',(x0+x1)*.5-.012,(x0+x1)*.5+.012,y0,y1,cut,cut+.004,gate)
            else:span('Sash line',x0,x1,(y0+y1)*.5-.012,(y0+y1)*.5+.012,cut,cut+.004,gate)
        group('Plinth')
        span('Stone skirting',x0-.009-jitter,x1+.009+jitter,y0-.009-jitter,y1+.009+jitter,-.009,.082+jitter,base,.001)

windows=[]
for j,(x,y,n,r,count,d) in enumerate(plan['openings'][:-1]):
    # Store the fixed axis, minimum and maximum along the wall, and heights.
    side=r==90
    ax,lo,hi=(x/100,-(y+n)/100,-y/100) if side else (-y/100,x/100,(x+n)/100)
    sill,head=[(1.215,2.36),(1.14,2.34),(.98,2.26),(.98,2.26),(.98,2.26),(1.66,2.23),(1.66,2.23)][j]
    windows.append((side,ax,lo,hi,sill,head,count))
for (x0,y0,x1,y1,th,confidence) in plan['walls']:
    side=x0==x1
    ax,lo,hi=(x0/100,min(-y0,-y1)/100,max(-y0,-y1)/100) if side else (-y0/100,min(x0,x1)/100,max(x0,x1)/100)
    half=th/200
    lo,hi=lo-half,hi+half
    ends=[(lo,hi)]
    def run(start,end):
        return (ax-half,ax+half,start,end) if side else (start,end,ax-half,ax+half)
    for vertical,k,a,b,sill,head,n in windows:
        if vertical!=side or abs(k-ax)>.001 or lo>=b or hi<=a:continue
        ends=[interval for u,v in ends for interval in [(u,min(v,a)),(max(b,u),v)] if interval[1]-interval[0]>.00001]
    for a,b in ends:partition(*run(a,b),section if confidence=='observed' else faint)
for side,ax,lo,hi,sill,head,n in windows:
    partition(*((ax-.05,ax+.05,lo,hi) if side else (lo,hi,ax-.05,ax+.05)),sill=sill,head=head)
    group('Glazing')
    def frame(name,t,z,width,height,depth,ma,offset=0):
        pos,size=((ax+offset,t,z),(depth,width,height)) if side else ((t,ax+offset,z),(width,depth,height))
        return box(name,pos,size,ma,min(.002,height*.15))
    mid=(lo+hi)*.5
    frame('Sill',mid,sill-.012,hi-lo+.038,.031,.182,kfront)
    for z in [sill,head,sill+.22*(head-sill),head-.19*(head-sill)]:
        frame('Sash',mid,z,hi-lo,.025,.047,blk)
    for i in range(4*n+1):
        frame('Security bar',lo+i*(hi-lo)/(4*n),(sill+head)/2,.035 if i%4==0 else .013,head-sill,.041,blk)
    group('Sky')
    # Limit the dining light panel to its own reveal beside the bathroom.
    left=F+.10 if not side and lo<2 else lo-.165
    right=hi+.165
    o=frame('Diffuse window',(left+right)/2,(sill+head)/2,right-left,head-sill+.36,.012,sky,.104 if ax>0 else -.104)
    o.visible_shadow=False
    group('Light')
    if side:
        light('Side window',(ax+(.13 if ax<0 else -.13),mid,(sill+head)/2),115 if n>=3 else 31,hi-lo,'f3f7ff',(ax+(2 if ax<0 else -2),mid,.88),head-sill)

# Doorway trim and open leaves. Their hinge and two endpoints come from the swing symbols.
foldFinish=mat('Cream folding panel','eadcc1',.42)
for j,(x,y,ex,ey,px,py,*kind) in enumerate(plan['doors']):
    x,y,ex,ey,px,py=x*.01,-y*.01,ex*.01,-ey*.01,px*.01,-py*.01
    side=x==ex
    group('Doors')
    finish=door if j>=3 else kfront
    if j==5:
        for z,h in [(1.045,2.08),(.44,.55),(1.025,.32),(1.637,.732)]:
            box('Narrow door leaf',(x,ey+SL/2,z),(.04 if h>2 else .058,SL if h>2 else SL-.123,h),door,.006)
            if h<2:box('Secondary bevel',(x,ey+SL/2,z),(.07,SL-.159,h-.042),door,.006)
        box('Side jamb',(x,ey+SL,1.065),(.144,.043,2.13),door,.005)
        group('Cut')
        box('Side leaf cap',(x,ey+SL/2,cut),(.065,SL,.009),door)
        group('Doors')
    for a,b in [(x,y),(ex,ey)]:
        box('Casing',(a,b,1.065),(.144,.043,2.13) if side else (.043,.144,2.13),finish,.005)
    width=math.hypot(ex-x,ey-y)
    for z,th,hh,ma in [(2.11,.144,.06,finish),((2.135+H)*.5,.10,H-2.135,wall)]:
        extra=SL if j==5 else 0
        box('Lintel',((x+ex)/2,(y+ey+extra)/2,z),(th,width+.045+extra,hh) if side else (width+.045,th,hh),ma,.003)
    if kind==['fold']:
        for u,v,a,b in [(x,y,px,py),(px,py,x+.03,y-.18)]:
            orient=(0,0,math.atan2(b-v,a-u))
            for z,h,d,m in [(1.044,2.07,.024,white),(.51,.905,.028,foldFinish),(1.542,.99,.028,foldFinish)]:
                box('Bifold panel',((u+a)/2,(v+b)/2,z),(math.hypot(b-v,a-u)-(0 if m==white else .055),d,h),m,.003,orient)
            group('Cut')
            box('Folded trim',((u+a)/2,(v+b)/2,cut),(math.hypot(b-v,a-u),.035,.008),white,.002,orient)
            group('Doors')
        continue
    def leaf(t,z,l,d,h,ma,offset=0):
        box('Door field',(x+(px-x)*t+(offset if not side else 0),y+(py-y)*t+(offset if side else 0),z),(l,d,h) if side else (d,l,h),ma,.004)
    leaf(.51,1.048,width-.028,.037,2.072,finish)
    for t in [.285,.736]:
        for z,h in [(.436,.581),(1.027,.315),(1.628,.667)]:
            leaf(t,z,width*.376,.053,h,finish)
            leaf(t,z,width*.308,.066,h-.064,finish)
    for sign in [-1,1]:
        a=x+.873*(px-x)
        b=y+.873*(py-y)
        dx,dy=(0,.083*sign) if side else (.083*sign,0)
        rod('Lock',(a,b,.979),(a+dx,b+dy,.979),.017,chrome)
        ball('Handle',(a+dx,b+dy,.979),.038,chrome)
    group('Cut')
    leaf(.51,cut-.002,width-.028,.052,.006,finish)

group('Walls')
span('Petrol wall',-B,-.004,-.005,.003,0,H,teal)
span('Passage header',-.10,0,P,L,2.175,H,wall)
span('Kitchen header',W,W+.1,K2,K1,2.399,H,wall)
span('Balcony header',-B-.09,-B, -T,0,2.46,H,wall)
# Metal frame, overlapping slider halves and transom.
group('Doors')
mid=(K1+K2)/2
for y in [K2+.015,mid,K1-.015]:box('Slider jamb',(W+.043,y,1.192),(.071,.046,2.398),blk,.004)
for z in [.022,2.068,2.382]:box('Slider track',(W+.05,mid,z),(.084,K1-K2,.047),blk,.005)
for y in [(K2+mid)/2,(K1+mid)/2]:box('Transom',(W+.041,y,2.222),(.008,mid-K2-.035,.263),clear)
for i in [0,1]:
    box('Sliding panel',(W+.02+.048*i,(K1+mid)/2-.042*i,1.033),(.009,K1-mid-.022,2.017),clear)
box('Leading edge',(W+.013,mid-.065,1.035),(.043,.036,2.05),blk,.004)
box('Handle',(W-.026,mid-.037,1.007),(.029,.032,.242),blk,.006)
group('Grilles')

# security grille with central leaf slid back
for y in [-T,-2.655,-1.15,-.45,0]:
    box('Balcony jamb',(-B,y,1.222),(.074,.045,2.45),gate,.004)
for z in [.025,2.11,2.45]:box('Balcony track',(-B,-T/2,z),(.117,T,.048),gate,.004)
for y in np.arange(-T+.065,0,.126):
    box('Fanlight',(-B,y,2.295),(.018,.014,.32),gate,.002)
    if not (-2.615<y<-1.15):
        box('Security bars',(-B,y,1.07),(.021,.015,2.07),gate,.002)
for a,b in [(-T,-2.655),(-1.15,0)]:
    for z in [.887,1.02]:box('Cross rail',(-B,(a+b)/2,z),(.022,b-a,.014),gate,.002)
    for y in np.arange(a+.073,b-.065,.134):
        wire('Ring', [(-B,y+.062*cos(t),.954+.061*sin(t)) for t in np.linspace(0,tau,17)],.0058,gate,6)
span('Balcony kerb',-B-A-.03,-B-A+.04,-T,0,-.055,.42,base,.005)
for z in [.43,1.055]:rod('Railing',((-B-A),-T,z),((-B-A),0,z),.028,blk,16)
for j in range(4):
    y=-T+j*T/4;space=T/4
    rod('Railing',((-B-A),y,.43),((-B-A),y,1.055),.017,blk)
    for z1,z2 in [(.43,1.05),(1.05,.43)]:rod('Balustrade',((-B-A),y,z1),((-B-A),y+space,z2),.007,blk)
    wire('Balcony loop',[((-B-A),y+.5*space+.113*cos(a),.74+.113*sin(a)) for a in np.linspace(0,tau,25)],.007,blk)
