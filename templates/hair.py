"""Soi R24c91 hair, traced from E1-I06-concept-soi-01/06_hair.png (front, back) and 06c_hair3.png (side).
blender -b Saved/research24/exp/R10-R24c91/base.blend --python Tools/r25/HR_soi.py -- [--out <hair.blend>]
A high ponytail: cap combed back to one tie, traced fringe, two side locks, one tail of five pointed locks on one curved axis, ribbon, star.
Colour: UV0.v is the share of the coral tip colour (T_HairTip.png, as Hayun)."""
import bpy, sys, os, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from HR_lib import *
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
B = "R24c91"
OUT = os.path.abspath(a[a.index("--out") + 1]) if "--out" in a else ROOT + "/Saved/research24/exp/R10-%s/hair.blend" % B
HX, BOW, PIN, IN, LINE = "M_HairX", "M_HairAcc", "M_CH_%s_HairAccPin" % B, "M_CH_%s_HairAccIn" % B, "M_CH_%s_HairAccLine" % B
BASE, TIP = np.array([.922, .242, .283]), np.array([.982, .342, .202])
RGB = {HX: tuple(BASE), BOW: (.045, .037, .050), PIN: (.863, .624, .178), IN: (.694, .138, .195), LINE: (.144, .020, .033)}
YC = .006
TAB = [(1.6655, .001, -.004, .016), (1.659, .045, -.030, .045), (1.650, .066, -.055, .075), (1.637, .085, -.078, .095), (1.620, .102, -.095, .109),
       (1.600, .1135, -.108, .119), (1.575, .119, -.114, .126), (1.540, .1215, -.118, .130), (1.510, .119, -.117, .128), (1.490, .114, -.116, .124),
       (1.470, .106, -.114, .117), (1.450, .097, -.112, .106), (1.430, .084, -.110, .092), (1.410, .066, -.108, .074), (1.390, .052, -.106, .060), (1.340, .050, -.104, .058)]
SHL = Shell(TAB, YC)
H = Hair("CH_%s_Hair" % B, SHL, (0, .008, 1.540), skull=bvh_of(["CH_%s_Head" % B], 1.40), mats=[HX, BOW, PIN, IN, LINE])
H.inside_down = True; H.inside_in = True
S = .77e-3                                                   # metres per sheet pixel: drawn head half width 157 px = 121 mm
FX = lambda X: ((X / 3 + 225) - 437) * S                     # X, Y: read in the 3x enlargement of 06_hair.png from (225, 0)
Z = lambda Y: 1.38 + (462 - Y / 3) * S
SY = lambda px: -.122 + (px - 520) * S                       # side view of 06c_hair3.png
SZ = lambda py: 1.38 + (461 - py) * S
sh_n = lambda G: nrm((G - np.array([0, .008, 1.50])) * np.array([1.15, 1, .7]))
gNone = lambda V: np.zeros(len(V))
gTail = lambda V: ss(1.250, 1.060, V[:, 2])                  # the colour turns below row 650, full at row 870


def tint(g):
    H.UV[-1][:, 1] = .004 + .04 * np.clip(H.UV[-1][:, 1], 0, 1) + .95 * np.clip(g(H.V[-1]), 0, 1)


def grid(L, R, n, K):
    l, r = pair(L, R, n); s = np.linspace(0, 1, K)[None, :, None]
    return l[:, None] * (1 - s) + r[:, None] * s


