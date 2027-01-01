"""Quick pictures of the engine bay and of the parts under the truck, to compare a change with a photo or a drawing.
blender -b out/raw.blend -P src/tools/engine_views.py -- outdir [view,view] [only=word,word] [all]
Make out/raw.blend first: in src, blender -b --factory-startup -P build.py (about 5 minutes). To build some modules again in it: -- only=lc_drive,lc_engine
Views: bay, cover, bayl, bayr, top, under, underf, trans, dip, transf. Each picture takes some seconds. They are not the final stills of render.py.
The pictures leave out the hood and the parts that the 1999 page leaves out of the whole truck: the names in the list parts of
src/page/y1999.json with the fit absent or option, and the parts with AHC, VVT or air injection in the name. The word all keeps them.
only= keeps only the parts with one of the words in the name, to look at one unit alone."""
import bpy, sys, os, math, json
from mathutils import Vector
a = sys.argv[sys.argv.index('--')+1:]; out = os.path.abspath(a[0]); os.makedirs(out, exist_ok=True)
only = next((x[5:].split(',') for x in a if x.startswith('only=')), None); keep = 'all' in a
views = next((x.split(',') for x in a[1:] if x != 'all' and not x.startswith('only=')), None)
s = bpy.context.scene; M = [o for o in s.objects if o.type == 'MESH']
P = [o.matrix_world @ Vector(c) for o in M for c in o.bound_box]
lo = Vector([min(p[i] for p in P) for i in range(3)]); hi = Vector([max(p[i] for p in P) for i in range(3)])
k = .001 if (hi-lo).length < 100 else 1.                                 # the model can be in millimetres or in metres
# A point of the model: x to the rear from the front axle, y to the left, z up, in millimetres. In the file the truck points to -y and its left side is +x.
axle = lo.y+(hi.y-lo.y)*895/4890; mid = (lo.x+hi.x)/2
W = lambda x, y, z: Vector((mid+y*k, axle+x*k, lo.z+z*k))
# Each view: the eye, the target and the lens in millimetres
VIEWS = dict(bay=((-1750, 0, 2250), (-250, 0, 1000), 26), cover=((-800, 0, 1950), (-70, 0, 1120), 32), bayl=((-1350, -1000, 1950), (-250, -420, 1000), 28),
             bayr=((-1350, 1000, 1950), (-250, 420, 1000), 28), top=((-250, 0, 3400), (-250, 1, 900), 35), under=((900, 0, -1900), (900, 1, 500), 26),
             underf=((-100, 0, -1700), (-100, 1, 500), 26), trans=((700, 1700, 250), (700, 0, 520), 40), dip=((-250, 560, 1750), (280, 200, 1060), 50),
             transf=((-500, 1500, 1000), (480, 0, 640), 40))
here = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
Y = json.load(open(os.path.join(here, 'src', 'page', 'y1999.json'), encoding='utf-8'))
gone = [n for p in Y['parts'] if p['fit'] in ('absent', 'option') for n in p.get('names', [])]
def left_out(n):
    if 'ood' in n and ('Hood' in n or 'hood' in n): return True
    if keep: return False
    return any(n.startswith(g) for g in gone) or any(w in n for w in ('AHC', 'VVT', 'Air injection', 'air injection', 'Air pump', 'Height control', 'Camshaft timing oil control'))
for o in M:
    n = o.get('pid') or o.name
    o.hide_render = left_out(n) or bool(only and not any(w in n for w in only))
s.render.engine = 'CYCLES'; s.cycles.samples = 48; s.cycles.use_denoising = True; s.render.resolution_x, s.render.resolution_y = 1400, 840; s.render.image_settings.file_format = 'JPEG'; s.render.image_settings.quality = 88
try:
    p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL' if sys.platform == 'darwin' else p.compute_device_type; p.get_devices()
    if any(d.use for d in p.devices) and p.compute_device_type != 'NONE': s.cycles.device = 'GPU'
except Exception as err: print('engine_views: the GPU is not used:', err)
Wd = bpy.data.worlds.new('views'); s.world = Wd; Wd.use_nodes = True; Wd.node_tree.nodes['Background'].inputs[0].default_value = (.9, .92, .95, 1); Wd.node_tree.nodes['Background'].inputs[1].default_value = 1.3
for n, at, e in (('views lamp', (-900, 0, 2300), 90), ('views lamp 2', (600, 0, -1200), 120), ('views lamp 3', (700, 1500, 400), 60)):     # above the bay, under the truck and at its left side
    L = bpy.data.objects.new(n, bpy.data.lights.new(n, 'POINT')); L.data.energy = e*(1 if k < 1 else 1e6); L.data.shadow_soft_size = 300*k; L.location = W(*at); s.collection.objects.link(L)
cam = bpy.data.objects.new('views cam', bpy.data.cameras.new('views cam')); cam.data.clip_start = 20*k; cam.data.clip_end = 20000*k; s.collection.objects.link(cam); s.camera = cam
for v in (views or VIEWS):
    eye, at, lens = VIEWS[v]; cam.data.lens = lens; cam.location = W(*eye); cam.rotation_euler = (W(*at)-cam.location).to_track_quat('-Z', 'Y').to_euler()
    s.render.filepath = os.path.join(out, v+'.jpg'); bpy.ops.render.render(write_still=True); print('view', v, s.render.filepath)
