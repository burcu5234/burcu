"""Yıl özeti carousel'inin üç boyutlu sahneleri (Blender/bpy, Cycles).
Kullanım: python sahne.py VERI.json CIKTI_KLASORU FONT.ttf HARITA.json [--kareler 1,2] [--taslak]
Kurulum: bkz. BENIOKU.md. Rakamlar VERI.json'dan gelir; burada elle rakam yazılmaz."""
import bpy, json, math, os, random, sys
from mathutils import Vector

VERI, CIKTI, FONT, HARITA = sys.argv[1:5]
TASLAK = '--taslak' in sys.argv
KARELER = [int(k) for k in sys.argv[sys.argv.index('--kareler') + 1].split(',')] if '--kareler' in sys.argv else range(1, 8)
veri = json.load(open(VERI, encoding='utf8'))
R = math.radians


def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c) + (1,)


def mat(ad, renk, puruz=.4, metal=0, gecir=0, ior=1.45, kat=0, isik=0, saten=0):
    m = bpy.data.materials.get(ad)
    if m: return m
    m = bpy.data.materials.new(ad); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    for k, v in {'Base Color': lin(renk), 'Roughness': puruz, 'Metallic': metal, 'Transmission Weight': gecir, 'IOR': ior,
                 'Coat Weight': kat, 'Coat Roughness': .15, 'Sheen Weight': saten}.items(): b.inputs[k].default_value = v
    if isik: b.inputs['Emission Color'].default_value = lin(renk); b.inputs['Emission Strength'].default_value = isik
    return m


def sifirla():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'
    s.cycles.samples = 48 if TASLAK else 128
    s.cycles.use_denoising = True; s.cycles.max_bounces = 14; s.cycles.transmission_bounces = 12
    s.cycles.sample_clamp_indirect = 4; s.cycles.caustics_refractive = False; s.cycles.caustics_reflective = False
    s.render.resolution_x, s.render.resolution_y = 1080, 1350
    s.render.resolution_percentage = 50 if TASLAK else 100
    s.view_settings.view_transform = 'Standard'
    s.world = bpy.data.worlds.new('w'); s.world.use_nodes = True
    return s


def dunya(renk, guc):
    n = bpy.context.scene.world.node_tree.nodes['Background']
    n.inputs[0].default_value = lin(renk); n.inputs[1].default_value = guc


def ekle(o, m=None):
    bpy.context.collection.objects.link(o)
    if m: o.data.materials.append(m)
    return o


def bos(ad='grup'):
    return ekle(bpy.data.objects.new(ad, None))


def isik(yer, hedef, guc, boy, renk='#FFF3E0', boy2=None):
    l = bpy.data.lights.new('l', 'AREA'); l.energy = guc; l.size = boy; l.color = lin(renk)[:3]
    if boy2: l.shape = 'RECTANGLE'; l.size_y = boy2
    o = ekle(bpy.data.objects.new('l', l)); o.location = yer
    o.rotation_euler = (Vector(hedef) - Vector(yer)).to_track_quat('-Z', 'Y').to_euler()
    return o


def kamera(yer, hedef, mm, kay=(0, 0)):
    c = bpy.data.cameras.new('k'); c.lens = mm; c.shift_x, c.shift_y = kay
    o = ekle(bpy.data.objects.new('k', c)); o.location = yer
    o.rotation_euler = (Vector(hedef) - Vector(yer)).to_track_quat('-Z', 'Y').to_euler()
    bpy.context.scene.camera = o


def fon(m, y=5, yari=3.5):
    """Zemin ve arka planı köşesiz birleştiren stüdyo fonu."""
    kes = [(-30, 0)] + [(y - yari + yari * math.sin(a), yari - yari * math.cos(a)) for a in [R(90) * i / 24 for i in range(25)]] + [(y, 40)]
    v = [(x, p, z) for x in (-40, 40) for p, z in kes]; n = len(kes)
    me = bpy.data.meshes.new('fon'); me.from_pydata(v, [], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)])
    for p in me.polygons: p.use_smooth = True
    return ekle(bpy.data.objects.new('fon', me), m)