def F(tag, L, R, off, T, chain=0, t0=.45, n=60, K=11, dy=0, zmin=0, ymin=None, **kw):
    """a lock of the front view: two traced edges, depth from the shell plus dy along the lock; ymin: (y, z0, z1) hangs straight down there"""
    g = grid(L, R, n, K); x, z = FX(g[..., 0]), Z(g[..., 1]); e = np.linspace(0, 1, n + 1)
    y = SHL.front(x, np.maximum(z, zmin), -1) + prof(dy, e)[:, None]
    if ymin is not None:
        ym = y.mean(1); y = y + ((ymin[0] - ym) * (1 - ss(ymin[1], ymin[2], z.mean(1))))[:, None]
    if tag[0] == "p":                                        # beside the face the lock lies on the skin, never in it
        sg = np.sign(x.mean()); m = np.zeros(n + 1)
        for i, k in np.ndindex(x.shape):
            h = H.skull.ray_cast(Vector((sg * .2, y[i, k], z[i, k])), Vector((-sg, 0, 0)), .2)[0]
            if h is not None and z[i, k] > 1.440: m[i] = max(m[i], abs(h.x) + .0030 - abs(x[i, k]))
        w = m.copy()
        for _ in range(60): w[1:-1] = (w[:-2] + 2 * w[1:-1] + w[2:]) / 4; w = np.maximum(w, m * .98)
        x = x + sg * w[:, None]; print("[HR]", tag, "out by mm", (w.max() * 1e3).round(1))
    H.sheet(np.stack([x, y, z], -1), [(0, off[0]), (.10, off[0] * .4), (.22, off[1])] + [(float(q), v) for q, v in zip(np.linspace(.3, 1, len(off) - 1), off[1:])],
            T * (1 - .75 * ss(.72, 1, e)) * (.25 + .75 * ss(.05, .30, e)), inmat=3, chain=chain, t0=t0, tag=tag, bulge=.8, lean=.75, **kw); tint(gNone)


# ---------------------------------------------------------------- cap: combed back to one tie; its edge is the hairline and lies on the skin
HL = curve([(-.060, 1.462), (-.044, 1.4575), (-.028, 1.4600), (-.014, 1.4690), (-.003, 1.4810), (.010, 1.4895), (.024, 1.4925), (.037, 1.4880), (.0455, 1.4750), (.0480, 1.4580), (.0455, 1.4420), (.0430, 1.4290), (.0450, 1.4200), (.0530, 1.4150), (.064, 1.4130)], 200, 4)
HA = np.array([math.degrees(math.atan2(SHL.lateral(np.array([y_]), np.array([z_]), 1)[0], -(y_ - YC))) for y_, z_ in HL]); HA = np.maximum.accumulate(HA) + np.arange(len(HA)) * 1e-5


