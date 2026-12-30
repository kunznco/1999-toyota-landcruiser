"""Build only the outer body and the cabin, to try a change of the dash fast.
blender -b --factory-startup -P src/tools/cabin_only.py -- out/try_cabin.blend
Look at it with cabin_views.py. A section that needs parts of another module can fail here. The full build is the test."""
import sys, os, time, traceback
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
import lc_lib, lc_panels as P, lc_detail, lc_cabin, lc_steering
bad = []
for f in [P.build_body]+lc_detail.SECTIONS+lc_cabin.SECTIONS+lc_steering.SECTIONS:
    t = time.time()
    try: f()
    except Exception: lc_lib.CUR.clear(); bad.append(f.__name__); print('FAILED', f.__name__, traceback.format_exc())
    print(f'section {f.__name__} {time.time()-t:.1f} s', flush=True)
print('failed sections:', ', '.join(bad) or 'none')
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(sys.argv[sys.argv.index('--')+1]), copy=True)
