#!/usr/bin/env python3
"""
Eigene, CC0-lizenzierte Beispielmodelle für den 3D-Druck-Verkaufskatalog.
Jede Funktion liefert ein CadQuery-Solid; __main__ exportiert STL + PNG-Vorschau.

Alle Modelle sind bewusst einfach gehalten (Grundform + ein Gestaltungsmerkmal),
damit sie schnell druckbar sind und als Bild im Katalog dienen.
"""
import math
import os

import cadquery as cq

OUT_STL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stl")
OUT_IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "images")


# --------------------------------------------------------------- Helfer
def poly_wire(r, z=0.0, sides=64, rot=0.0, zsquash=1.0):
    pts = []
    for i in range(sides):
        a = 2 * math.pi * i / sides + rot
        pts.append(cq.Vector(r * math.cos(a), r * math.sin(a), z * zsquash))
    return cq.Wire.makePolygon(pts, close=True)


def loft_solid(sections, ruled=False):
    return cq.Solid.makeLoft(sections, ruled)


def lathe(profile_pts, angle=360):
    """Profil in der XZ-Ebene (x = Radius, z = Hoehe) um die Z-Achse rotieren."""
    w = cq.Workplane("XZ").moveTo(*profile_pts[0])
    for p in profile_pts[1:]:
        w = w.lineTo(*p)
    w = w.close()
    # Achse in lokalen Koordinaten der XZ-Ebene: (0,1,0) == global Z
    return w.revolve(angle, (0, 0, 0), (0, 1, 0)).val()


def hollow(solid, wall=1.6, open_top=True, floor=1.8):
    bb = solid.BoundingBox()
    try:
        if open_top:
            return solid.faces(">Z").shell(-wall)
        return solid.shell(-wall)
    except Exception:
        inner = solid.scale(0.9)
        return solid.cut(inner)


# --------------------------------------------------------------- Modelle
def spirol_vase(h=130.0, r=32.0, twist=260.0, n=16, sides=8):
    secs = []
    for i in range(n):
        t = i / (n - 1)
        rr = r * (0.55 + 0.45 * math.sin(math.pi * (0.15 + 0.8 * t)))
        secs.append(poly_wire(rr, z=t * h, sides=sides, rot=math.radians(twist) * t))
    inner = []
    for i in range(n):
        t = i / (n - 1)
        rr = r * (0.55 + 0.45 * math.sin(math.pi * (0.15 + 0.8 * t)))
        z = max(4.0, t * h) if t * h < 4.0 else t * h
        inner.append(poly_wire(max(2.0, rr - 1.8), z=z, sides=sides,
                               rot=math.radians(twist) * t))
    return loft_solid(secs).cut(loft_solid(inner))


def facetten_vase(h=110.0, r0=26.0, r1=42.0, sides=7, n=10):
    secs = []
    for i in range(n):
        t = i / (n - 1)
        rr = r0 + (r1 - r0) * math.sin(math.pi * t * 0.75) ** 0.8
        secs.append(poly_wire(rr, z=t * h, sides=sides, rot=math.radians(14) * t))
    inner = []
    for i in range(n):
        t = i / (n - 1)
        rr = r0 + (r1 - r0) * math.sin(math.pi * t * 0.75) ** 0.8
        inner.append(poly_wire(max(2.0, rr - 2.0), z=max(4.0, t * h), sides=sides,
                               rot=math.radians(14) * t))
    return loft_solid(secs, ruled=True).cut(loft_solid(inner))


def uebertoepf(r=38.0, h=70.0, wall=2.0):
    s = lathe([(0, 0), (r, 0), (r, h), (r * 0.92, h), (r * 0.92, 3.0), (0, 3.0)])
    saucer = lathe([(0, 0), (r * 1.25, 0), (r * 1.25, 6), (0, 6)])
    return s.fuse(saucer)


