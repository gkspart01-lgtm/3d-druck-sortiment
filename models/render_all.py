#!/usr/bin/env python3
"""Rendert alle Beispielmodelle als PNG (orthografisch, ohne GL) -> ../images/"""
import os
import sys

import numpy as np
import trimesh
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection

HERE = os.path.dirname(os.path.abspath(__file__))
STL = os.path.join(HERE, "stl")
IMG = os.path.join(HERE, "..", "images")

# Farbwelt je Kategorie
COL = {
    "deko": (0.86, 0.80, 0.72),      # warmes Beige
    "kueche": (0.74, 0.79, 0.83),    # kuehles Grau-Blau
    "bad": (0.72, 0.82, 0.80),       # Salbei
    "buero": (0.78, 0.76, 0.84),     # Lavendelgrau
    "werkstatt": (0.80, 0.80, 0.80),
}
MAP = {
    "spiralvase": "deko", "facettenvase": "deko", "lampenschirm": "deko",
    "teelichthalter": "deko", "fotorahmen": "deko", "steckspiel": "deko",
    "eierhalter": "deko", "schluesselanhaenger": "deko",
    "uebertopf": "deko", "quadrattopf": "deko",
    "untersetzer": "kueche", "serviettenhalter": "kueche", "tablett": "kueche",
    "keksausstecher": "kueche", "gewuerzregal": "kueche", "kabelclip": "buero",
    "seifenschale": "bad",
    "stiftehalter": "buero", "handyhalter": "buero", "buchstuetze": "buero",
    "kopfhoererhaken": "buero", "wandhaken": "werkstatt",
    "tetris_magnete": "deko", "magnet_fotorahmen": "buero",
    "teelicht_stern": "deko", "strichmaennchen": "buero",
}


def rot(yaw, pitch):
    cy, sy = np.cos(np.radians(yaw)), np.sin(np.radians(yaw))
    cp, sp = np.cos(np.radians(pitch)), np.sin(np.radians(pitch))
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rx = np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]])
    return Rx @ Ry


def draw(ax, mesh, yaw, pitch, color, light=(0.45, -0.35, 0.82)):
    V, F = mesh.vertices, mesh.faces
    M = rot(yaw, pitch)
    Vr = V @ M.T
    tri = Vr[F]
    n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    n /= (np.linalg.norm(n, axis=1, keepdims=True) + 1e-12)
    L = np.array(light) / np.linalg.norm(light)
    lam = np.clip(n @ L, 0, 1)
    shade = 0.30 + 0.80 * lam
    order = np.argsort(tri[:, :, 1].mean(axis=1))[::-1]
    polys = tri[order][:, :, [0, 2]]
    cols = np.clip(shade[order][:, None] * np.array(color)[None, :], 0, 1)
    ax.add_collection(PolyCollection(polys, facecolors=cols, edgecolors=cols,
                                     linewidths=0.1, antialiased=True))
    ax.autoscale_view()
    ax.set_aspect("equal")
    ax.axis("off")


def render_one(path, out, color, yaw=34, pitch=24, px=900):
    mesh = trimesh.load(path, force="mesh")
    fig = plt.figure(figsize=(6, 6), dpi=px // 6, facecolor="white")
    ax = fig.add_axes([0.02, 0.02, 0.96, 0.96])
    draw(ax, mesh, yaw, pitch, color)
    fig.savefig(out, facecolor="white")
    plt.close(fig)
    return mesh


if __name__ == "__main__":
    os.makedirs(IMG, exist_ok=True)
    names = sys.argv[1:] or sorted(f[:-4] for f in os.listdir(STL) if f.endswith(".stl"))
    for name in names:
        p = os.path.join(STL, name + ".stl")
        if not os.path.exists(p):
            print(name, "fehlt")
            continue
        col = COL[MAP.get(name, "deko")]
        m = render_one(p, os.path.join(IMG, name + ".png"), col)
        print("%-20s %s  watertight=%s  %.1f cm3" % (
            name, "images/%s.png" % name, m.is_watertight, m.volume / 1000))
