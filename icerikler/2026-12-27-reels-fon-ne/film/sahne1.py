"""Bölüm 1 filminin 3B sahnesi (bpy 5.2.6).
python sahne1.py KLASOR GENISLIK ORNEK kare,kare | bas-son"""
import bpy,math,random,sys,os,time
from mathutils import Vector
OUT,W,SPP,K=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
FPS,SURE=24,33
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
kl=lambda v:max(0,min(1,v))
def e(v):v=kl(v);return v*v*v*(v*(6*v-15)+10)
ar=lambda t,a,b:e((t-a)/(b-a));l=lambda a,b,k:a+(b-a)*k
def lin(h):return [((v+.055)/1.055)**2.4 if v>.04045 else v/12.92 for v in [int(h[i:i+2],16)/255 for i in(0,2,4)]]+[1]
def mat(n,h,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=lin(h)
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return m
GOLD=mat('gold','C39A5E',Metallic=1,Roughness=.27);KREM=mat('krem','E9DBC1',Roughness=.36,Coat_Weight=.35);KAHVE=mat('kahve','38241A',Roughness=.28,Coat_Weight=.5);ORTA=mat('orta','8C6A51',Roughness=.34,Coat_Weight=.35)
ZEMIN=mat('zemin','F1E9DD',Roughness=.7);KAIDE=mat('kaide','F6EFE4',Roughness=.5)
def yum(o,m,aci=.6):
    o.data.materials.append(m);bpy.context.view_layer.objects.active=o
    for p in o.data.polygons:p.use_smooth=True
    return o
def pah(o,g,s=4):
    b=o.modifiers.new('b','BEVEL');b.width=g;b.segments=s;b.limit_method='ANGLE';w=o.modifiers.new('n','WEIGHTED_NORMAL');return o
A=bpy.ops.mesh
A.primitive_plane_add(size=120);yum(bpy.context.object,ZEMIN)
# --- havuz: kaide + gold çerçeve
A.primitive_cylinder_add(vertices=160,radius=1.6,depth=4);kaide=pah(yum(bpy.context.object,KAIDE),.05)
A.primitive_torus_add(major_segments=200,minor_segments=24,major_radius=1.6,minor_radius=.055);halka=yum(bpy.context.object,GOLD)
# --- paralar: merkez = izleyicinin payı
r=.165;N=44;random.seed(5);B=[]
for i in range(N+1):
    A.primitive_uv_sphere_add(segments=64,ring_count=32,radius=r);o=bpy.context.object
    d=0 if i==0 else 1.36*math.sqrt((i+1.2)/(N+1.2));a=i*2.39996
    yum(o,GOLD if i==0 else random.choice([KREM,KAHVE,ORTA]));B.append((o,d*math.cos(a),d*math.sin(a),random.random()))
# --- dört fon çeşidi (oran iması yok, büyüme iması yok)
YER=[(-1.06,1.0),(1.06,1.0),(-1.06,-1.25),(1.06,-1.25)];DR=.82;F=[]
for j,(px,py) in enumerate(YER):
    A.primitive_cylinder_add(vertices=128,radius=DR,depth=4);k=pah(yum(bpy.context.object,KAIDE),.04)
    A.primitive_torus_add(major_segments=160,minor_segments=20,major_radius=DR,minor_radius=.038);h=yum(bpy.context.object,GOLD);ic=[]
    def ekle(o,x,y,z):ic.append((o,x,y,z,o.rotation_euler.z))
    if j==0:   # kısa vadeli araçlar: diskler
        for x,y,m,n in[(-.3,.2,KREM,3),(.32,.14,KAHVE,2),(0,-.36,ORTA,3)]:
            for q in range(n):A.primitive_cylinder_add(vertices=96,radius=.25,depth=.1);ekle(pah(yum(bpy.context.object,m),.022),x,y,.055+q*.108)
    elif j==1: # altın: külçe
        for x,y,z,w in[(-.23,0,.1,.08),(.23,.02,.1,-.05),(0,0,.3,.75)]:
            A.primitive_cube_add(size=1);o=bpy.context.object;o.data.transform(__import__('mathutils').Matrix.Diagonal((.36,.8,.19,1)))
            for v in o.data.vertices:
                if v.co.z>0:v.co.x*=.76;v.co.y*=.88
            o.rotation_euler.z=w;ekle(pah(yum(o,GOLD),.025),x,y,z)
    elif j==2: # hisseler: eş boy küpler
        for q,(x,y) in enumerate([(-.3,.28),(.12,.34),(.42,-.02),(-.42,-.16),(.02,-.08),(.2,-.46),(-.2,-.5)]):
            A.primitive_cube_add(size=.27);o=bpy.context.object;o.rotation_euler.z=q*.5;ekle(pah(yum(o,[KAHVE,KREM,GOLD,ORTA][q%4]),.03),x,y,.136)
    else:      # katılım: farklı biçimler
        A.primitive_uv_sphere_add(segments=64,ring_count=32,radius=.22);ekle(yum(bpy.context.object,GOLD),-.26,.22,.22)
        A.primitive_cube_add(size=.36);bpy.context.object.rotation_euler.z=.4;ekle(pah(yum(bpy.context.object,KREM),.04),.3,.18,.18)
        A.primitive_cylinder_add(vertices=96,radius=.23,depth=.3);ekle(pah(yum(bpy.context.object,KAHVE),.03),.02,-.36,.15)
    F.append((k,h,ic,px,py))
def isik(loc,g,s,c,t=(0,0,0)):
    q=bpy.data.lights.new('l','AREA');q.energy=g;q.size=s;q.color=c;o=bpy.data.objects.new('l',q);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(t)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
isik((-6,3.5,7),1050,2.6,(1,.92,.82));isik((6,-3,6),260,6,(1,.96,.91));isik((1,8,5),260,4,(1,.88,.74))
isik((0,17,8),2600,14,(1,.93,.85),(0,17,0))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(1,.95,.88,1);bg.inputs[1].default_value=.62
c=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',c);sc.collection.objects.link(cam);sc.camera=cam;c.sensor_fit='VERTICAL';c.sensor_height=36;c.lens=50;c.dof.use_dof=True
# kamera anahtarları: sn, bakış noktası, uzaklık, yükseklik açısı, yatay açı, f
CAM=[(0,(0,.6,1.0),7.6,29,-16,.5),(3.7,(0,.5,.98),7.0,32,-6,.5),(5.6,(0,.18,.66),4.3,29,6,.35),(7.6,(0,.2,.66),4.2,30,12,.35),(10,(0,1.25,.4),10.6,46,4,1.4),(15.4,(0,.75,.5),9.4,42,-10,1.1),(20.6,(0,.6,.6),8.5,31,12,.8),(22,(0,.8,1.0),10.4,21,8,1.4),(26,(0,.8,.9),10.4,21,-6,1.4),(29,(0,1.0,.1),13.6,52,-2,3),(33.1,(0,1.0,.1),13.0,54,2,3)]
def kamera(t):
    i=max(0,min(len(CAM)-2,sum(k[0]<=t for k in CAM)-1));p=[CAM[max(0,i-1)],CAM[i],CAM[i+1],CAM[min(len(CAM)-1,i+2)]]
    T=[k[0] for k in p];s=(t-T[1])/(T[2]-T[1]);D=T[2]-T[1]
    def h(f):
        v=[f(k) for k in p];m1=(v[2]-v[0])/(T[2]-T[0]) if i>0 else 0;m2=(v[3]-v[1])/(T[3]-T[1]) if i<len(CAM)-2 else 0
        if (v[1]-v[0])*(v[2]-v[1])<=0:m1=0
        if (v[2]-v[1])*(v[3]-v[2])<=0:m2=0
        return (2*s**3-3*s*s+1)*v[1]+(s**3-2*s*s+s)*D*m1+(-2*s**3+3*s*s)*v[2]+(s**3-s*s)*D*m2
    hd=Vector([h(lambda k:k[1][q]) for q in range(3)]);u,el,az,f=h(lambda k:k[2]),math.radians(h(lambda k:k[3])),math.radians(h(lambda k:k[4])),h(lambda k:k[5])
    cam.location=hd+u*Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)));cam.rotation_euler=(hd-cam.location).to_track_quat('-Z','Y').to_euler();c.dof.aperture_fstop=f
