import sys;sys.path.insert(0,'/tmp/claude-1000/s/994067559765/scratchpad/r')
from lib import *
D=json.load(open(W+'work/data.json'));L=D['L']['2F']
def inside(P,poly):
    P=np.asarray(P);r=np.zeros(len(P),bool)
    for R in poly:
        R=np.array(clean(R));a=R;b=np.roll(R,-1,0)
        for (x0,y0),(x1,y1) in zip(a,b):
            c=(y0>P[:,1])!=(y1>P[:,1]);r^=c&(P[:,0]<(x1-x0)*(P[:,1]-y0)/((y1-y0) or 1e-9)+x0)
    return r
def sample(polys,dens):
    o=[]
    for p in polys:
        R=np.array(p[0]);a,b=R.min(0),R.max(0);n=rng.poisson((b-a).prod()*dens);q=a+rng.random((n,2))*(b-a);o.append(q[inside(q,p)])
    return np.concatenate(o) if o else np.zeros((0,2))
# ---- materials
cream=texm('cream','plastered_wall_04',3.2,(.72,.60,.43),.75,sat=.5,val=1.4,nor=.5,dirt=.45,rough=.9)
white=texm('white','plastered_wall_04',3.2,(.66,.675,.67),.78,sat=.4,val=1.4,nor=.5,dirt=.40,rough=.88)
pale=texm('pale','plastered_wall_04',3.2,(.80,.74,.62),.7,sat=.5,val=1.4,nor=.3,dirt=.3,rough=.9)
grey=texm('grey','plastered_wall_04',3.2,(.55,.60,.64),.6,sat=.4,val=1.2,nor=.3,dirt=.3,rough=.85)
clink=texm('clink','red_brick',1.4,(.50,.26,.20),1,sat=.95,val=1.0,nor=1,rough=.6)
roofm=texm('roof','bitumen',9,(.075,.08,.08),.75,nor=.3,dirt=.3,rough=.85)
asph=asphalt('asph')
CK=json.load(open(W+'r/clinker.json'))
def clinkm(name,deg):
    "herringbone clinker, zigzags across a road that runs at deg"
    q=N(name);g=q.n('ShaderNodeNewGeometry');mp=q.n('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/CK['tile'],)*3;mp.inputs['Rotation'].default_value=(0,0,math.radians(45-deg));q.l(g.outputs['Position'],mp.inputs[0]);o=[]
    for f in('clinker_diff','clinker_disp'):
        x=q.n('ShaderNodeTexImage');x.image=bpy.data.images.load(TX+f+'.png',check_existing=True);x.image.colorspace_settings.name='sRGB' if f[-1]=='f' else 'Non-Color';q.l(mp.outputs[0],x.inputs[0]);o.append(x.outputs[0])
    n=q.n('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.45;n.inputs['Detail'].default_value=7;q.l(g.outputs['Position'],n.inputs[0]);r=q.n('ShaderNodeMapRange')
    for i,v in enumerate((.42,.72,0,.42)):r.inputs[i+1].default_value=v
    q.l(n.outputs[0],r.inputs[0]);hs=q.n('ShaderNodeHueSaturation',i_Saturation=1.14,i_Value=.74);q.l(o[0],hs.inputs['Color']);q.l(q.mix(hs.outputs[0],(.52,.50,.50),r.outputs[0],'MULTIPLY'),q.b.inputs['Base Color']);q.b.inputs['Roughness'].default_value=.72
    b=q.n('ShaderNodeBump');b.inputs['Strength'].default_value=.8;b.inputs['Distance'].default_value=.007;q.l(o[1],b.inputs['Height']);q.l(b.outputs[0],q.b.inputs['Normal']);return q.m
def edgem():
    q=N('edgebrick');g=q.n('ShaderNodeNewGeometry');r=q.n('ShaderNodeValToRGB');r.color_ramp.interpolation='CONSTANT';E=r.color_ramp.elements;P=[(.243,.11,.074),(.20,.088,.064),(.27,.132,.087),(.17,.097,.08),(.225,.104,.07),(.13,.108,.10)]
    while len(E)<len(P):E.new(.5)
    for i,(e,c) in enumerate(zip(E,P)):e.position=(0,.22,.42,.6,.72,.93)[i];e.color=(*c,1)
    q.l(g.outputs['Random Per Island'],r.inputs[0]);n=q.n('ShaderNodeTexNoise');n.inputs['Scale'].default_value=60;n.inputs['Detail'].default_value=5;q.l(g.outputs['Position'],n.inputs[0]);q.l(q.mix(r.outputs[0],(.45,.42,.41),n.outputs[0],'MULTIPLY'),q.b.inputs['Base Color']);q.b.inputs['Roughness'].default_value=.72
    b=q.n('ShaderNodeBump');b.inputs['Strength'].default_value=.4;b.inputs['Distance'].default_value=.004;q.l(n.outputs[0],b.inputs['Height']);q.l(b.outputs[0],q.b.inputs['Normal']);return q.m
ebrick=edgem();joint=plain('joint',(.045,.042,.030),1)
stone=texm('stone','plastered_wall_04',1.1,(.095,.095,.092),.82,val=1.0,nor=.8,dirt=.4,rough=.85)
street=texm('street','asphalt_02',3,val=1.1,dirt=.3)
pave=texm('pave','rectangular_paving',2,(.40,.355,.29),.35,sat=.6,val=1.35,nor=1.2,dirt=.45,rough=.82)
sidew=texm('sidew','square_concrete_pavers',1.8,(.30,.29,.27),.5,sat=.3,val=1.1,dirt=.3,rough=.85)
grid=texm('grid','grass_concrete_pavement',1.97,sat=1,val=1.25,green=True,rough=.9)
bay=texm('bay','concrete_pavers',1.92,(.33,.32,.30),.3,sat=.5,val=1.4,nor=1.3,dirt=.4,rough=.85)
soil=texm('soil','leafy_grass',2,(.030,.055,.010),.86,rough=1);yard=texm('yard','concrete_pavers',1.92,sat=.6,val=1.1,dirt=.4,rough=.9)
kerb=texm('kerb','plastered_wall_04',1.1,(.42,.41,.39),.6,val=1.2,nor=.5,dirt=.3,rough=.85);conc=texm('conc','plastered_wall_04',1.3,(.5,.49,.47),.5,val=1.2,nor=.5,dirt=.3,rough=.9)
frame=plain('frame',(.80,.80,.78),.35);brown=plain('brown',(.075,.035,.015),.4);zinc=plain('zinc',(.33,.35,.36),.42,.75);dark=plain('dark',(.02,.022,.024),.45);iron=plain('iron',(.025,.027,.028),.4,.3)
room=plain('room',(.035,.03,.026),.95);lit=[plain(f'lit{i}',(.035,.03,.026),.95) for i in range(3)];RL=random.Random(12);curt=plain('curt',(.62,.60,.55),.95);blind=plain('blind',(.42,.38,.31),.9);paint=plain('paint',(.55,.55,.52),.7);canvas=plain('canvas',(.62,.55,.42),.9);wood=plain('wood',(.22,.11,.045),.55);teal=plain('teal',(.05,.2,.21),.5)
q=N('glass');t=q.t;gl=q.n('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.015;tr=q.n('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.72,.78,.77,1);fr=q.n('ShaderNodeFresnel');fr.inputs[0].default_value=1.9;mx=q.n('ShaderNodeMixShader');q.l(fr.outputs[0],mx.inputs[0]);q.l(tr.outputs[0],mx.inputs[1]);q.l(gl.outputs[0],mx.inputs[2]);q.l(mx.outputs[0],t.nodes['Material Output'].inputs[0]);glass=q.m
bark=texm('bark','bark_willow',1.0,(.16,.13,.10),.5,nor=2,rough=.95)
lime=leafm('lime',(.045,.115,.018),(.10,.19,.035));limed=leafm('limed',(.03,.085,.018),(.065,.14,.03));young=leafm('young',(.10,.20,.035),(.17,.27,.06));ivym=leafm('ivym',(.022,.07,.014),(.07,.14,.028),.25);boxm=leafm('boxm',(.028,.075,.015),(.06,.13,.025),.25);gr=leafm('gr',(.045,.10,.014),(.115,.18,.035),.35);petal=leafm('petal',(.75,.45,.52),(.85,.68,.72),.3)
# ---- facades with real openings
F=Mesh('facade')
def wall(o,u,n,w,h,holes,m,z0=0,thick=.42):
    "o origin (x,y); u along; n outward; holes: (centre,zcentre,w,h,panes,kind)"
    ox,oy=o;P=lambda a,z,k=0:(ox+u[0]*a+n[0]*k,oy+u[1]*a+n[1]*k,z)
    H=[x for x in holes if x[0]-x[2]/2>0.02 and x[0]+x[2]/2<w-.02]
    X=sorted({0,w,*[round(x[0]+s*x[2]/2,4) for x in H for s in(-1,1)]});Z=sorted({z0,h,*[round(x[1]+s*x[3]/2,4) for x in H for s in(-1,1)]})
    flip=(u[0]*n[1]-u[1]*n[0])>0
    def quad(a,m):F.poly(a[::-1] if flip else a,m)
    for a,b in zip(X,X[1:]):
        for c,d in zip(Z,Z[1:]):
            if any(abs((a+b)/2-x[0])<x[2]/2 and abs((c+d)/2-x[1])<x[3]/2 for x in H):continue
            quad([P(a,c),P(b,c),P(b,d),P(a,d)],m)
    ang=math.atan2(u[1],u[0])
    def bx(a,z,k,dw,dh,dk,m):F.box(P(a,z,k),(dw,dk,dh),m,ang)
    for (c,z,ww,hh,pn,kind) in H:
        a,b,e,f=c-ww/2,c+ww/2,z-hh/2,z+hh/2;dp=-.17
        for p in([P(a,e),P(a,e,dp),P(a,f,dp),P(a,f)],[P(b,e),P(b,f),P(b,f,dp),P(b,e,dp)],[P(a,f),P(a,f,dp),P(b,f,dp),P(b,f)],[P(a,e),P(b,e),P(b,e,dp),P(a,e,dp)]):quad(p,m)
        fm=brown if kind in('cellar','door') else frame;T=.07;k=dp+.0
        F.poly([P(a,e,dp-.02),P(b,e,dp-.02),P(b,f,dp-.02),P(a,f,dp-.02)],glass)
        rm=RL.choice(lit) if RL.random()<(.42 if kind=='win' else 1 if kind in('stair','shop') else 0) else room
        F.poly([P(a,e,-.75),P(b,e,-.75),P(b,f,-.75),P(a,f,-.75)],rm)
        for p in([P(a,e,dp),P(a,f,dp),P(a,f,-.75),P(a,e,-.75)],[P(b,e,dp),P(b,f,dp),P(b,f,-.75),P(b,e,-.75)]):F.poly(p,room)
        if kind=='win':
            r=random.random()
            if r<.45:
                g=random.uniform(.18,.34)*ww
                for q0,q1 in((a,a+g),(b-g,b)):
                    nf=9
                    for i in range(nf): x0=q0+(q1-q0)*i/nf;x1=q0+(q1-q0)*(i+1)/nf;F.poly([P(x0,e,-.33-.05*(i%2)),P(x1,e,-.33-.05*((i+1)%2)),P(x1,f,-.33-.05*((i+1)%2)),P(x0,f,-.33-.05*(i%2))],curt)
            elif r<.7: d=random.uniform(.3,.85)*hh;F.poly([P(a,f-d,-.27),P(b,f-d,-.27),P(b,f,-.27),P(a,f,-.27)],random.choice((blind,curt)))
        bx(c,f-T/2,k,ww,T,.07,fm);bx(c,e+T/2,k,ww,T,.07,fm);bx(a+T/2,z,k,T,hh-2*T,.07,fm);bx(b-T/2,z,k,T,hh-2*T,.07,fm)
        for i in range(1,pn): bx(a+ww*i/pn,z,k,.11,hh-2*T,.075,fm)
        if kind=='win': bx(c,e-.02,.03,ww+.1,.03,.13,zinc)
def pipe(x,y,z0,z1,r=.055,m=zinc):
    n=10
    for i in range(n):
        a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;F.poly([(x+r*math.cos(a),y+r*math.sin(a),z0),(x+r*math.cos(b),y+r*math.sin(b),z0),(x+r*math.cos(b),y+r*math.sin(b),z1),(x+r*math.cos(a),y+r*math.sin(a),z1)],m)
AX=[9.2,27.7,46.2,64.8,83.6];EV,RD,BD=14.86,16.28,12.6;BL=[(0,18.4),(18.4,36.95),(36.95,55.4),(55.4,74.2),(74.2,93)]
REAR=[(o,y,2.26,1.73,3) for y in(2.9,6.18,9.26,12.37) for o in(-6.73,6.73)]+[(o,y,1.55,1.73,2) for y in(2.9,6.18,9.26,12.37) for o in(-3.17,3.17)]+[(0,y,1.5,1.5,2) for y in(4.41,7.69,10.77)]+[(0,13.62,1.5,.98,1)]
CEL=[(-7.38,.8,1),(-5.96,.8,1),(-3.17,.8,1),(3.17,1.33,2),(5.96,.8,1),(7.38,.8,1)]
for (x0,x1),a in zip(BL,AX):
    w=x1-x0;c=a-x0
    wall((x0,0),(1,0),(0,1),w,EV,[(c+o,y,ww,h,k,'win') for o,y,ww,h,k in REAR]+[(c,1.27,1.58,2.54,1,'door')],cream,z0=.53)
    wall((x0,.05),(1,0),(0,1),w,.53,[(c+o,.31,ww,.4,k,'cellar') for o,ww,k in CEL]+[],clink)
    F.poly([(x0,.05,.53),(x1,.05,.53),(x1,0,.53),(x0,0,.53)],clink)
    wall((x0,-BD),(1,0),(0,-1),w,EV,[(c+o,y,2.27,1.73,3,'win') for y in(2.81,6.09,9.18,12.29) for o in(-6.25,-2.91,2.91,6.25)],cream)
    # door leaf, clinker portal, canopy, steps
    F.box((a,-.12,1.27),(1.44,.06,2.5),brown);F.box((a+.22,-.085,1.45),(.34,.02,1.3),glass);F.box((a+.22,-.088,1.45),(.34,.018,1.3),dark);F.box((a-.42,-.05,1.15),(.03,.05,.7),zinc)
    for s in(-1,1):F.box((a+s*.955,.15,1.43),(.33,.3,2.86),clink)
    F.box((a,.15,2.70),(1.58,.3,.32),clink);F.box((a,.5,2.93),(2.28,1.0,.09),kerb)
    A=[(-1.16,2.98),(1.16,2.98),(1.16,3.05),(0,3.27),(-1.16,3.05)]
    F.poly([(a+p,1.05,z) for p,z in A][::-1],zinc);[F.poly([(a+p[0],0,p[1]),(a+q[0],0,q[1]),(a+q[0],1.05,q[1]),(a+p[0],1.05,p[1])],zinc) for p,q in zip(A,A[1:]+A[:1])]
    F.box((a,.42,.09),(2.24,.55,.08),conc);F.box((a+1.75,.06,2.45),(.16,.12,.26),dark)
    # eaves, gutter, downpipes, roof, chimneys
    for y,s in((0,1),(-BD,-1)):
        F.box(((x0+x1)/2,y+s*.1,EV-.09),(w,.2,.14),cream);F.box(((x0+x1)/2,y+s*.26,EV-.01),(w,.13,.11),zinc);pipe(x0+.14,y+s*.1,2.2,EV-.05);pipe(x0+.14,y+s*.1,.1,2.2,.065,dark)
        F.poly([(x0,y+s*.3,EV+.03),(x1,y+s*.3,EV+.03),(x1,-BD/2,RD),(x0,-BD/2,RD)],roofm)
    for o,ww,t,z in[(6.88,.77,16.78,7.4),(1.99,1.1,16.78,7.4),(-1.93,1.1,16.78,7.4),(-6.84,.77,16.78,7.4),(1.81,.6,16.59,3.4),(-1.82,.6,16.59,3.4)]:F.box((a+o,z-BD,t-.7),(ww,.6,1.4),pale);F.box((a+o,z-BD,t+.04),(ww+.14,.74,.08),conc)
    F.box((x0,-BD/2,16.05),(.3,BD*.55,1.4),cream);F.box((x0,-BD/2,16.8),(.42,BD*.55+.1,.07),zinc)
    for o in(-4.5,4.6):F.box((a+o,-4,15.87),(.8,1,.16),zinc)
wall((93,0),(0,-1),(1,0),BD,EV,[],cream);F.poly([(93,0,EV),(93,-BD,EV),(93,-BD/2,RD)],cream)
F.box((93.88,-9.13,.45),(1.72,6.86,.9),conc)  # side stairs / ramp block on the 2016 survey
for i in range(8):
    y=-12.4+i*.93;F.box((94.68,y,1.4),(.04,.04,1.0),iron)
F.box((94.68,-9.15,1.9),(.05,6.6,.05),iron)
# ---- Mierosławskiego 19 (from the aerial photos)
MH=14.7;TH=17.6;LH=10.9;fl=(2.75,6.05,9.2,12.35)
wall((-9.1,0),(1,0),(0,1),9.1,MH,[(3.6,z,2.2,1.6,3,'win') for z in fl]+[(7.15,z,2.0,1.6,3,'win') for z in fl]+[(.85,8.7,1.0,10.6,1,'stair'),(.85,1.25,1.2,2.4,1,'door')]+[(3.6,.42,.95,.45,1,'cellar'),(7.15,.42,.95,.45,1,'cellar')],white)
for i in range(1,11):F.box((-8.25,-.15,3.4+i*.965),(1.0,.08,.07),frame)
F.box((-8.25,-.13,1.25),(1.08,.06,2.3),brown);F.box((-8.25,-.095,1.5),(.5,.02,1.2),dark);F.box((-8.25,.45,2.75),(1.5,.9,.1),conc)
side=[(d,z,1.35,1.55,2,'win') for z in fl for d in(1.75,3.9)]+[(d,15.9,.8,.6,1,'win') for d in(1.6,3.3,5.0)]+[(6.1,z-.3,.95,2.2,1,'win') for z in fl[1:3]]+[(6.1,fl[3],.95,1.55,1,'win'),(5.0,1.25,1.0,2.4,1,'door')]
side=[x for x in side if not(x[0]==3.9 and x[1]==fl[0])]
wall((-9.1,0),(0,1),(1,0),7.1,TH,side,white);F.box((-9.22,5.0,1.25),(.06,.9,2.3),brown)
for z in fl[1:3]:
    n=14;c=(-9.1,6.1);r=.95;R=[(c[0]+r*math.sin(math.pi*i/n),c[1]-.9*math.cos(math.pi*i/n)) for i in range(n+1)]
    F.poly([(*p,z-1.4) for p in R],white);F.poly([(*p,z-1.55) for p in R][::-1],white)
    for p,q in zip(R,R[1:]):F.poly([(*p,z-1.55),(*q,z-1.55),(*q,z-.45),(*p,z-.45)],white);F.box(((p[0]+q[0])/2,(p[1]+q[1])/2,z-.42),(math.dist(p,q)+.03,.07,.05),zinc,math.atan2(q[1]-p[1],q[0]-p[0]))
wall((-7.8,7.1),(0,1),(1,0),5.85,LH,[(2.9,z,2.2,1.6,3,'win') for z in fl[:3]],white);wall((-9.1,7.1),(1,0),(0,-1),1.3,LH,[],white)
wall((-20,12.95),(1,0),(0,1),12.2,LH,[(2.0,z,1.5,1.55,2,'win') for z in fl[1:3]]+[(6.6,z,1.5,1.55,2,'win') for z in fl[1:3]]+[(2.4,1.35,2.6,2.3,3,'shop'),(6.4,1.35,2.6,2.3,3,'shop')],white)
F.box((-15.6,13.05,5.7),(8.8,.22,11.4),white) if 0 else None
F.box((-15.5,12.9,11.15),(9,.25,.7),white);F.box((-15.5,12.9,11.53),(9.1,.36,.06),zinc);F.box((-9.4,13.05,10.95),(3.3,.16,.12),zinc)
wall((-20,-12.6),(0,1),(-1,0),25.6,LH,[(d,z,2.0,1.6,3,'win') for z in fl[:3] for d in(2.5,6.2,9.8,14,17.6,22.5)],white)
wall((-20,-12.6),(0,1),(-1,0),20,MH,[(d,fl[3],2.0,1.6,3,'win') for d in(2.5,6.2,9.8,14,17.6)],white,z0=LH);wall((-20,-12.6),(1,0),(0,-1),20,MH,[(d,z,2.2,1.6,3,'win') for z in fl for d in(2.6,6.2,9.9,13.6,17.2)],white)
wall((-20,7.1),(1,0),(0,1),10.9,TH,[(3.2,12.6,1.9,1.5,3,'win'),(7.6,12.6,1.9,1.5,3,'win'),(5.4,15.9,1.9,1.1,3,'win')],white,z0=LH-.6)
wall((-20,-2),(0,1),(-1,0),9.1,TH,[],white,z0=MH);wall((-20,-2),(1,0),(0,-1),10.9,TH,[],white,z0=MH);wall((-9.1,-2),(0,1),(1,0),2,TH,[],white,z0=MH)
for z,(x0,x1,y0,y1) in((LH-.05,(-20,-7.8,7.1,12.9)),(TH-.35,(-20,-9.1,-2,7.1))):F.poly([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],roofm)
for a,b in(((-20,-2),(-9.1,-2)),((-9.1,-2),(-9.1,7.1)),((-9.1,7.1),(-20,7.1)),((-20,7.1),(-20,-2))):F.box(((a[0]+b[0])/2,(a[1]+b[1])/2,TH+.02),(math.dist(a,b)+.3,.34,.06),zinc,math.atan2(b[1]-a[1],b[0]-a[0]))
F.poly([(-20.2,.25,MH),(0,.25,MH),(0,-6.3,16.1),(-14,-6.3,16.1)],roofm);F.poly([(-20.2,-12.85,MH),(0,-12.85,MH),(0,-6.3,16.1),(-14,-6.3,16.1)],roofm);F.poly([(-20.2,.25,MH),(-20.2,-12.85,MH),(-14,-6.3,16.1)],roofm)
F.box((-4.5,.26,MH),(9.1,.13,.11),zinc);pipe(-.15,.1,.1,MH);
for x,y in((-3,-5),(-6,-8),(-12,-4.5),(-12,3),(-16,1)):F.box((x,y,16.6+(1.4 if y>-3 else 0)),(1.5,.6,1.5),pale)
for z in(fl[1]-1.35,fl[2]-1.35): # round balconies at the street corner
    R=[(-19.6+1.35*math.cos(t),12.95+1.35*math.sin(t)) for t in np.linspace(0,math.pi,17)];F.poly([(*p,z) for p in R],white);F.poly([(*p,z-.15) for p in R][::-1],white)
    for p,q in zip(R,R[1:]):F.poly([(*p,z-.15),(*q,z-.15),(*q,z+.95),(*p,z+.95)],white)
# ---- neighbours
for b in D['nb']:
    if b[0].startswith(('Mier','2')):continue
    p=clean(b[2]);h=b[1];ar=sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p)));p=p if ar>0 else p[::-1]
    m={'17':pale,'11A':grey,'Plac Inwalidów 10':white}.get(b[0],conc if h<5 else pale)
    for i in range(len(p)):
        a,c=p[i],p[(i+1)%len(p)];l=math.dist(a,c)
        if l<.3:continue
        u=((c[0]-a[0])/l,(c[1]-a[1])/l);n=(u[1],-u[0]);H=[]
        if h>8:
            k=int(l/3.1);nf=round(h/3.35);off=b[0]=='11A';
            if not off or l>17:H=[((j+.5)*l/k,(f+.55)*h/nf,2.7 if off else 1.5,1.7 if off else 1.5,3 if off else 2,'win') for j in range(k) for f in range(nf)]
        wall(a,u,n,l,h,H,m)
    slab(F,[p],h-.02,h+.12,roofm,zinc)
