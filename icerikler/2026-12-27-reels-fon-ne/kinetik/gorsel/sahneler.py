"""python sahneler.py AD cikti.png ORNEK yazi.ttf [YUZDE] [k 0-1]
AD: hisse tahvil takvim katilim sepet degisken serbest. Şeffaf zemin, altin.py ile aynı ışık dili (bpy 5.2)."""
import bpy,sys,math
from mathutils import Vector
AD,CIK,ORN,FONT=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4];YUZ=int(sys.argv[5]) if len(sys.argv)>5 else 100;K=float(sys.argv[6]) if len(sys.argv)>6 else 0
R=math.radians
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;fnt=bpy.data.fonts.load(FONT)
def mat(ad,renk,rough,met=0,kat=0):
    m=bpy.data.materials.new(ad);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Metallic'].default_value=met;b.inputs['Roughness'].default_value=rough;b.inputs['Coat Weight'].default_value=kat;return m
G=mat('altin',(.78,.47,.135),.22,1);GM=mat('altinmat',(.70,.42,.13),.38,1);KH=mat('kahve',(.045,.02,.011),.32,0,.5);OR=mat('orta',(.25,.13,.075),.4,0,.3);KR=mat('krem',(.80,.68,.50),.45,0,.2);KG=mat('kagit',(.90,.85,.76),.62);CZ=mat('cizgi',(.55,.45,.35),.6);BY=mat('beyaz',(.93,.90,.85),.4,0,.2)
def bos(yer=(0,0,0),don=(0,0,0)):
    e=bpy.data.objects.new('e',None);sc.collection.objects.link(e);e.location=yer;e.rotation_euler=[R(a) for a in don];return e
def kutu(m,x,y,z,sx,sy,sz,p=None,bev=.04,don=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.data.transform(__import__('mathutils').Matrix.Diagonal((sx,sy,sz,1)));o.location=(x,y,z);o.rotation_euler=[R(a) for a in don];o.data.materials.append(m)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=min(bev,min(sx,sy,sz)*.45);b.segments=5
        for f in o.data.polygons:f.use_smooth=True
        o.modifiers.new('w','WEIGHTED_NORMAL')
    if p:o.parent=p
    return o
def sil(m,a,b,r,p=None):
    a,b=Vector(a),Vector(b);d=b-a;bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d.length,vertices=48,location=(a+b)/2);o=bpy.context.object;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();o.data.materials.append(m)
    b=o.modifiers.new('b','BEVEL');b.width=r*.25 if d.length>r else d.length*.2;b.segments=3;b.limit_method='ANGLE'
    for f in o.data.polygons:f.use_smooth=True
    if p:o.parent=p
    return o
def yazi(s,x,y,z,boy,m,p=None,kal=.006,ara=1.04,hiza='CENTER',en=None):
    bpy.ops.object.text_add(location=(x,y,z),rotation=(R(90),0,0));o=bpy.context.object;d=o.data;d.body=s;d.font=fnt;d.size=boy;d.align_x=hiza;d.align_y='CENTER';d.extrude=kal;d.space_character=ara;d.materials.append(m)
    if en:
        bpy.context.view_layer.update()
        if o.dimensions.x>en:d.size*=en/o.dimensions.x
    if p:o.parent=p
    return o
def belge(baslik,yer,don,w=1.75,h=2.25,m=KG):
    e=bos(yer,don);kutu(m,0,0,h/2,w,.05,h,e,.02);y=-.028
    for a,b,c,d in((0,h-.1,w-.2,.022),(0,.1,w-.2,.022),(-w/2+.1,h/2,.022,h-.2),(w/2-.1,h/2,.022,h-.2)):kutu(GM,a,y,b,c,.012,d,e,0)
    yazi(baslik,0,y-.004,h-.48,.34,KH,e,en=w-.42);kutu(GM,0,y,h-.76,.5,.01,.02,e,0)
    for i,q in enumerate((.72,.72,.6,.66)):kutu(CZ,-(.72-q)*w/2,y,h-1.0-i*.17,q*w,.008,.035,e,0)
    sil(G,(w/2-.42,y-.03,.42),(w/2-.42,y+.02,.42),.2,e);sil(GM,(w/2-.42,y-.045,.42),(w/2-.42,y,.42),.13,e)
    kutu(CZ,-w/2+.5,y,.34,.5,.008,.03,e,0);return e
