import bpy,math,json,random
import numpy as np
from mathutils import Vector,Matrix
from mathutils.geometry import tessellate_polygon
W='/tmp/claude-1000/s/994067559765/scratchpad/';TX=W+'ph/a/tex/'
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;rng=np.random.default_rng(7);random.seed(7)
def link(o): S.collection.objects.link(o);return o
_im={}
def img(n,data=False):
    if n not in _im:
        i=bpy.data.images.load(TX+n+'.jpg');_im[n]=i
        if data:i.colorspace_settings.name='Non-Color'
    return _im[n]
class N:
    def __init__(s,name):
        s.m=bpy.data.materials.new(name);s.m.use_nodes=True;s.t=s.m.node_tree;s.b=s.t.nodes['Principled BSDF']
    def n(s,k,**p):
        x=s.t.nodes.new(k)
        for a,v in p.items():
            if a.startswith('i_'): x.inputs[a[2:].replace('_',' ')].default_value=v
            else:setattr(x,a,v)
        return x
    def l(s,a,b): s.t.links.new(a,b)
    def mix(s,a,b,f,mode='MIX'):
        x=s.n('ShaderNodeMix',data_type='RGBA',blend_type=mode);
        for i,v in((0,f),(6,a),(7,b)):
            if hasattr(v,'links'): s.l(v,x.inputs[i])
            else:x.inputs[i].default_value=v if i==0 else (*v,1)
        return x.outputs[2]
def plain(name,c,rough=.6,metal=0,**k):
    q=N(name);q.b.inputs['Base Color'].default_value=(*c,1);q.b.inputs['Roughness'].default_value=rough;q.b.inputs['Metallic'].default_value=metal
    for a,v in k.items(): q.b.inputs[a.replace('_',' ')].default_value=v
    return q.m