def quadrat_topftopf(a=78.0, h=85.0, wand=2.6, boden=5.0):
    """Eckiger Uebertopf mit gerundeten Ecken und Ablaufloechern."""
    aussen = (cq.Workplane("XY").rect(a, a).extrude(h)
              .edges("|Z").fillet(10).val())
    innen = (cq.Workplane("XY").rect(a - 2 * wand, a - 2 * wand).extrude(h + 4)
             .edges("|Z").fillet(10 - wand).translate((0, 0, boden)).val())
    s = aussen.cut(innen)
    for (x, y) in ((18, 18), (-18, 18), (18, -18), (-18, -18)):
        s = s.cut(cq.Solid.makeCylinder(2.0, 14.0, cq.Vector(x, y, -3),
                                        cq.Vector(0, 0, 1)))
    return s


def lampenschirm(r0=62.0, r1=96.0, h=120.0, wand=2.0):
    """Konischer Schirm mit umlaufender Nut (Ringprofil im Schnitt)."""
    pts = []
    n = 8
    for i in range(n + 1):                      # Aussenkontur mit Wellen
        t = i / n
        r = r0 + (r1 - r0) * t + (2.5 if i % 2 else 0.0)
        pts.append((r, t * h))
    for i in range(n, -1, -1):                  # Innenkontur zurueck
        t = i / n
        r = r0 + (r1 - r0) * t + (2.5 if i % 2 else 0.0) - wand
        pts.append((max(r, 2.0), t * h))
    return lathe(pts)


def teelichthalter(r=42.0, h=26.0, sides=6):
    s = lathe([(0, 0), (r, 0), (r * 0.86, h), (0, h)])
    s = s.cut(cq.Solid.makeCylinder(20.0, 14.0, cq.Vector(0, 0, h - 14)))
    # Fenster
    for i in range(sides):
        a = 2 * math.pi * i / sides
        box = cq.Solid.makeBox(10, 5, 9)
        box = box.rotate((0, 0, 0), (0, 0, 1), math.degrees(a))
        box = box.translate(cq.Vector(r * 0.82 * math.cos(a), r * 0.82 * math.sin(a), 10))
        s = s.cut(box)
    return s


def untersetzer(r=45.0, h=6.0, rillen=8):
    s = lathe([(0, 0), (r, 0), (r, h), (0, h)])
    s = s.edges(">Z").fillet(1.2) if False else s
    for i in range(rillen):
        a = math.pi * i / rillen
        box = cq.Solid.makeBox(3.0, 2 * r, 3.0)
        box = box.rotate((0, 0, 0), (0, 0, 1), math.degrees(a))
        box = box.translate(cq.Vector(0, -r, h - 1.4))
        s = s.cut(box)
    return s


def buchstuetze(h=120.0, t=6.0, b=90.0):
    L = cq.Workplane("XY").box(b, t, h).translate((b / 2, 0, h / 2))
    foot = cq.Workplane("XY").box(b, 55, t).translate((b / 2, 25, t / 2))
    s = L.union(foot).val()
    # Dreiecksrippe
    rib = (cq.Workplane("XZ").moveTo(0, t).lineTo(b * 0.7, t).lineTo(0, h * 0.75)
           .close().extrude(5.0))
    return s.fuse(rib.val())


def handyhalter(b=78.0, t=60.0, h=95.0, slot=12.0):
    base = cq.Workplane("XY").box(t, b, 12).translate((t / 2, 0, 6))
    back = cq.Workplane("XY").box(10, b, h).translate((5, 0, h / 2))
    s = base.union(back).val()
    cut = cq.Workplane("XY").box(20, b + 2, 8).translate((t - 6, 0, 16)).val()
    return s.cut(cut)


def kopfhoerer_haken(r=15.0, laenge=90.0):
    s = lathe([(0, 0), (r, 0), (r, 6), (0, 6)])
    stem = cq.Solid.makeCylinder(4.0, laenge, cq.Vector(0, 0, 0), cq.Vector(0, 1, 0))
    tip = cq.Solid.makeTorus(r * 0.9, 6.0) if False else cq.Solid.makeCylinder(
        10.0, 8.0, cq.Vector(0, laenge - 8, 0), cq.Vector(0, 1, 0))
    return s.fuse(stem).fuse(tip)