ochre=texm('ochre','plastered_wall_04',3.2,(.60,.47,.25),.75,sat=.5,val=1.4,dirt=.4,rough=.9)
def block(x0,x1,y0,y1,h,m):
    for a,b in(((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))):
        l=math.dist(a,b);u=((b[0]-a[0])/l,(b[1]-a[1])/l);k=int(l/3.3);f=round(h/3.2);wall(a,u,(u[1],-u[0]),l,h,[((j+.5)*l/k,(i+.55)*h/f,1.7,1.5,2,'win') for j in range(k) for i in range(f)],m)
    slab(F,[[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]],h,h+.3,roofm,zinc)
block(-15,100,-76,-63,16,ochre);block(-112,-100,-20,40,15,pale);block(-108,-60,95,107,13,pale);block(128,140,30,80,12,pale);block(20,90,112,124,12,white)
F.done()
# ---- ground
G=Mesh('ground')
def E(ps,z,m,z0=-.1): [slab(G,p,z0,z,m) for p in(ps or [])]
G.poly([(-150,-150,-.06),(200,-150,-.06),(200,200,-.06),(-150,200,-.06)],soil)
G.poly([(-34,-60,-.04),(-22.5,-60,-.04),(-22.5,120,-.04),(-34,120,-.04)],street);G.poly([(-22.5,-15,-.03),(-19.5,-15,-.03),(-19.5,60,-.03),(-22.5,60,-.03)],sidew)
G.poly([(-22.5,-20,-.025),(110,-20,-.025),(110,-12.62,-.025),(-22.5,-12.62,-.025)],sidew);G.poly([(-60,-45,-.045),(160,-45,-.045),(160,-31,-.045),(-60,-31,-.045)],street)
G.poly([(5,22.4,-.03),(47,22.4,-.03),(66,20,-.03),(66,60,-.03),(5,60,-.03)],yard)
G.poly([(95.9,-31.2,-.02),(99.35,-31.2,-.02),(99.35,-19.9,-.02),(95.9,-19.9,-.02)],asph);G.poly([(-37.5,-60,-.03),(-34,-60,-.03),(-34,120,-.03),(-37.5,120,-.03)],sidew);G.box((-33.95,30,-.03),(.15,180,.10),stone);E(CK['lane'],-.008,joint);[E([p],.0,clinkm(f'clinker{i}',a),-.02) for i,(p,a) in enumerate(CK['field'])];[G.box((x,y,-.02),(l,w,.04+.002*random.random()),ebrick,a) for x,y,l,w,a in CK['bricks']];E(L['walk'],.075,pave);E(L['terr'],.085,pave);E(L['green'],.05,soil);E(L['beds'],.06,soil);E(L['hedge'],.06,soil);E(L['ivy'],.05,soil);E(L['apron'],.02,grid)
for k,qd in L['stalls']:E([[qd]],.02,grid)
def line(a,b,w,z,m):
    l=math.dist(a,b);G.box(((a[0]+b[0])/2,(a[1]+b[1])/2,z),(l+w*.5,w,.01),m,math.atan2(b[1]-a[1],b[0]-a[0]))
