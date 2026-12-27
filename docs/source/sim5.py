# 2F: each temporary space tested with the other one occupied and all neighbours parked
import sys
from sim2 import *
sel=sys.argv[1:]
def ras2(name,free):
    c=27.7+(2.35 if free=='right' else -2.35);x0,x1=(27.1,b[2]) if free=='right' else (b[0],28.3)
    A=unary_union([lane,box(x0,7.05,x1,14.4)]).buffer(.13).buffer(-.13).difference(unary_union([walk,st]).buffer(-.01)).buffer(.01)
    A=unary_union([A,box(96.05,-14,99.25,-12)]).difference(box(*((27.7-2.35-1,8.3,27.7-2.35+1,14) if free=='right' else (27.7+2.35-1,8.3,27.7+2.35+1,14))))
    im=Image.new('L',(2560,800),0);d=ImageDraw.Draw(im);T=lambda r:[((x+22)*20,(y+14)*20) for x,y in r]
    for g in getattr(A,'geoms',[A]):
        d.polygon(T(g.exterior.coords),fill=1)
        for h in g.interiors:d.polygon(T(h.coords),fill=0)
    np.array(im,dtype=np.uint8).tofile(name);return c
J=[];N=[]
for side in('left','right'):
    c=ras2(f'g_{side}.bin',side)
    for n,v in V.items():
        if sel and n not in sel:continue
        gy=8.05+.05+v[3]
        for t,a in(('in',(-10,19.4,0,c,gy,90)),('out by Mickiewicza',(c,gy,90,97.65,-6,-90)),('out by Mieroslawskiego',(c,gy,90,-10,19.4,180))):J.append([f'g_{side}.bin',*v,.08,*a]);N.append((side,n,t))
for a,x in zip(N,run(J,8)):print(*a,'|',x)