def kabelclip(l=26.0, w=14.0, h=12.0, r_kabel=4.5):
    base = cq.Workplane("XY").box(l, w, h).translate((l / 2, 0, h / 2)).val()
    notch = cq.Workplane("XY").box(l + 2, r_kabel * 2, r_kabel * 2).translate(
        (l / 2, 0, h - r_kabel)).val()
    s = base.cut(notch)
    lip = cq.Workplane("XY").box(4, r_kabel * 2 + 4, 3).translate((4, 0, h)).val()
    return s.fuse(lip)


def wandhaken(h=70.0):
    platte = cq.Workplane("XY").box(24, 8, h * 0.45).translate((0, 0, h * 0.225)).val()
    arm = cq.Solid.makeCylinder(7.0, 40.0, cq.Vector(0, 0, 0), cq.Vector(0, -1, 0))
    kugel = cq.Solid.makeSphere(11.0, cq.Vector(0, -34, 0))
    return platte.fuse(arm).fuse(kugel)


def seifenschale(b=90.0, t=70.0, h=16.0):
    s = lathe([(0, 0), (b / 2, 0), (b / 2, h), (b / 2 - 3, h), (b / 2 - 3, 4), (0, 4)])
    for i in range(7):
        y = -t / 2 + 10 + i * (t - 20) / 6
        box = cq.Solid.makeBox(b * 0.75, 3.0, 6.0).translate(
            cq.Vector(-b * 0.375, y - 1.5, 3.0))
        s = s.cut(box)
    return s


def stiftehalter(r=42.0, h=95.0, faecher=3):
    s = lathe([(0, 0), (r, 0), (r, h), (r - 2.4, h), (r - 2.4, 2.4), (0, 2.4)])
    for i in range(faecher):
        a = math.radians(360 / faecher) * i
        wand = cq.Solid.makeBox(2.0, r, h).translate(cq.Vector(0, -r / 2 - 2.4, 2.4))
        wand = wand.rotate((0, 0, 0), (0, 0, 1), math.degrees(a))
        s = s.fuse(wand)
    return s


def serviettenhalter(b=120.0, t=45.0, h=55.0):
    boden = cq.Workplane("XY").box(b, t, 8).translate((0, 0, 4)).val()
    back = cq.Workplane("XY").box(8, t, h).translate((-b / 2 + 4, 0, h / 2)).val()
    front = cq.Workplane("XY").box(8, t, h * 0.45).translate((b / 2 - 4, 0, h * 0.225)).val()
    return boden.fuse(back).fuse(front)


def keksausstecher(r=40.0, h=16.0, wall=1.2):
    ring = lathe([(r, 0), (r, h), (r - wall, h), (r - wall, 0.4), (r, 0.4)])
    griff = cq.Solid.makeBox(4.0, 22.0, 8.0).translate(cq.Vector(r - 1, -11, h - 6))
    return ring.fuse(griff)


def tablet(b=160.0, t=110.0, h=22.0, wall=4.0):
    aussen = cq.Workplane("XY").rect(b, t).extrude(h).edges("|Z").fillet(14).val()
    innen = (cq.Workplane("XY").rect(b - 2 * wall, t - 2 * wall).extrude(h)
             .edges("|Z").fillet(14 - wall).translate((0, 0, wall)).val())
    s = aussen.cut(innen)
    for sx in (-1, 1):
        griff = cq.Workplane("XY").rect(26, 30).extrude(7).edges("|Z").fillet(8).translate(
            (sx * (b / 2 + 6), 0, h - 7)).val()
        s = s.fuse(griff)
    return s


def fotorahmen(b=100.0, h=130.0, t=8.0, schlitz=3.0):
    rahmen = cq.Workplane("XY").rect(b, h).extrude(t).val()
    fenster = (cq.Workplane("XY").rect(b - 2 * 12, h - 2 * 12).extrude(t + 2)
               .translate((0, 0, -1)).val())
    s = rahmen.cut(fenster)
    fuß = cq.Workplane("XY").box(50, 6, 60).translate((0, -t / 2 - 10, -12)).val()
    return s.fuse(fuß)