def texm(name,t,size,tint=None,tf=1,sat=1,val=1,nor=1,dirt=0,green=False,rough=None,rot=0):
    q=N(name);g=q.n('ShaderNodeNewGeometry');mp=q.n('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/size,)*3;mp.inputs['Rotation'].default_value=(0,0,rot);q.l(g.outputs['Position'],mp.inputs[0])
    def I(s,data):
        x=q.n('ShaderNodeTexImage');x.image=img(f'{t}_{s}',data);x.projection='BOX';x.projection_blend=.05;q.l(mp.outputs[0],x.inputs[0]);return x.outputs[0]
    d=I('diff',False);h=q.n('ShaderNodeHueSaturation',i_Saturation=sat,i_Value=val);q.l(d,h.inputs['Color']);c=h.outputs[0]
    if green:
        sp=q.n('ShaderNodeSeparateColor',mode='HSV');q.l(d,sp.inputs[0]);r=q.n('ShaderNodeMapRange');r.inputs[1].default_value=.16;r.inputs[2].default_value=.3;q.l(sp.outputs[1],r.inputs[0]);c=q.mix(c,(.045,.075,.018),r.outputs[0])
    if tint: c=q.mix(c,tint,tf,'MULTIPLY' if tf==1 else 'MIX')
    if dirt:
        n=q.n('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.35;n.inputs['Detail'].default_value=8;q.l(g.outputs['Position'],n.inputs[0]);r=q.n('ShaderNodeMapRange');r.inputs[1].default_value=.35;r.inputs[2].default_value=.75;r.inputs[3].default_value=0;r.inputs[4].default_value=dirt;q.l(n.outputs[0],r.inputs[0]);c=q.mix(c,(.55,.52,.47),r.outputs[0],'MULTIPLY')
    q.l(c,q.b.inputs['Base Color'])
    if rough is None:q.l(I('rough',True),q.b.inputs['Roughness'])
    else:q.b.inputs['Roughness'].default_value=rough
    # bump from displacement works on every box-projected face
    b=q.n('ShaderNodeBump');b.inputs['Strength'].default_value=min(1,.6*nor);b.inputs['Distance'].default_value=.012*nor;q.l(I('disp',True),b.inputs['Height']);q.l(b.outputs[0],q.b.inputs['Normal']);return q.m
def asphalt(name):
    q=N(name);g=q.n('ShaderNodeNewGeometry')
    def no(sc,det,a,b,c,d):
        n=q.n('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det;q.l(g.outputs['Position'],n.inputs[0]);r=q.n('ShaderNodeMapRange')
        for i,v in enumerate((a,b,c,d)):r.inputs[i+1].default_value=v
        q.l(n.outputs[0],r.inputs[0]);return r.outputs[0]
    v=q.n('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=130;q.l(g.outputs['Position'],v.inputs[0]);sp=q.n('ShaderNodeSeparateColor');q.l(v.outputs['Color'],sp.inputs[0])
    c=q.mix((.040,.040,.041),(.135,.132,.126),sp.outputs[0]);c=q.mix(c,(.45,.45,.45),no(.5,7,.42,.72,0,.75),'MULTIPLY');c=q.mix(c,(.11,.10,.085),no(1.7,9,.55,.75,0,.5))
    q.l(c,q.b.inputs['Base Color']);q.l(no(.8,6,.3,.7,.72,.95),q.b.inputs['Roughness']);b=q.n('ShaderNodeBump');b.inputs['Strength'].default_value=.55;b.inputs['Distance'].default_value=.004;q.l(v.outputs['Distance'],b.inputs['Height']);q.l(b.outputs[0],q.b.inputs['Normal']);return q.m
def leafm(name,c1,c2,tr=.45):
    q=N(name);o=q.n('ShaderNodeObjectInfo');a=q.n('ShaderNodeAttribute',attribute_name='rnd');ad=q.n('ShaderNodeMath',operation='ADD');q.l(o.outputs['Random'],ad.inputs[0]);q.l(a.outputs['Fac'],ad.inputs[1]);fr=q.n('ShaderNodeMath',operation='FRACT');q.l(ad.outputs[0],fr.inputs[0])
    c=q.mix(c1,c2,fr.outputs[0]);q.l(c,q.b.inputs['Base Color']);q.b.inputs['Roughness'].default_value=.45;q.b.inputs['Specular IOR Level'].default_value=.35
    t=q.n('ShaderNodeBsdfTranslucent');h=q.n('ShaderNodeHueSaturation',i_Saturation=1.15,i_Value=1.7);q.l(c,h.inputs['Color']);q.l(h.outputs[0],t.inputs[0]);m=q.n('ShaderNodeMixShader');m.inputs[0].default_value=tr;q.l(q.b.outputs[0],m.inputs[1]);q.l(t.outputs[0],m.inputs[2]);q.l(m.outputs[0],q.t.nodes['Material Output'].inputs[0]);return q.m
class Mesh:
    "one mesh, many quads, one material slot per material"
    def __init__(s,name): s.name=name;s.v=[];s.f=[];s.mi=[];s.mats=[]
    def mat(s,m):
        if m not in s.mats:s.mats.append(m)
        return s.mats.index(m)
    def poly(s,p,m): i=len(s.v);s.v+=[tuple(q) for q in p];s.f.append(tuple(range(i,i+len(p))));s.mi.append(s.mat(m))
    def box(s,c,d,m,r=0):
        x,y,z=[a/2 for a in d];co,si=math.cos(r),math.sin(r)
        P=[(c[0]+a*co-b*si,c[1]+a*si+b*co,c[2]+e) for a in(-x,x) for b in(-y,y) for e in(-z,z)]
        for f in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)): s.poly([P[i] for i in f],m)
    def done(s,bevel=0):
        me=bpy.data.meshes.new(s.name);me.from_pydata(s.v,[],s.f)
        for m in s.mats:me.materials.append(m)
        me.polygons.foreach_set('material_index',s.mi);me.update();o=link(bpy.data.objects.new(s.name,me))
        if bevel:
            import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5);b.to_mesh(me);b.free();mo=o.modifiers.new('b','BEVEL');mo.width=bevel;mo.segments=2
        return o
def clean(r): r=[tuple(p) for p in r];return r[:-1] if r[0]==r[-1] else r
from mathutils.geometry import delaunay_2d_cdt
SL=[]
def slab(M,poly,z0,z1,m,side=None):
    rs=[clean(r) for r in poly];fl=[];fc=[]
    for r in rs:fc.append(list(range(len(fl),len(fl)+len(r))));fl+=[Vector(p) for p in r]
    v,_,tri,_,_,_=delaunay_2d_cdt(fl,[],fc,3 if len(rs)>1 else 1,1e-4);area=0
    for t in tri:
        a,b,c=[tuple(v[i]) for i in t][:3];q=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);area+=abs(q)/2
        if q<0:b,c=c,b
        M.poly([(*a,z1),(*b,z1),(*c,z1)],m)
    sh=lambda r:abs(sum(r[i][0]*r[(i+1)%len(r)][1]-r[(i+1)%len(r)][0]*r[i][1] for i in range(len(r))))/2
    want=sh(rs[0])-sum(map(sh,rs[1:]));SL.append((area,want))
    if abs(area-want)>.02+.001*want:print('AREA MISMATCH',round(area,2),round(want,2),rs[0][:2])
    for r in rs:
        for i in range(len(r)): a,b=r[i],r[(i+1)%len(r)];M.poly([(*a,z0),(*b,z0),(*b,z1),(*a,z1)],side or m)
