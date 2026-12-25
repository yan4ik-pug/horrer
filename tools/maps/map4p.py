"""«Руїни»: signs, more kinds, furniture, forest and hills around, river"""
from facj import *
from facj import _blk1, _blk2
from kitw import VN, ss, fbm, ridge, rocky, rockwall, vnorm
from kit3 import *
from place import groundy
from fac import solid_at
import place, arch

def R_(a):
    return math.radians(a)
b_ = lambda *a: [a]

def pre(M):
    F = M.fix
    dc = lambda k, w, h=None, t=None, r=0: lambda s, p, u, v: (s.decal(p, u, v, w, h or w, k, None, hx(t) if t else W, rot=r), p.det.append((u - w / 2 - 0.1, u + w / 2 + 0.1, v - 0.1, v + (h or w) + 0.1)))
    for x, z, y, sd, k, w in ((26.0, -6.4, 1.9, 'w', 'A', 1.7), (40.2 - 4.2, 8.0, 1.9, 's', 'A', 1.8), (35.6, -30.0, 1.7, 's', 'A', 1.7), (36.2, -47.0, 1.9, 'n', 'A', 1.7), (16.0, -49.4, 1.9, 'w', 'A', 1.6), (16.0, 54.4, 1.8, 'w', 'A', 1.7), (-26.0, -10.0, 1.9, 'e', 'B', 1.7), (-48.2, 10.0, 1.9, 's', 'B', 1.8), (-16.0, -49.4, 1.9, 'e', 'B', 1.6), (-48.6, -44.6, 1.9, 'n', 'B', 1.7), (-16.0, 55.2, 1.8, 'e', 'B', 1.7), (-26.0, 18.2, 1.9, 'e', 'B', 1.6)):
        F(x, z, y, sd, dc(k, w))
    for x, z, y, sd, w in ((-9.4, -31.0, 1.6, 'n', 2.9), (9.4, -31.0, 1.6, 'n', 2.9), (-6.4, 1.6, 1.5, 'e', 2.9), (-26.4, -58.0, 1.6, 's', 2.9), (-33.4, -38.6, 1.5, 'w', 2.7), (-9.6, 43.4, 1.5, 'n', 2.8), (9.4, 32.0, 1.5, 's', 2.8), (33.4, -35.6, 1.5, 'e', 2.9), (24.4, 35.4, 5.6, 'w', 2.6), (27.0, -44.0, 5.7, 's', 2.8)):
        F(x, z, y, sd, dc('mural', w, w * 0.5))

def signj(k, w=1.7, h=0.5, H=1.55, seed=0):
    """board with letters on two poles; looks to +z"""
    g = G()
    u = atl(k)
    c = LOG * 0.95
    for s in (-1, 1):
        g.join(pole(H + 0.35, 0.045, seed + s + 3, c, 0), mv(s * (w / 2 - 0.12), 0, -0.05))
    g.box(-w / 2 - 0.05, w / 2 + 0.05, H - h / 2 - 0.05, H + h / 2 + 0.05, -0.03, 0.0, 'wood', WD * 0.6, 0.008)
    P = [(-w / 2, H - h / 2, 0.006), (w / 2, H - h / 2, 0.006), (w / 2, H + h / 2, 0.006), (-w / 2, H + h / 2, 0.006)]
    g.quad(*P, 'atl', W, uv=u, k=0.0)
    g.quad(*[(x, y, -0.034) for x, y, _ in P[::-1]], 'wood', WD * 0.55)
    return g

def ftree(seed=0, s=8.0):
    """forest seen from afar: three pictures crossed, light from above"""
    g = G()
    r = rnd(seed + 40)
    u = atl('canop' if seed % 4 else 'crown')
    t = np.array([(0.8, 0.92, 0.74), (0.7, 0.86, 0.66), (0.92, 0.98, 0.72), (0.76, 0.84, 0.58)][seed % 4])
    for i in range(3):
        a = i * 1.047 + r.random() * 0.4
        h = np.array([math.cos(a), 0, math.sin(a)])
        w = s * (0.85 + 0.3 * r.random())
        H = w * (0.8 + 0.25 * r.random())
        c = np.array([r.uniform(-0.5, 0.5), 0, r.uniform(-0.5, 0.5)])
        P = [c - h * w / 2 + [0, -H * 0.34, 0], c + h * w / 2 + [0, -H * 0.34, 0], c + h * w / 2 + [0, H * 0.66, 0], c - h * w / 2 + [0, H * 0.66, 0]]
        n = np.array([math.sin(a), 0, -math.cos(a)])
        T = np.stack([t * 0.42, t * 0.42, t * 1.02, t * 1.02])
        N = np.array([(0, 0.6, 0)] * 2 + [(0, 1.0, 0)] * 2)
        for sg in (1, -1):
            M_ = N + n * 0.55 * sg
            M_ /= np.linalg.norm(M_, axis=1)[:, None]
            g.add(P, M_, u, [(0, 1, 2), (0, 2, 3)] if sg < 0 else [(0, 2, 1), (0, 3, 2)], 'atl', T, k=2.0)
    P = [(-s * 0.42, s * 0.42, -s * 0.42), (s * 0.42, s * 0.36, -s * 0.42), (s * 0.42, s * 0.42, s * 0.42), (-s * 0.42, s * 0.36, s * 0.42)]
    g.add(P, np.tile((0, 1.0, 0), (4, 1)), u, [(0, 2, 1), (0, 3, 2)], 'atl', t * 1.05, k=2.0)
    return g

