import json,sys,os,subprocess,concurrent.futures as cf,urllib.request
R='/tmp/claude-1000/s/994067559765/scratchpad/ph/a'
def J(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'blender-asset-client'}),timeout=30))
def dl(u,p):
    os.makedirs(os.path.dirname(p),exist_ok=True)
    if os.path.exists(p) and os.path.getsize(p): return
    subprocess.run(['curl','-sf','-m','100','-A','blender-asset-client','-o',p,u],check=True)
jobs=[]
def model(k,r):
    f=J('https://api.polyhaven.com/files/'+k)['blend'];r=r if r in f else sorted(f)[0];b=f[r]['blend'];o=[(b['url'],f'{R}/{k}/{k}.blend')]
    for n,i in b.get('include',{}).items():
        assert '..' not in n; o.append((i['url'],f'{R}/{k}/{n}'))
    return k,r,b['size']+sum(i['size'] for i in b.get('include',{}).values()),o
def tex(k,r='2k'):
    f=J('https://api.polyhaven.com/files/'+k);o=[]
    for m,n in(('Diffuse','diff'),('nor_gl','nor'),('Rough','rough'),('Displacement','disp')):
        if m in f: o.append((f[m][r]['jpg']['url'],f'{R}/tex/{k}_{n}.jpg'))
    return k,r,0,o
L=[lambda k=k,r=r:model(k,r) for k,r in [('island_tree_01','1k'),('tree_small_02','1k'),('jacaranda_tree','2k'),('fir_tree_01','1k'),('shrub_02','1k'),('shrub_03','1k'),('shrub_04','1k'),('periwinkle_plant','1k'),('grass_medium_01','1k'),('grass_bermuda_01','1k'),('covered_car','1k'),('outdoor_table_chair_set_01','1k'),('searsia_lucida','1k')]]
L+=[lambda k=k:tex(k) for k in('asphalt_02','clean_asphalt','concrete_pavers','rectangular_paving','grass_concrete_pavement','white_plaster_02','white_plaster_rough_01','plastered_wall_04','red_brick','brick_wall_006','leafy_grass','sparse_grass','bitumen','concrete_pavement','bark_willow','square_concrete_pavers')]
def hd():
    f=J('https://api.polyhaven.com/files/kloofendal_48d_partly_cloudy_puresky')['hdri']['4k']['hdr'];return 'sky','4k',f['size'],[(f['url'],R+'/sky.hdr')]
L.append(hd)
with cf.ThreadPoolExecutor(8) as x:
    A=[]
    for f in [x.submit(q) for q in L]:
        try:A.append(f.result())
        except Exception as e:print('ERR',repr(e)[:150])
    for k,r,s,o in A:
        if s:print(k,r,round(s/1e6),'MB',len(o))
    def t(q):
        try:dl(*q);return 0
        except Exception as e:print('ERR',q[1][-60:],str(e)[-60:]);return 1
    print('failed',sum(x.map(t,[q for a in A for q in a[3]])))
