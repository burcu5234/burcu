"""python3 altin.py cikti.png [örnek] [yazı tipi.ttf]  -> şeffaf zeminde külçe altın (Blender/Cycles)"""
import bpy,sys,math,bmesh,os
from mathutils import Vector
cik=sys.argv[1];orn=int(sys.argv[2]) if len(sys.argv)>2 else 160
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mat(ad,renk,rough,bump):
    m=bpy.data.materials.new(ad);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF']
    b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=rough
    c=n.new('ShaderNodeTexCoord');a=n.new('ShaderNodeTexNoise');a.inputs['Scale'].default_value=2.2;a.inputs['Detail'].default_value=3
    k=n.new('ShaderNodeBump');k.inputs['Strength'].default_value=bump;k.inputs['Distance'].default_value=.12
    l.new(c.outputs['Object'],a.inputs['Vector']);l.new(a.outputs['Fac'],k.inputs['Height']);l.new(k.outputs['Normal'],b.inputs['Normal']);return m
G=mat('altin',(.78,.47,.135),.21,.035);KOYU=mat('koyu',(.46,.25,.06),.4,.02)
def kulce(yer,donus,yazi=True):
    L,W,H=2.3,1.12,.62;t=.8;bm=bmesh.new()
    a=[bm.verts.new((x*L/2,y*W/2,0)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))];u=[bm.verts.new((x*(L/2-.17),y*W/2*t*.88,H)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]
    bm.faces.new(a[::-1]);bm.faces.new(u)
    for i in range(4):bm.faces.new((a[i],a[(i+1)%4],u[(i+1)%4],u[i]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bmesh.ops.bevel(bm,geom=list(bm.edges),offset=.055,segments=5,profile=.6,affect='EDGES')
    me=bpy.data.meshes.new('k');bm.to_mesh(me);bm.free();o=bpy.data.objects.new('k',me);sc.collection.objects.link(o);o.data.materials.append(G)
    # üst yüzde çökük pano
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,H));c=bpy.context.object;c.scale=(1.72,.66,.07)
    bv=c.modifiers.new('b','BEVEL');bv.width=.03;bv.segments=3
    d=o.modifiers.new('d','BOOLEAN');d.object=c;d.operation='DIFFERENCE';d.solver='EXACT';c.hide_render=True;c.parent=o
    for p in me.polygons:p.use_smooth=True
    w=o.modifiers.new('w','WEIGHTED_NORMAL')
    if yazi:
        bpy.ops.object.text_add(location=(0,0,H-.036));x=bpy.context.object;x.data.body='ALTIN';x.data.align_x='CENTER';x.data.align_y='CENTER';x.data.size=.5;x.data.space_character=1.18;x.data.extrude=.012;x.data.bevel_depth=.005;x.data.bevel_resolution=3
        try:x.data.font=bpy.data.fonts.load(sys.argv[3])
        except Exception as e:print('font',e)
        x.data.materials.append(KOYU);x.parent=o
    o.location=yer;o.rotation_euler=[math.radians(v) for v in donus];return o
V=os.environ.get('V','a')
if V=='a':kulce((-.95,.95,0),(0,0,24),False);kulce((.95,1.25,0),(0,0,24),False);kulce((.0,1.05,.625),(0,0,24))
else:kulce((0,1,0),(0,0,24))
# zemin: yalnızca gölge
bpy.ops.mesh.primitive_plane_add(size=30);p=bpy.context.object;p.is_shadow_catcher=True
def isik(yer,boy,guc,renk,hedef=(0,.6,.6)):
    d=bpy.data.lights.new('i','AREA');d.shape='RECTANGLE';d.size,d.size_y=boy;d.energy=guc;d.color=renk;o=bpy.data.objects.new('i',d);sc.collection.objects.link(o);o.location=yer;o.rotation_euler=(Vector(hedef)-Vector(yer)).to_track_quat('-Z','Y').to_euler();return o
H=(0,1,.6)
isik((-4.5,-1,4.5),(1.6,5),150,(1,.95,.86),H);isik((4.8,-2.5,2.4),(.9,4.5),95,(1,.88,.72),H);isik((.5,5.5,4.8),(5,.9),190,(1,.97,.9),H);isik((-1.2,-6,2.2),(1.1,3),55,(1,.95,.88),H)
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;n=wd.node_tree.nodes;l=wd.node_tree.links
c=n.new('ShaderNodeTexCoord');g=n.new('ShaderNodeTexGradient');mp=n.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,math.radians(-90),0);r=n.new('ShaderNodeValToRGB')
r.color_ramp.elements[0].color=(.035,.018,.008,1);r.color_ramp.elements[1].color=(.80,.66,.46,1);r.color_ramp.elements[0].position=.42;r.color_ramp.elements[1].position=.8
s=n.new('ShaderNodeSeparateXYZ');a=n.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=.5;a.inputs[2].default_value=.5
l.new(c.outputs['Generated'],s.inputs[0]);l.new(s.outputs['Z'],a.inputs[0]);l.new(a.outputs[0],r.inputs['Fac']);l.new(r.outputs['Color'],n['Background'].inputs['Color']);n['Background'].inputs['Strength'].default_value=.55
k=bpy.data.cameras.new('c');k.lens=62 if V=='a' else 95;ko=bpy.data.objects.new('c',k);sc.collection.objects.link(ko);ko.location=(-.6,-6.6,6.0);ko.rotation_euler=(Vector((0,1.05,.42) if V=='a' else (0,1,.3))-ko.location).to_track_quat('-Z','Y').to_euler();sc.camera=ko
sc.render.engine='CYCLES';sc.cycles.samples=orn;sc.cycles.use_denoising=True;sc.render.film_transparent=True;sc.render.resolution_x=1400;sc.render.resolution_y=1050;sc.render.resolution_percentage=100 if orn>60 else 50
sc.view_settings.view_transform='Standard';sc.render.image_settings.color_mode='RGBA';sc.render.filepath=cik;bpy.ops.render.render(write_still=True)