def farpyr(seed=0):
    """second temple in the forest: five steps, stairs, house and comb on the top; 34 m wide"""
    g = G()
    r = rnd(seed)
    w = 17.0
    y = 0.0
    for i in range(6):
        h = 3.3
        g.box(-w, w, y, y + h, -w, w, 'moss', MOS * (1.0 + 0.05 * (i % 2)), 0.0, skip='b')
        g.box(-w - 0.25, w + 0.25, y + h - 0.7, y + h + 0.02, -w - 0.25, w + 0.25, 'moss', MOS * 1.08, skip='b')
        y += h
        w -= 2.35
    for a in range(4):
        L = G()
        L.quad((-3.2, 0, 19.9), (3.2, 0, 19.9), (3.2, y + 0.15, 5.6), (-3.2, y + 0.15, 5.6), 'moss', MOS * 0.86)
        L.box(-4.0, -3.2, 0, 0.1, 19, 20, 'moss', MOS)
        g.join(L, mv(0, 0, 0, ry=a * math.pi / 2))
    g.box(-2.7, 2.7, y, y + 4.4, -2.2, 2.2, 'moss', MOS * 1.04, skip='b')
    g.box(-3.0, 3.0, y + 3.2, y + 4.5, -2.5, 2.5, 'relief', REL, skip='b')
    g.box(-2.4, 2.4, y + 4.4, y + 7.6, -0.35, 0.35, 'moss', MOS * 0.96, skip='b')
    for s in (-1, 1):
        g.box(-0.6, 0.6, y, y + 2.2, s * 2.21 - 0.02, s * 2.21 + 0.02, 'plain', hx('14150f'))
    return g

def fallw(w, prof, seed=0):
    """water that falls down a rock along the profile [(x,y)…] from the foot up, looks to −x"""
    g = G()
    u = atl('fall')
    P0 = np.array(prof, float)
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(P0, axis=0).T))]
    b = w * 1.66
    n = max(2, round(s[-1] / b))
    for k, (z0, z1, x, t) in enumerate(((-w / 2, w * 0.2, 0.0, 0.92), (-w * 0.22, w / 2, -0.28, 1.0))):
        for i in range(n):
            m = 3
            for j in range(m):
                q0, q1 = ((i + j / m) / n * s[-1], (i + (j + 1) / m) / n * s[-1])
                A = [np.interp(q0, s, P0[:, 0]) + x, np.interp(q0, s, P0[:, 1])]
                B = [np.interp(q1, s, P0[:, 0]) + x, np.interp(q1, s, P0[:, 1])]
                e = 1 + 0.10 * math.sin(k * 2 + q0 * 0.7), 1 + 0.10 * math.sin(k * 2 + q1 * 0.7)
                V = [(A[0], A[1], z0 * e[0]), (A[0], A[1], z1 * e[0]), (B[0], B[1], z1 * e[1]), (B[0], B[1], z0 * e[1])]
                v = lambda y: u[0] + (u[3] - u[0]) * y
                h = lambda y: u[1] + (u[2] - u[1]) * y
                d = np.array([-(B[1] - A[1]), B[0] - A[0] + 1e-6, 0])
                d /= np.linalg.norm(d)
                g.quad(*V, 'atl', np.array([0.90, 0.95, 0.95]) * t, uv=np.array([v(j / m), h(j / m), h((j + 1) / m), v((j + 1) / m)]), n=tuple(d * 0.8 + np.array([0, 0.5, 0])), k=2.0)
    return g

