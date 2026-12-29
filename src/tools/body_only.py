"""Build only the outer body (panels, wheels, front, trim, rear lamps), to try a change fast.
blender -b --factory-startup -P src/tools/body_only.py -- out/try.blend
The file is like out/ext.blend of the full build. Look at it with body_views.py."""
import sys, os, time, traceback
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
import lc_lib, lc_panels as P, lc_detail
bad = []
for f in [P.build_body]+lc_detail.SECTIONS:
    t = time.time()
    try: f()
    except Exception: lc_lib.CUR.clear(); bad.append(f.__name__); print('FAILED', f.__name__, traceback.format_exc())
    print(f'section {f.__name__} {time.time()-t:.1f} s', flush=True)
if bad: raise RuntimeError('The body did not build: '+', '.join(bad))
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(sys.argv[sys.argv.index('--')+1]), copy=True)