done=set()
for k,qd in L['stalls']:
    r=clean(qd)
    for a,b in zip(r,r[1:]+r[:1]):
        key=tuple(sorted((tuple(np.round(a,1)),tuple(np.round(b,1)))))
        if key in done:continue
        done.add(key);line(a,b,.07,.022,paint)
bx=np.array(L['bay'][0][0]);x0,y0=bx.min(0);x1,y1=bx.max(0)
# temporary spaces: dashed outline of pale setts laid flush in the clinker, and a flat '15 MIN'
sett=texm('sett','concrete_pavers',.9,(.62,.60,.55),.75,sat=.2,val=1.5,nor=.6,dirt=.25,rough=.8)
def dash(a,b,n):
    a,b=np.array(a),np.array(b);l=np.linalg.norm(b-a);u=(b-a)/l;an=math.atan2(u[1],u[0]);p=l/(2*n-1)
    for i in range(n):
        k=max(1,round(p/.2))
        for j in range(k):c=a+u*(2*i*p+(j+.5)*p/k);G.box((*c,.0),(p/k-.006,.10,.0075+.05),sett,an)
TXT=[]
for q in L['temp']:
    r=np.array(q[0]);a,b=r.min(0),r.max(0);dash(a,(a[0],b[1]),7);dash((b[0],a[1]),b,7);dash(a,(b[0],a[1]),4);dash((a[0],b[1]),b,4)
    for t,sz,dy in(('P',1.15,.62),('15 MIN',.62,-.35)):
        cu=bpy.data.curves.new('t','FONT');cu.body=t;cu.size=sz;cu.align_x='CENTER';cu.align_y='CENTER';cu.offset=.012;o=link(bpy.data.objects.new('txt',cu));o.location=((a[0]+b[0])/2,(a[1]+b[1])/2+1.6-dy,.0062);o.rotation_euler=(0,0,math.pi);cu.materials.append(paint)
