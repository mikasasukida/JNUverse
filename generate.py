import bpy,json
from mathutils import Vector
from pathlib import Path
from collections import defaultdict
root=Path(__file__).resolve().parent
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
mats={}
groups=defaultdict(list)
import sys
sys.path.insert(0,str(root))
import detail
from campus_axis import world
items=json.loads((root/'Data/campus.json').read_text())
parts=detail.build(items)
def emit(item,c,verts,faces):

    mesh=bpy.data.meshes.new(item['name'])
    mesh.from_pydata(verts,[],faces); mesh.update()
    ob=bpy.data.objects.new(item['name'],mesh); sc.collection.objects.link(ob)
    ob['source']=item['source'];ob['height_m']=item.get('height',0)+item.get('z',0) if item.get('height') else 0
    if c not in mats:
        mat=bpy.data.materials.new(c)
        mat.diffuse_color=tuple((b/255)**2.2 for b in bytes.fromhex(c))+(1,)
        surface = mat.node_tree.nodes.get("Principled BSDF")
        surface.inputs["Base Color"].default_value = mat.diffuse_color
        if item['name']=='Lake':
            surface.inputs["Roughness"].default_value = .21
            surface.inputs["Metallic"].default_value = .27
            nodes = mat.node_tree.nodes
            links = mat.node_tree.links
            noise = nodes.new('ShaderNodeTexNoise')
            noise.inputs['Scale'].default_value = 1.75
            noise.inputs['Detail'].default_value = 2
            coord = nodes.new('ShaderNodeTexCoord')
            bump = nodes.new('ShaderNodeBump')
            bump.inputs['Strength'].default_value = .22
            bump.inputs['Distance'].default_value = .075
            links.new(coord.outputs['Object'], noise.inputs['Vector'])
            links.new(noise.outputs['Fac'], bump.inputs['Height'])
            links.new(bump.outputs['Normal'], surface.inputs['Normal'])
        if c in ('364958', '324550', '304752', '3a505e'):
            surface.inputs["Roughness"].default_value = .19
            surface.inputs["Metallic"].default_value = .32
        # World-scale colour variation without extra UE geometry or image files.
        if c in ('91b99b','88ad4b','80a749','64813a','426a42','658440',
                 '315e46','4f8051','587a3e','779347','cec7b8','cbc8ba','d6cfc1'):
            nodes, links = mat.node_tree.nodes, mat.node_tree.links
            coord = nodes.new('ShaderNodeTexCoord')
            noise = nodes.new('ShaderNodeTexNoise')
            noise.inputs['Scale'].default_value = .27
            noise.inputs['Detail'].default_value = 5
            ramp = nodes.new('ShaderNodeValToRGB')
            for stop, factor in zip(ramp.color_ramp.elements, (.51, 1.28)):
                stop.color = tuple(a*factor for a in mat.diffuse_color[:3]) + (1,)
            links.new(coord.outputs['Object'], noise.inputs['Vector'])
            links.new(noise.outputs['Fac'], ramp.inputs[0])
            links.new(ramp.outputs[0], surface.inputs['Base Color'])
        mats[c]=mat
    mesh.materials.append(mats[c])
    mesh.calc_loop_triangles()
    for tri in mesh.loop_triangles:
        for i in reversed(tri.vertices):
            x,y,z=verts[i];groups[c].extend((round(y,3),round(x,3),round(z,3)))