def kulce(yer,donz,s=1):
    import bmesh;L,W,H=2.0,.95,.55;bm=bmesh.new();a=[bm.verts.new((x*L/2,y*W/2,0)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))];u=[bm.verts.new((x*(L/2-.16),y*W*.35,H)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]
    bm.faces.new(a[::-1]);bm.faces.new(u)
    for i in range(4):bm.faces.new((a[i],a[(i+1)%4],u[(i+1)%4],u[i]))
    bmesh.ops.bevel(bm,geom=list(bm.edges),offset=.05,segments=5,profile=.6,affect='EDGES');me=bpy.data.meshes.new('k');bm.to_mesh(me);bm.free()
    for f in me.polygons:f.use_smooth=True
    o=bpy.data.objects.new('k',me);sc.collection.objects.link(o);me.materials.append(G);o.modifiers.new('w','WEIGHTED_NORMAL');o.location=yer;o.rotation_euler=(0,0,R(donz));o.scale=(s,)*3
    return o
KAM=((-2.6,-8.6,4.0),(0,0,.95),62)
if AD=='hisse':
    e=bos((0,0,0),(0,0,8))
    def bina(m,x,y,w,d,h,c,n):
        kutu(m,x,y,h/2,w,d,h,e,.05);kutu(m,x,y,h+.04,w*.62,d*.62,.12,e,.03)
        kat=int((h-.55)/.36);
        for r in range(kat):
            for q in range(n):
                xx=x-w/2+w*(q+.5)/n;kutu(c,xx,y-d/2-.004,h-.32-r*.36,w/n*.55,.02,.2,e,0)
                yy=y-d/2+d*(q+.5)/n;kutu(c,x-w/2-.004,yy,h-.32-r*.36,.02,d/n*.55,.2,e,0)
        kutu(c,x,y-d/2-.01,.17,.26,.03,.34,e,0)
    bina(KR,-1.3,.25,1.05,1.0,1.95,KH,3);bina(KH,0,.35,1.15,1.05,2.7,G,3);bina(OR,1.3,.25,1.05,1.0,1.6,KR,3)
    for i,x in enumerate((-1.3,0,1.3)):
        q=bos((x,-1.15,0),(-14,0,0));q.parent=e;kutu(G,0,0,.26,1.02,.09,.5,q,.05);yazi('HİSSE',0,-.05,.26,.27,KH,q)
    KAM=((-2.6,-8.8,4.4),(0,0,1.02),58)
elif AD=='tahvil':
    belge('TAHVİL',(-.95,.25,0),(-10,0,9));belge('BONO',(.98,-.15,0),(-10,0,-9))
    KAM=((-.6,-9,3.2),(0,0,1.08),66)
elif AD=='takvim':
    e=bos((0,0,.0),(-14,0,10));w,h=2.9,2.5
    kutu(KH,0,.06,h/2,w+.1,.12,h+.1,e,.05);kutu(BY,0,-.04,h/2,w,.08,h,e,.03);kutu(KH,0,-.075,h-.27,w,.06,.54,e,.03);yazi('VADE',0,-.108,h-.27,.34,KR,e,ara=1.15)
    for i in range(8):
        x=-w/2+.35+i*(w-.7)/7;bpy.ops.mesh.primitive_torus_add(location=(x,0,h),rotation=(0,R(90),0),major_radius=.13,minor_radius=.024,major_segments=40);o=bpy.context.object;o.data.materials.append(G);o.parent=e
        for f in o.data.polygons:f.use_smooth=True
    for r in range(4):
        for q in range(7):
            n=r*7+q;x=-w/2+.32+q*(w-.64)/6;z=h-.84-r*.43;son=n>=25
            kutu(G if son else KR,x,-.09,z,.31,.05 if son else .025,.31,e,.03);yazi(str(n+1),x,-.12 if son else -.106,z,.15,KH if son else CZ,e,kal=.002)
    kutu(OR,0,.75,.05,2.6,.5,.1,None,.03)
    KAM=((-2.2,-9,3.6),(-.12,0,1.2),62)
elif AD=='katilim':
    belge('KİRA SERTİFİKASI',(-1.0,.55,0),(-10,0,10),1.8,2.25)
    e=bos((1.05,.55,0),(-10,0,-10));kutu(KH,0,0,.95,1.5,.12,1.9,e,.06);kutu(GM,0,-.064,.95,1.28,.01,1.68,e,0);kutu(KH,0,-.068,.95,1.24,.012,1.64,e,0);yazi('KATILMA',0,-.08,1.2,.23,KR,e);yazi('HESABI',0,-.08,.93,.23,KR,e);sil(G,(0,-.09,.5),(0,-.06,.5),.13,e)
    kulce((-.05,-.75,0),10,.86);KAM=((-1.6,-8.8,4.2),(0,0,.95),62)
elif AD=='sepet':
    e=bos((0,0,0),(0,0,14));W,DD,H=2.7,1.5,1.05;fl=.16
    def ks(z):k=z/H*fl;return W/2-fl+k,DD/2-fl+k
    kutu(KH,0,0,.05,W-2*fl,DD-2*fl,.08,e,.03)
    for z,r in((.08,.035),(.4,.024),(.72,.024),(H,.05)):
        a,b=ks(z);P=[(-a,-b,z),(a,-b,z),(a,b,z),(-a,b,z)]
        for i in range(4):
            sil(G,P[i],P[(i+1)%4],r,e);bpy.ops.mesh.primitive_uv_sphere_add(radius=r*1.02,location=P[i]);o=bpy.context.object;o.data.materials.append(G);o.parent=e
            for f in o.data.polygons:f.use_smooth=True
    a0,b0=ks(.08);a1,b1=ks(H)
    for i in range(10):
        u=-1+2*i/9
        for sg in(-1,1):sil(G,(u*a0,sg*b0,.08),(u*a1,sg*b1,H),.02,e)
    for i in range(6):
        u=-1+2*i/5
        for sg in(-1,1):sil(G,(sg*a0,u*b0,.08),(sg*a1,u*b1,H),.02,e)
    for x,y,w,h,m,c,dz in((-.72,.12,.72,1.75,KH,G,4),(.02,.2,.72,2.05,KR,KH,-3),(.74,.08,.72,1.7,OR,KR,5)):
        q=bos((x,y,.1),(0,0,dz));q.parent=e;kutu(m,0,0,h/2,w,.72,h,q,.05);yazi('FON',0,-.365,h-.32,.25,c,q)
    KAM=((-2.4,-8.6,4.3),(0,0,.92),64)
elif AD=='degisken':
    e=bos((0,0,0),(0,0,9));A=(1.9,1.1,.85,.6);B=(.7,1.75,.6,1.35);k=K*K*(3-2*K)
    kutu(BY,0,-.05,.06,4.3,1.5,.12,e,.05)
    for i,(s,m,c) in enumerate((('HİSSE',KH,G),('TAHVİL',OR,KR),('ALTIN',G,KH),('DİĞER',KR,KH))):
        x=-1.5+i;h=A[i]+(B[i]-A[i])*k;kutu(m,x,0,.12+h/2,.84,.84,h,e,.06);yazi(s,x,-.425,.12+.24,.19,c,e,en=.72)
    KAM=((-2.2,-8.8,4.2),(0,0,.82),60)
elif AD=='serbest':
    def kart(m,yer,don,on):
        e=bos(yer,don);kutu(m,0,0,.95,3.0,.07,1.9,e,.035)
        if on:
            for a,b,c,d in((0,1.8,2.8,.018),(0,.1,2.8,.018),(-1.4,.95,.018,1.7),(1.4,.95,.018,1.7)):kutu(GM,a,-.036,b,c,.01,d,e,0)
            yazi('NİTELİKLİ',-1.2,-.045,1.2,.42,KR,e,hiza='LEFT');yazi('YATIRIMCI',-1.2,-.045,.74,.42,KR,e,hiza='LEFT')
    kart(G,(.35,.75,.02),(-12,0,-3),False);kart(KH,(-.1,0,.02),(-12,0,9),True);KAM=((-1.5,-9,3.4),(.05,.1,.95),66)
bpy.ops.mesh.primitive_plane_add(size=40);p=bpy.context.object;p.is_shadow_catcher=True
def isik(yer,boy,guc,renk,h=(0,0,.8)):
    d=bpy.data.lights.new('i','AREA');d.shape='RECTANGLE';d.size,d.size_y=boy;d.energy=guc;d.color=renk;o=bpy.data.objects.new('i',d);sc.collection.objects.link(o);o.location=yer;o.rotation_euler=(Vector(h)-Vector(yer)).to_track_quat('-Z','Y').to_euler()
isik((-5,-4.5,6),(3,5),520,(1,.95,.88));isik((5.5,-3.5,3),(1.4,5),170,(1,.89,.75));isik((.5,5,5.5),(6,1.2),260,(1,.97,.9))
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;n=wd.node_tree.nodes;l=wd.node_tree.links;c=n.new('ShaderNodeTexCoord');r=n.new('ShaderNodeValToRGB');s=n.new('ShaderNodeSeparateXYZ');a=n.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=.5;a.inputs[2].default_value=.5
r.color_ramp.elements[0].color=(.05,.03,.018,1);r.color_ramp.elements[1].color=(.85,.74,.58,1);r.color_ramp.elements[0].position=.4;r.color_ramp.elements[1].position=.8
l.new(c.outputs['Generated'],s.inputs[0]);l.new(s.outputs['Z'],a.inputs[0]);l.new(a.outputs[0],r.inputs['Fac']);l.new(r.outputs['Color'],n['Background'].inputs['Color']);n['Background'].inputs['Strength'].default_value=.6
kk=bpy.data.cameras.new('c');ko=bpy.data.objects.new('c',kk);sc.collection.objects.link(ko);ko.location,hd,kk.lens=KAM;ko.rotation_euler=(Vector(hd)-ko.location).to_track_quat('-Z','Y').to_euler();sc.camera=ko
sc.render.engine='CYCLES';sc.cycles.samples=ORN;sc.cycles.use_denoising=True;sc.render.film_transparent=True;sc.render.resolution_x=1400;sc.render.resolution_y=1050;sc.render.resolution_percentage=YUZ;sc.view_settings.view_transform='Standard';sc.render.image_settings.color_mode='RGBA';sc.render.filepath=CIK;bpy.ops.render.render(write_still=True)
