# relaxed black sofa with welt seams, buttons, piped arms and dark feet
def sofa(small):
    sw,depth=(1.56,.775) if small else (1.773,.805)
    m=coffee if small else leath
    for x in [-1,1]:
        for y in [-1,1]:box('Foot',(x*(sw/2-.107),y*.292,.058),(.067,.066,.117),walnut,.009)
    puff('Apron',(0,0,.219),(sw-.03,depth-.033,.302),sand if small else m,.147,.155,N=40)
    puff('Seat',(0,-.088,.373),(sw-.238,depth-.173,.174),sand if small else m,.193,.32,N=40)
    puff('Back',(0,.285,.606),(sw-.139,.212,.613),m,.229,.225,(-.182,0,0),N=44,M=26)
    puff('Rear panel',(0,.333,.412),(sw-.05,.109,.627),m,.13,.2,(-.079,0,0))
    for sign in [-1,1]:
        x=sign*(sw*.5-.074)
        puff('Arm',(x,0,.365),(.153,depth,.523),m,.216,.207,(.019,0,0),N=32,M=20)
        if small:
            box('Apron insert',(sign*(sw/2+.001),0,.298),(.012,.702,.32),sand,.006)
        wire('Arm piping',[(x+sign*.053,y,.614+.015*y-.032*(abs(y)/.383)**14) for y in np.linspace(-.38,.38,30)],.0037,m)
    if not small:
        for x in np.linspace(-.593,.593,6):
            ball('Tuft button',(x,.195,.729),(.03,.022,.031),kedge,12)
    wire('Welt',[(x,-.390 if not small else -.375,.406-.011*(abs(x)/(.5*sw-.18))**8) for x in np.linspace(-sw/2+.16,sw/2-.16,21)],.0039,m)
piece('sofa');sofa(False)
piece('love');sofa(True)
# Dining table and chairs. Six independent chairs can be moved or set aside.
piece('table')
rr('Smoked glass top',(0,0,.753),.85,1.43,.031,.27,darkglass,11,.005)
rr('Apron',(0,0,.719),.804,1.375,.045,.243,blk,7,.004)
for side in [-1,1]:
    y=.401*side
    cyl('Trestle',(0,y,.423),.043,.57,blk)
    for sg in [-1,1]:
        wire('Runner',[(0,y,.167),(.19*sg,y,.167),(.253*sg,y,.157),(.29*sg,y,.131),(.308*sg,y,.077),(.308*sg,y,.014)],.027,blk,12)
        rod('Leg',(0,y,.604),(.29*sg,y,.705),.017,blk)
rod('Stretcher',(0,-.415,.214),(0,.415,.214),.022,blk)
def chair():
    # bent polypropylene shell
    coords=[(-.217,.455,.195),(-.229,.442,.203),(-.2,.429,.214),(-.141,.423,.221),(-.01,.414,.227),(.108,.422,.216),(.163,.441,.212),(.187,.482,.205),(.191,.563,.193),(.21,.675,.187),(.245,.765,.179),(.258,.797,.168),(.262,.82,.139),(.263,.837,.082),(.263,.839,.017)]
    v=[];N=15
    for y,z,r in coords:
        for t in np.linspace(-1,1,N):
            f=(z-.415)/.435
            v.append((r*t,y-.072*t*t*f,(z+.036*t*t*(1-f))))
    o=grid('Seat shell',v,len(coords),N,graph,cyclic=False)
    sm=o.modifiers.new('Smooth','SUBSURF');sm.levels=1;sm.render_levels=2
    so=o.modifiers.new('Gauge','SOLIDIFY');so.thickness=.012
    for sx in [-1,1]:
        for sy in [-1,1]:
            a=(.203*sx,.196*sy,.018);b=(.112*sx,.11*sy,.425)
            rod('Beech leg',a,b,.012,oak,12,.019);ball('Foot',(a[0],a[1],.012),.013,blk,8)
            rod('Frame',(.182*sx,.17*sy,.125),(-.107*sx,.111*sy,.4),.005,blk,8)
            rod('Cross brace',(.182*sx,.17*sy,.125),(.108*sx,-.11*sy,.4),.005,blk,8)
for j in range(6):
    # local forward faces -y. On the left side face +x.
    piece('chair'+str(j+1))
    chair()
# proposed soft furnishings
rust=mat('Washed terracotta','ab593f',.89,0,.59,scale=235)
cream=mat('Ecru cotton','f3e8d3',.86,0,.61,scale=286)
sage=mat('Lichen','79917b',.85,0,.62,scale=190)
woven=mat('Loop pile','c4ac8a',.99,0,.83,scale=505)
stripe=mat('Sisal border','8e7457',.94,0,.76,scale=264)
pot=mat('Speckled stoneware','b39675',.59,0,.53,scale=125)
book=mat('Moss','455e53',.66)
clay=mat('Burnt sienna','93452c',.64)
foliage=[mat('Green '+str(j),s,.48,0,.64,scale=13) for j,s in enumerate(['28462e','355336','5d783d','637738','334e27','688552'])]
def bowl(x,y,z,rad,m):
    return lathe('Bowl',(x,y,z),[(.34*rad,0),(.39*rad,.012),(.764*rad,.24*rad),(rad,.40*rad),(rad,.428*rad),(.96*rad,.441*rad),(.731*rad,rad*.27),(.36*rad,.109*rad),(.05*rad,.108*rad)],m,38)