G.done()
K=Mesh('kerb')
for p in CK['kerb']:
    r=p[0]
    sg=[]
    for a,b in zip(r,r[1:]):
        if a[0]<-19.3 and b[0]<-19.3 or a[1]<-12.5 and b[1]<-12.5:continue
        nn=max(1,round(math.dist(a,b)));sg+=[([a[i]+(b[i]-a[i])*j/nn for i in(0,1)],[a[i]+(b[i]-a[i])*(j+1)/nn for i in(0,1)],nn) for j in range(nn)]
    for a,b,nn in sg:
        l=math.dist(a,b)-(.056 if nn>1 else 0)
        if l>.02:
            m=((a[0]+b[0])/2,(a[1]+b[1])/2);flush=any(inside([m],[[list(np.mean(qd[:4],0)+(np.array(c)-np.mean(qd[:4],0))*1.04) for c in qd]])[0] for _,qd in L['stalls']) or (abs(m[1]-y0)<.1 and 27.0<m[0]<28.4)
            kn=globals().get('kn',0)+1;K.box((*m,(.0 if flush else .035)+(kn%3)*.0012),(l+.05,.10,.06 if flush else .13),stone,math.atan2(b[1]-a[1],b[0]-a[0]))
for p in L['well']: # light wells: concrete rim + grate
    r=np.array(p[0]);a,b=r.min(0),r.max(0);c=(a+b)/2;w,d=b-a
    for s in(-1,1):K.box((c[0]+s*(w/2-.05),c[1]+.02,.06),(.1,d,.14),conc)
    K.box((c[0],b[1]-.05,.06),(w,.1,.14),conc);F2=None;K.box((c[0],c[1],-.05),(w-.2,d,.01),room)
    for x in np.arange(a[0]+.12,b[0]-.1,.035):K.box((x,c[1]-.03,.115),(.008,d-.1,.022),iron)
K.done()
# fence on the northern plot edge
Q=Mesh('fence');rs=[(12,21.55),(18.95,22.25),(45.4,22.3),(48.3,20.65),(54.5,14.95),(61.2,10.4),(74.4,9.17),(100.7,5.98)]
for a,b in zip(rs,rs[1:]):
    l=math.dist(a,b);ang=math.atan2(b[1]-a[1],b[0]-a[0])
    for z in(.18,1.22):Q.box(((a[0]+b[0])/2,(a[1]+b[1])/2,z),(l,.03,.035),iron,ang)
    for t in np.arange(0,l,.115):Q.box((a[0]+(b[0]-a[0])*t/l,a[1]+(b[1]-a[1])*t/l,.7),(.014,.014,1.15),iron,ang)
    for t in np.arange(0,l,2.5):Q.box((a[0]+(b[0]-a[0])*t/l,a[1]+(b[1]-a[1])*t/l,.68),(.05,.05,1.36),iron,ang)
