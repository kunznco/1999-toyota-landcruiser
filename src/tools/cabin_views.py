"""Quick pictures of the cabin, to compare a change of the dash with a photo or a drawing.
blender -b out/work.blend -P src/tools/cabin_views.py -- outdir [view,view]
Views: dash, stack, wheel, console, gate, consrear, driver, cluster, seats, row2, door, side, doorf, doorr, dswitch, row2f. The views seats, row2, row2f, door and side show the seats. The views doorf, doorr and dswitch show the door trim. Each picture takes some seconds. They are not the final stills of render.py."""
import bpy, sys, os, math
from mathutils import Vector
a = sys.argv[sys.argv.index('--')+1:]; out = os.path.abspath(a[0]); os.makedirs(out, exist_ok=True)
s = bpy.context.scene; M = [o for o in s.objects if o.type == 'MESH']
P = [o.matrix_world @ Vector(c) for o in M for c in o.bound_box]
lo = Vector([min(p[i] for p in P) for i in range(3)]); hi = Vector([max(p[i] for p in P) for i in range(3)])
k = .001 if (hi-lo).length < 100 else 1.                                 # the model can be in millimetres or in metres
# A point of the model: x to the rear from the front axle, y to the left, z up, in millimetres. In the file the truck points to -y and its left side is +x.
axle = lo.y+(hi.y-lo.y)*895/4890; mid = (lo.x+hi.x)/2
W = lambda x, y, z: Vector((mid+y*k, axle+x*k, lo.z+z*k))
# Each view: the eye, the target and the lens in millimetres
VIEWS = dict(dash=((1900, 0, 1330), (1050, 0, 1080), 20), stack=((1560, 0, 1150), (1050, 0, 1010), 32), wheel=((1750, 372, 1230), (1150, 372, 1090), 30),
             console=((1700, 0, 1500), (1420, 0, 820), 26), gate=((1420, 150, 1230), (1265, 40, 870), 40), consrear=((2260, 90, 1190), (1900, 0, 830), 35), driver=((1900, 372, 1300), (1050, 200, 1080), 20), cluster=((1560, 372, 1190), (1078, 372, 1128), 55),
             seats=((900, -150, 1420), (1750, 250, 900), 20), row2=((1500, -100, 1450), (2500, 200, 900), 20), door=((1500, -250, 1150), (1500, 800, 950), 22), side=((1450, -300, 1250), (1150, 700, 1050), 20),
             doorf=((1380, -350, 1000), (1380, 800, 930), 24), doorr=((2330, -350, 1000), (2330, 800, 930), 24), dswitch=((1330, 330, 1330), (1230, 760, 930), 40), row2f=((1250, 0, 1350), (2450, 0, 950), 24))
s.render.engine = 'CYCLES'; s.cycles.samples = 48; s.cycles.use_denoising = True; s.render.resolution_x, s.render.resolution_y = 1400, 840; s.render.image_settings.file_format = 'JPEG'; s.render.image_settings.quality = 88
try:
    p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL' if sys.platform == 'darwin' else p.compute_device_type; p.get_devices()
    if any(d.use for d in p.devices) and p.compute_device_type != 'NONE': s.cycles.device = 'GPU'
except Exception as err: print('cabin_views: the GPU is not used:', err)
Wd = bpy.data.worlds.new('views'); s.world = Wd; Wd.use_nodes = True; Wd.node_tree.nodes['Background'].inputs[0].default_value = (.9, .92, .95, 1); Wd.node_tree.nodes['Background'].inputs[1].default_value = 1.2
for n, at, e in (('views lamp', (1500, 0, 1560), 60), ('views lamp 2', (1750, 0, 1250), 25)):     # a lamp under the roof and one at the eye, because little daylight reaches the dash
    L = bpy.data.objects.new(n, bpy.data.lights.new(n, 'POINT')); L.data.energy = e*(1 if k < 1 else 1e6); L.data.shadow_soft_size = 200*k; L.location = W(*at); s.collection.objects.link(L)
cam = bpy.data.objects.new('views cam', bpy.data.cameras.new('views cam')); cam.data.clip_start = 20*k; cam.data.clip_end = 20000*k; s.collection.objects.link(cam); s.camera = cam
hide = [o for o in M if any(t in o.name for t in ('seat', 'Seat', 'headrest', 'Headrest'))]             # the seats stand between the eye and the dash
for o in hide: o.hide_render = True
def between(o):                                                                                          # the wheel, the column and its switches stand between the eye and the meter
    c = sum((o.matrix_world @ Vector(b) for b in o.bound_box), Vector())/8; x, y, z = (c.y-axle)/k, (c.x-mid)/k, (c.z-lo.z)/k
    return 1110 < x < 1560 and abs(y-372) < 260 and 880 < z < 1300
wheel = [o for o in M if o not in hide and between(o)]
for v in (a[1].split(',') if len(a) > 1 else VIEWS):
    for o in wheel: o.hide_render = v == 'cluster'
    for o in hide: o.hide_render = v not in ('seats', 'row2', 'door', 'side')
    eye, at, lens = VIEWS[v]; cam.data.lens = lens; cam.location = W(*eye); cam.rotation_euler = (W(*at)-cam.location).to_track_quat('-Z', 'Y').to_euler()
    s.render.filepath = os.path.join(out, v+'.jpg'); bpy.ops.render.render(write_still=True); print('view', v, s.render.filepath)