def yazi(s, boy, kalin, pah, m, ofs=0, ebeveyn=None, yer=(0, 0, 0), aralik=1):
    c = bpy.data.curves.new('y', 'FONT'); c.body = s; c.size = boy; c.font = bpy.data.fonts.load(FONT, check_existing=True)
    c.align_x = 'CENTER'; c.align_y = 'BOTTOM_BASELINE'; c.extrude = kalin / 2; c.bevel_depth = pah; c.bevel_resolution = 5
    c.offset = ofs; c.space_character = aralik; c.resolution_u = 24
    o = ekle(bpy.data.objects.new('y', c), m); o.rotation_euler = (R(90), 0, 0); o.location = yer
    if ebeveyn: o.parent = ebeveyn
    return o


def rakam(s, boy, ebeveyn, govde, yuz, kenar, derin=.75, aralik=1.02):
    """Üç katmanlı rakam: derin gövde, ince mat gold kenar, krem yüz."""
    yazi(s, boy, derin, 0, govde, .012, ebeveyn, (0, 0, 0), aralik)
    yazi(s, boy, .06, .012, kenar, .012, ebeveyn, (0, -derin / 2 - .05, 0), aralik)
    yazi(s, boy, .05, .01, yuz, -.04, ebeveyn, (0, -derin / 2 - .1, 0), aralik)


def kutu(en, der, yuk, pah, m, ebeveyn, yer):
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object
    o.scale = (en, der, yuk); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    b = o.modifiers.new('b', 'BEVEL'); b.width = pah; b.segments = 6
    o.data.materials.append(m); o.location = yer; o.parent = ebeveyn
    for p in o.data.polygons: p.use_smooth = True
    return o


def serit(nokta, en, m, burgu=None, kapali=False):
    c = bpy.data.curves.new('s', 'CURVE'); c.dimensions = '3D'; c.extrude = en / 2; c.bevel_depth = .006; c.resolution_u = 40
    c.twist_smooth = 8; c.twist_mode = 'MINIMUM'
    s = c.splines.new('NURBS'); s.points.add(len(nokta) - 1); s.order_u = 4
    s.use_endpoint_u = not kapali; s.use_cyclic_u = kapali
    for i, p in enumerate(nokta):
        s.points[i].co = (*p, 1); s.points[i].tilt = R(burgu[i]) if burgu else 0
        if not kapali: s.points[i].radius = 1
    return ekle(bpy.data.objects.new('s', c), m)


def figur(m, yer, olcek=1, ebeveyn=None):
    """Sade insan figürü: yuvarlak baş, omuzdan daralan gövde."""
    pr = [(0, 0), (.30, 0), (.345, .03), (.36, .09), (.345, .3), (.29, .5), (.2, .64), (.1, .7), (0, .715)]
    n = 48; me = bpy.data.meshes.new('f')
    v = [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n), z) for r, z in pr for k in range(n)]
    f = [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(len(pr) - 1) for k in range(n)]
    me.from_pydata(v, [], f); o = ekle(bpy.data.objects.new('f', me), m)
    sb = o.modifiers.new('s', 'SUBSURF'); sb.levels = sb.render_levels = 2
    for p in me.polygons: p.use_smooth = True
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=.215, location=(0, 0, .93)); b = bpy.context.object
    bpy.ops.object.shade_smooth(); b.data.materials.append(m); b.parent = o
    o.location = yer; o.scale = (olcek,) * 3
    if ebeveyn: o.parent = ebeveyn
    return o


def ciz(no):
    s = bpy.context.scene; s.render.filepath = os.path.join(CIKTI, f'{no:02d}.png'); s.render.image_settings.file_format = 'PNG'
    bpy.ops.render.render(write_still=True); print('kare', no, 'tamam', flush=True)


def ortak():
    return dict(
        krem=mat('krem', '#F8F1E4', .38, kat=.25), gold=mat('gold', '#B98F4B', .36, metal=.85),
        espresso=mat('espresso', '#3A2418', .16, gecir=.35, kat=.6), kahve=mat('kahve', '#6E4A32', .16, gecir=.45, kat=.6),
        karamel=mat('karamel', '#B58A5E', .16, gecir=.5, kat=.6), saten=mat('saten', '#E3CDA4', .33, metal=.25, saten=.5),
        koyusaten=mat('koyusaten', '#A98047', .34, metal=.55))


