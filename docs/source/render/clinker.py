# clinker road: seamless herringbone texture + laying plan (sections, edge courses)
import numpy as np,json,math
from PIL import Image
def gf(a,s,mode=None):
    fx=np.fft.rfftfreq(a.shape[1]);fy=np.fft.fftfreq(a.shape[0])[:,None];return np.fft.irfft2(np.fft.rfft2(a)*np.exp(-2*(np.pi*s)**2*(fx**2+fy**2)),a.shape).astype(np.float32)
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
W='/tmp/claude-1000/s/994067559765/scratchpad/';g=np.random.default_rng(5)
n=4;C=80;S=4096;TILE=C*.051           # 20 x 4.7 cm brick + 4 mm joint; tile 4.08 m
u=(np.arange(S)+.5)/S*C;X,Y=np.meshgrid(u,u);i=X.astype(int);j=Y.astype(int);k=(i-j)%(2*n);hz=k<n
al=np.where(hz,k,2*n-1-k);si=np.where(hz,i-al,i)%C;sj=np.where(hz,j,j-al)%C
A=np.where(hz,al+X-i,al+Y-j);B=np.where(hz,Y-j,X-i)       # along 0..4, across 0..1
idd=(sj*C+si)*2+hz;R=g.random((C*C*2+2,6))
def noise(s):
    x=gf(g.normal(size=(S,S)).astype(np.float32),s,mode='wrap');return x/x.std()
fine=noise(1.2);mid=noise(9);big=noise(150);wob=noise(14)*.012
e=np.minimum(np.minimum(A,n-A),np.minimum(B,1-B))+wob      # distance to edge in brick widths
ch=R[:,2][idd]*.012;J=.04+ch;brick=np.clip((e-J)/.03,0,1);rnd=np.clip((e-J)/.13,0,1)
pal=np.array([(.265,.098,.068),(.30,.118,.080),(.225,.080,.060),(.33,.145,.095),(.185,.088,.076),(.130,.098,.098),(.165,.075,.062)])*np.array((.90,1.10,1.06));pr=[.27,.22,.17,.10,.11,.06,.07]
ci=g.choice(len(pal),len(R),p=pr);col=(pal[ci]*(.86+.28*R[:,3:4]))[idd]
col=col*(1+.07*fine+.09*mid)[...,None]*(1-.10*np.clip(big,-1.5,1.5))[...,None];col*=(.80+.20*rnd)[...,None]
moss=np.clip(noise(60)*.8-.55,0,1)[...,None];jo=np.array((.050,.042,.034))*(1+.25*fine)[...,None];jo=jo*(1-moss)+np.array((.045,.065,.018))*moss
col=np.clip(jo*(1-brick[...,None])+col*brick[...,None],.004,1)
srgb=np.where(col<.0031308,col*12.92,1.055*col**(1/2.4)-.055);Image.fromarray((srgb*255).astype(np.uint8)).save(W+'ph/a/tex/clinker_diff.png')
tilt=((A/n-.5)*(R[:,4][idd]-.5)+(B-.5)*(R[:,5][idd]-.5)*.6)*.22
h=.12+.62*rnd**.5+brick*(.14*(R[:,1][idd]-.5)+tilt+.012*fine+.02*mid);h=np.clip(h,0,1);Image.fromarray((h*65535).astype(np.uint16)).save(W+'ph/a/tex/clinker_disp.png')
# --- laying plan
L=json.load(open(W+'work/data.json'))['L']['2F'];U=[Polygon(p[0],p[1:]).buffer(0) for p in L['lane']+L['bay']]
KB=unary_union(U).buffer(.01,join_style=2).buffer(-.01,join_style=2);KB=max(getattr(KB,'geoms',[KB]),key=lambda x:x.area)
U+=[Polygon([(-23,16.5),(-18.8,16.5),(-18.8,21.35),(-23,21.35)]),Polygon([(95.9,-20),(99.35,-20),(99.2,-12),(95.96,-12)])]
lane=unary_union(U).buffer(.01,join_style=2).buffer(-.01,join_style=2);print('lane',lane.geom_type,round(lane.area,1));lane=max(lane.geoms,key=lambda x:x.area) if lane.geom_type!='Polygon' else lane
rd=L['road']
def left(a,b):  # half plane left of a->b
    a,b=np.array(a),np.array(b);t=(b-a)/np.linalg.norm(b-a);m=np.array((-t[1],t[0]));p=a-t*400;q=b+t*400;return Polygon([p,q,q+m*900,p+m*900])
west1,west2,west3=left(rd['i1'],rd['o1']),left(rd['i2'],rd['o2']),left(rd['i3'],rd['o3']);low=box(-50,-50,200,-5.2)
ang=lambda a,b:math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
f=lane.buffer(-.216,join_style=2,mitre_limit=3);sec=[(f&west1,0),((f-west1)&west2,ang(rd['o1'],rd['o2'])),((f-west2)&west3-west1,ang(rd['o2'],rd['o3'])),((f-west3)-low,103.1),((f-west3)&low,90)]
polys=lambda s:[p for p in getattr(s,'geoms',[s]) if p.geom_type=='Polygon' and p.area>1e-3]
rg=lambda p:[[list(c) for c in r.coords] for r in[p.exterior,*p.interiors]]
out={'tile':TILE,'field':[[rg(p),a] for s,a in sec for p in polys(s)],'bricks':[]}
print('field',round(f.area,2),round(sum(s.area for s,_ in sec),2),[round(a,1) for _,a in sec])
for off,wd in((.105,.105),(.187,.047)):
    for p in polys(lane.buffer(-off,join_style=2,mitre_limit=3)):
        c=np.array(p.exterior.simplify(.002).coords)[:-1];m=len(c);d=np.roll(c,-1,0)-c;an=np.arctan2(d[:,1],d[:,0]);turn=np.abs((an-np.roll(an,1)+np.pi)%(2*np.pi)-np.pi);cor=[q for q in range(m) if turn[q]>.3] or [0]
        for a,b in zip(cor,cor[1:]+[cor[0]+m]):
            q=c[[x%m for x in range(a,b+1)]];s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];N=max(1,round(s[-1]/.204));t=np.linspace(0,s[-1],N+1);P=np.c_[np.interp(t,s,q[:,0]),np.interp(t,s,q[:,1])]
            for v,w in zip(P,P[1:]):
                l=math.dist(v,w)
                if l>.03:out['bricks'].append([*((v+w)/2).round(4).tolist(),round(l-.005,4),wd,math.atan2(w[1]-v[1],w[0]-v[0])])
out['lane']=[rg(lane)];out['kerb']=[rg(KB)];print('edge bricks',len(out['bricks']));json.dump(out,open('clinker.json','w'))
