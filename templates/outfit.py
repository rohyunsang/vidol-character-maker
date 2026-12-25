# Soi: marching jacket, pleated skirt, thigh-high socks, high-tops. Runs inside Tools/r25/G_make.py (all its helpers are available).
# Heights: rows of 01_front.png -> metres, tied at the landmarks of the body (soles, skirt hem, waist, foot of the collar); in between straight.
PX = lambda y: float(np.interp(y, [342, 577, 845, 1525], [1.283, 1.074, .763, 0]))
META = dict(like="R24c54", hem=PX(845))


def soi_shoes(BD):
    BK, GD, IV = srgb("#37323a"), srgb("#f0c866"), srgb("#f9eedd"); h = .044; pal = dict(l=srgb("#59525e"), p=GD, t=BK * .92, g=GD)
    top = lambda a: .150 + .004 * ss(-.2, -1, np.cos(a)) - .006 * ss(.4, 1, np.cos(a))
    M, T = G_shoes.pair(BD, h, top, G_shoes.platform(h), (.52, .93, 4, .0150), BK, pal, tongue=(.026, .0165, "t", "g"), pad=(.147, .162, .0046, .62), side=1.42)
    def p(f):
        x, y, z = f["x"], f["y"], f["z"]; up = z > h + .0035; U = up[:, None]; ax = np.abs(x); c = mix(flat(f, IV), BK, up * 1.); q = G_shoes.cap(y, z, h, .62, 3.0)
        def gold(c, d, on, w=.0021): return np.where(U & on[:, None], mix(c, GD, np.clip((w - np.abs(d)) / .0006 + .5, 0, 1)), c)
        c = gold(c, q * .16, ax < 1); c = gold(c, ax - .0215, (q < 0) & (y > .40)); rr = np.hypot(np.maximum(y, 0) / .34, np.maximum((z - h) / .11, 0) / .52); c = np.where(U, line(c, (rr - 1) * .06, .0009, .45), c)
        return np.where(U, c, line(line(c, z - h + .009, .0008, .4), z - .0030, .0008, 0))
    return dict(shoe=M, pshoe=p, stT=T, stpal=pal)


