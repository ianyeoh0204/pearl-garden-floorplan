"""Generate the apartment from the same centimetre plan as the SVG, using Blender."""
import bpy, math, sys, json, random, zlib, hashlib
from mathutils import Vector, Matrix, Euler
import numpy as np
from math import sin, cos, tau, pi, radians, sqrt
from pathlib import Path
from collections import defaultdict

folder = Path(__file__).resolve().parent
assets = folder.parent / 'assets'
source = (folder/'structure.json').read_bytes()
definition = json.loads(source)
home = definition['layout']
plan = definition['structure']
hall, wing = home['hall'], home['inferred']
specs = {record[0]:record for record in home['furniture']}
def to3(p):
    return (p[0]/100,-p[1]/100,-p[2]) if p else None
def dim(d,fields):
    return [d[k]/100 for k in fields.split()]
W,B,T,L,P,K1,K2,D,DL = dim(hall,'width extension tvToTeal tealToDining passage sliderTop sliderBottom doorHinge doorLeaf')
E,KE,A,B3,B2,C,F,M,N,EN = dim(wing,'kitchenEdge kitchenEnd balconyDepth bedroom3Edge bedroom2Edge passageEdge bathEdge mainPartition mainEnd ensuiteEnd')
SL=hall['sideLeaf']/100
J,gateX,gap,landingStart,landingEnd=dim(wing,'bathPartition gateLine gateOpening entryStart entryEnd')
H = home['lowerCeiling']/100
pitch = home['pitch']/100
random.seed(770)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.file_preview_type='NONE'
sc=bpy.context.scene
sc.name='01   |   Current'
sc.unit_settings.system='METRIC'
sc.unit_settings.length_unit='METERS'
sc.unit_settings.scale_length=1
sc['Basis']='Photo estimates. Verify bedrooms, bathrooms, openings and entry on site.'
R=math.pi/2
def rgb(css):
    return tuple((((int(css[a:a+2],16)/255+.055)/1.055)**2.4) for a in (0,2,4))
