from mathutils.bvhtree import BVHTree
from mathutils import Vector
def geom():
    geo=defaultdict(list)
    dg=bpy.context.evaluated_depsgraph_get()
    def arr(size,n,tp,p,k):a=np.empty(size*n,dtype=tp);p.foreach_get(k,a);return a.reshape((-1,n))
    for g,obs in objects.items():
        if g in ('chair2','chair3','chair4','chair5','chair6'): continue
        for ob in obs:
            if ob.type!='MESH':continue
            o=ob.evaluated_get(dg);me=o.data
            me.calc_loop_triangles()
            m=me.materials[0].name
            mx=ob.matrix_world if g not in roots else ob.matrix_basis
            rot=np.array(mx,dtype=np.float32)[:3,:3];off=np.array(mx.translation,dtype=np.float32)
            pos=arr(len(me.vertices),3,np.float32,me.vertices,'co')@rot.T+off
            lp=arr(len(me.loops),1,np.int32,me.loops,'vertex_index').ravel()
            ids=arr(len(me.loop_triangles),3,np.int32,me.loop_triangles,'loops').ravel()
            normals=arr(len(me.corner_normals),3,np.float32,me.corner_normals,'vector')@rot.T
            parts=g
            if g in ('Kitchen','Bathrooms','Headwall') and pos[:,2].min()>1.06: parts='Upper joinery'
            geo[(parts,m)].append(np.column_stack([pos[lp[ids]],normals[ids]]))
    print('Mesh parts:',len(geo),flush=True)
    # Indirect occlusion in a static room and each movable piece separately.
    arrays={key:np.concatenate(v,axis=0).astype(np.float32) for key,v in geo.items()}
    bvh={}
    def bucket(g):
        if g in ('Sky','Cut','Ceiling'):return 'none'
        if g in roots:return g
        return 'base'
    groups=set([bucket(g) for g,m in arrays])-{'none'}
    for src in sorted(groups):
        vs=np.concatenate([a[:,:3] for (g,m),a in arrays.items() if bucket(g)==src and len(webmats[m])==4],axis=0)
        bvh[src]=BVHTree.FromPolygons(vs.tolist(),np.arange(len(vs)).reshape(-1,3).tolist(),all_triangles=True)
    buf=bytearray();meta=[]
    for (g,m),data in arrays.items():
        packed=np.round(data*np.array([1000,1000,1000,127,127,127])).astype(np.int16)
        uniques,inds=np.unique(packed,axis=0,return_inverse=True)
        vc=len(uniques)
        inds=inds.ravel().astype('<u2' if vc<65536 else '<u4')
        vals=uniques[:,:3].astype(np.float32)/1000
        norms=uniques[:,3:6].astype(np.float32)/127
        tree=bvh.get(bucket(g))
        shade=np.ones(vc,dtype=np.float32)
        if tree and not (m.startswith('Pearl porcelain') or m in ['Kitchen ceramic','Ivory wall tile','Ceiling white']):
            for j,(po,nor) in enumerate(zip(vals,norms)):
                nv=Vector(nor);p=Vector(po)+nv*.004
                if p.z<.013 or nv.length<.1:continue
                a=nv.orthogonal().normalized();b=nv.cross(a)
                f=0
                for u,v in [(.72,.81),(-.72,-.81),(.81,-.72),(-.81,.72)]:
                    hit=tree.ray_cast(p,nv+a*u+b*v,.38)[3]
                    if hit!=None:f+=max(0,1-hit/.38)
                shade[j]=max(.47,1-.112*f)
        if g=='Floor':shade[:]=.97
        if g=='Sofa styling':shade[:]=1.
        # Position millimetres, normal and occlusion, then indices. All sections are 4-byte aligned.
        buf+=uniques[:,:3].astype('<i2').tobytes()+uniques[:,3:6].astype('i1').tobytes()
        buf+=np.round(shade*255).astype('u1').tobytes()+b'\0'*((-(len(buf)+vc))%4)
        buf+=inds.tobytes()
        buf+=b'\0'*((-len(buf))%4)
        meta.append((g,m,vc,len(inds)))
    fdata={k:dict(pos=list(o.location),direction=list(o.rotation_euler.to_matrix()@Vector((0,0,-1))),lens=o.data.lens) for k,o in cams.items()}
    binary=zlib.compress(buf,9)
    package=dict(revision=home['revision'],groups=meta,mats=webmats,cams=fdata,
                 source=hashlib.sha256(source).hexdigest(),bytes=len(buf),cut=cut,
                 geometry=hashlib.sha256(binary).hexdigest())
    (assets/'scene.json').write_text(json.dumps(package,separators=(',',':'))+'\n')
    (assets/'apartment.bin').write_bytes(binary)
    print('Model bytes',len(buf),'deflated',len(binary),flush=True)

args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
bpy.context.view_layer.update()
if '--skip-web' not in args:geom()
collections['Cut'].use_fake_user=True
addons={'Media styling','Sofa styling','Table styling'}
# Separate furniture parents, linked architecture across all three scenes.
new=sc.copy()
fixed=sc.copy()
fixed.name='03   |   Fixed only'
new.name='02   |   Proposed'
for s in (sc,new,fixed):
    s.use_fake_user=True
    s.camera=cams['Main']
    s.render.filepath='//Interior.png'
for c in list(new.collection.children):new.collection.children.unlink(c)
for g,col in collections.items():
    if g in items or g in addons or g=='Cut': fixed.collection.children.unlink(col)
    if g in items:
        if items[g]['b'] is not None:
            nc=bpy.data.collections.new('02   |   '+items[g]['name'])
            new.collection.children.link(nc)
            ro=roots[g].copy()
            nc.objects.link(ro)
            place(ro,items[g]['b'])
            for subgroup in [g]+[a for a in sorted(addons) if roots.get(a)==roots[g]]:
                for ob in objects[subgroup]:
                    oo=ob.copy()
                    oo.parent=ro
                    nc.objects.link(oo)
        if not items[g]['a']:sc.collection.children.unlink(col)
    elif g in addons or g=='Cut':
        sc.collection.children.unlink(col)
        if g=='Media styling':new.collection.children.link(col)
    else:new.collection.children.link(col)

txt=bpy.data.texts.new('START HERE')
txt.write('''Pearl Garden · Revision 04 · Planning model
Use the Scene menu for Current, Proposed and Fixed only. The room cameras are in Cameras.
From dining, Bedroom 2 (single) is straight ahead and Bedroom 3 (twins) is on the left.
In the Outliner search for MOVE and select the parent of a piece. G moves it and R Z rotates it.
The model uses metres. It shares its floor layout with the interactive plan. Heights, bedroom and
bathroom details are estimated. The gated landing and cabinet sizes remain approximate.
The distant scenery and artwork are illustrative. Confirm sizes on site before renovations.
''')
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            spc=area.spaces.active
            spc.clip_start=.02
            spc.clip_end=120
            spc.region_3d.view_perspective='CAMERA'
            spc.region_3d.view_camera_zoom=10
            spc.overlay.show_overlays=False
            spc.shading.color_type='MATERIAL'
            spc.shading.show_cavity=True
bpy.context.window.scene=sc
bpy.context.view_layer.update()
if '--blend' in args:
    bpy.context.preferences.filepaths.save_version=0
    filename=Path(args[args.index('--blend')+1]).resolve()
    bpy.ops.wm.save_as_mainfile(filepath=str(filename),compress=True)
print('Objects by layout',len(sc.objects),len(new.objects),len(fixed.objects),flush=True)
