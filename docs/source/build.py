import json,math
from shapely.geometry import Polygon,LineString,Point,box,mapping
from shapely.ops import unary_union
SITE=Polygon([(9.87,21.26),(18.95,22.22),(45.34,22.28),(48.28,20.59),(54.5,14.91),(61.21,10.34),(74.39,9.11),(100.84,5.91),(99.74,.72),(99.25,-12.72),(92.83,-12.68),(92.99,0),(-9.1,0.02),(-9.12,7.09),(-7.81,7.08),(-7.82,12.82),(-12.58,12.97),(-12.57,18.64),(-19.54,18.65),(-20.01,21.34)])
PL={'133/3':Polygon([(18.4,-1),(18.4,0),(18.34,21.4),(36.84,21.45),(36.95,.05),(36.95,-1)])}
PL['133/1']=SITE.intersection(Polygon([(-25,-1),(0,-1),(0,0),(.21,21.3),(.21,30),(-25,30)]));PL['133/3']=PL['133/3'].intersection(SITE)
PL['133/4']=SITE.difference(unary_union(list(PL.values())))
P232=Polygon([(-19.47,13.07),(-19.54,18.65),(-12.57,18.64),(-12.58,12.97)])
P135=box(-20,21.2,10.4,22.8)
G1=Polygon([(-12.58,17.52),(-9.46,17.44),(-9.51,12.88),(-12.58,12.97)])
G3=[box(a,11.42,b,17.7) for a,b in((7.31,10.45),(10.45,13.5),(13.5,16.66))]
WALLS=unary_union([LineString([(-9.1,0),(92.99,0)]),LineString([(-9.1,0),(-9.12,7.09),(-7.81,7.08),(-7.82,12.82),(-20,13.05)]),LineString([(-19.91,24.49),(1.96,24.62),(1.87,35.17)])])
PIPES=unary_union([LineString(l) for l in([(-7.8,8),(17.3,7.6),(17.4,3),(91,2.2),(92.3,8.4)],[(4.1,7.8),(4,2.8),(-.3,2.7),(-.4,0)],[(8.4,7.7),(8.3,2.8),(13.9,2.7),(13.9,0)],[(47.2,2.8),(47.2,18.7)])])
STEPS=[box(82.06,0,84.34,.94),box(75.13,0,77.02,.59),box(50.83,0,52.69,1.14),box(92.87,-12.6,94.75,-5.7)]
ST2=[STEPS[1],STEPS[3]]  # 2F assumes the deep steps at 24 and 22 are gone, as in the no. 26 project
OLD=[(7,9.3,3.2),(12.3,8.9,3.4),(20.5,7.6,3.1),(37.5,8,3),(42,9.3,3.4),(51,7,2.4),(58.5,5.5,3.3)]
NEIGH=[(-11,23.6,2.5),(-6.5,23.7,3),(-2,23.6,2.6),(12.5,25.5,2.3),(33,23.2,4.6),(28.5,24.5,2.2,1),(51.5,20.5,2.2,1),(57.5,15.5,2.3,1),(62,12.8,2,1),(65,13,3.4),(71,14,3),(80,12.5,4.2),(87,10.5,4)]
def fillet(P,R):
    out=[P[0]]
    for i in range(1,len(P)-1):
        a,b,c=P[i-1],P[i],P[i+1];r=R[i-1]
        u=(a[0]-b[0],a[1]-b[1]);v=(c[0]-b[0],c[1]-b[1]);lu,lv=math.hypot(*u),math.hypot(*v)
        u=(u[0]/lu,u[1]/lu);v=(v[0]/lv,v[1]/lv);th=math.acos(max(-1,min(1,u[0]*v[0]+u[1]*v[1])))
        t=r/math.tan(th/2);assert t<lu and t<lv,('fillet too big',i,t,lu,lv)
        p=(b[0]+u[0]*t,b[1]+u[1]*t);q=(b[0]+v[0]*t,b[1]+v[1]*t)
        m=(u[0]+v[0],u[1]+v[1]);lm=math.hypot(*m);h=r/math.sin(th/2);C=(b[0]+m[0]/lm*h,b[1]+m[1]/lm*h)
        a0=math.atan2(p[1]-C[1],p[0]-C[0]);a1=math.atan2(q[1]-C[1],q[0]-C[0]);da=(a1-a0+math.pi)%(2*math.pi)-math.pi
        out+=[(C[0]+r*math.cos(a0+da*k/14),C[1]+r*math.sin(a0+da*k/14)) for k in range(15)]
    return out+[P[-1]]
DG=lambda t,o:(48.28+.784*t-.621*o,20.59-.621*t-.784*o)
S2=lambda s,o:(s-.1111*o,10.34-.1118*(s-61.21)-.9938*o)
import os
SH=-1.0
B1=lambda t,o:(61.21+.9957*t-.0929*o,10.34-.0929*t-.9957*o)
B2=lambda t,o:(74.39+.9928*t-.1201*o,9.11-.1201*t-.9928*o)
def isect(a,b,c,d):
    x1,y1,x2,y2,x3,y3,x4,y4=*a,*b,*c,*d;D=(x1-x2)*(y3-y4)-(y1-y2)*(x3-x4)
    p=x1*y2-y1*x2;q=x3*y4-y3*x4;return((p*(x3-x4)-(x1-x2)*q)/D,(p*(y3-y4)-(y1-y2)*q)/D)
def diag(t0,o0,o1,L=6): return Polygon([DG(t0,o0),DG(t0+L,o0),DG(t0+L,o1),DG(t0,o1)])
def row(s,d0,seq):
    out=[]
    for k in seq:
        w={'a':3.6,'c':2.5}[k] if isinstance(k,str) else k
        if isinstance(k,str): out.append((k,box(s,d0,s+w,d0+5)))
        s+=w
    return out,s
