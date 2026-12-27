# blender -b scene.blend --python walk.py -- W samples outdir ids...
import bpy,sys,os,time,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pts import P
a=sys.argv[sys.argv.index('--')+1:];S=bpy.context.scene;w,n,out=int(a[0]),int(a[1]),a[2];os.makedirs(out,exist_ok=True)
S.render.resolution_x=w;S.render.resolution_y=w//2;S.render.resolution_percentage=100;S.cycles.samples=n;S.cycles.adaptive_threshold=.03;S.render.use_persistent_data=True;S.render.image_settings.file_format='PNG'
c=bpy.data.objects['cam_pano'];S.camera=c
if os.environ.get('NIGHT'):from night import night;night()
for k in a[3:] or P:
    if os.path.exists(f"{out}/{k}.png"):continue
    t=time.time();s,d,z,_=P[k];c.location=(s,d,z);c.rotation_euler=(math.pi/2,0,math.pi)
    S.render.filepath=f'{out}/{k}.png';bpy.ops.render.render(write_still=True);print('SHOT',k,round(time.time()-t,1),flush=True)