Q.done()
# ---- grass
def tuft(i,n,r,h):
    V=[];Fc=[];R=[]
    for j in range(n):
        a=rng.random()*6.28;q=r*rng.random()**.5;x,y=q*math.cos(a),q*math.sin(a);t=rng.random()*6.28;w=.0022;hh=h*(.55+.6*rng.random());le=rng.random()*.6*hh;dx,dy=math.cos(t),math.sin(t);s=len(V)
        V+=[(x-dy*w,y+dx*w,0),(x+dy*w,y-dx*w,0),(x+dx*le*.35+dy*w*.8,y+dy*le*.35-dx*w*.8,hh*.6),(x+dx*le*.35-dy*w*.8,y+dy*le*.35+dx*w*.8,hh*.6),(x+dx*le,y+dy*le,hh)];Fc+=[(s,s+1,s+2,s+3),(s+3,s+2,s+4)];c=rng.random()*.35;R+=[c,c]
    return src(f'tuft{r}{h}{i}',V,Fc,gr,R)
def flat(P,z):return np.column_stack([P,np.full(len(P),z)])
def up(n,j=.12):return np.column_stack([rng.normal(size=(n,2))*j,rng.random(n)*6.28])
P=sample(L['green'],330);scatter('lawn',flat(P,.045),up(len(P)),.75+.5*rng.random(len(P)),[tuft(i,46,.06,.055) for i in range(5)])
B=[]
for p in[[qd] for _,qd in L['stalls']]+L['apron']:
    r=np.array(p[0]);a,b=r.min(0),r.max(0);s=.1515;g=np.arange(-200,1200)
    X=np.concatenate([np.arange(math.floor(a[0]/s),b[0]/s+1)*s+.146]);Y=np.arange(math.floor(a[1]/s),b[1]/s+1)*s+.146
    gx,gy=np.meshgrid(X,np.arange(a[1],b[1],.05));q1=np.column_stack([gx.ravel(),gy.ravel()]);gx,gy=np.meshgrid(np.arange(a[0],b[0],.05),Y);q2=np.column_stack([gx.ravel(),gy.ravel()]);q=np.concatenate([q1,q2]);q=q+rng.normal(size=q.shape)*.008;q=q[inside(q,p)];B.append(q[rng.random(len(q))<.75])
B=np.concatenate(B);scatter('joints',flat(B,.012),up(len(B)),.6+.6*rng.random(len(B)),[tuft(10+i,14,.024,.035) for i in range(5)])
R2=np.concatenate([np.column_stack([-19.3+rng.random(26000)*42,21.65+rng.random(26000)*14]),np.column_stack([99.6+rng.random(5000)*3.9,-12+rng.random(5000)*18])])
R2=R2[~(np.logical_or.reduce([inside(R2,[b[2]]) for b in D['nb']])|((R2[:,0]>12)&(R2[:,1]<22.6)&(R2[:,1]>20))|((R2[:,0]>4.6)&(R2[:,1]>22.3)))]
P=np.column_stack([rng.random(60000)*150-25,rng.random(60000)*32+8]);k=(P[:,1]>23.2-np.clip(P[:,0]-45,0,16)*.8-np.clip(P[:,0]-61,0,40)*.1)&((P[:,0]>66)|((P[:,1]<22.2)&(P[:,0]>47)));k&=~np.logical_or.reduce([inside(P,[b[2]]) for b in D['nb']]);P=np.concatenate([P[k],R2]);scatter('rough',flat(P,-.05),up(len(P)),1+rng.random(len(P)),[tuft(20+i,40,.09,.13) for i in range(4)])
# ---- planting
IV=np.array([(0,0,0),(-.30,.02,.03),(-.62,.30,.06),(-.30,.48,.03),(-.42,.86,.04),(-.13,.78,.02),(0,1.2,-.08),(.13,.78,.02),(.42,.86,.04),(.30,.48,.03),(.62,.30,.06),(.30,.02,.03),(0,.45,-.04)]);IF=[(i,12,i+1) for i in range(11)]+[(11,12,0)]
one=[src(f'leaf{i}',IV*np.array((1,1,s)),IF,ivym) for i,s in enumerate((1,1.6,.4))];oneb=[src(f'leafb{i}',LEAF*np.array((1.1,1,s)),LF,boxm) for i,s in enumerate((1,1.6))]
C=Mesh('hedgecore');hp=[];hr=[]
def bushbox(p,z1,dens,ins=.07):
    r=np.array(p[0]);q=sample([p],dens);q=flat(q,z1)+rng.normal(size=(len(q),3))*(.02,.02,.035);hp.append(q);hr.append(np.column_stack([rng.normal(size=len(q))*.6,rng.normal(size=len(q))*.6,rng.random(len(q))*6.28]))
    for a,b in zip(r,r[1:]):
        l=math.dist(a,b);n=rng.poisson(l*z1*dens)
        if not n:continue
        t=rng.random(n);z=.05+rng.random(n)*(z1-.05);q=np.column_stack([a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,z])+rng.normal(size=(n,3))*.03;hp.append(q);hr.append(np.column_stack([-.9+rng.normal(size=n)*.5,rng.normal(size=n)*.6,rng.random(n)*6.28]))
    slab(C,p,0,z1-ins,dhed,dhed)
dhed=plain('dhed',(.012,.022,.006),1)
for p in L['hedge']:bushbox(p,.95,2600)
for p in L['beds']:bushbox(p,.6,2000)
hp_=np.concatenate(hp);scatter('hedge',hp_,np.concatenate(hr),.032+.022*rng.random(len(hp_)),oneb)
hp.clear();hr.clear()
for p in L['ivy']:bushbox(p,.24,1500,.12)
C.done();hp_=np.concatenate(hp);scatter('groundivy',hp_,np.concatenate(hr),.05+.035*rng.random(len(hp_)),one)
def blur(a,s):
    fx=np.fft.rfftfreq(a.shape[1]);fy=np.fft.fftfreq(a.shape[0])[:,None];return np.fft.irfft2(np.fft.rfft2(a)*np.exp(-2*(np.pi*s)**2*(fx**2+fy**2)),a.shape)