def drow(x0,y1,kinds,ang=60):
    # one-way diagonal bays on the right-hand side; y1 = aisle edge. returns stalls, end s, opening strip
    if ang==90: r,x=row(x0,y1-5,kinds);return r,x,None
    a=math.radians(ang);ax=(math.cos(a),-math.sin(a));w=(math.sin(a),math.cos(a));out=[];x=x0;e=x0
    for k in kinds:
        W={'a':3.6,'c':2.5}[k];B=(x,y1-W*w[1]);q=[B,(B[0]+W*w[0],y1)];q+=[(q[1][0]+5*ax[0],q[1][1]+5*ax[1]),(B[0]+5*ax[0],B[1]+5*ax[1])]
        out.append((k,Polygon(q)));e=q[2][0];x+=W/math.sin(a)
    return out,e,box(x0-.2,y1-2.5*w[1]-.02,out[-1][1].bounds[0]+2.5*w[0],y1+.3)
end=(97.75,4.05)
ANG=60
EV=lambda k,v:float(os.environ.get(k,v))
RI=float(os.environ.get('RI','2'));DW=float(os.environ.get('DW','.8'));RX=float(os.environ.get('RX','9'))
def layout(sc,mode):
    L=dict(id=f'{sc}{mode}',stalls=[],bikes=None,paths=[],newtrees=[])
    keep=sc==1; A=mode=='A';tech=mode in 'EF';F2=mode=='F';dw=0 if F2 else DW
    if tech: mode='D'
    d0=20.75 if keep else 19.6
    if mode=='D':
        k=isect((0,17.95),(9,17.95),DG(0,2.72),DG(9,2.72));e=isect(B2(0,1.54),B2(9,1.54),(97.6,9),(97.6,0));q=isect(B1(0,1.54),B1(9,1.54),B2(0,1.54),B2(9,1.54))
        # three parallel cars at no. 24: chain of lane-side edges (start point, angles, gaps)
        LAY=os.environ.get('LAY','arc');Y0=float(os.environ.get('Y0','15.1'));CC=float(os.environ.get('CC','1.7'))
        dg=math.degrees(math.atan2(DG(9,0)[1]-DG(0,0)[1],DG(9,0)[0]-DG(0,0)[0]))
        AN=[dg*.1,dg*.55,dg] if LAY=='arc' else [0,dg,dg]
        ch=[];p=(39.72 if LAY=='arc' else 39.62,Y0)
        for i,an in enumerate(AN):
            u=(math.cos(math.radians(an)),math.sin(math.radians(an)))
            if i:
                de=math.radians(AN[i-1]-an);g=5*math.tan(de/2)+.02;m=math.radians((an+AN[i-1])/2);p=(p[0]+g*math.cos(m),p[1]+g*math.sin(m))
            e2=(p[0]+6*u[0],p[1]+6*u[1]);nn=(u[1],-u[0]);ch.append((p,e2,(e2[0]+2.5*nn[0],e2[1]+2.5*nn[1]),(p[0]+2.5*nn[0],p[1]+2.5*nn[1])));p=e2
        ofs=lambda c,o:[(z[0]-(c[2][0]-c[1][0])/2.5*o,z[1]-(c[2][1]-c[1][1])/2.5*o) for z in c[:2]]
        o2=ofs(ch[1],CC);o3=ofs(ch[2],CC);h=17.0 if LAY=='arc' else (Y0+19.3)/2
        mid=[isect((0,h),(9,h),*o2)]+([isect(*o2,*o3)] if LAY=='arc' else [])+[isect(*o3,B1(0,1.54),B1(9,1.54))]
        pts=[(-20,19.6),(-12,19.6),(-5,18.9),(10.5,18.9),(17,17.0)]+([(33,17.0),(38,h)] if LAY!='arc' else [])+mid+[q,e,(97.6,-12.7)];R=[14,14,8,8]+([20,20] if LAY!='arc' else [])+[8]*len(mid)+[30,6]
        ais=[Polygon([(90,4.05),(94.3,2.9),(95.96,1.4),(95.96,-4),(99.2,-4),(99.7,.8),(100.6,5.6),(92,6.85)]),Polygon([z for c in ch for z in c[:2]]+mid[::-1]+[(39.6,17)]),box(-6.55,16.3,15.5,21.25),box(13.2,14.25,39.6,19.3),box(39.5,17,46,19.3),box(23.4,13.95,25.9,14.3),box(29.5,13.95,34.5,14.3),box(-8,17.4,-5,21.25),Polygon([B1(1,.02),B1(13.5,.02),B1(13.3,3.06),B1(4.8,3.06)]),Polygon([B2(0,.02),B2(12.5,.02),B2(12.5,3.06),B2(-.2,3.06)])]
        W=3.6;AXD=27.7;x1=AXD-W/2;x2=AXD+W/2
        for x0,d0,n in((x1-32.5,11.3,8),(x1-12.5,9.6,1),(x1-10,9.25,3),(x1-2.5,8.95,1),(x2,8.95,2),(x2+5,9.25,2)): r,x=row(x0,d0,'c'*n);L['stalls']+=r
        L['PX']=AXD-.6;L['bay']=box(x1,7.05,x2,14.25);QX=x2+10.02
        L['stalls']+=[('c',box(15.9+6*i,19.3,21.9+6*i,21.8)) for i in range(5)]
        L['stalls']+=[('c',Polygon(c)) for c in ch]
        L['stalls']+=[('c',Polygon([f(t,3.07),f(t+6,3.07),f(t+6,5.57),f(t,5.57)])) for f,t in((B1,SH+6),(B2,SH-1.05),(B2,SH+4.95))]
        
        L['rain']=(40.3,5.4,2.2,1.2);L['newtrees']=[(-1.3,5.2),(1.7,5.3),(1.9,10.0),(23,5.4),(44.6,5.6)]
        if F2:
            # planes (P), silver maples (S), magnolias (M): s, d, crown radius drawn at about 20 years
            NT=[(-.5,10,3.6,'P'),(45,20.5,3.6,'P'),(33.3,7.2,3.1,'S'),(50.3,17.35,3.1,'S'),(-2.6,5.2,1.7,'M'),(1.6,5.3,1.7,'M'),(14.8,4.9,1.7,'M'),(24.6,5.2,1.7,'M'),(30.8,5.2,1.7,'M'),(44.6,5.6,1.7,'M'),(62.4,5.2,1.7,'M')]
            L['newtrees']=[t[:3] for t in NT];L['spec']=[t[3] for t in NT]
            # low path lights 0.25 m off the paving, garden side; 'b' bollard, 'w' step light in the ramp wall at no. 22
            lt=[(s,2.2) for s in(-3.6,1,5.6,10.2,14.8,19.4,24)]+[(s,2.2) for s in(31.4,36,40.6,45.2,49.8,54.4,59)]+[(s,2.2) for s in(68.4,73,77.6,82.2,86.8,91.4)]
            lt+=[(26.85,3.6),(28.55,3.6),(26.85,6.3),(28.55,6.3),(63.95,3.9),(65.65,3.9),(-6.35,4.2),(-6.35,7.2),(-6.35,10)]
            L['lights']=[(*p,'b') for p in lt]+[(94.76,q,'w') for q in(-6.3,-8.3,-10.3,-12.2)]+[(23.35,7.0,'c'),(32.05,7.0,'c')]
            L['hammock']=[(7,9.3),(12.3,8.9)]
            # 2F: road outline first. Constant width per section, straight kerbs, one angle per bend.
            F=14.25;WA=EV('WA','5.0');W2=EV('W2','3.5');W3=EV('W3','3.0');TH=math.radians(EV('TH','29'));N=F+WA;XI=95.96;RO=EV('RO','1')
            c,sn=math.cos(TH),math.sin(TH);B0=(45.5,F-2.5);f0=(B0[0]+2.5*sn,B0[1]+2.5*c)
            al=lambda t,o:(f0[0]+c*t+sn*o,f0[1]-sn*t+c*o)     # along the angled cars, o = into the road
            sl2=-.1115;q=math.hypot(1,sl2);uu=(1/q,sl2/q);at=lambda t,o:(65.7+uu[0]*t-uu[1]*o,6.88+uu[1]*t+uu[0]*o)  # along the cars at 22A/22
            L['stalls']=[]
            BX0,BX1=x1-2.5,x2+2.5;AXB=(BX0+BX1)/2;assert abs(AXB-27.7)<.001   # centred on the door axis of no. 26
            L['bay']=unary_union([box(BX0,7.05,BX1,F).buffer(-1.5).buffer(1.5,quad_segs=12),box(BX0,10,BX1,F)])
            L['temp']=[box(AXB+q*2.35-1.5,8.05,AXB+q*2.35+1.5,14.05) for q in(-1,1)]
            tn=math.tan(TH);S0=13.4;SE=S0+(16.25-F)/tn;sh=WA*math.tan(TH/2);fr=16.25-2.5*tn   # diagonal at no. 28: both kerbs at the same angle
            for x0,d0,n in((x1-32.5,11.25,8),(S0,fr-5,1),(x1-10,F-5,3),(BX1,F-5,3)): r,x=row(x0,d0,'c'*n);L['stalls']+=r
            L['apron']=unary_union([Polygon([(S0,fr),(S0+2.5,fr),(S0,16.25)]),Polygon([(S0+2.5,F),(SE,F),(S0+2.5,fr)])])
            L['stalls']+=[('c',box(18.4+6*i,N,24.4+6*i,N+2.5)) for i in range(4)]+[('c',box(39.5,F-2.5,45.5,F))]
            L['stalls']+=[('c',Polygon([al(6*i,0),al(6*i+6,0),al(6*i+6,-2.5),al(6*i,-2.5)])) for i in range(2)]
            L['stalls']+=[('c',Polygon([at(6*i,0),at(6*i+6,0),at(6*i+6,-2.5),at(6*i,-2.5)])) for i in range(3)]
            L22a=lambda x:6.88+sl2*(x-65.7)
            i1=isect((0,F),(9,F),al(0,0),al(9,0));i2=isect(al(0,0),al(9,0),at(0,0),at(9,0));XC=EV('XC','94.3');KY=EV('KY','-5.2');TOP=1.94;i3=isect(at(0,0),at(9,0),(XC,TOP),(95.96,KY))
            o1=isect((0,N),(9,N),al(0,W2),al(9,W2));o2=isect(al(0,W2),al(9,W2),at(0,W3),at(9,W3));xs=EV('XS','1');o3=isect(at(0,W3),at(9,W3),(99.2+.52*xs,.72),(99.2,-12.7))
            inner0=fillet([(-6.6,16.25),(S0,16.25),(SE,F),i1,i2,(80,L22a(80))],[.5,.5,2,2])
            for RX2 in [x/10 for x in range(60,5,-1)]:   # largest exit curve that clears the square walkway corner
                try: arc=fillet([(80,L22a(80)),i3,(95.96,KY)],[RX2])
                except AssertionError: continue
                if arc[-2][1]>TOP+.1: break   # the curve ends just above the square walkway corner
            L['rx']=RX2
            inner=[(-20.1,17.42),(-6.6,17.42)]+inner0[:-1]+arc[1:]+[(95.96,-12.7)]
            outer=fillet([(-20.1,21.25),(S0+sh,21.25),(SE+sh,N),o1,o2,o3,(99.2,-12.7)],[2,.5,4,4,RO])
            L['tlane']=Polygon(inner+outer[::-1]);assert L['tlane'].is_valid,'lane outline'
            L['slack']=round(L['tlane'].difference(SITE.union(P232)).area,2);L['road']=dict(o1=o1,o2=o2,o3=o3,i1=i1,i2=i2,i3=i3,W=[WA,W2,W3])
            L22=lambda x:6.88+sl2*(x-65.7);h=F+WA/2
            pts=[(-20,19.6),(-12,19.6),(-5,18.75),(S0+sh/2,18.75),(SE+sh/2,h),isect((0,h),(9,h),al(0,W2/2),al(9,W2/2)),isect(al(0,W2/2),al(9,W2/2),at(0,W3/2),at(9,W3/2)),isect(at(0,W3/2),at(9,W3/2),(XC+1.75,TOP),(95.96+1.63,KY)),(95.96+1.63,KY-.5),(95.96+1.63,-12.7)];R=[14,14,4,4,8,8,EV('RC','3.5'),6]
        elif tech:
            # 2E: every kerb is a straight line; bends are single angles with a rounded corner
            F=14.25;N=19.55;V=(54.5,14.91);C0=(43.2,N)
            a2=math.degrees(math.atan2(V[1]-C0[1],V[0]-C0[0]));a3=math.degrees(math.atan2(10.34-V[1],61.21-V[0]))
            ch=[];p=(39.5,F);AN=[0,a2,a3]   # cars parallel to the opposite kerb
            for i,an in enumerate(AN):
                u=(math.cos(math.radians(an)),math.sin(math.radians(an)))
                if i:
                    de=math.radians(AN[i-1]-an);g=5*math.tan(de/2)+.02;m=math.radians((an+AN[i-1])/2);p=(p[0]+g*math.cos(m),p[1]+g*math.sin(m))
                e2=(p[0]+6*u[0],p[1]+6*u[1]);nn=(u[1],-u[0]);ch.append((p,e2,(e2[0]+2.5*nn[0],e2[1]+2.5*nn[1]),(p[0]+2.5*nn[0],p[1]+2.5*nn[1])));p=e2
            sl2=-.1115;L22=lambda x:6.88+sl2*(x-65.7);A22=(60,L22(60));B22=(90,L22(90));uu=(math.cos(math.atan(sl2)),math.sin(math.atan(sl2)))
            L['stalls']=[]
            for x0,d0,n in((x1-32.5,11.25,9),(x1-10,F-5,4),(x2,F-5,4)): r,x=row(x0,d0,'c'*n);L['stalls']+=r
            L['stalls']+=[('c',box(18.4+6*i,N,24.4+6*i,N+2.5)) for i in range(4)]+[('c',Polygon(c)) for c in ch]
            at=lambda t,o:(65.7+uu[0]*t+uu[1]*o,L22(65.7)+uu[1]*t-uu[0]*o)
            L['stalls']+=[('c',Polygon([at(6*i,0),at(6*i+6,0),at(6*i+6,2.5),at(6*i,2.5)])) for i in range(3)]
            k1=isect(*ch[0][:2],*ch[1][:2]);k2=isect(*ch[1][:2],*ch[2][:2]);lo=lambda x:L22(x)-DW;k3=isect(*ch[2][:2],(60,lo(60)),(90,lo(90)));j0=at(-.02,0);j1=at(-.02,DW);k4=isect(A22,B22,(94.52,2.38),(95.97,.93))
            inner=[(-20.1,17.42),(-6.6,17.42)],[(-6.6,16.25),(15.9,16.25),(15.9,F)],fillet([(39.5,F),k1,k2,k3,j1],[2.5,2.5,RI]),fillet([j0,k4,(95.9,1.0)],[RX]),[(95.9,-12.7)]
            outer=[(-20.1,21.4),(9.87,21.26)]+fillet([(9.87,21.26),(16.24,21.26),(17.95,N),C0,V],[1,1,3.5])+[(61.21,10.34),(74.39,9.11),(100.84,5.91),(99.74,.72),(99.25,-12.7)]
            L['tlane']=Polygon(sum([list(q) for q in inner],[])+outer[::-1]);assert L['tlane'].is_valid,'lane outline'
            off=lambda c,o:[(z[0]-(c[2][0]-c[1][0])/2.5*o,z[1]-(c[2][1]-c[1][1])/2.5*o) for z in c[:2]]
            c2,c3=off(ch[1],1.9),off(ch[2],1.95);l2=[(A22[0]-uu[1]*1.51,A22[1]+uu[0]*1.51),(B22[0]-uu[1]*1.51,B22[1]+uu[0]*1.51)]
            pts=[(-20,19.6),(-12,19.6),(-5,18.8),(11.6,18.8),(19,16.95),isect((0,16.95),(9,16.95),*c2),isect(*c2,*c3),isect(*c3,*l2),isect(*l2,(97.6,9),(97.6,0)),(97.6,-12.7)];R=[14,14,8,8,8,8,8,6]
    elif mode=='C':
        k=isect((0,18.05),(9,18.05),DG(0,2.72),DG(9,2.72));j=isect(DG(0,2.72),DG(9,2.72),S2(61,2.3),S2(90,2.3));e=isect(S2(61,2.1),S2(90,2.1),(97.75,9),(97.75,0))
        pts=[(-20,d0),(-12,d0),(-3,19.6 if keep else 19.25),(14.5,19.6 if keep else 19.25),(20,18.05),k,j,S2(67.6,4.25),S2(79.8,4.25),S2(86,2.1),e,(97.75,-12.7)]
        R=[14,14,8,8,8,8,8,14,14,6];rim=[]
        if keep:
            r,x=row(-4.3,11.3,'accc');L['stalls']+=r;ais=[box(-9.4,16.3,7.2,21.25)];n2='c'*(5 if ANG==60 else 6)
        else:
            r,x,o=drow(-4.6 if ANG==60 else -4.3,17.25,'a'+'c'*(5 if ANG==60 else 6),ANG);L['stalls']+=r;rim+=[o];ais=[box(-7.7,17.25,17.5,21.25)];n2='c'*(5 if ANG==60 else 6)
        lo=15.55
        r,x,o=drow(18.2,lo,n2,ANG);L['stalls']+=r;rim+=[o]
        ais+=[box(17.4,lo,46,19.6),box(17.0,17.9,20,21.25)]
        if ANG==60: ais+=[g for g in rim]
        for i in range(4): L['stalls']+=[('c',box(20.6+6*i,19.62,26.6+6*i,22.12))]
        L['stalls']+=[('c',diag(1.25,4.35,6.85)),('c',diag(7.25,4.35,6.85))]
        for i in range(2): L['stalls']+=[('c',Polygon([S2(67.8+6*i,.05),S2(73.8+6*i,.05),S2(73.8+6*i,2.55),S2(67.8+6*i,2.55)]))]
        ais+=[Polygon([S2(67.8,2.55),S2(79.8,2.55),S2(79.8,5.7),S2(67.8,5.7)])]
        L['bay']=box(34.8,12.55,44.8,15.55);L['paths']+=[box(34.6,2.5,35.9,12.6)]
        L['rain']=(31,6.5,2.5,1.4)
        L['newtrees']=[(-1.3,5.2),(1.7,5.3),(26,5.7),(44.8,5.6)]+([(22,6)] if 0 else [])
    elif A:
        k=isect((0,18.8),(9,18.8),DG(0,2.6),DG(9,2.6));j=isect(DG(0,2.6),DG(9,2.6),S2(61,2.1),S2(90,2.1));e=isect(S2(61,2.1),S2(90,2.1),(97.75,9),(97.75,0))
        pts=[(-20,d0),(-12,d0),(-4 if not keep else 0,19.6 if keep else 18.8)]
        if keep: pts+=[(19,19.6),(27,18.8)]
        pts+=[k,j,e,(97.75,-12.7)];R=[14,14]+([30,30] if keep else [])+[8,14,6]
        if keep: ais=[box(-9.4,16.3,7.2,21.25),box(17.0,16.1,46,21.3)]
        else: ais=[box(-7.7,16.3,10,21.25),box(10,16.1,46,21.3)]
        if keep:
            s,x=row(-4.3,11.3,'accc');L['stalls']+=s
            s,x=row(17.1,11.3,'ccc');L['stalls']+=s;b=x
            s,x=row(b+10,11.3,'ccc');L['stalls']+=s
        else:
            s,x=row(-4.3,11.3,'a'+'c'*9);L['stalls']+=s;b=x+5
            s,x=row(b+10,11.3,'ccc');L['stalls']+=s
        L['stalls']+=[('c',diag(1,4.35,6.85)),('c',diag(7,4.35,6.85))]
        L['bay']=box(b,13.1,b+10,16.1);L['paths']+=[box(b+1.6,2.5,b+3.1,13.1)]
        L['rain']=(31 if keep else 32.3,6.3,2.7,1.5)
        L['newtrees']=[(-1.3,5.2),(1.7,5.3),(24.3,6) if keep else (23.6,9.2),(44.8,5.6)]+([(24.9-2,10.0)] if keep else [(24.3,13.4),(25.3,5.6),(1.9,10),(16.9,10.1)])
    else:
        o2=5.1
        k=isect((0,13.8),(9,13.8),DG(0,o2),DG(9,o2));m=DG(7.5,o2);n=(61.5,7.0);e=isect((75,6.95),S2(93,2.0),(97.75,9),(97.75,0))
        if keep: pts=[(-20,d0),(-12,d0),(0,19.6),(19.6,19.6),(25,13.8)];R=[14,14,6,6]
        else: pts=[(-20,d0),(-8.3,d0),(-2.8,13.8)];R=[6,6]
        pts+=[k,n,(75,6.95),e,(97.75,-12.7)];R+=[8,14,30,6]
        ais=[box(17 if keep else 1.5,11.3,46,16.3)]
        if keep:
            ais+=[box(-9.4,16.3,7.2,21.25),box(17,16.3,26,21.3)]
            s,x=row(-4.3,11.3,'accc');L['stalls']+=s
            s,x=row(17.1,6.3,'cccc');L['stalls']+=s;b=x
            s,x=row(b+10,6.3,'ccccc' if 0 else 'ccc');L['stalls']+=s
            if x+2.5<=47: s,x=row(x,6.3,'c'*int((46.2-x)/2.5));L['stalls']+=s
            s,x=row(28,16.3,'c'*7);L['stalls']+=s
            L['newtrees']=[(-1.3,5.2),(1.7,5.3),(26.9,19.6)]
        else:
            ais+=[box(2.4,16.2,10.6,21.25)]
            s,x=row(2,6.3,'accccc');L['stalls']+=s;b=x+2.4
            s,x=row(b+10,6.3,'c'*6);L['stalls']+=s
            s,x=row(10.7,16.3,['c']*5+[2.5]+['c']*8);L['stalls']+=s
            L['newtrees']=[(-1.3,5.2),(-3.2,10.6),(19.4,9.8),(24.45,19)]
        ais+=[Polygon([DG(-3,3.25),DG(7,3.25),DG(7,6.6),DG(-3,6.6)])]
        ais+=[box(62.4,5.25,75.6,7)]
        L['stalls']+=[('c',diag(.4,.75,3.25))]
        L['stalls']+=[('c',box(63,2.75,69,5.25)),('c',box(69,2.75,75,5.25))]
        L['bay']=box(b,8.3,b+10,11.3);L['paths']+=[box(b+1.6,2.5,b+3.1,8.3)];L['rain']=(1.5,10.3,2.4,1) if keep and 0 else None
    x0={'1A':28.1,'2A':30.3,'1B':30.6,'2B':24,'1C':29.2,'2C':29.2,'2D':29.1,'2E':29.1,'2F':29.1}[L['id']];y0=2.42 if mode=='D' else 2.64
    L['bikes']=[]
    path=LineString(fillet(pts,R));L['path']=path;L['R']=min(R)
    W=3.1 if mode in 'CD' else 3.4
    allowed=unary_union([SITE,P135]) if keep else unary_union([SITE,P232])
    ent=box(-20.1,18.7,-9.3,22.8) if keep else box(-20.1,17.42 if mode=='D' else 17.9,-7.6,21.3)
    acc=box(2.4,21,10.4,22.85)
    body=path.buffer(W/2,cap_style=2).difference(box(-21,10,-9.3,24)).difference(box(95,-13,101,-1.9))
    ex=box(96.0 if mode=='D' else 96.25,-12.7,99.27,-1.8)
    lane=unary_union([body,ent,ex]+ais).buffer(.3,join_style=2).buffer(-.3,join_style=2).buffer(-.3).buffer(.3)
    if tech: lane=L['tlane'].intersection(unary_union([SITE,P232]))
    elif mode=='D' and os.path.exists('sweep.json'):
        lane=unary_union([lane]+[Polygon(p) for p in json.load(open('sweep.json'))]).buffer(1.2).buffer(-1.2)
    blds=([P232,G1]+G3) if keep else []
    walk=[box(-9.1,.02,93,2.62),box(48.8,2,54.5,3),box(80.5,2,86,3),box(-7.7,2,-5.8,13)]
    corner=Polygon([(92,0),(92,2.5),(94.7,2.5),(97.5,.5),(97.5,-3),(96.25,-5),(96.25,-12.7),(94.75,-12.7),(92.9,-12.7),(92.99,0)])
    walk.append(corner)
    if keep: walk.append(Polygon([(-9.45,12.85),(-5.8,12.85),(-5.8,16.4),(-9.4,16.4)]))
    else: walk+=[box(-19.55,15.9,-5.8,17.9),box(-7.8,12.5,-5.8,16.4)]
    terr=None if keep else box(-19.5,13.05,-7.82,15.9)
    solid=unary_union([g for _,g in L['stalls']]+[L['bay']]+blds+L['bikes']+([L['apron']] if L.get('apron') else []))
    walk=unary_union(walk+L['paths'])
    L['ivy']=None
    if mode=='D':
        OFF=.74 if F2 else 1.15;ST=ST2 if F2 else STEPS;cl=[(-20,16.8),(-7.21,16.8),(-7.21,OFF+.61),(95.35,OFF+.61),(95.35,-13)]
        if F2:
            vx,vy=95.96-XC,KY-TOP;vl=math.hypot(vx,vy);nx,ny=vy/vl*.6,-vx/vl*.6   # centre line 0.6 m inside the outer edge
            sA,sB=(XC+nx,TOP+ny),(95.96+nx,KY+ny);cl=[(-20,16.8),(-7.21,16.8),(-7.21,TOP-.6),isect((0,TOP-.6),(9,TOP-.6),sA,sB),isect(sA,sB,(95.36,0),(95.36,9)),(95.36,-13)]
        AX=[9.2,27.7,46.2,64.8,83.6]  # building axes; portal 2.24 m wide per the 2018 facade project (sheet PB-21B)
        pas=[box(a-1.12,0,a+1.12,OFF+1.2) for a in AX[:4]]+[box(72.8,0,74.9,OFF+1.2),box(-9.05,0,-7.05,OFF+1.2),box(-8.6,4.9,-6.62,7.0),Polygon([(93.05,-1.3),(XC+(95.96-XC)*3.24/(TOP-KY),-1.3),(XC+(95.96-XC)*5.34/(TOP-KY),-3.4),(93.05,-3.4)]) if F2 else box(94.1,-2.2,95.96,-.15)]
        links=[box(-9.08,.02,-6.6,OFF+1.2),box(-9.08,OFF,-7.7,7.07),Polygon([(64.2,OFF),(65.4,OFF),(65.4,L22(65.4)-dw),(64.2,L22(64.2)-dw)]) if tech else box(64.2,OFF,65.4,6.75),box(82.06,0,84.72,1.3),box(75.13,.55,77.02,1.3)]
        L['pas']=pas
        lk=box(L['PX'],1.5,L['PX']+1.2,7.05)
        walk=unary_union([LineString(cl).buffer(.6 if F2 else .61,cap_style=2,join_style=2),lk]+pas+links)
        CH=1.45
        if not F2: walk=walk.union(box(93.1,-.15,94.8,1.2)).difference(box(92,-.2,93.0,-.0))
        if not F2: walk=walk.difference(Polygon([(95.97,2.38),(95.97-CH,2.38),(95.97,2.38-CH)]))
        lane=lane.difference(walk)
        iv=[box(-9.1,0,92.9,OFF)]
        # light wells per sheet PB-43: outer 1.07 x 0.64 m; the double window's well 1.6 m
        W2=[box(a+o-h,0,a+o+h,.64) for a in AX for o,h in((-7.38,.535),(-5.96,.535),(-3.17,.535),(3.17,.8),(5.96,.535),(7.38,.535))]
        W2=[w for w in W2 if not any(w.intersects(q) for q in ST+pas+links)]+[box(-6.2,0,-4.8,.6),box(-2.7,0,-1.2,.6),box(-9.1,3.1,-8.66,4.4),box(-9.1,5.5,-8.66,7.1)]
        L['wells']=W2
        L['ivy']=unary_union(iv).difference(unary_union(W2+ST+pas+links+[box(-.9,0,.1,.7),box(13.4,0,14.4,.7)])).difference(walk).buffer(-.1,join_style=2).buffer(.1,join_style=2)
        terr=box(-19.5,13.05,-7.85,16.1)
        L['well']=unary_union(W2);walk=walk.difference(L['well'])
    allow=unary_union([SITE,P135,P232]).buffer(.03)
    lane=lane.intersection(allow).difference(solid)
    if mode=='D' and not tech:
        sl=SITE.difference(unary_union([lane,walk,solid,terr])).buffer(-.2).buffer(.21)
        lane=lane.union(SITE.intersection(lane.buffer(.45)).difference(unary_union([walk,solid,terr,sl]))).buffer(.01).buffer(-.01).intersection(allow).difference(unary_union([solid,walk]))
    walk=walk.intersection(allow).difference(unary_union([lane,solid]))
    if terr is not None: walk=walk.difference(terr)
    hard=unary_union([lane,walk,solid]+L.get('wells',[])+([terr] if terr is not None else []))
    green=SITE.difference(hard).buffer(-.12).buffer(.12)
    L.update(lane=lane,walk=walk,terr=terr,green=green,blds=blds)
    L['kept']=[t for t in OLD if not Point(t[:2]).buffer(1.2).intersects(hard)];L['lost']=[t for t in OLD if t not in L['kept']]
    L['allowed']=allowed
    hz=[]
    for k_,g in L['stalls']:
        x0,y0,x1,y1=g.bounds
        if abs((x1-x0)*(y1-y0)-g.area)<.1 and y1-y0>4.5: hz.append(box(x0,y0-1,x1,y0-.25) if y0<16 else box(x0,y1+.1,x1,y1+.8))
    hz+=[box(-19.4,17.75,-9,17.9)] if 0 else []
    if mode=='C': hz+=[box(18.2,9.0,34,9.75)]+([] if keep else [box(-3.5,10.7,17.5,11.45)])
    green_in=green.buffer(-.08)
    L['hedge']=unary_union(hz).buffer(.01).intersection(green_in).difference(unary_union([Point(t[:2]).buffer(.5) for t in L['kept']+(L['newtrees'] if F2 else [])]))
    L['beds']=unary_union([green_in.intersection(box(60,2.4,101,10.5)),green_in.intersection(box(10,21.3,62,23)).difference(L['lane'].buffer(.1))]).difference(L['hedge'].buffer(.1))
    L['paths']=[]
    if mode=='D':
        L['beds']=L['beds'].intersection(box(0,9.5,62,24))
        L['w22a']=green.intersection(box(60.5,1.96 if F2 else 2.37,74.2,6)).area;L['w22']=green.intersection(box(74.2,1.96 if F2 else 2.37,94.2,6)).area
    return L