def cap():
    NA, R = 241, 56; az = np.linspace(-180, 180, NA); ZB = []
    for A in az:
        q = abs(A); zb = np.interp(q, [0, 30, 46, 58, 70, 84], [1.606, 1.600, 1.566, 1.510, 1.476, 1.480])
        if q > 62: k = float(ss(62, 84, q)); zb = zb * (1 - k) + (float(np.interp(q, HA, HL[:, 1])) + .002) * k
        if q > 146: zb = 1.4125 + (zb - 1.4125) * ((180 - q) / 34) ** 2
        ZB.append(zb)
    ZB = np.array(ZB); zs = ZB[:-1].copy()
    for _ in range(30): zs = (np.roll(zs, 1) + 2 * zs + np.roll(zs, -1)) / 4
    ZB = np.append(zs, zs[0]); V = np.zeros((NA, R + 1, 3))
    for i, (A, zb) in enumerate(zip(az, ZB)):
        for j in range(R + 1):
            e = j / R; z = 1.6655 - (1.6655 - zb) * e ** 1.5
            V[i, j] = SHL.polar(np.array([A]), np.array([z]), -.0030)[0]
            if e > .55:                                      # the last part comes down to the skin: hair that is combed back, no rim standing off the head
                p = V[i, j]; c = np.array([0, .012, p[2]]); d = nrm(p - c); h = H.skull.ray_cast(Vector(c + d * .20), Vector(-d), .2)[0]
                if h is not None: V[i, j] = p + (np.array(h) + d * .0030 - p) * float(ss(.60, 1.0, e)) ** 1.3 * float(ss(50, 74, abs(A)))
    for _ in range(6):                                       # ear lobe and jaw corner: the drop to the skin has no steps
        V[1:-1, 30:] = (V[:-2, 30:] + 2 * V[1:-1, 30:] + V[2:, 30:]) / 4; V[0, 30:] = V[-1, 30:] = (V[1, 30:] + V[-2, 30:]) / 2
    for j in range(6): k_ = j / 6; V[:, j] = np.column_stack([V[:, 6, 0] * k_, YC + (V[:, 6, 1] - YC) * k_, 1.6642 + (V[:, 6, 2] - 1.6642) * k_ ** 2])
    V = V.reshape(-1, 3); NV = H.proxy(V); H._clear(V, .0022); n = R + 1
    F_ = [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(NA - 1) for j in range(R)]
    w_ = lambda k: 0 if k % n == 0 else k % ((NA - 1) * n)
    F_ = [tuple(dict.fromkeys(w_(k) for k in f)) for f in F_]; use = sorted({k for f in F_ for k in f}); ix = {k: i for i, k in enumerate(use)}
    H.add(V[use], [tuple(ix[k] for k in f) for f in F_], 0, np.array([(k // n / (NA - 1), .3 * (k % n) / R) for k in use]), 0.0, NV[use], None); tint(gNone)
    # the cap has one side only: seen from inside (between fringe and temple, 3/4 view) the engine shows the outline hull there. A dark inside for the two front sides
    I_ = V - nrm(V - np.array([0, .012, 1.56])) * .0007; G_ = [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(NA - 1) for j in range(12, R) if 14 < abs(az[i]) < 100]
    use = sorted({k for f in G_ for k in f}); ix = {k: i for i, k in enumerate(use)}
    H.add(I_[use], [tuple(ix[k] for k in f) for f in G_], 3, np.array([(k // n / (NA - 1), .3 * (k % n) / R) for k in use]), .6, -NV[use], None); tint(gNone)


cap()


def line(tag, P, w, off=.0002, mat=4, ends=(.12, .55)):
    """a drawn line: thin strip flush on the outermost surface; P = 3D points on the shell"""
    T_ = BVHTree.FromPolygons(np.concatenate(H.V).tolist(), H.F); c = np.asarray(curve(P, 90, 4))[:91]; N = sh_n(c); tg = nrm(np.gradient(c, axis=0)); b = nrm(np.cross(N, tg)); e = np.linspace(0, 1, len(c))
    h = w * np.minimum(ss(-.03, ends[0], e), 1 - ss(ends[1], 1.02, e)) + .00002
    q = c[:, None] + b[:, None] * (h[:, None] * np.linspace(1, -1, 5)[None])[..., None]; Nf = np.repeat(N[:, None], 5, 1); d = np.full(q.shape[:2], np.nan)
    for i in np.ndindex(d.shape):
        hit = T_.ray_cast(Vector(q[i] + Nf[i] * .025), Vector(-Nf[i]), .06)[0]
        if hit is not None: d[i] = np.dot(np.array(hit) - q[i], Nf[i])
    r = np.nanmean(d, 1); ok = ~np.isnan(r); r = np.interp(np.arange(len(r)), np.where(ok)[0], r[ok]); d = r.copy()
    for _ in range(20): d[1:-1] = (d[:-2] + 2 * d[1:-1] + d[2:]) / 4; d = np.maximum(d, r)
    H.sheet(q + Nf * (d + off)[:, None, None], .30, .25, mat=mat, inmat=mat, tag=tag, bulge=.5, lean=1.0, Nf=Nf, keep_out=False); tint(gNone); LN.append(tag)


LN = []
sd = lambda P, sg: [np.array([SHL.lateral(np.array([[SY(x)]]), np.array([[SZ(y)]]), sg)[0, 0], SY(x), SZ(y)]) for x, y in P]
for sg in (1, -1):                                           # combed lines of the side view, from behind the fringe up to the tie
    for k, (P, w) in enumerate((([(828, 158), (795, 170), (755, 187), (712, 197)], .00060), ([(832, 172), (806, 220), (765, 252), (716, 275)], .00066), ([(838, 190), (826, 250), (792, 300), (745, 331)], .00066),
                                ([(846, 215), (842, 275), (815, 335), (775, 372), (737, 390)], .00062), ([(806, 140), (770, 122), (725, 124), (668, 138)], .00050))):
        line("ln%d%s" % (k, "LR"[sg < 0]), sd(P, sg), w)

# ---------------------------------------------------------------- fringe: parting a little to her left, five pointed locks sweep to her right, one to her left
A1 = [(728, 374), (620, 340), (500, 362), (400, 418), (300, 500), (225, 600), (165, 710), (125, 830), (103, 940), (113, 1028)]
A2 = [(730, 380), (560, 420), (420, 480), (305, 572), (250, 660), (205, 765), (160, 850), (125, 940), (113, 1028)]
B1 = [(729, 377), (565, 408), (430, 470), (318, 560), (255, 650), (208, 755), (195, 850), (215, 950), (255, 1040), (305, 1095), (350, 1122)]
B2 = [(733, 379), (590, 415), (460, 520), (365, 660), (308, 800), (290, 920), (296, 1010), (318, 1080), (350, 1122)]
C1 = [(731, 378), (580, 412), (450, 520), (355, 660), (300, 800), (286, 900), (292, 975)]
C2 = [(735, 382), (650, 455), (560, 625), (505, 720), (420, 825), (292, 975)]
D1 = [(733, 380), (640, 455), (560, 590), (510, 720), (465, 860), (430, 942)]
D2 = [(737, 384), (712, 535), (706, 640), (680, 715), (610, 830), (530, 900), (430, 942)]
E1 = [(735, 382), (707, 535), (698, 640), (675, 750), (645, 850), (615, 916)]
E2 = [(742, 384), (772, 480), (780, 590), (760, 700), (715, 810), (665, 880), (615, 916)]
G1 = [(733, 380), (765, 480), (784, 600), (850, 700), (900, 810), (928, 920), (925, 1020), (890, 1122)]
G2 = [(735, 374), (830, 394), (915, 470), (980, 590), (1015, 720), (1025, 840), (1010, 950), (960, 1050), (890, 1122)]
F("fC", C1, C2, [-5, 3.0, 3.6, 3.6], 6, 1, t0=.5, dy=[0, 0, .004, .010])
F("fE", E1, E2, [-5, 3.4, 4.0, 4.0], 6, 2, t0=.5)
F("fD", D1, D2, [-5, 4.8, 5.6, 5.6], 6, 2, t0=.5)
F("fA", A1, A2, [-5, 3.0, 4.0, 4.0], 6, 1, t0=.5, dy=[0, 0, .012, .030, .040])
F("fB", B1, B2, [-5, 5.0, 6.4, 6.4], 7, 1, t0=.5, dy=[0, 0, .012, .032, .050], zmin=1.50)
F("fG", G1, G2, [-5, 5.0, 6.4, 6.4], 7, 3, t0=.5, dy=[0, 0, .012, .032, .050], zmin=1.50)


def under(tag, E_, dy, sg, y0, y1, chain):
    """dark inner hair from the inner edge of an outer fringe lock back to the temple: without it the 3/4 view looks through between lock and head"""
    n, K = 40, 9; c = np.asarray(curve(E_, 200))[:201]; e = np.linspace(0, 1, 201); d = prof(dy, e); q = (c[:, 1] > y0) & (c[:, 1] < y1); ix = np.flatnonzero(q); ix = ix[np.linspace(0, len(ix) - 1, n + 1).astype(int)]
    x, z = FX(c[ix, 0]) + sg * .014, Z(c[ix, 1]); y = SHL.front(x[:, None], np.maximum(z, 1.50)[:, None], -1)[:, 0] + d[ix] + .003; B_ = []      # 14 mm under the lock, which swings
    for yy, zz in zip(y, z):
        h = H.skull.ray_cast(Vector((sg * .2, yy + .040, zz)), Vector((-sg, 0, 0)), .2)[0]; B_.append(abs(h.x) + .0015 if h is not None else .076)
    B_ = np.array(B_)
    for _ in range(20): B_[1:-1] = (B_[:-2] + 2 * B_[1:-1] + B_[2:]) / 4
    A_ = np.stack([x, y, z], -1); R_ = np.stack([sg * B_, y + .040, z], -1); s = np.linspace(0, 1, K)[None, :, None]
    H.sheet(A_[:, None] * (1 - s) + R_[:, None] * s, 0, .6, mat=3, inmat=3, chain=chain, t0=.5, tag=tag, bulge=.2, keep_out=False, lean=.5, out=np.array([sg * 1.0, -.6, 0]))
    H.W[-(n + 1) * (2 * K - 2):] = [(chain, float(v), .5) for v in e[ix] for _ in range(2 * K - 2)]; H.chains[chain].pop(); tint(gNone)      # moves as the lock does at the same height


under("fuL", G1, [0, 0, .012, .032, .050], 1, 530, 1000, 3)
under("fuR", B2, [0, 0, .012, .032, .050], -1, 720, 1000, 1)
# side locks in front of the ears
P1 = [(262, 640), (264, 800), (272, 960), (280, 1085), (290, 1200), (320, 1340), (370, 1450), (425, 1520)]
P2 = [(330, 640), (326, 860), (326, 1000), (342, 1120), (352, 1200), (365, 1330), (390, 1430), (425, 1520)]
Q1 = [(942, 640), (940, 800), (936, 960), (916, 1110), (906, 1200), (895, 1320), (872, 1430), (843, 1522)]
Q2 = [(1010, 640), (1008, 800), (998, 960), (980, 1060), (975, 1160), (955, 1290), (910, 1420), (843, 1522)]
F("pR", P1, P2, [0, 1.0, 1.5, 2.0], 6, 4, t0=.40, zmin=1.50, ymin=(-.018, 1.480, 1.640), keep_out=False)
F("pL", Q1, Q2, [0, 1.0, 1.5, 2.0], 6, 5, t0=.40, zmin=1.50, ymin=(-.018, 1.480, 1.640), keep_out=False)


# ---------------------------------------------------------------- the ponytail: locks round one curved axis (y, z, half width, half depth), outer side = over the top and down the back
AX = [(.088, 1.632, .012, .012), (.096, 1.664, .034, .024), (.117, 1.689, .053, .028), (.143, 1.678, .060, .030), (.157, 1.630, .063, .031), (.165, 1.5765, .074, .036), (.169, 1.50, .084, .045), (.168, 1.423, .099, .054),
      (.166, 1.346, .122, .062), (.165, 1.27, .141, .070), (.165, 1.19, .152, .075), (.166, 1.13, .152, .075), (.168, 1.07, .140, .066), (.170, 1.01, .112, .050), (.170, .960, .078, .032)]
AX = np.array(AX)


def tail(ch=11):
    P = np.stack([np.zeros(len(AX)), AX[:, 0], AX[:, 1]], 1); ln = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); ln /= ln[-1]
    C = curve(P.tolist(), 400, 8)[:401]; cu = np.linspace(0, 1, len(C)); rx, ry = np.interp(cu, ln, AX[:, 2]), np.interp(cu, ln, AX[:, 3])
    for _ in range(40):
        for q in (rx, ry): q[1:-1] = (q[:-2] + 2 * q[1:-1] + q[2:]) / 4
    t_ = nrm(np.gradient(C, axis=0)); e1 = np.tile([1.0, 0, 0], (len(C), 1)); e2 = nrm(np.cross(e1, t_))
    at = lambda A, q: np.stack([np.interp(q, cu, A[:, k]) for k in range(3)], -1)

    def lock(tag, ph, half, t1, split, off, bend, T=2.6, mat=0, r=1.0, K=11, n=140, band=None):
        e = np.linspace(0, 1, n + 1); q = e * t1; c, a1, a2 = at(C, q), nrm(at(e1, q)), nrm(at(e2, q)); wx, wy = np.interp(q, cu, rx) * r, np.interp(q, cu, ry) * r
        k = np.clip((q - split) / (t1 - split), 0, 1); h = half * np.clip(1 - k ** 1.45, 0, 1) ** .85; sm = np.repeat(np.linspace(0, 1, K)[None], n + 1, 0)
        if band is not None:
            w = np.interp(e, [0, band[1], band[2], band[3], 1], [0, 0, band[4], 0, 0])
            for _ in range(8): w[1:-1] = (w[:-2] + 2 * w[1:-1] + w[2:]) / 4
            w = np.clip(w, .003, .85); sm = np.concatenate([np.zeros((n + 1, 1)), w[:, None] + (1 - w[:, None]) * np.linspace(0, 1, K - 1)[None]], 1)
            if band[0] == 1: sm = 1 - sm[:, ::-1]
        an = np.radians(ph + h[:, None] * (2 * sm - 1)); sn = np.sin(an)
        sn = np.where(sn < 0, sn * np.interp(q, [0, .03, .08, .15, .24], [1, .55, .38, .55, 1])[:, None], sn)      # flat on the inside of the bend: rounder than the bend itself the rows crossed
        G = c[:, None] + a1[:, None] * (wx[:, None] * np.cos(an))[..., None] + a2[:, None] * (wy[:, None] * sn)[..., None]
        G = G + (k ** 2)[:, None, None] * (a1[:, None] * bend[0] + a2[:, None] * bend[1])
        H.sheet(G, off, T * (1 - .7 * k) * (.6 + .4 * ss(0, .1, e)), mat=mat, inmat=3 if band is not None else mat, chain=ch, t0=.10, tag=tag, bulge=.8, keep_out=False, lean=.35, sm=sm, band=band[0] if band else None, n_out=G - c[:, None])
        H.W[-(n + 1) * (2 * K - 2):] = [(ch, float(v), .10) for v in q for _ in range(2 * K - 2)]; tint(gTail)
    o = lambda o0, o1: [(0, -1), (.05, o0), (.2, o0), (.5, o1), (.8, o1), (1, o1 * .6)]
    lock("tC", 90, 178, .78, .52, [-5, -5, -6], (0, 0), 4, mat=3, r=.88, K=29)                 # dark inside
    for sx, m in ((1, lambda x: x), (-1, lambda x: 180 - x)):
        s_ = "LR"[sx < 0]
        lock("to" + s_, m(0), 52, .925, .60, o(.2, .8), (sx * -.010, 0))
        lock("tb" + s_, m(58), 20, .980, .63, o(2.0, 2.8), (sx * .002, .002), band=(1 if sx < 0 else 0, .30, .62, .97, .16))
        lock("tf" + s_, m(-58), 20, .975, .63, o(1.8, 2.6), (sx * .002, 0), band=(0 if sx < 0 else 1, .20, .60, .97, .34))
    lock("tbC", 90, 21, 1.0, .66, o(4.8, 5.8), (0, 0)); lock("tfC", 270, 21, .995, .66, o(4.6, 5.4), (0, 0))
    H.chains[ch] = [(C, .10)]; return C, t_


C_, T_t = tail()


# ---------------------------------------------------------------- ribbon: two loops, a knot, the band round the root of the tail
def surf(V, nu, nv, mat, caps=True):
    V = np.asarray(V, float).reshape(-1, 3); F_ = [(i * nv + j, i * nv + (j + 1) % nv, (i + 1) * nv + (j + 1) % nv, (i + 1) * nv + j) for i in range(nu - 1) for j in range(nv)]
    if caps: F_ += [tuple(range(nv))[::-1], tuple((nu - 1) * nv + j for j in range(nv))]
    c = V.reshape(nu, nv, 3).mean(1); f = F_[(nu // 2) * nv]
    if np.dot(np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[0]]), V[f[0]] - c[nu // 2]) < 0: F_ = [f[::-1] for f in F_]
    H.add(V, F_, mat, np.random.RandomState(1).rand(len(V), 2) * .5 + .2, 0.0, None, None)


KN = np.array([0, .080, 1.6715]); up = nrm(np.array([0, .42, .90])); fw = np.array([0, -up[2], up[1]])


def bow():
    for sg in (1, -1):
        d = nrm(np.array([sg, -.06, -.02])); V = []
        for t in np.linspace(0, 1, 25):                      # narrow at the knot, full and square at the end, the lower corner hangs a little
            hw = .0085 + .0295 * ss(0, .92, t) ** .85 - .0020 * ss(.94, 1, t); th = .0040 + .0110 * math.sin(math.pi * min(t * .62 + .05, 1)) - .006 * ss(.88, 1, t)
            c = KN + d * (.004 + .088 * t) + up * (.002 * t - .004 * t * t)
            for j in range(28):
                q = 2 * math.pi * j / 28; cs, sn = math.cos(q), math.sin(q); sx = np.sign(cs) * abs(cs) ** .55; sy = np.sign(sn) * abs(sn) ** .85
                V.append(c + up * hw * sx + d * (-.005 * sx * ss(.5, 1, t)) + fw * th * sy * (1 - .40 * math.exp(-(sx / .20) ** 2) * (1 - t) ** .7))
        surf(V, 25, 28, 1)
    V = []
    for t in np.linspace(-1, 1, 13):
        r = (1 - abs(t) ** 5) ** .4
        for j in range(20):
            q = 2 * math.pi * j / 20; cs, sn = math.cos(q), math.sin(q); V.append(KN + fw * .003 + up * .0100 * t + np.array([1.0, 0, 0]) * .0135 * np.sign(cs) * abs(cs) ** .7 * (r * .9 + .1) + fw * .0105 * np.sign(sn) * abs(sn) ** .8 * (r * .9 + .1))
    surf(V, 13, 20, 1)
    V = []
    for i, u in enumerate(np.linspace(.004, .034, 7)):       # band
        k = int(u * 400); c, t = C_[k], T_t[k]; e2 = nrm(np.cross([1.0, 0, 0], t)); rr = np.interp(u, [0, .02, .04], [.0215, .0235, .0245]) - (.002 if i in (0, 6) else 0)
        V += [c + np.array([1.0, 0, 0]) * rr * math.cos(q) + e2 * rr * .95 * math.sin(q) for q in 2 * np.pi * np.arange(28) / 28]
    surf(V, 7, 28, 1)


bow()


def star():
    T_ = BVHTree.FromPolygons(np.concatenate(H.V).tolist(), H.F); d = nrm(np.array([math.sin(math.radians(46)), -math.cos(math.radians(46)), .12])); c = np.array([0, YC, 1.548]); h, no, *_ = T_.ray_cast(Vector(c + d * .3), Vector(-d), .3)
    nn = nrm(nrm(np.array(no)) * .5 + d * .5 + np.array([0, -.25, 0])); p = np.array(h) + nn * .0050; up_ = nrm(np.array([0, 0, 1.0]) - nn * nn[2]); rt = np.cross(up_, nn)
    ro = math.radians(10); up_, rt = up_ * math.cos(ro) + rt * math.sin(ro), rt * math.cos(ro) - up_ * math.sin(ro)
    pt = lambda i: (.0185 if i % 2 == 0 else .0090) * np.array([math.sin(math.pi * i / 5), math.cos(math.pi * i / 5)]); out = np.array([pt(i) * (1 - f) + pt((i + 1) % 10) * f for i in range(10) for f in np.linspace(0, 1, 6, endpoint=False)])
    out = (np.roll(out, 1, 0) + 6 * out + np.roll(out, -1, 0)) / 8; rings = [(1.0, -.0040), (1.0, .0008), (.90, .0021), (.45, .0028), (.02, .0030)]; M = len(out)
    V = np.concatenate([p + rt * (out[:, :1] * s) + up_ * (out[:, 1:] * s) + nn * h_ for s, h_ in rings]); F_ = [(i * M + j, i * M + (j + 1) % M, (i + 1) * M + (j + 1) % M, (i + 1) * M + j) for i in range(4) for j in range(M)]; f = F_[M]
    if np.dot(np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[0]]), nn) < 0: F_ = [f[::-1] for f in F_]
    H.add(V, F_, 2, np.random.RandomState(1).rand(len(V), 2) * .5 + .2, 0.0, np.tile(nn, (len(V), 1)), None); print("[HR] star at", p.round(3))


star()
H.zchain = {1: 1.555, 2: 1.555, 3: 1.555, 4: 1.525, 5: 1.525}
H.dash = dict(auto=False, deep=LN, off={k: [(None, 0, 1)] for k in LN})
arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
o = H.finish(arm, bpy.data.objects["CH_%s_Head" % B].users_collection[0], "head", RGB)
o.data["hr_tip"] = [float(v) for v in TIP]
im = bpy.data.images.new("T_HairTip", 8, 256); g = np.clip((np.linspace(0, 1, 256)[:, None] - .024) / .95, 0, 1); c = BASE * (1 - g) + TIP * g; c = np.where(c < .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055)
im.pixels.foreach_set(np.concatenate([np.repeat(c[:, None], 8, 1), np.ones((256, 8, 1))], 2).astype(np.float32).ravel()); im.filepath_raw = os.path.dirname(OUT) + "/T_HairTip.png"; im.file_format = "PNG"; im.save(); bpy.data.images.remove(im)
if "--nosave" not in a: bpy.ops.wm.save_as_mainfile(filepath=OUT)
print("[HR_soi] saved", OUT)