ivyt=leafm('ivyt',(.075,.17,.03),(.13,.23,.045),.35);oneT=[src(f'leaft{i}',IV*np.array((1,1,s)),IF,ivyt) for i,s in enumerate((1,1.7))]
IVY=[]
def climb(name,x0,x1,top,roots,holes,to3,rz,seed,soft=1.2):
    "climber on a wall: vines grow and branch from the roots around the openings, then carry leaves"
    g=np.random.default_rng(seed);c=.05;pad=40;nx,ny=int((x1-x0)/c)+2*pad,int((top+2)/c)+2*pad;blk=np.zeros((ny,nx),bool);ix=lambda x:((np.asarray(x)-x0)/c+pad).astype(int);iy=lambda y:(np.asarray(y)/c+pad).astype(int)
    for a,b,d,e in holes:blk[iy(d):iy(e)+1,ix(a):ix(b)+1]=1
    ok=lambda x,y:x0<x<x1 and .05<y<top and not blk[iy(y),ix(x)]
    den=np.zeros((ny,nx));cu=bpy.data.curves.new(name+'_v','CURVE');cu.dimensions='3D';cu.bevel_depth=1;cu.bevel_resolution=1;cu.materials.append(bark)
    ph=g.random(4)*6.28;vig=lambda x:np.clip(.74+.34*math.sin(x*.33+ph[0])+.24*math.sin(x*.83+ph[1])+.16*math.sin(x*1.9+ph[2]),.28,1.25)
    for rx_ in roots:
        vg=vig(rx_)
        q=[(rx_,.06,g.normal()*.25,g.uniform(9,19)*vg,.016)]+[(rx_+g.normal()*.1,.06,s*g.uniform(.5,1.1),g.uniform(6,13)*vg,.012) for s in(-1,1)];cnt=0
        while q and cnt<2600:
            x,y,h,life,r=q.pop(0);P=[(x,y)];bias=h*.55
            while life>0:
                h+=g.normal()*.20-(h-bias)*.06+(.10 if x<x0+soft else -.10 if x>x1-soft else 0)
                for t in(0,.35,-.35,.7,-.7,1.1,-1.1,1.6,-1.6,2.1,-2.1):
                    X_,Y_=x+.13*math.sin(h+t),y+.13*math.cos(h+t)
                    if ok(X_,Y_):h+=t;break
                else:break
                x,y=X_,Y_;P.append((x,y));life-=.13;cnt+=1;den[iy(y),ix(x)]+=1
                if g.random()<.085 and life>.8:q.append((x,y,h+g.choice((-1,1))*g.uniform(.45,1.1),life*g.uniform(.45,.9),r*.7))
            if len(P)>2:
                sp=cu.splines.new('POLY');sp.points.add(len(P)-1)
                for i,(p,(u,v)) in enumerate(zip(sp.points,P)):p.co=(*to3(u,.012,v),1);p.radius=max(.0022,r*(1-.8*i/len(P)))
    link(bpy.data.objects.new(name+'_v',cu))
    f=blur(den,4.2)*2*math.pi*4.2**2;nz=blur(g.normal(size=den.shape),6);nz/=nz.std();nb=blur(g.normal(size=den.shape),26);nb/=nb.std();wx=blur(g.normal(size=den.shape),4);wx*=1.7/wx.std();wy=blur(g.normal(size=den.shape),4);wy*=1.7/wy.std();cl=blur(g.normal(size=den.shape),11);cl/=cl.std();cov=np.clip((f*(1+.38*nz+.38*nb)-1.5)/3.6,0,1)
    n=int((x1-x0)*top*1150);x=x0+g.random(n)*(x1-x0);y=.1+g.random(n)*(top-.1);C_=cov[iy(y),ix(x)];k=(g.random(n)<C_**.8);
    jx,jy=x+g.normal(size=n)*.035,y+g.normal(size=n)*.03-.03;I,J=iy(y),ix(x);k&=~blk[np.clip(iy(jy)+np.rint(wy[I,J]).astype(int),0,ny-1),np.clip(ix(jx)+np.rint(wx[I,J]).astype(int),0,nx-1)];x,y,C_=x[k],y[k],C_[k];n=len(x)
    wallpix=~blk[pad:iy(top),pad:nx-pad];IVY.append((name,n,round(float((cov[pad:iy(top),pad:nx-pad]>.35)[wallpix].mean()),2)))
    I,J=iy(y),ix(x);out=.015+(.03+.24*C_*np.clip(.75+.45*cl[I,J]+.2*nz[I,J],.12,1.9))*g.random(n)**.7;P=np.array(to3(x,out,y)).T;R=np.column_stack([-1.0+g.normal(size=n)*.38,g.normal(size=n)*.45,rz+g.normal(size=n)*.40]);sz=(.05+.055*g.random(n))*(.65+.45*C_)
    t=g.random(n)<.06+.40*(1-C_)**1.5;scatter(name,P[~t],R[~t],sz[~t],one);scatter(name+'_t',P[t],R[t],sz[t]*.85,oneT)
H=[(-9.2,-7.55,0,16),(-8,-7.4,0,16)]
for a in AX:
    H+=[(a-1.28,a+1.28,0,3.35)]+[(a+o-w/2-.05,a+o+w/2+.05,wy-h/2-.10,wy+h/2+.03) for o,wy,w,h in[r[:4] for r in REAR]]+[(a+o-w/2-.05,a+o+w/2+.05,0,.6) for o,w,_ in CEL]
H+=[(xx-1.2,xx+1.2,z-.92,z+.84) for xx in(-5.5,-1.95) for z in fl]+[(xx-.6,xx+.6,0,.72) for xx in(-5.5,-1.95)]
rt=[]
for p in L['ivy']:
    r=np.array(p[0]);a,b=r[:,0].min(),r[:,0].max()
    if r[:,1].min()<.3:rt+=[x for x in np.arange(a+.15,b-.05,1.0)]
rt=[x for x in rt if rng.random()<.86];print('IVY roots',len(rt),round(min(rt),1),round(max(rt),1))
climb('wallivy',-7.4,92.95,14.55,rt,H,lambda x,o,y:(x,o,y) if np.ndim(x)==0 else (x,o,y),0,21)
climb('gableivy',-12.4,-.05,14.4,[-1.0,-2.2,-3.4,-4.6,-5.3],[(-12.6,-5.65,0,1.0)],lambda x,o,y:(93+o,x,y) if np.ndim(x)==0 else (93+o,x,y),-math.pi/2,22,.3)
print('IVY',IVY)
def lib(k,ns):
    with bpy.data.libraries.load(f'{W}ph/a/{k}/{k}.blend') as(a,b):b.collections=[n for n in a.collections if n in ns]
    return list(b.collections)
def objs(c):
    o=[]
    for x in c.all_objects:
        if x.type=='MESH':x.location=(0,0,0);x.rotation_euler=(0,0,0);o.append(x)
    return o
sh=objs(lib('shrub_02',['shrub_02_LOD0'])[0])+objs(lib('shrub_03',['shrub_03_LOD0'])[0]);pw=objs(lib('periwinkle_plant',['periwinkle_plant_LOD1'])[0])
X,Y,rx,ry=L['rain'];n=420;a=rng.random(n)*6.28;q=rng.random(n)**.5;scatter('rain',np.column_stack([X+rx*q*np.cos(a),Y+ry*q*np.sin(a),np.full(n,.04)]),up(n,.1),.6+.7*rng.random(n),[tuft(30+i,60,.10,.5) for i in range(3)]+pw)
e=[]
for t in L['kept']+[[*x[:2],1] for x in L['new']]:
    n=int(26*min(t[2],2.4));a=rng.random(n)*6.28;r=.25+rng.random(n)*.75;e.append(np.column_stack([t[0]+r*np.cos(a),t[1]+r*np.sin(a),np.full(n,.04)]))
e=np.concatenate(e);e=e[np.logical_or.reduce([inside(e[:,:2],p) for p in L['green']])];scatter('under',e,up(len(e),.1),.45+.5*rng.random(len(e)),pw)
P=[]
for a,b in zip(rs[3:],rs[4:]):
    n=int(math.dist(a,b)*4);t=rng.random(n);P.append(np.column_stack([a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t+.7+rng.random(n)*1.2,np.full(n,-.05)]))