def groups(G,g=5):
    G=list(G);seen=[];
    while G:
        c=[G.pop()];ch=True
        while ch:
            ch=False
            for x in G[:]:
                if any(x.distance(y)<g-1e-6 for y in c): c.append(x);G.remove(x);ch=True
        seen.append(c)
    return seen
def check(L):
    r={};S=[g for _,g in L['stalls']];cars=[g for k,g in L['stalls'] if k=='c']
    allS=S+[L['bay']]
    for i,a in enumerate(allS):
        assert SITE.buffer(.02).contains(a),(L['id'],'stall outside',a.bounds)
        for b in allS[i+1:]: assert a.intersection(b).area<.02,(L['id'],'overlap',a.bounds,b.bounds)
        assert a.distance(L['lane'])<.12,(L['id'],'no lane contact',a.bounds)
        for b in L['blds']: assert a.intersection(b).area<.02,(L['id'],'bld',a.bounds)
        for t in L['kept']: assert a.distance(Point(t[:2]))>.5
    b=L['path'].buffer(1.5,cap_style=2).intersection(box(-19.9,-12.6,120,40))
    out=b.difference(L['lane'].buffer(.03)).area
    assert out<.6,(L['id'],'3.0 m swept lane blocked',out,[(round(p.area,2),p.centroid.coords[0]) for p in getattr(b.difference(L['lane'].buffer(.03)),'geoms',[])])
    for b in L['bikes']:
        assert all(b.intersection(g).area<.02 for g in allS),(L['id'],'bikes')
        assert all(b.distance(Point(t[:2]))>.9 for t in L['kept']+L['newtrees']),(L['id'],'bikes tree')
        assert L['rain'] is None or Point(L['rain'][:2]).distance(b)>1.2,(L['id'],'bikes rain')
    for t in L['newtrees']:
        assert Point(t).distance(PIPES)>=2,(L['id'],'pipe',t,Point(t).distance(PIPES))
        assert L['green'].buffer(-.4).contains(Point(t)),(L['id'],'tree not in green',t)
    if L['id']=='2F':
        NW=[(*t[:2],k) for t,k in zip(L['newtrees'],L['spec'])];ALL=[(*t[:2],'K') for t in L['kept']]+NW
        for t in NW:
            p=Point(t[:2]);big=t[2] in 'PS'
            assert WALLS.distance(p)>=(7 if big else 4.8),('tree near wall',t,WALLS.distance(p))
            assert L['lane'].distance(p)>=.9 and all(g.distance(p)>=.6 for g in S+[L['bay']]),('tree near paving',t)
            for u in ALL:
                if u!=t:
                    m=5.5 if big and u[2] in 'PS' else 3;assert math.dist(t[:2],u[:2])>=m,('trees too close',t,u,math.dist(t[:2],u[:2]))
        for a,b,k in L['lights']:
            if k=='b':assert L['green'].distance(Point(a,b))<.01 and .1<=L['walk'].distance(Point(a,b))<=.4,('light',a,b,L['green'].distance(Point(a,b)),L['walk'].distance(Point(a,b)))
            if k=='c':assert L['green'].contains(Point(a,b)) and .3<L['bay'].distance(Point(a,b))<1,('bay light',a,b)
        for q in L['temp']:assert L['bay'].buffer(.001).contains(q),'temporary space outside the bay'
        r['temp']=len(L['temp'])
    wk=L['walk'].difference(unary_union((ST2 if L['id']=='2F' else STEPS)+L.get('wells',[])+[box(-6.2,0,-4.8,.6),box(-2.7,0,-1.2,.6),box(86.9,0,91.5,.7),box(42.6,0,44.1,.74)]))
    def conn(w):
        z=wk.buffer(-w/2+.01);z=[z] if z.geom_type=='Polygon' else list(z.geoms)
        return any(q.distance(Point(-7,11))<1.2 and q.distance(Point(95.5,-12))<1.3 for q in z)
    if L.get('pas'):
        for p in L['pas']:
            free=wk.intersection(p.buffer(.02));assert free.area>=.97*min(p.area,3.6),(L['id'],'passing place',p.bounds,free.area,p.area)
    r['ivyA']=L['ivy'].area if L['ivy'] is not None else 0
    r['ivyL']=sum(max(g.bounds[2]-g.bounds[0],g.bounds[3]-g.bounds[1]) for g in getattr(L['ivy'],'geoms',[])) if r['ivyA'] else 0
    r['walk']=max([w/10 for w in range(8,26) if conn(w/10)] or [0])
    def conn2(w):
        z=wk.buffer(-w/2+.01);z=[z] if z.geom_type=='Polygon' else list(z.geoms)
        return any(q.distance(Point(-6.75,11))<.6 and q.distance(Point(93.6,1.4))<1 for q in z)
    r['walkIn']=max([w/10 for w in range(8,26) if conn2(w/10)] or [0])
    r['win']=min(g.distance(WALLS) for g in cars);r['bou']=min(g.distance(SITE.exterior) for g in S)
    r['groups']=sorted((sum(2 if x is L['bay'] else 1 for x in c) for c in groups(allS)),reverse=True)
    r['bayWin']=L['bay'].distance(WALLS);r['bayBou']=L['bay'].distance(SITE.exterior)
    r['cars']=len(S);r['garages']=len(L['blds'])-1 if L['blds'] else 0
    r['green']=L['green'].area;r['grassed']=sum(g.area for g in cars)+(L['apron'].area if L.get('apron') else 0);r['lane']=L['lane'].intersection(SITE).area
    r['off']=L['lane'].intersection(P135).difference(SITE).difference(box(2.3,20,11,24)).area
    r['kept']=len(L['kept']);r['lost']=len(L['lost']);r['new']=len(L['newtrees']);r['R']=L['R']
    if 'w22' in L: r['w22a']=L['w22a'];r['w22']=L['w22'];r['near']=sorted(round(g.distance(WALLS),1) for g in cars)[:5]
    if L['id'] in('2D','2E','2F'):
        ss=[g for _,g in L['stalls']];assert all(a.intersection(b).area<.01 for n,a in enumerate(ss) for b in ss[:n]),'stall overlap'
        f_=L['id']=='2F';band=box(-5,.76,92,1.93) if f_ else box(-5,1.17,92,2.34);assert band.difference(L['walk']).area<.02,('band',band.difference(L['walk']).area)
        out=L['walk'].intersection(box(-4,1.97 if f_ else 2.38,92,5)).difference(unary_union([box(L['PX']-.5,1.9,L['PX']+1.7,15),box(63.9,1.9,65.7,9)]));assert out.area<.02,('band bulges',out.area)
        r['plots']={}
        for g in ss+[L['bay']]:
            w=max(PL,key=lambda k:PL[k].intersection(g).area);r['split']=r.get('split',0)+(g.difference(PL[w]).area>.05)
            if g is not L['bay']: r['plots'][w]=r['plots'].get(w,0)+1
        WG=[LineString([(a+o-h,0),(a+o+h,0)]) for a in(9.2,27.7,46.2,64.8,83.6) for o,h in((-6.73,1.13),(-3.17,.78),(3.17,.78),(6.73,1.13))]
        r['wd']=[round(min(w.distance(g) for w in WG),1) for g in ss[-3:]]
        r['tree']=min(g.distance(Point(58.5,5.5)) for g in ss)
    r['terr']=L['terr'].area if L['terr'] is not None else 0
    return r
