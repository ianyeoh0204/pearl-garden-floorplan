"""Offline fallback views. Run against the .blend made by scene.py."""
from pathlib import Path
import sys, bpy, bmesh
from mathutils import Vector
folder=Path(__file__).resolve().parent.parent/'assets'
def snapshot(s, key, filename, w, h, samples=10):
    s.camera=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith(key))
    s.render.resolution_x=w
    s.render.resolution_y=h
    s.render.resolution_percentage=100
    s.cycles.samples=samples
    s.render.image_settings.file_format='WEBP'
    s.render.image_settings.quality=88
    s.render.filepath=str(folder/(filename+'.webp'))
    s.render.use_stamp=False
    print('Rendering',filename,flush=True)
    bpy.ops.render.render(write_still=True,scene=s.name)
def overview(s):
    skip={'Light','Ceiling','Curtains','Sky','Glazing','Decor','Main air'}
    clipped={'Walls','Doors','Grilles','Kitchen','Bathrooms','Closet','Fridge','Twin closet','Main closet','Headwall','Entry storage','Shoe cabinet'}
    # Trim the walls only for the fallback. The interactive viewer uses a clipping plane.
    bpy.context.window.scene=s
    deps=bpy.context.evaluated_depsgraph_get()
    for o in list(s.objects):
        col=o.users_collection[0].name
        if col in skip:
            o.hide_render=True
        elif o.type=='MESH' and col in clipped:
            heights=[(o.matrix_world @ Vector(p)).z for p in o.bound_box]
            z=.947 if col in ('Doors','Walls','Grilles') else 1.10
            if min(heights)>=z:
                o.hide_render=True
            elif max(heights)>z:
                bm=bmesh.new()
                bm.from_object(o,deps)
                inv=o.matrix_world.inverted()
                p=inv@Vector((0,0,z))
                n=inv.to_3x3()@Vector((0,0,1))
                data=bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),plane_co=p,plane_no=n,clear_outer=True,dist=.00001)
                edges=[e for e in data['geom_cut'] if isinstance(e,bmesh.types.BMEdge) and e.is_valid]
                if edges:bmesh.ops.holes_fill(bm,edges=edges)
                o.modifiers.clear()
                bm.to_mesh(o.data)
                bm.free()
    if bpy.data.collections.get('Cut'):
        s.collection.children.link(bpy.data.collections['Cut'])
    bpy.ops.mesh.primitive_cube_add(size=1,location=(3.405,1.025,1.101))
    bpy.context.object.dimensions=(.61,.63,.012)
    bpy.ops.mesh.primitive_plane_add(size=190,location=(0,0,-.17))
    o=bpy.context.object
    m=bpy.data.materials.new('Studio')
    m.use_nodes=True
    m.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(.92,.91,.85,1)
    o.data.materials.append(m)
    center=Vector((.17,2.84,.29))
    bpy.ops.object.camera_add(location=(6,-13.6,24.2))
    cam=bpy.context.object
    cam.name='Overview'
    cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.type='ORTHO'
    cam.data.ortho_scale=15.18
    bpy.ops.object.light_add(type='AREA',location=(-4.5,-3.6,9))
    a=bpy.context.object
    a.rotation_euler=(center-a.location).to_track_quat('-Z','Y').to_euler()
    a.data.energy=1540
    a.data.size=6.7
    s.view_settings.exposure=.01
    s.world.node_tree.nodes['Background'].inputs[1].default_value=.925
    s.world.node_tree.nodes['Background'].inputs[0].default_value=(.97,.98,1,1)
    s.cycles.max_bounces=4
args=sys.argv[sys.argv.index('--')+1:]
name=args[0]
s=next(s for s in bpy.data.scenes if s.name.endswith(name))
for key in args[1:]:
    if key=='overview':
        overview(s)
        snapshot(s,'Overview',name.lower().split()[0]+'-plan',1058,1150,9)
    else:
        snapshot(s,key,name.lower().split()[0]+'-'+key,1080,702,10)
