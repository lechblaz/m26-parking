# turns the day scene into a clear evening, about 40 minutes after sunset: path lights, tree lights, lit windows, cafe
import bpy,json,math
W='/tmp/claude-1000/s/994067559765/scratchpad/'
def night():
    S=bpy.context.scene;L=json.load(open(W+'work/data.json'))['L']['2F'];M=bpy.data.materials
    def em(n,c,s):b=M[n].node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=s
    em('lamp',(1,.62,.30),22);em('lit0',(1,.55,.24),.9);em('lit1',(1,.64,.34),.55);em('lit2',(1,.48,.18),.35)
    own={'lamp','lit0','lit1','lit2'}
    for m in M:   # parked cars: headlights off
        if m.name in own or not m.use_nodes:continue
        for n in m.node_tree.nodes:
            if n.type=='EMISSION':
                for l in list(n.inputs['Strength'].links):m.node_tree.links.remove(l)
                n.inputs['Strength'].default_value=0
    nt=S.world.node_tree;nt.nodes.clear();N=nt.nodes.new;K=nt.links.new
    tc=N('ShaderNodeTexCoord');sp=N('ShaderNodeSeparateXYZ');r=N('ShaderNodeValToRGB');b=N('ShaderNodeBackground');o=N('ShaderNodeOutputWorld');K(tc.outputs['Generated'],sp.inputs[0]);K(sp.outputs[2],r.inputs[0]);K(r.outputs[0],b.inputs[0]);K(b.outputs[0],o.inputs[0])
    e=r.color_ramp.elements;e[0].position=0;e[0].color=(.15,.155,.21,1);e[1].position=1;e[1].color=(.010,.022,.070,1)
    for p,c in((.10,(.075,.10,.19)),(.35,(.024,.046,.125))):x=e.new(p);x.color=(*c,1)
    b.inputs[1].default_value=1.7
    s=bpy.data.objects['sun'];s.data.energy=.05;s.data.color=(.6,.75,1);s.data.angle=.05
    def lamp(k,p,**a):
        l=bpy.data.lights.new('n','SPOT' if k=='s' else 'POINT');ob=bpy.data.objects.new('n',l);S.collection.objects.link(ob);ob.location=p
        for q,v in a.items():setattr(l,q,v)
        return ob
    warm=(1,.60,.30)
    for x,y,k in L['lights']:
        if k in'bc':
            across=k=='b' and (x<-6 or y>2.5);dx=(.10 if (26.8<x<27 or 63.9<x<64) else -.10) if across else 0;dy=0 if across else .10 if k=='c' else -.10
            lamp('s',(x+dx,y+dy,.55),energy=190,color=warm,spot_size=2.85,spot_blend=.9,shadow_soft_size=.05)
        else:
            l=lamp('s',(x+.05,y,.40),energy=30,color=warm,spot_size=2.2,spot_blend=.8,shadow_soft_size=.04);l.rotation_euler=(0,-.7,0)
    # shielded uplights under selected trees
    for t,p in [(t,55) for t in L['kept']]+[(t,75 if k in 'PS' else 22) for t,k in zip(L['new'],L['spec'])]:
        big=p>30;a=-2.2;x,y=t[0]+math.cos(a)*(1.0 if big else .8),t[1]+math.sin(a)*(1.0 if big else .8)
        l=lamp('s',(x,y,.12),energy=p*22,color=(1,.74,.46),spot_size=1.6,spot_blend=.7,shadow_soft_size=.04);l.rotation_euler=(math.pi,0,0)
    for a in(9.2,27.7,46.2,64.8,83.6):lamp('s',(a,.75,2.84),energy=130,color=(1,.70,.42),spot_size=2.3,spot_blend=.8,shadow_soft_size=.12)
    lamp('s',(-8.25,.6,2.66),energy=130,color=(1,.70,.42),spot_size=2.3,spot_blend=.8,shadow_soft_size=.12)
    for i in range(4):lamp('p',(-18+i*2.8,14.55,2.2),energy=40,color=(1,.62,.32),shadow_soft_size=.08)
    lamp('p',(8.1,9.05,1.93),energy=28,color=(1,.60,.28),shadow_soft_size=.05)
    S.view_settings.look='AgX - Base Contrast';S.view_settings.exposure=1.75;S.cycles.sample_clamp_indirect=3;S.cycles.use_light_tree=True