def rboat(seed=0):
    """boat of the explorers: flat hull, awning on four posts, boxes, motor"""
    g = G()
    r = rnd(seed)
    L, B = (7.2, 2.2)
    n = 10
    s = np.linspace(0, 1, n)
    b = np.minimum(1, np.sin(np.pi * np.clip(s * 0.62 + 0.38, 0, 1)) ** 0.55 * 1.02)
    b = np.where(s < 0.45, (s / 0.45) ** 0.55, 1.0) * B / 2
    b[0] = 0.1
    zz = -L / 2 + L * s
    top = 0.72 + 0.55 * np.clip(1 - s / 0.45, 0, 1) ** 2
    c = hx('d8d2bc')
    P = np.zeros((n, 7, 3))
    for i in range(n):
        P[i] = [(-b[i], top[i], zz[i]), (-b[i] * 0.97, top[i] - 0.16, zz[i]), (-b[i] * 0.78, -0.1, zz[i]), (0, -0.34 + 0.3 * (s[i] < 0.12), zz[i]), (b[i] * 0.78, -0.1, zz[i]), (b[i] * 0.97, top[i] - 0.16, zz[i]), (b[i], top[i], zz[i])]
    T = np.tile(c, (n, 7, 1))
    T[:, 2:5] = hx('7a3a2a')
    T[:, (0, 6)] = hx('3f6a5a')
    a = G()
    a.sheet(P, 'metal', T)
    a.fin()
    m = (a.N * (a.V * [1, 0, 1] + [0, -0.5, 0])).sum(1).mean() > 0
    g.sheet(P, 'metal', T, flip=not m)
    g.sheet(P * [0.95, 1, 0.985] + [0, 0.02, 0], 'metal', c * 0.8, flip=bool(m))
    A = [tuple(p) for p in P[-1]]
    g.add(A, np.tile((0, 0, 1.0), (7, 1)), [(p[0], p[1]) for p in A], [(0, j, j + 1) for j in range(1, 6)] + [(0, j + 1, j) for j in range(1, 6)], 'metal', hx('3f6a5a'))
    for i in range(5):
        z = -1.6 + i * 1.1
        g.box(-1.0, 1.0, 0.16, 0.2, z, z + 1.06, 'wood', WD * (0.75 + 0.2 * r.random()))
    for x in (-0.98, 0.98):
        for z in (-0.9, 2.3):
            g.tube([(x, 0.6, z), (x, 2.35, z)], 0.028, 'metal', hx('c9c6b8'), 6)
    q = np.linspace(-1.2, 1.2, 7)
    S = np.stack([np.stack([q, 2.35 + 0.24 * (1 - (q / 1.2) ** 2), np.full(7, z)], 1) for z in (-1.2, 0.7, 2.6)])
    g.sheet(S, 'cloth', hx('c2b486'), flip=True, two=True)
    g.box(-0.9, 0.9, 0.5, 0.56, 1.9, 2.5, 'wood', WD)
    g.box(-0.28, 0.28, 0.2, 1.05, 0.6, 1.0, 'metal', hx('3f6a5a'), 0.03)
    g.box(-0.2, 0.2, 0.55, 1.15, 3.62, 3.95, 'metal', hx('2f3330'), 0.05)
    g.box(-0.05, 0.05, -0.3, 0.6, 3.72, 3.86, 'metal', hx('3a3d3a'))
    for x, z, w_, h_, c_ in ((-0.55, -1.6, 0.55, 0.42, '8a7a4a'), (0.45, -1.3, 0.62, 0.36, '5f6a4a'), (-0.6, 1.0, 0.5, 0.5, '9a7a50')):
        g.box(x - w_ / 2, x + w_ / 2, 0.2, 0.2 + h_, z - w_ / 2, z + w_ / 2, 'wood', hx(c_), 0.02, skip='b')
    return g

def jetty(L=7.0, w=1.8, seed=0):
    """jetty of logs, along z, y=0 at the boards"""
    g = G()
    r = rnd(seed)
    n = int(L / 0.24)
    for i in range(n):
        z = -L / 2 + L * i / n
        g.box(-w / 2 - 0.05 * r.random(), w / 2 + 0.05 * r.random(), -0.07, -0.01 * r.random(), z, z + L / n - 0.02, 'wood', WD * (0.72 + 0.26 * r.random()))
    for x in (-w / 2 + 0.12, w / 2 - 0.12):
        g.tube([(x, -0.13, -L / 2), (x, -0.13, L / 2)], 0.065, 'wood', LOG, 6)
    for z in np.linspace(-L / 2 + 0.2, L / 2 - 0.2, 3):
        for x in (-w / 2 - 0.06, w / 2 + 0.06):
            g.join(pole(3.2 + 0.5 * r.random(), 0.085, int(z * 7) + int(x * 3) + 60, LOG, 1), mv(x, -2.4, z))
    return g