P=np.concatenate(P);scatter('bushes',P,up(len(P),.1),.9+.9*rng.random(len(P)),sh)
# ---- trees
TR=[tree(f'T{i}',h,r,tk,nc,nl,.095,m,bark,seed=i+3) for i,(h,r,tk,nc,nl,m) in enumerate([(9.6,3.2,.17,420,62000,lime),(10.4,3.3,.19,460,68000,limed),(8.8,3.0,.15,380,56000,lime)])]
NT=[tree('N0',5.0,1.45,.05,130,12000,.075,young,bark,base=1.7,seed=11),tree('N1',4.6,1.4,.05,130,7000,.06,young,bark,base=1.6,seed=12,flower=petal)]
for i,t in enumerate(L['kept']):inst(TR[i%3],t[0],t[1],.0,t[2]/3.2,i*1.9)
pbark=N('pbark');g_=pbark.n('ShaderNodeNewGeometry');no=pbark.n('ShaderNodeTexNoise');no.inputs['Scale'].default_value=3.2;no.inputs['Detail'].default_value=3;no.inputs['Distortion'].default_value=.8;pbark.l(g_.outputs['Position'],no.inputs[0]);ra=pbark.n('ShaderNodeValToRGB');ra.color_ramp.interpolation='CONSTANT';el_=ra.color_ramp.elements;el_.new(.5);el_.new(.6)
for e_,(p_,c_) in zip(el_,((0,(.17,.15,.10)),(.43,(.33,.31,.21)),(.52,(.50,.48,.36)),(.62,(.24,.23,.15)))):e_.position=p_;e_.color=(*c_,1)
pbark.l(no.outputs[0],ra.inputs[0]);pbark.l(ra.outputs[0],pbark.b.inputs['Base Color']);pbark.b.inputs['Roughness'].default_value=.8   # plane tree: flaking pale bark
sbark=texm('sbark','bark_willow',1.0,(.24,.23,.21),.6,nor=1.4,rough=.9);planl=leafm('planl',(.05,.125,.022),(.12,.215,.04));silvl=leafm('silvl',(.075,.15,.045),(.24,.31,.19),.4);magl=leafm('magl',(.045,.12,.022),(.10,.19,.035),.35);magf=leafm('magf',(.62,.28,.40),(.86,.70,.74),.35)
SP={'P':[tree('PL0',12.6,3.6,.19,440,50000,.135,planl,pbark.m,base=4.4,seed=31)],'S':[tree('SM0',11.2,3.1,.15,420,60000,.095,silvl,sbark,base=3.9,seed=32)],'M':[tree('MG0',4.4,1.65,.06,150,9000,.115,magl,sbark,base=1.0,seed=33,flower=magf),tree('MG1',4.0,1.6,.055,140,8000,.115,magl,sbark,base=.9,seed=34,flower=magf)]}
for i,(t,k) in enumerate(zip(L['new'],L['spec'])):inst(SP[k][i%len(SP[k])],t[0],t[1],.02,1,i*1.3)
# hammock between the two trees at no. 28
def hammock(A,B):
    A,B=np.array(A,float),np.array(B,float);l=np.linalg.norm(B-A);u=(B-A)/l;v=np.array((-u[1],u[0]));X=Mesh('hammock');cl=[plain('hamA',(.62,.55,.42),.95),plain('hamB',(.10,.20,.17),.95)]
    h0,L0=1.75,2.7;s0=(l-L0)/2;Z=lambda s:.62+(h0-.62)*((s-l/2)/(l/2))**2;n,m=48,18
    def pt(i,j):
        f=i/n;s=s0+L0*f;w=.62*(.32+.68*math.sin(math.pi*min(1,max(0,f)))**.6);q=(j/m-.5)*2;p=A+u*s+v*w*q;return(p[0],p[1],Z(s)+.20*q*q*(.6+.4*math.sin(math.pi*f)))
    for i in range(n):
        for j in range(m):
            P=[pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1)];X.poly(P,cl[1] if j%6 in(1,) else cl[0])
    X.done();cu=bpy.data.curves.new('ropes','CURVE');cu.dimensions='3D';cu.bevel_depth=.006;cu.materials.append(cl[0])
    def rope(*P):
        sp=cu.splines.new('POLY');sp.points.add(len(P)-1)
        for a,b in zip(sp.points,P):a.co=(*b,1)
    for T,i,sg_ in((A,0,1),(B,n,-1)):
        kn=T+sg_*u*(s0*.55);kz=Z(s0*.55)+.06;K0=(kn[0],kn[1],kz)
        for j in range(0,m+1,2):rope(K0,pt(i,j))
        rope((T[0]+sg_*u[0]*.12,T[1]+sg_*u[1]*.12,h0+.12),K0)
        for z in(-.03,0,.03):rope(*[(T[0]+.19*math.cos(a),T[1]+.19*math.sin(a),h0+.12+z) for a in np.linspace(0,6.283,17)])
    link(bpy.data.objects.new('ropes',cu))
hammock(*L['hammock'])
# path lights: dark bollards 0.6 m, light only downwards; step lights in the ramp wall at no. 22
bronze=plain('bronze',(.022,.020,.018),.45,.5);lamp=plain('lamp',(.8,.78,.72),.4);Bl=Mesh('bollards')
for s_,d_,k in L['lights']:
    if k in'bc':
        a_=math.pi/2 if s_<-6 or (d_>2.5) else 0;Bl.box((s_,d_,.30),(.09,.055,.60),bronze,a_);tw=1 if k=='c' else -1;a_=0 if k=='c' else a_;q_=(s_,d_+tw*.06) if a_==0 else (s_+(.06 if (26.8<s_<27 or 63.9<s_<64) else -.06),d_)
        Bl.box((*q_,.585),(.09,.14,.03) if a_==0 else (.14,.09,.03),bronze);Bl.box((*q_,.568),(.07,.10,.006) if a_==0 else (.10,.07,.006),lamp)
    else:Bl.box((s_,d_,.42),(.03,.26,.09),bronze);Bl.box((s_+.012,d_,.40),(.012,.22,.03),lamp)
for z_,w_,m_ in((2.02,.10,bronze),(1.93,.075,lamp),(1.84,.10,bronze)):Bl.box((8.1,9.05,z_),(w_,w_,.03 if m_ is bronze else .15),m_)
Bl.box((8.1,9.05,2.5),(.008,.008,.95),bronze)
Bl.done()
fir=lib('fir_tree_01',['fir_tree_01_LOD1'])[0]
FR=[]
for o in list(fir.all_objects)[:3]:
    o.location=(0,0,0);c=bpy.data.collections.new('f'+o.name);c.objects.link(o);FR.append(c)
FR.sort(key=lambda c:-len(c.objects[0].data.polygons))
for i,t in enumerate(D['neigh']):
    if len(t)>3:
        for j in range(3):inst(FR[j%2],t[0]+[0,.4,-.4][j],t[1]+[0,.3,.35][j],[-3.2,-4.6,-1.2][j],t[2]/3.0,j*2.1+i,.72)
    else:inst(TR[i%3],t[0],t[1],-.05,t[2]/3.2,i*2.3)
g=random.Random(4)
for i in range(34):inst(TR[i%3],-42+g.uniform(-9,3),-30+i*4.2+g.uniform(-1,1),-.05,g.uniform(1.1,1.7),g.random()*6)
for i in range(30):inst(TR[i%3],-25+i*6.2+g.uniform(-1,1),-50+g.uniform(-3,3),-.05,g.uniform(1.0,1.5),g.random()*6)
for i in range(46):
    x,y=g.uniform(50,150),g.uniform(18,75)
    if not any(inside([(x,y)],[b[2]])[0] for b in D['nb']) and y>26:inst(TR[i%3],x,y,-.05,g.uniform(.9,1.5),g.random()*6)
for i in range(26):inst(TR[i%3],-10+i*5+g.uniform(-2,2),66+g.uniform(-6,10),-.05,g.uniform(1.0,1.5),g.random()*6)
for i in range(150):
    x,y=g.uniform(-98,-46),g.uniform(-55,120)
    if x<-62 or g.random()<.4:inst(TR[i%3],x,y,-.05,g.uniform(1.0,1.6),g.random()*6)
for i in range(120):
    x,y=g.uniform(100,190),g.uniform(-60,120)
    if (x>140 or y>22) and not(125<x<143 and 27<y<83):inst(TR[i%3],x,y,-.05,g.uniform(1.0,1.6),g.random()*6)
# ---- cars
with bpy.data.libraries.load(W+'ph/car/bmw27/bmw27_cpu.blend') as(a,b):b.scenes=a.scenes[:1]
s=b.scenes[0];root=s.objects['carShell'];parts=[o for o in s.objects if o.parent==root or o==root]
bpy.context.window.scene=s;bpy.context.view_layer.update();MW={o:o.matrix_world.copy() for o in parts}
for n,f,sg in(('Tire1','Tire4',1.06),('Tire2','Tire3',-1.06)):
    m=s.objects[f].matrix_world.copy();m.translation=(-1.38,sg*.985,.45);MW[s.objects[n]]=m
bpy.context.window.scene=S
def bake(o):
    d=o.copy();d.animation_data_clear()
    for c in list(d.constraints):d.constraints.remove(c)
    d.parent=None;d.matrix_basis=MW[o];return d
