"""Run in Blender after generation to check saved geometry and preview cameras."""
import bpy
import json
from pathlib import Path
from mathutils import Vector

root = Path(__file__).resolve().parent
items = json.loads((root / 'Data/campus.json').read_text(encoding='utf8'))
lake = next(item['outline'] for item in items if item['name'] == 'Lake')


def in_lake(x, y):
    return sum((b > y) != (d > y) and x < (c-a)*(y-b)/(d-b)+a
               for (a,b), (c,d) in zip(lake, lake[1:]+lake[:1])) % 2


bpy.ops.wm.open_mainfile(filepath=str(root / 'Panyu.blend'))
objects = bpy.context.scene.objects
assert bpy.context.scene.camera.name == 'Panyu'
for name in ('Axis', 'Library', 'Residence', 'Bridge', 'Approach'):
    assert objects['View_'+name].type == 'CAMERA'
for name in ('LibraryScreen', 'FinCap', 'LampArm', 'PostCap', 'PlanWindows'):
    assert len(objects[name].data.polygons)
# Trunks are beams with two six-vertex rings. Check the base, not the crown.
verts = objects['Trunks'].data.vertices
assert len(verts) and len(verts) % 12 == 0
for i in range(0, len(verts), 12):
    base = sum((verts[j].co for j in range(i, i+6)), Vector()) / 6
    assert not in_lake(base.x, base.y), (i//12, base)
count = sum(len(ob.data.loop_triangles) for ob in objects if ob.type == 'MESH')
with (root / 'Data/scene.txt').open() as stream:
    exported = sum((len(row.split())-1)//9 for row in stream)
assert count == exported, (count, exported)
print(f'OK: {count} triangles, {len(verts)//12} dry tree bases, six cameras')