# scatter: instances of objects on points
_g={}
def scatter(name,pts,rot,sc,objs):
    me=bpy.data.meshes.new(name);me.vertices.add(len(pts));me.vertices.foreach_set('co',np.asarray(pts,np.float32).ravel())
    a=me.attributes.new('rot','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',np.asarray(rot,np.float32).ravel());a=me.attributes.new('sc','FLOAT','POINT');a.data.foreach_set('value',np.asarray(sc,np.float32).ravel())
    o=link(bpy.data.objects.new(name,me));c=bpy.data.collections.new(name+'_src')
    for x in objs:c.objects.link(x)
    g=bpy.data.node_groups.new(name,'GeometryNodeTree');g.interface.new_socket('G',in_out='INPUT',socket_type='NodeSocketGeometry');g.interface.new_socket('G',in_out='OUTPUT',socket_type='NodeSocketGeometry')
    nn=g.nodes.new;L=g.links.new;i=nn('NodeGroupInput');u=nn('NodeGroupOutput');ip=nn('GeometryNodeInstanceOnPoints');ci=nn('GeometryNodeCollectionInfo');ci.inputs['Collection'].default_value=c;ci.inputs['Separate Children'].default_value=True;ci.inputs['Reset Children'].default_value=True
    r=nn('GeometryNodeInputNamedAttribute');r.data_type='FLOAT_VECTOR';r.inputs[0].default_value='rot';e=nn('FunctionNodeEulerToRotation');s=nn('GeometryNodeInputNamedAttribute');s.data_type='FLOAT';s.inputs[0].default_value='sc'
    L(r.outputs[0],e.inputs[0]);L(e.outputs[0],ip.inputs['Rotation']);L(s.outputs[0],ip.inputs['Scale']);L(i.outputs[0],ip.inputs['Points']);L(ci.outputs[0],ip.inputs['Instance']);ip.inputs['Pick Instance'].default_value=True;L(ip.outputs[0],u.inputs[0])
    o.modifiers.new('g','NODES').node_group=g;return o
def src(name,V,F,m,rnd=None):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(map(float,v)) for v in V],[],F);me.materials.append(m)
    if rnd is not None:a=me.attributes.new('rnd','FLOAT','FACE');a.data.foreach_set('value',np.asarray(rnd,np.float32))
    return bpy.data.objects.new(name,me)
LEAF=np.array([(0,0,0),(-.38,.25,.08),(-.42,.55,.07),(0,1.05,-.1),(.42,.55,.07),(.38,.25,.08),(0,.5,-.02)]);LF=[(0,6,2,1),(0,5,4,6),(6,3,2),(6,4,3)]
def eul(rx,ry,rz):
    cx,sx,cy,sy,cz,sz=np.cos(rx),np.sin(rx),np.cos(ry),np.sin(ry),np.cos(rz),np.sin(rz);z=np.zeros_like(cx)
    return np.stack([np.stack([cy*cz,sx*sy*cz-cx*sz,cx*sy*cz+sx*sz],-1),np.stack([cy*sz,sx*sy*sz+cx*cz,cx*sy*sz-sx*cz],-1),np.stack([-sy,sx*cy,cx*cy],-1)],1)
def leaves(name,P,R,sz,m):
    "many real leaves in one mesh"
    n=len(P);V=(np.einsum('nij,kj->nki',R,LEAF)*np.asarray(sz).reshape(-1,1,1)+np.asarray(P)[:,None]).reshape(-1,3)
    me=bpy.data.meshes.new(name);me.vertices.add(len(V));me.vertices.foreach_set('co',V.astype(np.float32).ravel())
    ls=[];st=[];c=0
    for f in LF: st.append(c);c+=len(f);ls+=f
    lo=(np.array(ls)[None]+np.arange(n)[:,None]*7).ravel();me.loops.add(len(lo));me.loops.foreach_set('vertex_index',lo.astype(np.int32));ss=(np.array(st)[None]+np.arange(n)[:,None]*c).ravel();me.polygons.add(len(ss));me.polygons.foreach_set('loop_start',ss.astype(np.int32))
    a=me.attributes.new('rnd','FLOAT','FACE');a.data.foreach_set('value',np.repeat(rng.random(n),4).astype(np.float32));me.materials.append(m);me.update(calc_edges=True);me.validate();return bpy.data.objects.new(name,me)