def dusus(t,t0,h0,g=16):  # düşme + iki küçük sekme
    u=t-t0
    if u<0:return h0
    T=math.sqrt(2*h0/g)
    if u<T:return h0-g*u*u/2
    u-=T;v=g*T*.36
    for _ in range(3):
        if u<2*v/g:return v*u-g*u*u/2
        u-=2*v/g;v*=.36
    return 0
def kare(t):
    top=ar(t,10,12.8);cik=ar(t,11.6,13.6)
    # havuz yüksekliği: yukarı ve aşağı eşit süre ve eşit pay
    H=.34*cik+.8*(ar(t,21.3,22.9)-ar(t,23.1,24.7))-.8*0;H+=-.24*(ar(t,24.0,25.2)-ar(t,25.3,26.2))
    son=ar(t,26.2,27.6);H=l(H,-.12,son)
    kaide.location=(0,0,H-2);halka.location=(0,0,H-.005) if H>0 else (0,0,H-.1);kaide.hide_render=halka.hide_render=t<11.5 or t>27.7
    for i,(o,x,y,q) in enumerate(B):
        s=l(2.55+.12*math.sin(q*9),1,top);dr=(1-top)*.05;X=x*s+dr*math.sin(t*.7+q*6);Y=y*s+dr*math.cos(t*.6+q*6);z=r+max(H,0)*(1 if top>.6 else 0)
        if i==0:z+=dusus(t,4.0,5.5) if t<10 else 0;z+=.34*(ar(t,17.2,18.4)-ar(t,25.4,26.2));o.hide_render=t<4 or t>27.7
        else:o.hide_render=t>27.7
        k=1-ar(t,26.2+q*.5,27.0+q*.5);o.scale=(max(k,.001),)*3;o.location=(X,Y,z-r*(1-k))
    for j,(k,h,ic,px,py) in enumerate(F):
        g=ar(t,26.3+j*.15,27.5+j*.15);z=l(-.15,.3,g);k.location=(px,py,z-2);h.location=(px,py,z-.004);k.hide_render=h.hide_render=t<26.3
        for n,(o,x,y,zz,rz) in enumerate(ic):
            a=26.8+j*.18+n*.07;g2=ar(t,a,a+.55);o.hide_render=t<a;o.scale=(max(g2,.001),)*3;o.location=(px+x,py+y,z+zz*g2+(1-g2)*.25);o.rotation_euler.z=rz+(1-g2)*.8
    kamera(t);p=B[0][0].location;ho=Vector((0,0,max(H,0)+r));od=ho if t<4.3 or t>26 else Vector((p.x,p.y,min(p.z,2)));c.dof.focus_distance=(cam.location-od).length