for item in items:
    c=item['color']; p=item['outline']; h=item['height']; z=item['z']
    if sum(x*v-y*u for (x,y),(u,v) in zip(p,p[1:]+p[:1]))<0:p.reverse()
    n=len(p); verts=[(x,y,z) for x,y in p]; faces=[tuple(range(n))]
    if h:
        verts+=[(x,y,z+h) for x,y in p]
        faces=[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    emit(item,c,verts,faces)
for (name,c),(verts,faces) in parts.items():
    emit(dict(name=name,source='aerial-approximation'),c,verts,faces)
# Bake signage to triangles so UE and saved scenes have no font dependency.
def signage():
    from math import sin, cos
    from os import environ
    fontfile = Path(environ.get('JNU_FONT', 'C:/Windows/Fonts/simkai.ttf'))
    if not fontfile.is_file():
        print("No Chinese font. Set JNU_FONT to a local CJK .ttf to include signage.")
        return
    font = bpy.data.fonts.load(str(fontfile))
    curve = bpy.data.curves.new('Sign', 'FONT')
    curve.font = font
    curve.resolution_u = 3
    curve.align_x = 'CENTER'
    curve.align_y = 'CENTER'
    obj = bpy.data.objects.new('Sign', curve)
    sc.collection.objects.link(obj)

    def letters(name, color, text, place):
        points, faces = [], []
        for j, character in enumerate(text):
            curve.body = character
            bpy.context.view_layer.update()
            glyph = obj.to_mesh()
            glyph.calc_loop_triangles()
            for poly in glyph.loop_triangles:
                tri = [place(j, *glyph.vertices[i].co.xy) for i in poly.vertices]
                # Ignore sub-millimetre slivers lost to scene.txt rounding.
                xyz = [Vector(tuple(round(a,3) for a in v)) for v in tri]
                if (xyz[1]-xyz[0]).cross(xyz[2]-xyz[0]).length > .000005:
                    k = len(points)
                    points.extend(tri)
                    faces.append(tuple(range(k,k+len(tri))))
            obj.to_mesh_clear()
        emit(dict(name=name, source='aerial-approximation'), color, points, faces)

    for side in (1, -1):
        def arch(j, x, y):
            a = (j-1.5)*.235 + x*.127
            r = 16.52 + y*2.1
            return world(side*r*sin(a), 215+side*1.43, .25+r*detail.S*cos(a))
        letters('GateName', 'a77730', '暨南大学', arch)
    letters('LibraryName', 'b32d25', '图书馆',
            lambda j,x,y: world(40.83+1.92*x,-62.81,26-j*2.85+2.55*y))
    bpy.data.objects.remove(obj, do_unlink=True)
    bpy.data.curves.remove(curve)
    bpy.data.fonts.remove(font)


signage()
with (root/'Data/scene.txt').open('w') as f:
    for c,coords in groups.items():
        for i in range(0,len(coords),9000):print(c,*coords[i:i+9000],file=f)
bpy.ops.object.camera_add(location=(390,-1570,1580))
cam=bpy.context.object;cam.rotation_euler=(Vector((-14,28,0))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type='ORTHO';cam.data.ortho_scale=1540;cam.data.clip_end=6000;sc.camera=cam
bpy.ops.object.light_add(type='SUN',location=(0,0,500))
sun=bpy.context.object;sun.rotation_euler=(.67,.39,.82);sun.data.energy=2.3;sun.data.angle=.115
sc.world=bpy.data.worlds.new('Sky');sky=sc.world.node_tree.nodes['Background']
sky.inputs['Color'].default_value=(.67,.81,1,1)
sky.inputs['Strength'].default_value=.67
nodes, links = sc.world.node_tree.nodes, sc.world.node_tree.links
direction = nodes.new('ShaderNodeTexCoord')
split = nodes.new('ShaderNodeSeparateXYZ')
gradient = nodes.new('ShaderNodeValToRGB')
gradient.color_ramp.elements[0].color = (1.45,1.59,1.69,1)
gradient.color_ramp.elements[1].position = .46
gradient.color_ramp.elements[1].color = (.24,.53,.96,1)
links.new(direction.outputs['Generated'], split.inputs[0])
links.new(split.outputs['Z'], gradient.inputs[0])
links.new(gradient.outputs[0], sky.inputs['Color'])
sc.render.engine='CYCLES';sc.cycles.samples=6;sc.cycles.max_bounces=3;sc.cycles.use_denoising=True
sc.render.resolution_x=1680;sc.render.resolution_y=1160;sc.render.resolution_percentage=100
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'
sc.view_settings.exposure=.34
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        a=area.spaces.active;a.clip_end=10000;a.region_3d.view_distance=1120;a.region_3d.view_rotation=cam.rotation_euler.to_quaternion()
# Store each review angle in the blend, leaving the plan as the active camera.
cam.name = 'Panyu'
views = {'Panyu': cam}


def add_view(name, eye, target, lens):
    camera = bpy.data.objects.new('View_'+name, bpy.data.cameras.new(name))
    sc.collection.objects.link(camera)
    camera.location = eye
    camera.rotation_euler = (Vector(target)-camera.location).to_track_quat('-Z','Y').to_euler()
    camera.data.lens = lens
    camera.data.clip_end = 6000
    views[name] = camera


add_view('Axis', world(-6,-85,112), world(0,49,1), 34)
add_view('Library', world(1,119,94), world(0,4,6), 34)
add_view('Residence', (-289,278,49), (-322,391,29), 36)
add_view('Approach', world(26.5,33,6.3), world(9,-62,12), 32)
add_view('Bridge', world(-19,28,6), world(18,-15,7), 30)
sc.render.filepath='//Panyu.png'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(root/'Panyu.blend'),relative_remap=False)
for name, camera in views.items():
    sc.camera = camera
    preview = root / (name + '.render.png')
    sc.render.filepath = str(preview)
    sc.cycles.samples = 6 if camera == cam else 12
    bpy.ops.render.render(write_still=True)
    preview.replace(root / (name + ".png"))