def hutw(L=3.0, h=2.05, seed=0, win=0, door=0):
    """wall of a hut: mats between poles, along x, y=0 on the platform; both sides alike"""
    g = G()
    r = rnd(seed)
    n = max(1, round(L / 1.0))
    b = L / n
    c = THT * (0.8 + 0.14 * r.random())

    def mat(x0, x1, y0, y1):
        g.box(x0, x1, y0, y1, -0.022, 0.022, 'thatch', c, skip='')
    if door:
        mat(-L / 2, -0.62, 0, h)
        mat(0.62, L / 2, 0, h)
        mat(-0.62, 0.62, 1.95, h) if h > 1.97 else None
    elif win:
        mat(-L / 2, L / 2, 0, 0.95)
        mat(-L / 2, L / 2, 1.65, h)
        mat(-L / 2, -0.7, 0.95, 1.65)
        mat(0.7, L / 2, 0.95, 1.65)
    else:
        mat(-L / 2, L / 2, 0, h)
    for i in range(n + 1):
        x = -L / 2 + b * i
        (abs(x) > 0.6 or not door) and g.tube([(x, 0, 0), (x, h + 0.02, 0)], 0.045, 'wood', LOG * (0.86 + 0.2 * r.random()), 6)
    if door:
        [g.tube([(s * 0.64, 0, 0), (s * 0.64, h, 0)], 0.05, 'wood', LOG, 6) for s in (-1, 1)]
    for y in (0.3, 1.1, 1.78) if not win else (0.3, 0.93, 1.67):
        for s in (-1, 1):
            for a, d in ((-L / 2, L / 2),) if not door else ((-L / 2, -0.64), (0.64, L / 2)):
                g.tube([(a, y, s * 0.045), (d, y, s * 0.045)], 0.02, 'wood', BAM * (0.8 + 0.2 * r.random()), 4)
    return g

def wallr(L=3.0, h=0.86, seed=0, d=0.34):
    """low stone wall on the edge of a gallery: feet, openings, cope with missing stones; along x"""
    g = G()
    r = rnd(seed)
    n = max(1, round(L / 0.92))
    b = L / n
    g.box(-L / 2, L / 2, -0.01, 0.16, -d / 2, d / 2, 'moss', MOS * 0.96, 0.02, skip='b')
    for i in range(n + 1):
        x = min(max(-L / 2 + b * i, -L / 2 + 0.13), L / 2 - 0.13)
        g.box(x - 0.13, x + 0.13, 0.16, h - 0.17, -d / 2 + 0.03, d / 2 - 0.03, 'moss', MOS * (0.88 + 0.2 * r.random()), 0.02, skip='tb')
    for i in range(n):
        x = -L / 2 + b * (i + 0.5)
        if r.random() < 0.45:
            g.box(x - b / 2 + 0.12, x + b / 2 - 0.12, 0.16, h - 0.17, -0.07, 0.07, 'relief', REL * (0.9 + 0.15 * r.random()), skip='tblr')
    x = -L / 2
    while x < L / 2 - 0.05:
        w = min(0.7 + 0.7 * r.random(), L / 2 - x)
        w = L / 2 - x if L / 2 - x - w < 0.35 else w
        if r.random() < 0.88:
            g.box(x + 0.006, x + w - 0.006, h - 0.17, h + 0.02 * r.random(), -d / 2 - 0.03, d / 2 + 0.03, 'moss', MOS * (0.92 + 0.18 * r.random()), 0.03, skip='', uo=r.random(2) * 3)
        x += w
    return mossy(g, 0.8, 0.4, 0.9, seed)

def colX(h, R, seed=0, b=0.62):
    """high pillar of drums on a square foot with a square head"""
    g = G()
    r = rnd(seed)
    g.box(-b, b, -0.02, 0.3, -b, b, 'moss', MOS * 0.96, 0.04, skip='b')
    y = 0.3
    n = max(1, round((h - 0.72) / 0.92))
    k = (h - 0.72) / n
    for i in range(n):
        q = R * (1 + 0.03 * (r.random() - 0.5))
        t = MOS * (0.88 + 0.2 * r.random())
        g.lathe([(q - 0.03, y), (q, y + 0.04), (q, y + k - 0.04), (q - 0.03, y + k)], 'moss' if i % 3 else 'relief', t, 14)
        y += k
    g.box(-b * 0.86, b * 0.86, y, y + 0.2, -b * 0.86, b * 0.86, 'moss', MOS * 1.02, 0.03)
    g.box(-b, b, y + 0.2, h, -b, b, 'relief', REL * 0.98, 0.03, skip='t')
    return mossy(g, 0.5, 0.5, 0.95, seed)