def schluesselanhaenger(l=62.0, b=24.0, t=4.0):
    s = cq.Workplane("XY").rect(l, b).extrude(t).edges("|Z").fillet(9).val()
    loch = cq.Solid.makeCylinder(2.6, t + 2, cq.Vector(-l / 2 + 11, 0, -1))
    return s.cut(loch)


def steckspiel(t=14.0, n=5):
    """Stapel-Steckspiel (Deko, nicht als Spielzeug deklarieren)"""
    base = cq.Workplane("XY").circle(46).extrude(10).edges(">Z").fillet(2).val()
    zapfen = cq.Solid.makeCylinder(6.0, 120.0, cq.Vector(0, 0, 10))
    s = base.fuse(zapfen)
    for i in range(n):
        rr = 34 - i * 3.4
        ring = cq.Workplane("XY").circle(rr).circle(7.2).extrude(t).edges(">Z").fillet(1.5)
        ring = ring.val().translate(cq.Vector(0, 0, 12 + i * (t + 2)))
        s = s.fuse(ring)
    return s


def eierhalter(r=26.0, h=22.0):
    s = lathe([(0, 0), (r, 0), (r, h), (r - 2.0, h), (r - 2.0, 2.0), (0, 2.0)])
    loch = cq.Solid.makeSphere(17.0, cq.Vector(0, 0, h + 4))
    return s.cut(loch)


def gewuerzregal(b=140.0, t=60.0, h=70.0):
    boden = cq.Workplane("XY").box(b, t, 6).translate((0, 0, 3)).val()
    seiten = None
    for sx in (-1, 1):
        s = cq.Workplane("XY").box(6, t, h).translate((sx * (b / 2 - 3), 0, h / 2)).val()
        seiten = s if seiten is None else seiten.fuse(s)
    rueck = cq.Workplane("XY").box(b, 5, h).translate((0, t / 2 - 2.5, h / 2)).val()
    return boden.fuse(seiten).fuse(rueck)


def fix_mesh(path):
    """Dubletten-Vertices zusammenfuehren, Loecher schliessen, neu schreiben."""
    import trimesh
    m = trimesh.load(path, force="mesh")
    m.merge_vertices()
    m.update_faces(m.unique_faces())
    m.update_faces(m.nondegenerate_faces())
    m.remove_unreferenced_vertices()
    trimesh.repair.fill_holes(m)
    m.export(path)
    return m



# --------------------------------------------------- Magnete & Licht (12/2026)

def tetris_magnete(zelle=20.0, dicke=6.0, magnet_d=6.4, magnet_t=2.2, abstand=16.0):
    """7 Tetromino-Teile als Kuehlschrank-Magnete, Taschen fuer 6x2-mm-Neodym."""
    teile = [
        ("I", [(0, 0), (1, 0), (2, 0), (3, 0)]),
        ("O", [(0, 0), (1, 0), (0, 1), (1, 1)]),
        ("T", [(0, 0), (1, 0), (2, 0), (1, 1)]),
        ("S", [(1, 0), (2, 0), (0, 1), (1, 1)]),
        ("Z", [(0, 0), (1, 0), (1, 1), (2, 1)]),
        ("J", [(0, 0), (0, 1), (1, 1), (2, 1)]),
        ("L", [(2, 0), (0, 1), (1, 1), (2, 1)]),
    ]
    gesamt = None
    x_offset, y_offset, zeilenhoehe, max_breite = 0.0, 0.0, 0.0, 178.0
    for _name, zellen in teile:
        stueck = None
        for (cx, cy) in zellen:
            ecke = cq.Workplane("XY").rect(zelle + 1.6, zelle + 1.6).extrude(dicke).translate(
                (cx * zelle, cy * zelle, 0)).val()
            stueck = ecke if stueck is None else stueck.fuse(ecke)
        try:                                        # Aussenkanten einmalig runden
            stueck = cq.Workplane(obj=stueck).edges("|Z").fillet(3.0).val()
        except Exception:
            pass
        for (cx, cy) in zellen:                      # Magnettaschen von hinten
            tasche = cq.Solid.makeCylinder(
                magnet_d / 2.0, magnet_t + 1.0,
                cq.Vector(cx * zelle, cy * zelle, dicke - magnet_t), cq.Vector(0, 0, 1))
            stueck = stueck.cut(tasche)
        bb = stueck.BoundingBox()
        if x_offset + bb.xlen > max_breite and x_offset > 0:   # naechste Zeile
            x_offset = 0.0
            y_offset += zeilenhoehe + abstand
            zeilenhoehe = 0.0
        stueck = stueck.translate(cq.Vector(x_offset - bb.xmin, y_offset - bb.ymin, 0))
        gesamt = stueck if gesamt is None else gesamt.fuse(stueck)
        x_offset += bb.xlen + abstand
        zeilenhoehe = max(zeilenhoehe, bb.ylen)
    return gesamt


