import sys,os,sim2
from sim2 import *
w=b[2]-b[0];gx=(b[0]+b[2])/2
if sys.argv[1]=='make':
    v=V['Van 5.93'];ras('z.bin',False,True,w);gy=7.05+.12+1.25+.15
    print(run([['z.bin',*v,.08,30,17,0,97.65,-6,-90,'a.txt'],['z.bin',*v,.08,gx,gy,90,97.65,-6,-90,'b.txt']]))
    u=unary_union([swept(f,v)[0] for f in('a.txt','b.txt') if os.path.exists(f)]).buffer(.3).intersection(unary_union([Z,lane]).buffer(.02)).buffer(3).buffer(-3).intersection(unary_union([Z,lane]).buffer(.02)).difference(unary_union([st,walk]).buffer(.05)).buffer(-.3).buffer(.3)
    json.dump([[list(map(lambda c:round(c,3),q)) for q in g.exterior.coords] for g in getattr(u,'geoms',[u]) if g.area>.5],open('sweep.json','w'))
else:
    ras('fw.bin',True,False,w);ras('fk.bin',False,False,w);J=[];N=[]
    for n,v in V.items():
        gy=7.05+.12+v[3]+.15
        for f,t in(('fk','in, neighbours parked'),('fw','in, one neighbour space empty')):J.append([f+'.bin',*v,.08,-10,19.4,0,gx,gy,90,f'{f}_{n.replace(" ","_")}.txt']);N.append((n,t))
        J.append(['fk.bin',*v,.08,gx,gy,90,97.65,-6,-90]);N.append((n,'out by Mickiewicza'))
        J.append(['fk.bin',*v,.08,30,17,0,97.65,-6,-90]);N.append((n,'drive through past the bay'))
        J.append(['fk.bin',*v,.08,gx,gy,90,-10,19.4,180]);N.append((n,'out by Mieroslawskiego'));J.append(['fw.bin',*v,.08,gx,gy,90,-10,19.4,180]);N.append((n,'out by Mieroslawskiego, neighbour empty'))
    for a,x in zip(N,run(J,4)):print(*a,'|',x)