def postJ(h=2.4, seed=0):
    return pole(h + 0.02, 0.085, seed, LOG * 0.95, 0)
add('signT', lambda q, s: signj('s_tab', seed=s), b_(0, -0.05, 0.85, 0.06, 0, 1.8), 1)
add('signN', lambda q, s: signj('s_neb', seed=s), b_(0, -0.05, 0.85, 0.06, 0, 1.8), 1)
add('signR', lambda q, s: signj('s_roz', seed=s), b_(0, -0.05, 0.85, 0.06, 0, 1.8), 1)
add('signW', lambda q, s: signj('s_ric', seed=s), b_(0, -0.05, 0.85, 0.06, 0, 1.8), 1)
add('colH', lambda q, s: colX(6.16, 0.46, s % 3), [(0, 0, 0.62, 0.62, 0, 0.3), (0, 0, 0.46, 0.46, 0.3, 6.16)], 0)
add('colG', lambda q, s: colX(8.76, 0.6, s % 3, 0.8), [(0, 0, 0.8, 0.8, 0, 0.3), (0, 0, 0.6, 0.6, 0.3, 8.76)], 0)
add('col7', lambda q, s: colX(4.66, 0.4, s % 3, 0.55), [(0, 0, 0.55, 0.55, 0, 0.3), (0, 0, 0.4, 0.4, 0.3, 4.66)], 0)
add('pil42', lambda q, s: pilr(4.16, 0.8, s % 3), [(0, 0, 0.52, 0.52, 0, 0.34), (0, 0, 0.4, 0.4, 0.34, 4.16)], 0)
add('pil44', lambda q, s: pilr(4.36, 0.8, s % 3), [(0, 0, 0.52, 0.52, 0, 0.34), (0, 0, 0.4, 0.4, 0.34, 4.36)], 0)
add('pil46', lambda q, s: pilr(4.56, 0.8, s % 3), [(0, 0, 0.52, 0.52, 0, 0.34), (0, 0, 0.4, 0.4, 0.34, 4.56)], 0)
add('rboat', lambda q, s: rboat(s), [(0, 0.2, 1.1, 3.4, -0.3, 0.75), (0, -0.9, 0.05, 0.05, 0.7, 2.3)], 2)

def _p(M, k, x, z, a, y, dx, dz, da=0.0, **kw):
    c, s = (math.cos(R_(a)), math.sin(R_(a)))
    return M.prop(k, x + dx * c + dz * s, z - dx * s + dz * c, a + da, y=y, **kw)
I = lambda r, n: int(r.integers(n))
place.GRP.update({'potsG': lambda M, x, z, a, y, r: M.prop('pots', x, z, a, y=y, seed=I(r, 4)), 'pots2G': lambda M, x, z, a, y, r: M.prop('pots2', x, z, a, y=y, seed=I(r, 3)), 'pileG': lambda M, x, z, a, y, r: M.prop('pile', x, z, a + 90 * I(r, 2), y=y, seed=I(r, 4)), 'pileSG': lambda M, x, z, a, y, r: M.prop('pileS', x, z, a + 90 * I(r, 4), y=y, seed=I(r, 4)), 'blkG': lambda M, x, z, a, y, r: M.prop(('blk1', 'blk2')[I(r, 2)], x, z, a + float(r.uniform(-5, 5)), y=y, seed=I(r, 4)), 'steleG': lambda M, x, z, a, y, r: M.prop('stele', x, z, a, y=y, seed=I(r, 4)), 'colBG': lambda M, x, z, a, y, r: M.prop('colB', x, z, a, y=y, seed=0), 'ferG': lambda M, x, z, a, y, r: [_p(M, ('fern', 'fernS', 'heli')[I(r, 3)], x, z, a, y, d, 0.05, seed=I(r, 4)) for d in (-0.3, 0.35)], 'baskG': lambda M, x, z, a, y, r: [_p(M, 'bask', x, z, a, y, d, 0, seed=I(r, 6)) for d in (-0.31, 0.31)], 'idolG': lambda M, x, z, a, y, r: M.prop('idol', x, z, a, y=y, seed=I(r, 3)), 'altG': lambda M, x, z, a, y, r: M.prop('altar', x, z, a, y=y, seed=I(r, 2)), 'kitG': lambda M, x, z, a, y, r: (M.prop('crate', x, z, a + float(r.uniform(-4, 4)), y=y, seed=I(r, 3)),), 'sackG': lambda M, x, z, a, y, r: [_p(M, 'sackO' if I(r, 2) else 'sack', x, z, a, y, d, 0, float(r.uniform(-40, 40)), seed=I(r, 6)) for d in (-0.33, 0.33)], 'boulG': lambda M, x, z, a, y, r: M.prop('boulS', x, z, a + 90 * I(r, 4), y=y, seed=I(r, 4))})
TOMB = [('potsG', 0.66, 0.5), ('pots2G', 0.56, 0.4), ('steleG', 0.76, 0.55), ('pileSG', 0.62, 0.52), ('blkG', 0.68, 0.48), ('altG', 1.32, 0.74), ('potsG', 0.66, 0.5), ('idolG', 0.9, 0.95), ('baskG', 0.6, 0.28)]
GAL = [('pileG', 1.02, 1.02), ('pileSG', 0.62, 0.62), ('blkG', 0.68, 0.48), ('steleG', 0.76, 0.55), ('ferG', 0.62, 0.4), ('colBG', 0.6, 0.6), ('potsG', 0.66, 0.5), ('ferG', 0.62, 0.4)]
STOR = [('crate2', 0.84, 0.84), ('kitG', 0.66, 0.66), ('sackG', 0.62, 0.36), ('baskG', 0.6, 0.28), ('potsG', 0.66, 0.5), ('wbarrel2', 0.64, 0.36), ('shelf', 0.82, 0.24), ('pots2G', 0.56, 0.4)]
YARD = [('pileG', 1.02, 1.02), ('ferG', 0.62, 0.4), ('boulG', 0.5, 0.44), ('blkG', 0.68, 0.48), ('ferG', 0.62, 0.4), ('pileSG', 0.62, 0.62)]
SITE = (-59.0, -64.0, 59.0, 61.5)
CLIFF = [(96.0, -150.0), (104.0, -96.0), (92.0, -52.0), (98.0, -14.0), (90.0, 26.0), (97.0, 60.0)]