def kapak():
    sifirla(); M = ortak(); dunya('#FFFCF7', .85)
    fon(mat('zemin', '#F1EBE2', .6), 9)
    y0 = 2.3
    g = bos(); g.rotation_euler = (0, 0, R(-30)); g.location = (0, .35, 0)
    for metin, en, yuk, m, boy, dz in [('Özeti', 5.0, 1.42, M['espresso'], 1.6, 0), ('Portföy', 4.1, 1.24, M['kahve'], 1.22, 1.44), ('Ahlatcı', 3.2, 1.08, M['karamel'], 1.02, 2.7)]:
        z = y0 + dz; kutu(en, 1.35, yuk, .05, m, g, (0, 0, z + yuk / 2))
        yazi(metin, boy, .05, .012, M['krem'], 0, g, (.12, -.71, z + yuk / 2 - boy * (.27 if 'y' in metin else .345)))
    h = bos(); h.rotation_euler = (0, 0, R(-9)); h.location = (-.05, -.1, .04)
    rakam('2026', 3.02, h, M['kahve'], M['krem'], M['gold'], .8, .98); sigdir(h, 5.0)
    serit([(-3.9, -1.0, -.2), (-3.4, -1.5, .4), (-2.0, -1.9, 1.75), (.6, -2.5, 1.95), (3.0, -1.7, 2.5), (3.3, .6, 3.9), (1.4, 2, 4.9), (-1.0, 1.9, 5.0), (-2.8, 1.0, 5.7), (-3.1, .6, 6.4)],
          .27, M['saten'], [0, 20, 60, 30, 0, -30, -60, -40, 10, 40])
    isik((-5, -6, 8), (0, 0, 2), 270, 4, '#FFF8EE'); isik((6, -4, 5), (0, 0, 2.4), 150, 3, '#FFEBD0'); isik((0, 3.5, 9), (0, 0, 3), 170, 5, '#FFF8EE')
    isik((-5, -5, 2.5), (0, 0, 2.6), 60, 1.2, '#FFF8EE', 5)
    kamera((.6, -11.4, 1.3), (.05, 0, 2.95), 45); ciz(1)


def sigdir(grup, en, dikey=None):
    """Rakam kaç haneli olursa olsun aynı genişliğe oturur."""
    bpy.context.view_layer.update()
    gen = max(c.dimensions.x for c in grup.children)
    k = en / gen
    if dikey: k = min(k, dikey / max(c.dimensions.y for c in grup.children))
    grup.scale = (k,) * 3; bpy.context.view_layer.update(); return k


def koyu(no, metin, sus, en=5.45):
    sifirla(); M = ortak(); dunya('#6B4A30', .12)
    M['cam'] = mat('cam', '#8A5C38', .1, gecir=.35, kat=1)
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 5, 0), rotation=(R(90), 0, 0))
    bpy.context.object.data.materials.append(mat('duvar', '#2A1B12', .75))
    g = bos(); g.rotation_euler = (R(4), R(-5), R(-13)); g.location = (0, 0, .75)
    rakam('%' + metin, 3, g, M['cam'], M['krem'], M['gold'], .95, 1.0); k = sigdir(g, en, 2.5)
    g.location.z = 1.62 - 1.05 * k  # rakamın ortası hep aynı yükseklikte
    sus(M, g)
    isik((0, 1.6, 2), (0, 5, 2), 130, 2.2, '#FFD9AE')
    isik((-5, -6, 7), (0, 0, 1.4), 620, 3.2); isik((6, -3, 3), (0, 0, 1.4), 170, 2.2, '#FFE0B8', 5); isik((-6, 0, 0), (0, 0, 1.4), 95, 1.8, '#FFE0B8', 5)
    isik((0, -4, 9), (0, 0, 1.5), 250, 5)
    kamera((0, -15, 1.2), (0, 0, .45), 62); ciz(no)


def halka(M, z=1.35, rx=3.3, ry=2.9, egim=.5, en=.36):
    """Rakamın önünden ve arkasından geçen saten halka."""
    n = 14; p = []
    for i in range(n):
        a = 2 * math.pi * i / n
        p.append((rx * math.cos(a), -ry * math.sin(a), z + egim * math.cos(a) - 1.45 * math.sin(a) + .12 * math.sin(3 * a)))
    c = serit(p, en, mat('halka', '#C9A66B', .62, saten=.3), [25 * math.sin(2 * math.pi * i / n * 2) for i in range(n)], kapali=True)
    c.data.twist_mode = 'Z_UP'; return c


