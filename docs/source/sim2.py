import json,math,numpy as np,subprocess,sys,pickle
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
from shapely.geometry import Polygon,box,Point,LineString
from shapely.ops import unary_union
D=json.load(open('data.json'));import os;L=D['L'][os.environ.get('LID','2D')];S=Polygon(D['site'][0][0] if isinstance(D['site'][0][0][0],list) else D['site'][0])
U=lambda k:unary_union([Polygon(p[0],p[1:]).buffer(0) for p in L[k]])
lane=unary_union([U('lane'),U('apron')]) if L.get('apron') else U('lane');walk=U('walk');st=unary_union([Polygon(r) for _,r in L['stalls']]);green=U('green')
b=Polygon(L['bay'][0][0]).bounds
trees=unary_union([Point(t[:2]).buffer(1.6) for t in L['kept']])
Z=unary_union([box(45.95,15,56,23),box(54,7.6,63,14),box(57,6.4,66,14),box(86,2.6,101,8),box(97,-13,101,4)]).intersection(green).difference(trees)
def ras(name,path,zones,w=3.5,lo=7.05):
    A=unary_union([lane]+([Z] if zones else [])).buffer(.13).buffer(-.13).difference(unary_union([walk,st]).buffer(-.01)).buffer(.01)
    B=unary_union([box(b[0],lo,b[2],14.4)]+([box(b[0]-2.45,9.3,b[0]+.1,14.4)] if path else []));A=unary_union([A,B,box(96.05,-14,99.25,-12)])
    im=Image.new('L',(2560,800),0);d=ImageDraw.Draw(im);T=lambda r:[((x+22)*20,(y+14)*20) for x,y in r]
    for g in getattr(A,'geoms',[A]):
        d.polygon(T(g.exterior.coords),fill=1)
        for h in g.interiors:d.polygon(T(h.coords),fill=0)
    np.array(im,dtype=np.uint8).tofile(name)
V={'Taxi 4.9':(4.9,1.9,2.9,1.0,4.0),'Van 5.93':(5.93,2.175,3.665,1.25,4.15),'Van 6.97':(6.97,2.175,4.325,1.6,4.9),'Skip truck 7.0':(7.0,2.55,4.0,1.7,5.3),'Truck 8.0':(8.0,2.55,4.5,2.1,5.6)}
def run(J,n=2):
    with ThreadPoolExecutor(n) as e:
        return list(e.map(lambda j:subprocess.run(['./park']+[str(x) for x in j],capture_output=True,text=True).stdout.strip(),J))
def swept(f,v):
    l,w,wb,ro,r=v;out=[]
    for q in open(f):
        x,y,t,_=map(float,q.split());c,s=math.cos(t),math.sin(t)
        out.append(Polygon([(x+a*c-k*s,y+a*s+k*c) for a,k in((-ro,-w/2),(l-ro,-w/2),(l-ro,w/2),(-ro,w/2))]))
    return unary_union([p.union(q).convex_hull for p,q in zip(out,out[1:])]),out
if __name__=='__main__':
    ras('z.bin',True,True);ras('n.bin',True,False);J=[];N=[]
    for n,v in V.items():
        for f in('n.bin','z.bin'):
            J.append([f,*v,.08,26,16.6,0,97.65,-6,-90,'thru_'+n.replace(' ','_')+f[0]]);N.append((n,'drive through',f))
    for a,r in zip(N,run(J)):print(*a,r)
