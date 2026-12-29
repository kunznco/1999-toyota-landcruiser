"""Quick pictures of the outer body, to compare a change with a photo.
blender -b out/ext.blend -P src/tools/body_views.py -- outdir [view,view]
Views: front34, front, side, rear34, rear, wheel. Each picture takes some seconds. They are not the final stills of render.py."""
import bpy, sys, os, math
from mathutils import Vector
a = sys.argv[sys.argv.index('--')+1:]; out = os.path.abspath(a[0]); os.makedirs(out, exist_ok=True)
s = bpy.context.scene; M = [o for o in s.objects if o.type == 'MESH']
P = [o.matrix_world @ Vector(c) for o in M for c in o.bound_box]
lo = Vector([min(p[i] for p in P) for i in range(3)]); hi = Vector([max(p[i] for p in P) for i in range(3)]); mid = (lo+hi)/2; L = (hi-lo).length      # the model can be in millimetres or in metres
# In the file the truck points to -y, its left side is +x and z is up. T gives a direction as (to the front, to the left, up).
T = lambda f, l, u: Vector((l, -f, u)); H = hi.z-lo.z
nose = Vector((mid.x, lo.y, lo.z+.42*H)); tail = Vector((mid.x, hi.y, lo.z+.45*H)); wheel = Vector((hi.x, lo.y+.185*(hi.y-lo.y), lo.z+.2*H))
# Each view: the direction from the target to the eye, the distance in body lengths, and the target.
VIEWS = dict(front34=(T(1, .72, .2), 1.05, mid), front=(T(1, 0, .02), .62, nose), side=(T(0, 1, .03), 1.0, mid), rear34=(T(-1, .72, .2), 1.05, mid), rear=(T(-1, 0, .04), .62, tail), wheel=(T(.25, 1, .05), .2, wheel))
s.render.engine = 'CYCLES'; s.cycles.samples = 40; s.cycles.use_denoising = True; s.render.resolution_x, s.render.resolution_y = 1400, 840; s.render.image_settings.file_format = 'JPEG'; s.render.image_settings.quality = 88
try:
    p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL' if sys.platform == 'darwin' else p.compute_device_type; p.get_devices()
    if any(d.use for d in p.devices) and p.compute_device_type != 'NONE': s.cycles.device = 'GPU'
except Exception as err: print('body_views: the GPU is not used:', err)
W = bpy.data.worlds.new('views'); s.world = W; W.use_nodes = True; W.node_tree.nodes['Background'].inputs[0].default_value = (.86, .89, .94, 1); W.node_tree.nodes['Background'].inputs[1].default_value = .9
sun = bpy.data.objects.new('views sun', bpy.data.lights.new('views sun', 'SUN')); sun.data.energy = 3; sun.data.angle = .5; sun.rotation_euler = (math.radians(50), 0, math.radians(-125)); s.collection.objects.link(sun)
g = bpy.data.meshes.new('views ground'); r = 6*L; g.from_pydata([(mid.x-r, mid.y-r, lo.z), (mid.x+r, mid.y-r, lo.z), (mid.x+r, mid.y+r, lo.z), (mid.x-r, mid.y+r, lo.z)], [], [(0, 1, 2, 3)]); s.collection.objects.link(bpy.data.objects.new('views ground', g))
cam = bpy.data.objects.new('views cam', bpy.data.cameras.new('views cam')); cam.data.lens = 70; cam.data.clip_start = L/1000; cam.data.clip_end = L*50; s.collection.objects.link(cam); s.camera = cam
for v in (a[1].split(',') if len(a) > 1 else VIEWS):
    d, k, at = VIEWS[v]; cam.location = at+d.normalized()*k*L*2.3; cam.rotation_euler = (at-cam.location).to_track_quat('-Z', 'Y').to_euler()
    s.render.filepath = os.path.join(out, v+'.jpg'); bpy.ops.render.render(write_still=True); print('view', v, s.render.filepath)