def magnet_fotorahmen(b=96.0, h=116.0, t=7.0, rand=9.0):
    """Kuehlschrank-Fotorahmen fuer Polaroid/9x9-Foto, 2 Magnete 6x2 mm."""
    rahmen = (cq.Workplane("XY").rect(b, h).extrude(t)
              .edges("|Z").fillet(6.0).val())
    fenster = (cq.Workplane("XY").rect(b - 2 * rand, h - 2 * rand).extrude(t + 2)
               .translate((0, 0, -1)).val())
    s = rahmen.cut(fenster)
    lippe = (cq.Workplane("XY").rect(b - 2 * rand + 7, h - 2 * rand + 7).extrude(t + 2)
             .translate((0, 0, -1)).val())
    s = s.cut(lippe)
    for y in (-h / 4, h / 4):                        # Magnettaschen
        s = s.cut(cq.Solid.makeCylinder(3.2, 3.6, cq.Vector(0, y, t - 2.0),
                                        cq.Vector(0, 0, 1)))
    return s


def teelicht_stern(d=74.0, h=52.0, wand=2.6, sterne=8):
    """Teelichthalter mit Stern-Aussparungen (LED-Teelicht, Licht faellt durch)."""
    form = lathe([(0, 0), (d / 2, 0), (d / 2, h), (d / 2 - wand, h),
                  (d / 2 - wand, 5.0), (0, 5.0)])
    for i in range(sterne):
        winkel = 360.0 / sterne * i
        pts = []
        for k in range(10):
            r = 10.0 if k % 2 == 0 else 4.2
            ang = math.pi / 2 + k * math.pi / 5
            pts.append((r * math.cos(ang), r * math.sin(ang)))
        # Stern in der XZ-Ebene, extrudiert entlang -Y, dann an die Wand gedreht
        stern = (cq.Workplane("XZ").polyline(pts).close().extrude(18.0)
                 .translate((0, -(d / 2 - 5.0), h / 2 + 6.0))
                 .rotate((0, 0, 0), (0, 0, 1), winkel).val())
        form = form.cut(stern)
    return form



def _stab(p1, p2, r):
    """Zylinder zwischen zwei Punkten (Glied einer Strichfigur)."""
    a = cq.Vector(*p1)
    b = cq.Vector(*p2)
    d = b - a
    laenge = d.Length
    return cq.Solid.makeCylinder(r, laenge, a, d.normalized())


def _kugel(p, r):
    return cq.Solid.makeSphere(r, cq.Vector(*p))