def _pd(x, z, P=CLIFF):
    b = np.full(np.shape(x), 1000000000.0)
    for (x0, z0), (x1, z1) in zip(P[:-1], P[1:]):
        dx, dz = (x1 - x0, z1 - z0)
        t = np.clip(((x - x0) * dx + (z - z0) * dz) / (dx * dx + dz * dz), 0, 1)
        b = np.minimum(b, np.hypot(x - x0 - t * dx, z - z0 - t * dz))
    return b

def _cx(z):
    return np.interp(z, [p[1] for p in CLIFF], [p[0] for p in CLIFF])

def river(x, z):
    """>0 in the river: distance to its bank"""
    a = 61.2 + 4.0 * np.sin(x / 23.0 + 0.6) * ss(18, 40, np.abs(x))
    b = 101.0 + 7.0 * np.sin(x / 31.0) + 3 * np.sin(x / 13.0 + 1)
    return np.minimum(z - a, b - z)

def height(x, z, N=(VN(41), VN(42), VN(43))):
    """forest floor: river in the south, hills in the west and north, table land over the cliff in the east"""
    ds = np.hypot(np.maximum(np.maximum(SITE[0] - x, x - SITE[2]), 0), np.maximum(np.maximum(SITE[1] - z, z - SITE[3]), 0))
    rv = river(x, z)
    h = (5.0 * (0.5 + 0.5 * N[0](x / 34, z / 34)) + 17.0 * np.maximum(0, 0.35 + N[1](x / 78, z / 78)) * ss(30, 120, ds)) * ss(3, 34, ds) + ds * 0.045
    h = h + 22.0 * np.exp(-(((x + 96) / 34) ** 2 + ((z + 118) / 34) ** 2)) + 16 * ss(150, 235, np.hypot(x, z))
    c = np.where((z < 62) & (z > -155), ss(1.0, 5.0, x - _cx(z)), 0)
    h = np.where(c > 0, h * (1 - c) + (26.0 + 5 * N[2](x / 25, z / 25) + ds * 0.05) * c, h)
    h = np.where(rv > -14, h * ss(0, 14, -rv), h)
    return np.where(rv > 0, -0.45 - np.minimum(rv * 0.35, 2.4), h) - 0.25

def grid_(a, b, n0, n1, st, g=1.17, mx=16.0):
    L = list(np.arange(n0, n1 + 0.1, st))
    d = st
    while L[-1] < b:
        d = min(d * g, mx)
        L.append(L[-1] + d)
    d = st
    while L[0] > a:
        d = min(d * g, mx)
        L.insert(0, L[0] - d)
    return np.array(L)