R=sc.render;R.engine='CYCLES';y=sc.cycles;y.samples=SPP;y.use_adaptive_sampling=False;y.use_denoising=True;y.denoiser='OPENIMAGEDENOISE';y.max_bounces=3;y.diffuse_bounces=2;y.glossy_bounces=2;y.caustics_reflective=y.caustics_refractive=False;R.use_persistent_data=True
R.resolution_x=W;R.resolution_y=W*16//9;R.image_settings.file_format='PNG';R.image_settings.compression=15;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.55
os.makedirs(OUT,exist_ok=True)
if K=='iz':  # gold payın ekrandaki yeri (yazı katmanı için)
    import json;from bpy_extras.object_utils import world_to_camera_view as wv
    Z=[]
    for f in range(FPS*SURE):
        kare(f/FPS);bpy.context.view_layer.update();p=wv(sc,cam,B[0][0].location);Z.append([round(p.x*1080,1),round((1-p.y)*1920,1)])
    json.dump(Z,open(os.path.join(OUT,'iz.json'),'w'));sys.exit()
L=range(*map(int,K.split('-'))) if '-' in K else [int(v) for v in K.split(',')]
for f in L:
    yol=os.path.join(OUT,f'{f:05d}.png')
    if os.path.exists(yol):continue
    t0=time.time();kare(f/FPS);R.filepath=yol+'.tmp.png';bpy.ops.render.render(write_still=True);os.replace(yol+'.tmp.png',yol);print('KARE',f,round(time.time()-t0,1),flush=True)