def k2(M, g):
    # Rakamın arkasında kalabalık bir aile; bütün hanelerde çalışsın diye rakama değmez.
    halka(M)
    F = {'koyusaten': mat('gfig', '#A87533', .42, metal=.25), 'saten': mat('afig', '#E4D3B8', .5)}
    for x, y, z, o, m in [(-2.0, 1.5, .1, 1.95, 'koyusaten'), (-1.0, 2.0, .3, 2.2, 'saten'), (.05, 1.5, .4, 2.1, 'koyusaten'), (1.1, 2.0, .5, 2.4, 'saten'), (2.15, 1.5, .7, 2.05, 'koyusaten')]:
        figur(F[m], (x, y, z), o)


def plak(en, yuk, yc, kalin, m, ebeveyn, y, z=0, x=0):
    """Köşeleri yuvarlak levha."""
    c = bpy.data.curves.new('p', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = kalin / 2; c.bevel_depth = min(.02, kalin / 4)
    q = c.splines.new('POLY'); n = 12; q.points.add(4 * (n + 1) - 1); q.use_cyclic_u = True; i = 0
    for sx, sz, b in [(1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)]:
        for k in range(n + 1):
            a = R(b + 90 * k / n); q.points[i].co = (sx * (en / 2 - yc) + yc * math.cos(a), sz * (yuk / 2 - yc) + yc * math.sin(a), 0, 1); i += 1
    o = ekle(bpy.data.objects.new('p', c), m); o.rotation_euler = (R(90), 0, 0); o.location = (x, y, z); o.parent = ebeveyn; return o


def k4(M, g):
    # Telefon ekranındaki halka temsilîdir, veri göstermez.
    t = bos(); t.location = (.6, 1.7, 2.5); t.rotation_euler = (R(-6), R(9), R(-14))
    plak(2.15, 4.3, .34, .2, M['gold'], t, 0); plak(2.0, 4.15, .28, .04, mat('tekran', '#241912', .55), t, -.11)
    plak(.56, .15, .075, .02, mat('centik', '#0E0A08', .5), t, -.14, 1.82)
    for x, z, e in [(-.32, -.1, 1.0), (-.1, -.42, 1.44), (-.42, -.74, .8)]: plak(e, .15, .075, .02, mat('satir', '#6B4F3B', .6), t, -.14, z, x)
    for a0, a1, m in [(0, 150, 'gold'), (158, 262, 'krem'), (270, 352, 'karamel')]:
        c = bpy.data.curves.new('d', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = .1; c.use_fill_caps = True; q = c.splines.new('POLY'); q.points.add(40)
        for i in range(41):
            a = R(90 - a0 - (a1 - a0) * i / 40); q.points[i].co = (.52 * math.cos(a), 0, .52 * math.sin(a), 1)
        o = ekle(bpy.data.objects.new('d', c), M[m]); o.location = (0, -.2, 1.0); o.parent = t
    halka(M)


def k6(M, g):
    beyaz, kart2, kart3 = mat('kartkrem', '#F4EADA', .5), mat('kartkahve', '#5B3B28', .4, kat=.3), mat('kartgold', '#B98F4B', .45, metal=.3)
    for baslik, m, ym, yer, don in [(('Valör', 'nedir?'), beyaz, 'espresso', (-1.75, 1.2, 2.75), 12), (('Volatilite', 'nedir?'), kart3, 'espresso', (1.95, 1.0, 2.95), -13), (('Arbitraj', 'nedir?'), kart2, 'krem', (.1, 1.6, 3.2), -2)]:
        k = bos(); k.location = yer; k.rotation_euler = (R(-6), R(don), 0)
        kutu(1.95, .07, 2.6, .03, m, k, (0, 0, 0))
        for i, t in enumerate(baslik): yazi(t, .37, .004, 0, M[ym], 0, k, (0, -.045, .72 - i * .42))
    halka(M)


def aydinlik():
    sifirla(); M = ortak(); dunya('#FFFCF7', .8)
    isik((-5, -6, 9), (0, 0, 0), 300, 3, '#FFF8EE'); isik((6, -2, 5), (0, 0, 0), 160, 3, '#FFE2B8')
    return M


def yuz_kisi():
    """Yüz figür: gold olanların sayısı veri.json'daki orandır."""
    M = aydinlik(); s = bpy.context.scene; s.render.resolution_y = 900
    fon(mat('zemin3', '#F1E9DD', .6), 40)
    n = round(float(str(veri['ilk_yatirim']['ornek' if veri['ilk_yatirim']['deger'] is None else 'deger']).replace(',', '.')))
    gold, acik = mat('gfig', '#B8843A', .35, metal=.35, kat=.3), mat('afig', '#D9C7AC', .55)
    for i in range(100):
        a, b = i % 10, i // 10
        figur(gold if i < n else acik, ((a - 4.5) * .92, (b - 4.5) * .92, 0), .92)
    kamera((-5.5, -14.5, 12.5), (.42, -.15, .3), 51); ciz(3)


def seyrelt(h, d=.06):
    out = [h[0]]
    for p in h[1:]:
        if math.dist(p, out[-1]) > d: out.append(p)
    return out


def harita():
    M = aydinlik(); s = bpy.context.scene; s.render.resolution_y = 900
    fon(mat('zemin3', '#F1E9DD', .6), 40)
    P = json.load(open(HARITA)); k = .47
    xy = lambda x, y: ((x - 35.4) * k * .78, (y - 39.05) * k)
    c = bpy.data.curves.new('h', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = .17; c.bevel_depth = .012; c.bevel_resolution = 3
    for h in P:
        if len(h) < 12: continue
        sp = c.splines.new('POLY'); h = seyrelt(h[:-1]); sp.points.add(len(h) - 1); sp.use_cyclic_u = True
        for i, (x, y) in enumerate(h): sp.points[i].co = (*xy(x, y), 0, 1)
    o = ekle(bpy.data.objects.new('h', c), mat('hkahve', '#6E4A32', .35, kat=.4)); o.location = (0, 0, .2)
    gold, kr = mat('gfig', '#C4933F', .35, metal=.35, kat=.3), mat('kfig', '#F1E6D3', .5)
    # Krem: üç büyük şehir. Gold: diğer iller. Konum gerçektir, sayı ve boy veri anlatmaz.
    for x, y in [(28.98, 41.05), (32.85, 39.93), (27.14, 38.42)]: figur(kr, (*xy(x, y), .38), .5)
    for x, y in [(34.95, 40.55), (39.72, 41.0), (30.71, 36.9), (35.32, 37.0), (37.38, 37.07), (40.23, 37.91), (43.38, 38.5), (32.48, 37.87), (36.33, 41.29), (30.52, 39.78), (41.27, 39.9), (26.41, 40.15), (37.02, 39.75), (29.09, 37.78)]:
        figur(gold, (*xy(x, y), .38), .42)
    kamera((-1.0, -9.5, 10), (0, -.05, .1), 60); ciz(5)


def yil():
    """Son karenin altındaki yatık 2026."""
    M = aydinlik(); fon(mat('zemin7', '#EFE8DE', .6), 60)
    for t, yer in [('20', (1.45, 1.0, 0)), ('26', (-1.05, -2.85, 0))]:
        for kalin, z, m, ofs in [(1.3, .65, M['kahve'], .012), (.06, 1.33, M['gold'], .012), (.05, 1.38, M['krem'], -.04)]:
            o = yazi(t, 4.6, kalin, 0, m, ofs, None, (yer[0], yer[1], z), 1.0); o.rotation_euler = (0, 0, R(24))
    kamera((0, -9, 13), (.1, 5.75, 0), 46); ciz(7)


def deg(ad):
    d = veri[ad]['deger']; return 'XX' if d is None else str(d).replace('.', ',')


SAHNE = {1: kapak, 2: lambda: koyu(2, deg('artis'), k2), 3: yuz_kisi, 4: lambda: koyu(4, deg('yas'), k4), 5: harita, 6: lambda: koyu(6, deg('egitim'), k6), 7: yil}

if __name__ == '__main__':
    os.makedirs(CIKTI, exist_ok=True)
    for k in KARELER: SAHNE[k]()