def floorf(X, Z, keep, tile=8, seed=3):
    x, z = np.meshgrid(X, Z, indexing='ij')
    r = np.random.default_rng(seed)
    jx = np.minimum(np.diff(X, prepend=X[0] - 9)[:, None], np.diff(X, append=X[-1] + 9)[:, None])
    jz = np.minimum(np.diff(Z, prepend=Z[0] - 9)[None], np.diff(Z, append=Z[-1] + 9)[None])
    x = np.clip(x + r.uniform(-0.2, 0.2, x.shape) * jx, -247, 247)
    z = np.clip(z + r.uniform(-0.2, 0.2, x.shape) * jz, -247, 247)
    y = height(x, z)
    V = np.stack([x, y, z], -1).reshape(-1, 3)
    A, B = x.shape
    ok = keep(x, z)
    c = ok[:-1, :-1] & ok[1:, :-1] & ok[1:, 1:] & ok[:-1, 1:]
    I_, J = np.where(c)
    a, b, d, e = (I_ * B + J, (I_ + 1) * B + J, (I_ + 1) * B + J + 1, I_ * B + J + 1)
    w = (np.abs(V[a, 1] - V[d, 1]) < np.abs(V[b, 1] - V[e, 1]))[:, None]
    F = np.concatenate([np.where(w, np.stack([a, d, b], 1), np.stack([a, e, b], 1)), np.where(w, np.stack([a, e, d], 1), np.stack([b, e, d], 1))])
    n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    q = n[:, 1] < 0
    F[q] = F[q][:, ::-1]
    vn = vnorm(V, F)
    N = VN(9)
    t = 0.74 + 0.16 * N(V[:, 0] / 23, V[:, 2] / 23)
    T = np.concatenate([I_ // tile * 1000 + J // tile] * 2)
    o = []
    rv = river(V[:, 0], V[:, 2])
    tc = np.stack([t, t * 1.04, t * 0.86], 1) * (1 - 0.35 * ss(-3, 1, rv)[:, None])
    for k in np.unique(T):
        f = F[T == k]
        u, j = np.unique(f, return_inverse=True)
        g = G()
        c0 = V[u].mean(0)
        far = max(abs(c0[0]), abs(c0[2])) > 95
        g.add(V[u], vn[u], V[u][:, [0, 2]] * (0.22 if far else 0.6), j.reshape(-1, 3), 'grass', tc[u])
        o.append(g)
    return (o, len(F))
TREES = []

def land(M):
    pcs = rockwall(CLIFF, 28.0, 8, step=3.4, piece=16, taper=(14, 16), back=9.0, lean=0.12, amp=3.4, line=0)
    for i, g in enumerate(pcs):
        g.fin()
        g.T = g.T / hx('c6ccd6') * hx('b9b7a2')
        g.U = g.U * 0.36
        M.put(('uniq', 'cliff', i), lambda g=g: g, mv())
    keep = lambda x, z: ~((x > SITE[0] + 8) & (x < SITE[2] - 8) & (z > SITE[1] + 8) & (z < SITE[3] - np.where(np.abs(x) > 26, 8, 1.2))) & (river(x, z) < 22.0) & ~((np.abs(x - _cx(z) - 2.0) < 3.0) & (z > -150) & (z < 58))
    T, n = floorf(grid_(-240, 240, -66, 66, 6.6), grid_(-240, 240, -70, 112, 6.6), keep)
    for i, g in enumerate(T):
        M.put(('uniq', 'field', i), lambda g=g: g, mv())
    from rt import RT
    o = 0
    V_, F_ = [], []
    for g in pcs + T:
        g = g if not isinstance(g.F, list) else g.fin()
        V_.append(g.V)
        F_.append(g.F + o)
        o += len(g.V)
    rt = RT(np.concatenate(V_).astype(np.float32), np.concatenate(F_))
    for z, w in ((-22.0, 6.4), (8.0, 4.2)):
        Y = np.arange(0.5, 40, 0.5)
        X_ = np.full(len(Y), 1e9)
        for dz in np.linspace(-w / 2, w / 2, 7):
            O = np.stack([np.full(len(Y), 72.0), Y, np.full(len(Y), z + dz)], 1).astype(np.float32)
            p, t, _, _ = rt.hit(O, np.tile(np.float32([1, 0, 0]), (len(Y), 1)))
            X_ = np.minimum(X_, np.where(p >= 0, 72 + t, 1e9))
        k = next(i for i in range(20, len(Y)) if X_[i] > X_[max(0, i - 3):i].min() + 2.6)
        X_ = np.minimum.accumulate(X_[:k][::-1])[::-1] - 0.45
        top = Y[k - 1] + 0.35
        i0 = next(i for i in range(k) if X_[i] > X_[k // 2] - 4.5)
        prof = [(X_[i0], Y[i0] - 2.4)] + [(X_[i], Y[i] - 0.7) for i in range(i0, k - 1, 4)] + [(X_[k - 1] + 0.3, top - 0.5), (X_[k - 1] + 1.2, top), (X_[k - 1] + 5.0, top + 0.5)]
        print('waterfall', z, 'top', top, [tuple(round(float(q), 1) for q in p) for p in prof[::3]])
        M.put(('uniq', 'fallw', int(z)), lambda w=w, prof=prof: fallw(w, prof), mv(0, 0, z))
    y = float(height(np.array(-96.0), np.array(-118.0)))
    M.put(('uniq', 'farpyr'), farpyr, mv(-96.0, y - 2.0, -118.0, ry=0.55))
    r = np.random.default_rng(16)
    C = {}
    lib = [ftree(i, 1.0).fin() for i in range(8)]
    m = 0
    Pn = {}
    for _ in range(30000):
        R = 64 + 190 * float(r.random()) ** 0.9
        a = float(r.uniform(0, 6.2832))
        x, z = (R * math.cos(a) * 1.05, R * math.sin(a))
        ds = math.hypot(max(SITE[0] - x, x - SITE[2], 0), max(SITE[1] - z, z - SITE[3], 0))
        if ds < 7 or max(abs(x), abs(z)) > 242 or float(river(np.array(x), np.array(z))) > -3 or (abs(x - float(_cx(z)) - 1.0) < 5 and -150 < z < 58) or (math.hypot(x + 96, z + 118) < 20):
            continue
        s = float(r.uniform(7.0, 11.0)) * (1 if ds < 40 else 1.25 if ds < 110 else 1.7)
        k = (int(x // 14), int(z // 14))
        b = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
        if any((math.hypot(x - p[0], z - p[1]) < 0.42 * (s + p[2]) for i, j in b for p in Pn.get((k[0] + i, k[1] + j), ()))):
            continue
        Pn.setdefault(k, []).append((x, z, s))
        y = float(height(np.array(x), np.array(z)))
        q = (int((x + 400) // 58), int((z + 400) // 58))
        g = C.setdefault(q, G())
        f = 0.92 if ds < 60 else 0.86
        g.join(lib[int(r.integers(8))], mv(x, y + s * 0.42, z, ry=float(r.uniform(0, 6.28)), s=s), t=np.array([1.0, 1.0, 1.0]) * float(r.uniform(0.84, 1.1)) * f)
        m += 1
        if m >= 1150:
            break
    for k, g in C.items():
        M.put(('uniq', 'forest') + k, lambda g=g: g, mv())
    print('far trees', m, sum((len(g.F) if not isinstance(g.F, list) else 0 for g in C.values())), 'field', n, 'cliff', sum((len(g.F) for g in pcs)))

def _sea():
    import map4 as m
    cut = lambda S, st: sorted(set((round(float(v), 3) for a, b in zip(sorted(S)[:-1], sorted(S)[1:]) for v in np.linspace(a, b, max(1, int(math.ceil((b - a) / st))) + 1))))
    X = cut({q[i] for q in m.WAT for i in (0, 2)} | {-16.0, 16.0}, 2.4)
    Z = cut({q[i] for q in m.WAT for i in (1, 3)}, 2.4)
    X = [-240, -205, -172, -146, -122, -102, -86, -73, -63, -55] + X + [52.0, 58.0, 66, 76, 90, 106, 126, 150, 178, 208, 240]
    Z += [50.0, 61.0, 63.0, 65.0, 67.5, 70.5, 74.0, 79.0, 85.0, 92.0, 99.0, 106.0, 114.0]
    W_ = np.array(m.WAT)

    def on(x, z):
        k = np.zeros(x.shape, bool)
        for a, b, c, d in W_:
            k |= (x > a) & (x < c) & (z > b) & (z < d)
        return k | (z > 60.9) & (river(x, z) > -4)
    return dict(y=-0.45, X=X, Z=Z, on=on, clear=lambda x, z: np.where(z < 60.0, 0.6, np.clip(0.3 * (1 - (z - 61.0) / 5.0), 0, 1)))

class _L(dict):
    """made when it is asked for the first time"""

    def __getitem__(s, k):
        if not dict.__len__(s):
            dict.update(s, _sea())
        return dict.__getitem__(s, k)
SEA = _L()
SOFT = {'hamm', 'matj', 'fern', 'fernS', 'heli', 'bushj', 'bushJ', 'gras', 'lian', 'root', 'ivyw', 'hmos', 'bamb', 'bambS', 'jtree', 'jtreeS', 'kapok', 'thr', 'hutw', 'rail6', 'rail4', 'brid', 'strang', 'figtop', 'tentX', 'digr', 'digrS', 'lily', 'reed', 'banan', 'monst', 'Ltorch'}