def connect(t,a,o,b,i):t.links.new(a.outputs[o],b.inputs[i])
mats={};webmats={}
def mat(name,h,rough=.55,metal=0,noise=0,power=0,emit=None,scale=3,wood=None):
    m=bpy.data.materials.new(name);m.use_nodes=True; t=m.node_tree;p=t.nodes.get('Principled BSDF')
    co=rgb(h);m.diffuse_color=(*co,1);p.inputs['Base Color'].default_value=(*co,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
    if name in ('Original petrol wall',):p.inputs['Specular IOR Level'].default_value=.115
    if power:
        p.inputs['Emission Color'].default_value=(*rgb(emit or h),1);p.inputs['Emission Strength'].default_value=power
    if noise:
        tex=t.nodes.new('ShaderNodeTexCoord');tex.location=(-990,-40);no=t.nodes.new('ShaderNodeTexNoise');no.location=(-630,70)
        no.inputs['Scale'].default_value=scale;no.inputs['Detail'].default_value=3
        if wood:
            mult=t.nodes.new('ShaderNodeVectorMath');mult.operation='MULTIPLY';mult.location=(-815,50);mult.inputs[1].default_value=wood
            connect(t,tex,'Object',mult,0);connect(t,mult,0,no,0)
        else: connect(t,tex,'Object',no,0)
        cr=t.nodes.new('ShaderNodeValToRGB');cr.location=(-358,250)
        for e,f in zip(cr.color_ramp.elements,[1-noise,1+noise]): e.color=tuple(min(1,v*f) for v in co)+(1,)
        connect(t,no,0,cr,0);connect(t,cr,0,p,'Base Color')
        if scale>45 or wood:
            bump=t.nodes.new('ShaderNodeBump');bump.location=(-235,-170);bump.inputs['Strength'].default_value=.27;bump.inputs['Distance'].default_value=.00055 if not wood else .00025
            connect(t,no,0,bump,'Height');connect(t,bump,0,p,'Normal')
            if scale>95 and metal==0: p.inputs['Sheen Weight'].default_value=.16
    mats[name]=m;webmats[name]=[h,rough,metal,1 if power else 0];return m
def pane(n,col,a):
    m=mat(n,col,.18,.23);t=m.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Alpha'].default_value=a
    webmats[n].append(a);m.diffuse_color=(*rgb(col),a);return m
wall=mat('Warm white plaster','edeae2',.81,0,.055,scale=4)
white=mat('Plaster crown','faf8f1',.65)
ceil=mat('Ceiling white','f5f4f0',.83)
teal=mat('Original petrol wall','183d43',.61,0,.13,scale=5)
grout=mat('Tile joint','938979',.78);base=mat('Skirting','a19381',.35)
tiles=[mat('Pearl porcelain '+str(i),s,.142,0,.075,scale=5) for i,s in enumerate(['c9bfaf','cac1b2','c8bfb0','c8bfb1','c7beaf'])]
wet=mat('Kitchen ceramic','ded8c9',.28,.01,.06,scale=4);splash=mat('Ivory wall tile','e5e1d8',.33,.01,.13,scale=6)
chrome=mat('Polished nickel','b2b2ac',.24,.86);metal=mat('Brushed steel','92999c',.34,.8)
blk=mat('Black powder coat','1a1a18',.37,.26);gate=mat('Balcony grille','566260',.35,.42);door=mat('Sage door','9e9f92',.37,.02,.07,scale=5)
graph=mat('Charcoal','292829',.51);bronze=mat('Soft brass','b99760',.31,.76)
linen=mat('Smoke linen','726d69',.91,0,.6,scale=285);sheer=mat('Cotton','e4dccb',.89,0,.52,scale=220)
walnut=mat('Espresso veneer','3b322d',.37,0,.54,scale=3,wood=(1,26,42));oak=mat('Oiled oak','b68757',.38,0,.48,scale=3.5,wood=(1,38,52))
sand=mat('Upholstery sand','af9c84',.84,0,.48,scale=240);leath=mat('Graphite leather','2b2628',.45,.015,.28,scale=135)
coffee=mat('Espresso leather','352727',.41,.02,.29,scale=160)
ceramic=mat('Glazed stoneware','e5dcc9',.29,0,.25,scale=65)
shade=mat('Habutai','f6e6c7',.73,power=.62,emit='ffe1a0')
amber=mat('Filament','fff8e6',.35,power=6.5,emit='ffd688');led=mat('Downlight diffuser','fffbf1',.37,power=4.0,emit='fff1d7')
ash=mat('Warm stone','a18f78',.43); glass=pane('Cabinet glass','89a695',.36);clear=pane('Smoked slider','608582',.115)
sky=mat('Service well daylight','fdf8e7',.68,power=1.7)
kfront=mat('Linen laminate','eae5da',.37)
kedge=mat('Champagne trim','ab9986',.39,.2)
top=mat('Blue grey worktop','687379',.30,0,.55,scale=132)
kblack=mat('Black glass hob','141718',.16,.23); darkglass=mat('Dark dining glass','3b3330',.095,.33)
# project organisation
collections={};objects=defaultdict(list);G='Shell';roots={};items={}
def group(g):
    global G
    G=g
    if g not in collections:
        col=bpy.data.collections.new(g);sc.collection.children.link(col);collections[g]=col
    return collections[g]
group('Shell')
def add_obj(obj):
    collections[G].objects.link(obj)
    if G in roots:obj.parent=roots[G]
    else:
        obj.lock_location=(True,)*3;obj.lock_rotation=(True,)*3;obj.lock_scale=(True,)*3
    objects[G].append(obj)
    return obj
def place(o,pos):
    o.location=(*pos[:2],0);o.rotation_euler.z=radians(pos[2])

def piece(key):
    _,name,kind,w,d,a,b=specs[key]
    size=[w/100,d/100]
    a,b=to3(a),to3(b)
    group(key);ob=bpy.data.objects.new('MOVE   |   '+name,None);collections[key].objects.link(ob);roots[key]=ob;ob.empty_display_type='CIRCLE';ob.empty_display_size=.28
    ob.lock_location[2]=True;ob.lock_rotation[0]=True;ob.lock_rotation[1]=True;ob.lock_scale=(True,)*3;place(ob,a or b)
    items[key]=dict(name=name,size=size,a=a,b=b,kind=kind)
    ob['Note']='Select this parent to move all the parts together.'
def mesh(name,v,faces,m,loc=(0,0,0),rot=None,smooth=False,bevel=0,uv=None):
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],faces);me.materials.append(m)
    if smooth:me.polygons.foreach_set('use_smooth',np.ones(len(faces),dtype=bool))
    if uv is not None:
        layer=me.uv_layers.new(name='Photo')
        for lp in me.loops:layer.data[lp.index].uv=uv[lp.vertex_index]
    me.update()
    o=bpy.data.objects.new(name,me);o.location=loc
    if rot!=None:o.rotation_euler=rot
    if bevel:
        mod=o.modifiers.new('Soft edge','BEVEL');mod.width=bevel;mod.segments=2 if bevel<.014 else 4;mod.limit_method='ANGLE';mod.harden_normals=True
        # planar normals retained by bevel
    return add_obj(o)
def box(n,p,s,m,b=0,rot=None):
    a,h,k=(v*.5 for v in s)
    return mesh(n,[(-a,-h,-k),(a,-h,-k),(a,h,-k),(-a,h,-k),(-a,-h,k),(a,-h,k),(a,h,k),(-a,h,k)],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,p,rot,False,min(b,min(a,h,k)*.98))