if __name__=='__main__':
    out={};err=0
    for sc in(1,2):
        for m in ('ABCDEF' if sc==2 else 'ABC'):
            L=layout(sc,m)
            try: L['r']=check(L);print(L['id'],{k:(round(v,2) if isinstance(v,float) else v) for k,v in L['r'].items()})
            except AssertionError as e: print('FAIL',e);err=1
            out[L['id']]=L
    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
    fig,ax=plt.subplots(9,1,figsize=(20,66.8))
    def fill(a,g,c,**k):
        if g is None or g.is_empty: return
        for p in (g.geoms if hasattr(g,'geoms') else [g]):
            if p.geom_type=='Polygon':
                from matplotlib.path import Path;from matplotlib.patches import PathPatch
                v=[];co=[]
                for R in[p.exterior,*p.interiors]: q=list(R.coords);v+=q;co+=[1]+[2]*(len(q)-2)+[79]
                a.add_patch(PathPatch(Path(v,co),fc=c,ec='k',lw=.4,**k))
    for a,L in zip(ax,out.values()):
        fill(a,L['green'],'#9c6');fill(a,L['lane'],'#bbb');fill(a,L['walk'],'#fd9');fill(a,L['terr'],'#f97')
        for k,g in L['stalls']: fill(a,g,'#cde' if k=='c' else '#48f')
        fill(a,L['ivy'],'#c2f');fill(a,L['bay'],'#fc0');[fill(a,b,'#765') for b in L['bikes']];[fill(a,b,'#844') for b in L['blds']]
        a.plot(*SITE.exterior.xy,'r');a.plot(*L['path'].xy,'b--');[a.plot(*x.xy,'m',lw=.6) for x in PIPES.geoms]
        for t in L['kept']: a.plot(t[0],t[1],'go',ms=10)
        for t in L['lost']: a.plot(t[0],t[1],'rx',ms=12)
        for t in L['newtrees']: a.plot(t[0],t[1],'g^',ms=9)
        a.set_xlim(-22,102);a.set_ylim(-13,25);a.set_aspect('equal');a.set_title(L['id']);a.grid(alpha=.3)
    fig.tight_layout();fig.savefig('lay.png',dpi=62)
    if err: raise SystemExit('checks failed')
    import ezdxf
    from c2 import T,NB
    def J(g):
        if g is None or g.is_empty: return []
        g=g.simplify(.01);return [[[[round(x,2),round(y,2)] for x,y in R.coords] for R in [p.exterior,*p.interiors]] for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon' and p.area>.03]
    old=unary_union([Polygon([(-5.83,11.36),(14.64,11.43),(14.81,9.09),(19.95,9.09),(19.92,2.1),(-5.19,2.12),(-5.77,2.62)]),Polygon([(64.02,4.96),(64.02,2.17),(33.44,2.15),(33.27,9.24),(38.34,9.52),(38.17,13.74),(44.89,14.1),(46.51,14.1),(48.46,13.67),(50.41,12.69),(51.66,11.42),(53.24,9.62),(55.09,8.09),(57.02,6.94),(59.25,6.06)]),Polygon([(64.99,4.8),(64.94,2.17),(81.6,2.06),(91.5,2.5)])]).intersection(SITE)
    old=old.union(Polygon([(81.6,2.06),(82,3.2),(91.5,2.5),(91,2.1)])).buffer(0)
    print('today green',old.area,'site',SITE.area)
    D={'site':J(SITE),'plots':{k:J(v) for k,v in PL.items()},'p232':J(P232),'steps':[J(b)[0] for b in STEPS],'pipes':[list(x.coords) for x in PIPES.geoms],'neigh':NEIGH,'nb':NB,'today':{'green':old.area},'area':SITE.area,'L':{}}
    for i,L in out.items():
        D['L'][i]=dict(r=L['r'],stalls=[[k,J(g)[0][0]] for k,g in L['stalls']],bay=J(L['bay']),bikes=[J(b)[0] for b in L['bikes']],path=[[round(x,2),round(y,2)] for x,y in L['path'].coords],new=L['newtrees'],kept=L['kept'],lost=L['lost'],rain=L['rain'],spec=L.get('spec'),lights=L.get('lights'),hammock=L.get('hammock'),blds=[J(b)[0] for b in L['blds']],rx=L.get('rx'),slack=L.get('slack'),road=L.get('road'),**{k:J(unary_union(L[k]) if isinstance(L.get(k),list) else L.get(k)) for k in('lane','walk','terr','green','hedge','beds','ivy','well','apron','temp')})
    json.dump(D,open('data.json','w'),separators=(',',':'));print(len(open('data.json').read()))
