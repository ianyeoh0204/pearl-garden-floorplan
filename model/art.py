# Non-photographic substitutes for the art and skyline. No site images are used.
group('Decor')
night=mat('Indigo print','1c3048')
dusk=mat('Dusk','506883')
lightblue=mat('Afternoon','9abec5')
turmeric=mat('Marigold','f1b546')
terra=mat('Brick','bf5d41')
leaf=mat('Viridian','3e7764')
ochre=mat('Ochre','ca8a41')
ivory=mat('Mat board','faf3df')
def canal():
    # Two receding rows of warm facades and their reflections.
    box('Gallery canvas',(.021,1.695,1.485),(.042,1.93,1.23),graph,.004)
    def plane(x,y,z,w,h,material):
        quad('Print',[(x,1.695+y+q*w,1.485+z+r*h) for q,r in [(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)]],material)
    plane(.043,0,0,1.91,1.21,night)
    plane(.044,0,.32,1.91,.55,dusk)
    plane(.045,0,.16,1.91,.27,lightblue)
    plane(.046,0,.07,1.91,.11,ivory)
    palette=[terra,ochre,dusk,turmeric,night,terra,ivory]
    for s in [-1,1]:
        for i in range(7):
            a=.04+i**1.8*.027
            b=min(.946,.04+(i+1)**1.8*.027)
            if b<=a: continue
            mid=s*(a+b)*.5
            w=b-a
            top=.09+b*random.uniform(.24,.46)
            toe=-.015-b*.158
            ma=palette[(i+3*s)%len(palette)]
            plane(.047,mid,(top+toe)*.5,w,top-toe,ma)
            plane(.048,mid,top,w,.019,night)
            for j in [-.245,.245]:
                for k in [.26,.68]:plane(.048,mid+j*w,toe+k*(top-toe),w*.205,w*.24,ivory if j<0 else night)
            for j in range(8):
                plane(.047+j*.0008,mid+random.uniform(-.1,.1)*w,toe-.04*j-.017,w*random.uniform(.3,1.1),.023,ma if j%3 else dusk)
    for k in range(22):
        plane(.058,random.uniform(-.14,.14),-.023-.025*k,random.uniform(.04,.16),.008,random.choice([ivory,dusk,ochre]))
canal()
def botanical(center,w,h,axis,seed):
    n=Vector((0,-1,0)) if axis=='y' else Vector((-1,0,0))
    u=Vector((1,0,0)) if axis=='y' else Vector((0,-1,0))
    v=Vector((0,0,1))
    def pos(x,z,t):return tuple(Vector(center)+x*w*u+z*h*v+t*n)
    def card(t,w1,h1,ma):
        box('Framed print',pos(0,0,t),(w1,.022,h1) if axis=='y' else (.022,w1,h1),ma,.002)
    card(.014,w,h,blk)
    card(.018,w-.026,h-.026,ivory)
    def oval(x,z,r1,r2,ang,ma,t):
        pts=[(r1*cos(a),r2*sin(a)) for a in np.linspace(0,tau,23)[:-1]]
        quad('Silhouette',[pos(x+cos(ang)*a-sin(ang)*b,z+sin(ang)*a+cos(ang)*b,t) for a,b in pts],ma)
    oval(.12,.113,.182,.15,0,turmeric if seed%2 else terra,.031)
    for j in range(5):
        s=1 if j%2 else -1
        oval(-.056+s*.092,-.19+j*.102,.149,.044,s*.51,[leaf,olive,teal,dusk,ochre][(seed+j)%5],.033+j*.001)
olive=mat('Olive ink','869777')
for j,(x,z) in enumerate([(-1.46,1.692),(-.95,1.771)]):
    botanical((x,-.006,z),.405,.472,'y',j)
for j,(y,z,w,h) in enumerate([(.822,1.54,.276,.35),(.415,1.879,.28,.32),(-.01,1.84,.27,.31),(.84,1.18,.16,.21),(.42,1.28,.27,.334),(-.01,1.367,.36,.486)]):
    botanical((W-.005,y,z),w,h,'x',j+2)
# Stylised distant landscape beyond the balcony.
group('Sky')
haze=mat('Sky wash','c1dfe8',power=.54)
hill=[mat('Hill '+str(i),h,power=.15) for i,h in enumerate(['a3bfc6','83a8a1','5b8978'])]
cloud=mat('Porcelain tower','e5e7df',power=.38)
windowgrey=mat('Distant shadow','71888f',power=.12)
def far(y,z,w,h,ma,x):
    o=quad('Distant view',[(x,y+u*w,z+v*h) for u,v in [(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)]],ma)
    o.visible_shadow=False
far(0,3,53,42,haze,-19)
for j in range(3):
    for i in range(72):
        def point(k):
            y=k*.68-24
            return (-18+j*.42,y,1.24-j*.854+1.22*sin(y*.36+j)+.23*cos(y*1.13)+.096*cos(y*4))
        a,b=point(i),point(i+1)
        quad('Tree line',[a,b,(b[0],b[1],-12),(a[0],a[1],-12)],hill[j])
for j,(y,z,w) in enumerate([(-10,1.06,2.4),(-6.3,-.35,2.69),(-3.86,3.06,2.01),(3.06,1.9,2.47),(6.35,2.49,2.27),(9.7,.85,2.19)]):
    far(y,z-4,w,8,cloud,-13)
    far(y,z-.146,w+.14,.091,windowgrey,-12.96)
    for k in range(13):
        for s in [-1,1]:
            far(y+s*w*.22,z-.44-.52*k,.271*w,.277,windowgrey,-12.92)
            far(y+s*w*.22,z-.51-.52*k,.292*w,.093,cloud,-12.88)