def strichmaennchen(hoehe=70.0, strich=2.2, kopf_r=7.0, basis_d=44.0,
                    magnet_d=10.4, magnet_t=5.0):
    """Eigenes Strichmaennchen als Schreibtisch-/Whiteboard-Figur.

    Bewusst generisch: KEINE xkcd-Figuren und keine Comic-Merkmale (Zylinderhut,
    Beret o. Ae.), damit keine fremden Urheber-/Markenrechte beruehrt werden.
    Basis mit Tasche fuer einen 10x5-mm-Neodym-Magneten.
    """
    basis_h = 5.0
    fuss_z = basis_h
    huefte_z = basis_h + 0.40 * (hoehe - basis_h)
    schulter_z = basis_h + 0.70 * (hoehe - basis_h)
    hals_z = schulter_z + 1.6
    kopf_z = hals_z + kopf_r

    teile = []
    basis = cq.Solid.makeCylinder(basis_d / 2.0, basis_h, cq.Vector(0, 0, 0),
                                  cq.Vector(0, 0, 1))
    basis = basis.cut(cq.Solid.makeCylinder(magnet_d / 2.0, magnet_t + 1.0,
                                           cq.Vector(0, 0, basis_h - magnet_t),
                                           cq.Vector(0, 0, 1)))
    basis = cq.Workplane(obj=basis).edges(">Z").fillet(1.5).val()
    teile.append(basis)

    huefte = (0.0, 0.0, huefte_z)
    schulter = (0.0, 0.0, schulter_z)

    # Beine: leichte Schrittstellung
    for sx, fy in ((-1, -4.0), (1, 5.0)):
        fuss = (sx * 8.0, fy, fuss_z + 2.0)
        teile.append(_stab(huefte, fuss, strich))
        teile.append(_kugel(fuss, strich * 2.0))

    # Koerper + Hals + Kopf
    teile.append(_stab(huefte, schulter, strich * 1.15))
    teile.append(_kugel(schulter, strich * 1.6))
    teile.append(_kugel(huefte, strich * 1.6))
    teile.append(_stab(schulter, (0, 0, hals_z), strich * 0.9))
    teile.append(_kugel((0.0, -0.5, kopf_z), kopf_r))

    # Arme mit Ellenbogen: links locker nach unten, rechts winkend
    arme = (
        ((-9.5, -2.5, huefte_z + 13.0), (-13.5, -3.5, huefte_z + 2.0)),   # haengend
        ((9.0, -2.0, schulter_z + 8.0), (13.5, -2.5, schulter_z + 15.0)),  # winkend
    )
    for ellbogen, hand in arme:
        teile.append(_stab(schulter, ellbogen, strich))
        teile.append(_kugel(ellbogen, strich * 1.7))
        teile.append(_stab(ellbogen, hand, strich))
        teile.append(_kugel(hand, strich * 2.1))

    fig = teile[0]
    for t in teile[1:]:
        fig = fig.fuse(t)
    return fig


MODELS = {
    "spiralvase": spirol_vase,
    "facettenvase": facetten_vase,
    "uebertopf": uebertoepf,
    "quadrattopf": quadrat_topftopf,
    "lampenschirm": lampenschirm,
    "teelichthalter": teelichthalter,
    "untersetzer": untersetzer,
    "buchstuetze": buchstuetze,
    "handyhalter": handyhalter,
    "kopfhoererhaken": kopfhoerer_haken,
    "kabelclip": kabelclip,
    "wandhaken": wandhaken,
    "seifenschale": seifenschale,
    "stiftehalter": stiftehalter,
    "serviettenhalter": serviettenhalter,
    "keksausstecher": keksausstecher,
    "tablett": tablet,
    "fotorahmen": fotorahmen,
    "schluesselanhaenger": schluesselanhaenger,
    "steckspiel": steckspiel,
    "eierhalter": eierhalter,
    "gewuerzregal": gewuerzregal,
    "tetris_magnete": tetris_magnete,
    "magnet_fotorahmen": magnet_fotorahmen,
    "teelicht_stern": teelicht_stern,
    "strichmaennchen": strichmaennchen,
}

if __name__ == "__main__":
    import sys

    only = sys.argv[1:] or sorted(MODELS)
    os.makedirs(OUT_STL, exist_ok=True)
    for name in only:
        fn = MODELS[name]
        try:
            s = fn()
            if hasattr(s, "val"):
                s = s.val()
            vol = s.Volume() / 1000.0
            bb = s.BoundingBox()
            stl_path = os.path.join(OUT_STL, name + ".stl")
            cq.exporters.export(cq.Workplane(obj=s), stl_path,
                                tolerance=0.02, angularTolerance=0.12)
            fix_mesh(stl_path)
            m = fix_mesh(stl_path)
            print("%-20s ok  vol=%6.1f cm3  bbox=%5.0f x %5.0f x %5.0f  watertight=%s" % (
                name, vol, bb.xlen, bb.ylen, bb.zlen, m.is_watertight))
        except Exception as e:
            print("%-20s FEHLER: %s" % (name, e))