def vase(x,y,z,h,m):
    return lathe('Vase',(x,y,z),[(a*h,b*h) for a,b in [(.245,0),(.257,.047),(.35,.28),(.36,.412),(.354,.591),(.315,.697),(.235,.779),(.149,.86),(.143,.971),(.15,1),(.125,1),(.122,.875),(.147,.8)]],m,30)
def leaves(x,y,z,h,density,small=False):
    for j in range(density):
        ang=random.random()*tau;D=Vector((cos(ang),sin(ang),0));U=Vector((-sin(ang),cos(ang),0));sz=h*random.uniform(.64,1.05);b=Vector((x,y,z));dx=h*random.uniform(.08,.293)
        spine=[b+D*dx*t**1.66+Vector((0,0,sz*t)) for t in np.linspace(0,1,7)]
        wire('Stem',spine,.0035 if not small else .0018,foliage[1],6)
        def leaf(p,a,s):
            d1=Vector((cos(a),sin(a),0));u1=Vector((-sin(a),cos(a),0));v=[]
            up=random.uniform(.09,.74)
            for t in np.linspace(0,1,9):
                v0=p+s*d1*t+Vector((0,0,s*(up*t-.692*t*t+.203*sin(pi*t))))
                w=.222*s*(max(.001,sin(pi*t**1.257))**.8)
                for cc in [-1,0,1]:
                    v.append(tuple(v0+u1*w*cc+Vector((0,0,-abs(cc)*w*.194))))
            grid('Leaf',v,9,3,random.choice(foliage),cyclic=False)
        for r in range(3,7):
            leaf(spine[r],ang+(-1)**r*1.36+random.uniform(-.45,.46),h*random.uniform(.115,.288))
        leaf(spine[-1],ang,h*.223)
def books(x,y,z):
    for i,m in enumerate([rust,book]):
        box('Folio',(x,y,z+.014+i*.03),(.212,.152,.027),m,.003,(0,0,.126*i))
        box('Page block',(x,y,z+.014+i*.03),(.213,.151,.02),sheer,.003,(0,0,.126*i))
piece('rug')
rr('Handwoven rug',(0,0,.007),2.04,1.986,.014,.042,woven)
for y in [-.935,.935]:
    for i in range(3):box('Border',(0,y+i*.011,.0146),(2.032,.004,.0012),stripe)
    for j in range(100):
        x=-.994+j*.020
        rod('Fringe',(x,math.copysign(.976,y),.006),(x+.006,math.copysign(1.021+random.random()*.017,y),.006),.0026,woven,5)
piece('coffee')
for x,y,rot in [(-.213,.022,0),(.154,-.103,.6),(.112,.119,-.52)]:
    box('Solid oak foot',(x,y,.171),(.114,.148,.312),oak,.041,(0,0,rot))
puff('Pebble top',(0,0,.347),(.789,.614,.066),oak,.853,.205,N=48,M=12)
books(-.096,-.023,.38);bowl(.145,.035,.381,.1,ceramic)
piece('bench')
for x in [-.461,.461]:box('Trestle',(x,0,.216),(.062,.308,.41),oak,.012)
box('Shelf',(0,0,.141),(.919,.289,.026),oak,.006)
rr('Oak seat',(0,0,.434),1.116,.334,.043,.05,oak,8,.006)
puff('Seat pad',(.183,0,.477),(.665,.328,.072),sage,.19,.4)
bowl(-.342,-.021,.457,.123,ceramic)
piece('plant')
lathe('Planter',(0,0,0),[(.127,.008),(.139,.003),(.168,.035),(.196,.26),(.19,.328),(.18,.348),(.161,.35),(.16,.325)],ceramic,45)
cyl('Soil',(0,0,.319),.159,.017,walnut)
leaves(0,0,.327,1.005,12)
piece('lamp')
cyl('Lamp foot',(0,0,.024),.133,.048,bronze,28,b=.007)
cyl('Standard',(0,0,.715),.012,1.39,bronze,14)
lathe('Pleated shade',(0,0,1.304),[(.184,0),(.187,.011),(.135,.294),(.133,.3),(.127,.3),(.18,.009)],shade,45)
ball('Bulb',(0,0,1.414),.049,amber)
light('Reading lamp',(0,0,1.413),5.26,.095,'ffd39b',typ='POINT')
# optional styling tied to their host furniture
def extras(name,link):
    group(name)
    if link: roots[name]=roots[link]