def span(n,x0,x1,y0,y1,z0,z1,m,b=0):
    return box(n,((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(abs(x1-x0),abs(y1-y0),abs(z1-z0)),m,b)
def quad(n,pts,m,uv=None):
    return mesh(n,pts,[list(range(len(pts)))],m,uv=uv)
def grid(n,vs,rows,cols,m,loc=(0,0,0),rot=None,cyclic=True,smooth=True,end=False):
    fs=[]
    for i in range(rows-1):
        for j in range(cols if cyclic else cols-1):
            a=i*cols+j;b=i*cols+(j+1)%cols
            fs.append((a,b,b+cols,a+cols))
    if end:fs.extend([tuple(reversed(range(cols))),tuple(range((rows-1)*cols,rows*cols))])
    return mesh(n,vs,fs,m,loc,rot,smooth)
def lathe(n,p,pr,m,S=24,rot=None):
    o=grid(n,[(r*cos(k*tau/S),r*sin(k*tau/S),z) for r,z in pr for k in range(S)],len(pr),S,m,p,rot,end=True)
    o.data.polygons[-1].use_smooth=False;o.data.polygons[-2].use_smooth=False
    return o
def cyl(n,p,r,h,m,S=20,rot=None,b=0):
    l=h/2
    return lathe(n,p,[(r-b,-l),(r,-l+b),(r,l-b),(r-b,l)] if b else [(r,-l),(r,l)],m,S,rot)
def rod(n,a,b,r,m,S=12,rt=None):
    v=Vector(b)-Vector(a)
    if v.length<.0001:return
    return lathe(n,(Vector(a)+Vector(b))/2,[(r,-v.length/2),(rt if rt else r,v.length/2)],m,S,v.to_track_quat('Z','Y').to_euler())
def wire(n,points,r,m,S=8):
    vs=[];pts=[Vector(v) for v in points];prev=None
    for i,q in enumerate(pts):
        vec=(pts[min(len(pts)-1,i+1)]-pts[max(0,i-1)]).normalized()
        if prev==None:prev=vec.orthogonal().normalized()
        prev=(prev-vec.dot(prev)*vec).normalized();side=vec.cross(prev)
        vs.extend([tuple(q+r*(prev*cos(k*tau/S)+side*sin(k*tau/S))) for k in range(S)])
    return grid(n,vs,len(pts),S,m,end=True)
def sp(v,e):return math.copysign(abs(v)**e,v)
def puff(n,p,sz,m,ex=.32,ez=None,rot=None,N=32,M=16,crease=0):
    if not ez:ez=ex
    x,y,z=sz;v=[]
    for i in range(M+1):
        t=pi*(i/M-.5);k=sp(cos(t),ez);h=sp(sin(t),ez)
        for j in range(N):
            a=j/N*tau;vx=sp(cos(a),ex);vy=sp(sin(a),ex)
            f=1+crease*(sin(vx*30+vy*12+h*14)+.6*sin(vx*54+vy*23-h*10))*(.2+.8*h*h)
            v.append((k*vx*x/2,k*vy*y*f/2,h*z/2))
    return grid(n,v,M+1,N,m,p,rot)
def ball(n,p,r,m,S=16,rot=None):
    return puff(n,p,(r*2,)*3 if type(r)!=tuple else r,m,1,1,rot,S,S//2)
def rr(n,p,w,h,z,rad,m,s=8,bevel=0):
    v=[];pr=[(-z/2,0),(z/2,0)] if not bevel else [(-z/2,bevel),(-z/2+bevel,0),(z/2-bevel,0),(z/2,bevel)]
    for level,bv in pr:
        for c,(xm,ym) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
            for j in range(s):
                a=R*(c+j/(s-1));v.append((xm*(w/2-rad)+(rad-bv)*cos(a),ym*(h/2-rad)+(rad-bv)*sin(a),level))
    o=grid(n,v,len(pr),s*4,m,p,end=True);o.data.polygons[-1].use_smooth=False;o.data.polygons[-2].use_smooth=False;return o
def light(name,p,energy,size,color='fff4df',target=None,height=None,typ='AREA'):
    n=bpy.data.lights.new(name,typ);n.energy=energy;n.color=rgb(color)
    if typ=='AREA':
        n.size=size
        if height:n.shape='RECTANGLE';n.size_y=height
        else:n.shape='DISK'
    else:n.shadow_soft_size=size
    o=bpy.data.objects.new(name,n);o.location=p
    if target:o.rotation_euler=(Vector(target)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    return add_obj(o)

def fit_group(g, rect):
    # Fit a detailed asset in the corresponding plan footprint, retaining its height.
    if isinstance(rect,str): rect = plan['fixtures'][rect]
    x,y,w,d = rect
    x0,y0=x/100,-(y+d)/100
    delta=Vector((w/100,d/100))
    bpy.context.view_layer.update()
    coords=[o.matrix_basis @ Vector(v) for o in objects[g] if o.type=='MESH' for v in o.bound_box]
    a,b=np.min(coords,axis=0),np.max(coords,axis=0)
    mul=Matrix.Diagonal((delta.x/(b[0]-a[0]),delta.y/(b[1]-a[1]),1,1))
    mx=Matrix.Translation((x0,y0,0))@mul@Matrix.Translation((-a[0],-a[1],0))
    for obj in objects[g]:
        if obj.type!='MESH': continue
        obj.data.transform(mx @ obj.matrix_basis)
        obj.matrix_basis=Matrix.Identity(4)
def include(name):
    path = folder/name
    exec(compile(path.read_text(),str(path),'exec'),globals())
include('shell.py')
include('joinery.py')
include('fittings.py')
include('furniture.py')
include('art.py')
include('lighting.py')
include('export.py')