def tree(name,h,r,trunk,ncl,nleaf,ls,ml,mb,base=None,flat=1.0,seed=1,flower=None):
    "broadleaf tree: crown clusters joined to the trunk by the shortest natural path, pipe-model thickness"
    g=np.random.default_rng(seed);b=base or h*.28;cz=(h+b)/2;rz=(h-b)/2
    lob=g.normal(size=(9,3));lob/=np.linalg.norm(lob,axis=1)[:,None]
    C=[]
    while len(C)<ncl:
        d=g.normal(size=3);d/=np.linalg.norm(d);k=.72+.3*max(0,(lob@d).max()-.55)/.45;q=g.random()**(1/2.6)*k
        C.append((d[0]*r*q,d[1]*r*q,cz+d[2]*rz*q*flat))
    C=np.array(C);nodes=[np.array((0,0,0.))];par=[-1];pl=[0.]
    top=b+rz*1.1;k=int(top/.35)
    for i in range(1,k+1): nodes.append(np.array((.10*math.sin(i*.5+seed)*i*.12,.1*math.cos(i*.4+seed)*i*.12,top*i/k)));par.append(i-1);pl.append(top*i/k)
    low=int(b*.8/.35)
    for c in C[np.argsort(np.linalg.norm(C-np.array((0,0,b+rz*.5)),axis=1))]:
        A=np.array(nodes);D=np.linalg.norm(A-c,axis=1);cost=D+.35*np.array(pl)+np.where(A[:,2]>c[2]+.1,2.,0);cost[:low]=1e9;j=int(np.argmin(cost));L=D[j];s=max(1,int(L/.3));a=A[j];q=j
        for t in range(1,s+1):
            f=t/s;p=a+(c-a)*f;p[2]+=.12*L*math.sin(math.pi*f);p[:2]+=g.normal(size=2)*.025*(t<s);nodes.append(p);par.append(q);pl.append(pl[q]+L/s);q=len(nodes)-1
    A=np.array(nodes);n=len(A);w=np.zeros(n);kids=[[] for _ in range(n)]
    for i in range(1,n):kids[par[i]].append(i)
    for i in range(n-1,-1,-1): w[i]+= .006**2.35 if not kids[i] else 0; (par[i]>=0) and w.__setitem__(par[i],w[par[i]]+w[i])
    R=w**(1/2.35);R*=trunk/R[1];R=np.maximum(R,.005);R[0]=trunk*1.45;R[1]=trunk*1.1
    cu=bpy.data.curves.new(name+'_w','CURVE');cu.dimensions='3D';cu.bevel_depth=1;cu.bevel_resolution=2;cu.materials.append(mb);seen=set()
    for i in range(n):
        for c0 in kids[i]:
            if kids[i] and c0!=max(kids[i],key=lambda x:R[x]) or i==0:
                ch=[i,c0]
                while kids[ch[-1]]: ch.append(max(kids[ch[-1]],key=lambda x:R[x]))
                sp=cu.splines.new('POLY');sp.points.add(len(ch)-1)
                for p,x in zip(sp.points,ch): p.co=(*A[x],1);p.radius=min(R[x],R[c0]*1.1) if x==i and i else R[x]
    wood=bpy.data.objects.new(name+'_w',cu)
    m=nleaf//ncl;P=np.repeat(C,m,0)+g.normal(size=(ncl*m,3))*np.array((.30,.30,.2))*(r/3.2)**.5;out=P-np.array((0,0,cz-rz*.4));yaw=np.arctan2(out[:,1],out[:,0])-math.pi/2+g.normal(size=len(P))*.8
    L=leaves(name+'_l',P,eul(-.55+g.normal(size=len(P))*.5,g.normal(size=len(P))*.45,yaw),ls*(.7+.6*g.random(len(P))),ml)
    co=bpy.data.collections.new(name);co.objects.link(wood);co.objects.link(L)
    if flower:
        q=P[g.random(len(P))<.45]+g.normal(size=(1,3))*.02;co.objects.link(leaves(name+'_f',q,eul(g.normal(size=len(q)),g.normal(size=len(q)),g.random(len(q))*6.3),np.full(len(q),.055),flower))
    return co
def inst(c,x,y,z=0,s=1,rz=0,sz=None):
    e=link(bpy.data.objects.new('i_'+c.name,None));e.instance_type='COLLECTION';e.instance_collection=c;e.location=(x,y,z);e.scale=(s,s,sz or s);e.rotation_euler[2]=rz;return e