extras('Sofa styling','sofa')
for x,m,an in [(-.528,cream,-.175),(-.235,rust,.18),(.532,sage,.11)]:
    z=.661 if m!=rust else .627;w=.439 if m!=rust else .375
    puff('Scatter cushion',(x,.042 if m!=rust else -.065,z),(w,.223,w),m,.417,.497,(-.228,an,an),36,24,.031)
extras('Table styling','table')
vase(.006,.097,.77,.193,ceramic);leaves(.006,.097,.949,.365,6,True)
bowl(-.04,-.203,.77,.135,oak)
for i in range(3):ball('Mandarin',(-.04+.043*cos(i*tau/3),-.205+.043*sin(i*tau/3),.827),.042,clay,18)
group('Media styling')
vase(.396,-2.971,.519,.212,ceramic);vase(.244,-2.843,.519,.132,pot)
books(-1.355,-2.951,.521)
# subtle woven pattern, edge binding and thread lines
group('rug')
binding=mat('Warm jute','b89970',.93,0,.7,scale=420)
for i in range(8):
    x=-.858+.246*i
    for j in range(7):
        y=-.754+.242*j
        for sgn in [-1,1]:
            box('Hand stitch',(x+sgn*.042,y,.0143),(.102,.004,.0006),binding,0,(0,0,sgn*.55))
group('Sofa styling')
for x,m,an in [(-.528,cream,-.175),(-.235,rust,.18),(.532,sage,.11)]:
    z=.661 if m!=rust else .627;w=.439 if m!=rust else .375
    p=Vector((x,.042 if m!=rust else -.065,z));orientation=Euler((-.228,an,an)).to_matrix()
    wire('French seam',[tuple(p+orientation@Vector((w*.5*sp(cos(a),.43),-.008,w*.5*sp(sin(a),.43)))) for a in np.linspace(0,tau,79)],.0035,m,6)
# The fitted arch stays on the wall when the main bed moves.
almond=mat('Oat boucle','bdab91',.93,0,.67,scale=182)
cotton=mat('Washed percale','f3ede0',.88,0,.41,scale=292)
moss=mat('Olive linen','7d8872',.86,0,.52,scale=204)
biscuit=mat('Sand linen','c1ac93',.84,0,.5,scale=231)
def bed(key,cover):
    piece(key)
    w,h=items[key]['size']
    box('Recessed base',(0,0,.104),(w-.17,h-.161,.203),walnut,.024)
    frame=maple if key=='mainBed' else dove if key=='single' else oat
    box('Bed frame',(0,0,.229),(w,h,.306),frame,.018)
    if key!='mainBed':
        box('Head end',(0,-h/2+.042,.498),(w,.084,.954),frame,.016)
        puff('Inset',(0,-h/2+.094,.676),(w-.071,.047,.522),slate if key=='single' else ocean,.122,.158)
        for sg in [-1,1]:
            for y in [-.44,.47]:box('Storage panel',(sg*(w/2-.003),y,.207),(.016,.881,.214),frame,.006)
    puff('Mattress',(0,.073,.461),(w-.026,h-.157,.218),cotton,.145,.319,crease=.014)
    puff('Quilt',(0,.355,.573),(w-.009,h-.721,.123),sea if key=='mainBed' else cotton,.169,.465,crease=.011)
    num=2 if w>=1.307 else 1
    for n in range(num):
        xx=(w-.07)/num*(n+.5-num/2)
        puff('Linen pillow',(xx,-h/2+.445,.669),((w-.109)/num,.478,.207),cotton,.44,.582,(-.218,.029,n*.043-.032),40,20,.036)
    puff('Folded cover',(0,.671,.648),(w-.003,.489,.057),cover,.114,.35,(0,0,.015),38,16,.012)
    for t in [.497,.528,.583]:box('Woven edge',(0,t,.676),(w-.06,.011,.0023),cotton,.001,(0,0,.015))
    puff('Cushion',(-.03,-.341,.759),(min(.711,w*.78),.216,.36),cover,.367,.58,(-.305,0,.04),30,18,.024)
sea=mat('Bay blue linen','6187a7',.85,0,.38,scale=205)
bed('mainBed',sea)
bed('twin',ocean)
bed('second',ocean)
bed('single',biscuit)
piece('side')
box('Oak table',(0,0,.286),(.397,.4,.541),oak,.022)
for z in [.172,.411]:box('Drawer',(.196,0,z),(.018,.379,.221),oak,.01);handle(.211,.0,z,True,.081)
cyl('Reading lamp',(0,0,.582),.098,.036,bronze,28,b=.006)
rod('Stem',(0,0,.618),(0,0,.928),.013,bronze)
lathe('Linen shade',(0,0,.928),[(.146,-.122),(.103,.074),(.099,.073),(.142,-.122)],shade,38)

assert set(specs)==set(items)
for key,asset in items.items():
    w,d=asset['size']
    fit_group(key,[-50*w,-50*d,100*w,100*d])

# In plan coordinates the headboard sits on the negative-y edge.
for key in ('mainBed','twin','single','second','bench'):
    for ob in objects[key]:
        if ob.type=='MESH': ob.data.transform(Matrix.Rotation(pi,4,'Z'))
