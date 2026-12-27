import bpy,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
a=sys.argv[sys.argv.index('--')+1:];S=bpy.context.scene;w,h,n,out=int(a[0]),int(a[1]),int(a[2]),a[3]
S.render.resolution_x=w;S.render.resolution_y=h;S.render.resolution_percentage=100;S.cycles.samples=n;S.render.use_persistent_data=True;S.render.image_settings.file_format='PNG'
if os.environ.get('NIGHT'):from night import night;night()
for c in a[4:]:
    S.camera=bpy.data.objects['cam_'+c];S.render.filepath=f'{out}/{c}.png';bpy.ops.render.render(write_still=True);print('SHOT',c,flush=True)