col=[(.62,.63,.64,.9),(.018,.02,.024,.5),(.80,.80,.78,.0),(.10,.115,.13,.8),(.02,.05,.13,.6),(.22,.018,.015,.3),(.34,.33,.30,.8)];CAR=[]
shellmat=root.data.materials[0]
for i,c in enumerate(col):
    q=N(f'paint{i}');q.b.inputs['Base Color'].default_value=(*c[:3],1);q.b.inputs['Metallic'].default_value=c[3]*.7;q.b.inputs['Roughness'].default_value=.32;q.b.inputs['Coat Weight'].default_value=1;q.b.inputs['Coat Roughness'].default_value=.03
    k=bpy.data.collections.new(f'car{i}');r=bake(root);r.data=root.data.copy();r.data.materials[0]=q.m;k.objects.link(r)
    for o in parts:
        if o!=root:
            k.objects.link(bake(o))
    k.instance_offset=(.56,0,0);CAR.append(k)
def car(k,x,y,a,rev):inst(k,x,y,.02,.735,a+(0 if rev else math.pi))
skip={5,13,18};cov=lib('covered_car',['covered_car'])[0];g=random.Random(3)
for i,(k,qd) in enumerate(L['stalls']):
    q=np.array(qd[:4]);m=q.mean(0);e1,e2=q[1]-q[0],q[2]-q[1];v=e1 if np.linalg.norm(e1)>np.linalg.norm(e2) else e2;a=math.atan2(v[1],v[0]);long_=abs(v[0])>abs(v[1])
    if i in skip:continue
    if i==9:inst(cov,*m,.02,1,a+math.pi/2);continue
    # model nose points to -x; perpendicular cars mostly nose-in (towards the houses), parallel cars follow the traffic
    f=np.array((math.cos(a),math.sin(a)));want=f[0]<0 if long_ else (f[1]>0)!=(g.random()<.75) 
    if long_:want=f[0]>0
    car(CAR[[0,1,2,3,0,4,1,2,6,3,5,2][(i*5+i//4)%12]],m[0]+g.uniform(-.06,.06),m[1]+g.uniform(-.1,.1),a+g.uniform(-.012,.012),not want)
m=(25.35,11.0);car(CAR[2],*m,math.pi/2,False)
TS=Mesh('taxi');TS.box((m[0],m[1]-.15,1.47),(.62,.2,.14),plain('taxi',(.85,.55,.03),.3));TS.done(.02).location=(0,0,.0)
# ---- cafe
tb=lib('outdoor_table_chair_set_01',['outdoor_table_chair_set_01'])[0];U=Mesh('parasol')
for i in range(4):
    x=-18+i*2.8;y=14.55;inst(tb,x-.3,y,.085,1,i*.9);inst(tb,x+.95,y+(.35 if i%2 else -.35),.085,1,2+i) if i<3 else None
    pipe_r=.025
    for j in range(8):
        a,b=[2*math.pi*(j+k)/8 for k in(0,1)];U.poly([(x,y,2.95),(x+1.3*math.cos(a),y+1.3*math.sin(a),2.45),(x+1.3*math.cos(b),y+1.3*math.sin(b),2.45)],canvas);U.poly([(x+1.3*math.cos(a),y+1.3*math.sin(a),2.45),(x+1.3*math.cos(a),y+1.3*math.sin(a),2.28),(x+1.3*math.cos(b),y+1.3*math.sin(b),2.28),(x+1.3*math.cos(b),y+1.3*math.sin(b),2.45)],canvas)
    U.box((x,y,1.5),(.045,.045,2.9),wood);U.box((x,y,.12),(.55,.55,.08),conc)
pl=[]
for i in range(5):
    x=-18.6+i*2.45
    if i==2:continue
    U.box((x,15.88,.3),(1.3,.36,.44),dark);n=60;pl.append(np.column_stack([x-.6+rng.random(n)*1.2,15.75+rng.random(n)*.26,np.full(n,.5)]))
U.done();pl=np.concatenate(pl);scatter('planters',pl,up(len(pl),.15),.7+.5*rng.random(len(pl)),pw)
# ---- light: real sun direction for Warsaw, about 9:30 in June, turned into the local frame
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;nt=w.node_tree;e=nt.nodes.new('ShaderNodeTexEnvironment');im=bpy.data.images.load(W+'ph/a/sky.hdr');e.image=im
px=np.array(im.pixels[:],np.float32).reshape(im.size[1],im.size[0],4)[...,:3].sum(-1);iy,ix=np.unravel_index(px.argmax(),px.shape);u=(ix+.5)/im.size[0];el=((iy+.5)/im.size[1]-.5)*180;phi=math.pi-2*math.pi*u+0  # direction of u in Blender's equirect: phi = pi(1-2u)
az=math.radians(110);Es,No=math.sin(az),math.cos(az);want=math.atan2(.8746*Es+.4849*No,.4849*Es-.8746*No);phi=math.pi*(1-2*u)
tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,phi-want);nt.links.new(tc.outputs['Generated'],mp.inputs[0]);nt.links.new(mp.outputs[0],e.inputs[0]);nt.links.new(e.outputs[0],nt.nodes['Background'].inputs[0]);nt.nodes['Background'].inputs[1].default_value=1.4
print('SUN image elevation',round(el,1),'local azimuth',round(math.degrees(want),1))
sun=link(bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN')));sun.data.energy=1.5;sun.data.angle=.012;sun.data.color=(1,.93,.82);d=Vector((math.cos(want)*math.cos(math.radians(el)),math.sin(want)*math.cos(math.radians(el)),math.sin(math.radians(el))));sun.rotation_euler=d.to_track_quat('Z','Y').to_euler()
CAM={'delivery':((21.5,22.4,5.2),(28.2,9.5,.4),23),'hammock':((5.6,5.4,1.6),(10.4,9.5,1.25),26),'nwalk':((3.4,1.45,1.55),(24,2.6,1.2),24),'ngarden':((4.6,5.0,1.6),(10.6,9.6,1.35),20),'nbay':((20.5,20.2,2.6),(28.6,7,1.6),22),'nover':((14,30,17),(30,3,1.5),24),'overview':((42,31,45),(37,2.5,0),17.5),'top':((40,6,120),(40,6,0),50),'streetview':((.95,20.79,2.45),(.95-8.49,20.79-5.29,2.45+1.02),19),'entrance':((-25.5,20.3,1.75),(6,14.0,2.3),24),'walkway':((53.6,2.05,1.65),(16,3.0,2.7),25),'no26':((34.2,20.2,2.0),(26.6,2,4.3),21),'pano':((29.5,17.6,1.7),(29.5,0,1.7),20),'exit':((97.6,-19.5,1.75),(93.5,6,2.6),26),'garden':((57,12.6,1.9),(24,9.5,2.9),23),'parking':((-17.2,19.6,2.6),(10,10.5,1.6),24),'corner22':((96.8,9.5,7.5),(90.5,-2,.8),24)}
for n,(p,t,l) in CAM.items():
    c=link(bpy.data.objects.new('cam_'+n,bpy.data.cameras.new(n)));c.location=p;c.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.data.lens=l;
    if n=='top':c.data.type='ORTHO';c.data.ortho_scale=130;c.rotation_euler=(0,0,0)
    if n=='pano':c.data.type='PANO';c.data.panorama_type='EQUIRECTANGULAR';c.rotation_euler=(math.pi/2,0,math.pi)
    c.data.clip_end=800
S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=8;c.transparent_max_bounces=16;c.use_adaptive_sampling=True;c.adaptive_threshold=.02;c.sample_clamp_indirect=6;c.caustics_reflective=c.caustics_refractive=False
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.3;S.render.threads_mode='FIXED';S.render.threads=28
bpy.ops.wm.save_as_mainfile(filepath=W+'r/scene2.blend');print('SLABS',len(SL),round(sum(x[0] for x in SL),1),round(sum(x[1] for x in SL),1));print('SAVED')