@design("R24c91")
def soi():
    BK, INK, IV, SH, GD, SO = srgb("#39343c"), srgb("#1b171e"), srgb("#fbefdf"), srgb("#e3cdbf"), srgb("#f0c866"), srgb("#383239")
    hz = PX(577); M, ct, zt = jacket(hz, .004, WR - .004, .052, neckz=NC[2] + .006, off_t=.0085, off_s=.0090, puff=.003, cuffoff=.0030, flare=.010, k=.75)
    U = piece(BD, lambda f: np.where(f["arm"] > .5, -1, f["z"] - (WA - .05)), lambda f: hz + .03 - f["z"]); cloth(U, lambda f: .0032 + 0 * f["x"], lambda f: .0022 + 0 * f["x"], 20); over(M, [U])
    P = piece(BD, lambda f: np.where(f["arm"] > .5, -1, f["z"] - (CR - .020)), lambda f: WA - .052 - f["z"]); cloth(P, lambda f: .003 + 0 * f["x"], lambda f: .002 + 0 * f["x"], 20)
    K = piece(BD, lambda f: np.where(f["leg"] > .5, PX(918) - f["z"], -1)); cloth(K, lambda f: .0026 + 0 * f["x"], lambda f: .002 + 0 * f["x"], 10)
    CF = sub(M, 0., lambda f: np.where(f["arm"] > .5, f["t"] - ct, -1)); CF.Q += vnormals(CF) * (.0050 + .0014 * ss(ct + .05, ct, CF.fd["t"]))[:, None]
    pane = lambda z: np.interp(z, [PX(577), PX(480), PX(357)], [.047, .055, .061])                   # edge of the double-breasted front
    def pj(f):
        arm = f["arm"] > .5; c = flat(f, BK); fr = ~arm & (f["ny"] < 0); ax = np.abs(f["qx"])
        ink = lambda c, d, on, w=.0010: np.where(on[:, None], mix(c, INK, band(d, w)), c)
        c = ink(c, ax - pane(f["qz"]), fr & (f["qz"] < PX(357))); c = ink(c, f["qz"] - PX(352) - .10 * np.abs(f["qx"]), fr & (f["qx"] < 0) & (ax < .061))      # panel seams and the short edge up to the collar
        c = ink(c, np.abs(f["x"]) - .078, ~arm & (f["ny"] > .1), .0007); c = ink(c, f["t"] - .006, (f["qz"] > AP - .004) & (np.abs(f["x"]) > .05))                       # back seams, armhole
        gx = np.clip((np.abs(f["qx"]) - .050) / .060, 0, 1); kn = ss(.128, .100, np.abs(f["qx"])); sd = around(f) * (1 - kn) + kn * np.abs(f["qy"] + .003 - .011 * gx) * (1 - .27 * gx)
        c = mix(c, GD, band(sd, .0042) * step(f["u"] + .017 * ~arm) * step(.006 - f["t"]) * (f["qz"] > AP + .02))                                                       # gold line along the shoulder
        c = shade_folds(c, f, ct); c = mix(c, IV, arm * step(f["t"] - ct)); c = np.where(arm[:, None], mix(c, GD, band(f["t"] - ct - .0052, .0046)), c); return ink(c, f["t"] - ct - .0104, arm, .0006)
    pal = dict(iv=IV, sh=SH, ln=srgb("#8d7468"), bk=BK, ink=INK, gd=GD, gl=GD * .72); T = Trim(BD, pal)
    C = stand_collar(T, "iv", M, .045, lining="iv", wide=.009, fwd=.006, front=.008); th = np.linspace(-np.pi, np.pi, 96, endpoint=False); cen = np.array([0, NC[1], 0])
    out = nrm(np.stack([np.sin(th), -np.cos(th), 0 * th], 1)); at = lambda row, a: np.array([np.interp(a, th, row[:, k]) for k in range(3)])
    rim = C[-1] + out * .0008; rim = np.vstack([rim, rim[:1]]); d0 = np.vstack([out, out[:1]]); T.grid(np.array([rim + d0 * .0010 - [0, 0, .0068], rim + d0 * .0014 - [0, 0, .0030], rim + d0 * .0012 + [0, 0, .0010], rim - d0 * .0020 + [0, 0, .0014]]), "gd", False)      # gold edge
    for sg in (1, -1):                                                                                                                                                   # and down both sides of the opening
        G_ = np.array([[at(r_, sg * a_) + np.array([np.sin(sg * a_), -np.cos(a_), 0]) * .0016 for a_ in (.016, .05, .098)] for r_ in C]); T.grid(G_, "gd", flip=sg < 0)
    G_ = np.array([[at(r_, a_) + np.array([0, -.0011, 0]) for a_ in (-.018, 0, .018)] for r_ in C]); T.grid(G_, "ink")
    bv = surf_bvh(M)
    for y, x in ((371, .047), (421, .048), (472, .046), (523, .041)):
        for sg in (1, -1):
            h_ = bv.ray_cast(Vector((sg * x, -.5, PX(y))), Vector((0, 1, 0))); T.disc(np.array(h_[0]), np.array(h_[1]), .0095, .0032, "gd", hole=.00004)
    z0 = hz + .004; band_ring(T, z0 - .032, z0, .0066, "iv", edge="ln"); skirt(T, z0 - .031, PX(845), ("iv", "bk", "sh", "ln"), (.218, .199), 14, .018, stripe=[(.050, .038, "bk"), (.028, .016, "gd")])
    return dict(top=[M, K, CF], ptop=lambda f: np.where((f["leg"] > .5)[:, None], flat(f, SO), pj(f)), topbg=BK, under=[U, P], punder=lambda f: flat(f, IV * .80), underbg=IV * .80, trim=T, pal=pal, **soi_shoes(BD))
