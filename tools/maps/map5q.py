"""«Фортеця»: where everything stands"""
from map5p import *
from map5p import _p
import map5p as _mp
from kitv import cfire
from kitc import workb

def fr(M, L, pts, seed=5, **k):
    """furnish the rooms that hold these places (x,z,y)"""
    k.setdefault('lamp', 'lantf')
    ok = []
    for i, q in enumerate(M.ops):
        b = q['b']
        if q['a'] and q['tag'] not in ('door', 'can', 'shaft') and (q['y1'] < arch.SKY - 1) and any((b[0] < p[0] < b[2] and b[1] < p[1] < b[3] and (abs(q['y0'] - (p[2] if len(p) > 2 else 0)) < 0.2) for p in pts)):
            ok.append(i)
    assert len(ok) == len(pts), (pts, [M.ops[i]['b'] for i in ok])
    old = {i: M.ops[i]['k'] for i in ok}
    for i in ok:
        M.ops[i]['k'] = dict(old[i], bare=0, fill=1)
    n = M.furnish(L, seed=seed, skip=tuple((i for i in range(len(M.ops)) if i not in ok)), **k)
    for i in ok:
        M.ops[i]['k'] = old[i]
    return n

def pm(M, L, y=None):
    for q in L:
        M.prop(q[0], q[1], q[2], q[3] if len(q) > 3 else 0, y=q[5] if len(q) > 5 else y, seed=q[4] if len(q) > 4 else 0)

def run(M, x0, z0, x1, z1, y, k='c', seed=0):
    """parapet along a line; the outer side is to the right of the way from the first place to the second (seen from above, x east, z south)"""
    L = math.hypot(x1 - x0, z1 - z0)
    dx, dz = ((x1 - x0) / L, (z1 - z0) / L)
    b = {'c': 3.4, 'l': 2.6, 'w': 2.4}[k]
    n = max(1, round(L / b))
    l = round(L / n, 3)
    # model x goes along the wall, +z looks outwards: right of (dx,dz) is (-dz,dx) in x,z with z south
    a = math.atan2(-dz, dx)
    for i in range(n):
        t = (i + 0.5) * l
        x, z = (x0 + dx * t, z0 + dz * t)
        e = (seed + i) % 3
        if k == 'c':
            M.put(('cren', l, e), lambda e=e: cren(l, e), mv(x, y, z, ry=a))
            C = crenc(l)
        elif k == 'l':
            M.put(('parl', l, e), lambda e=e: parl(l, e), mv(x, y, z, ry=a))
            C = [(0, -0.17, l / 2, 0.17, 0, 0.95)]
        else:
            M.put(('raiw', l, e % 2), lambda e=e: raiw(l, e % 2), mv(x, y, z, ry=a))
            C = [(0, -0.05, l / 2, 0.05, 0, 0.98)]
        c, s = (math.cos(a), math.sin(a))
        for p, q, hx_, hz_, q0, q1 in C:
            M.col.append(dict(x=x + p * c + q * s, z=z - p * s + q * c, hx=hx_, hz=hz_, a=a, y0=y + q0, y1=y + q1, m=1 if k == 'w' else 0, f=1 if k == 'w' else 3))

def parl(L=2.6, seed=0):
    """low stone parapet with a coping"""
    g = G()
    r = rnd(seed + 3)
    g.box(-L / 2, L / 2, -0.02, 0.84, -0.34, 0, 'castle', var(CST, r, 0.05), skip='b')
    n = 2
    for i in range(n):
        g.box(-L / 2 + L * i / n + 0.004, -L / 2 + L * (i + 1) / n - 0.004, 0.84, 0.96, -0.40, 0.06, 'ashlar', var(CST, r, 0.07), 0.015, skip='b')
    return g

def raiw(L=2.4, seed=0):
    """wooden handrail"""
    g = G()
    r = rnd(seed + 7)
    n = max(1, round(L / 1.2))
    for i in range(n):
        x = -L / 2 + L * (i + 0.5) / n
        g.box(x - 0.05, x + 0.05, 0, 0.98, -0.10, 0.0, 'wood', var(BEA, r, 0.12), 0.01, skip='b')
    for y in (0.46, 0.90):
        g.box(-L / 2 - 0.02, L / 2 + 0.02, y, y + 0.09, -0.085, -0.02, 'wood', var(BEA, r, 0.12), 0.008)
    return g

def rtw(M, x, z, R, H, y=0.0, roof=1, seed=0, **k):
    """round tower with its body"""
    M.put(('rtow', R, H, roof, seed, y), lambda: rtow(R, H, seed, roof, **k), mv(x, y, z, ry=seed * 0.7))
    for i in range(4):
        a = i * math.pi / 8
        M.col.append(dict(x=x, z=z, hx=R * 0.985, hz=R * 0.42, a=a * 2 * 0.5 * 2, y0=y - 3, y1=y + H + (6 if roof else 0), m=0, f=3))

def big(M, k, f, x, z, a=0.0, y=0.0, s=1.0, t=None):
    M.put(('big', k), f, mv(x, y, z, ry=R_(a), s=s), t=t)

def carp(w=2.2, h=3.6, seed=0):
    """woven rug with a border"""
    g = G()
    c, d = (hx(('7a2320', '27455a', '4a5a34', '8a6a34')[seed % 4]), hx(('d8b878', 'e4d6b4', 'c9a24a', '5a2a20')[seed % 4]))
    for i, (e, t, y) in enumerate(((0.0, d * 0.92, 0.008), (0.10, c, 0.011), (0.24, d, 0.014), (0.29, c * 1.05, 0.017))):
        g.box(-w / 2 + e, w / 2 - e, 0, y, -h / 2 + e, h / 2 - e, 'cloth', t, skip='b')
    n = max(1, round(h / 1.1))
    for i in range(n):
        z = -h / 2 + 0.45 + (h - 0.9) * (i + 0.5) / n
        L = G()
        L.box(-0.24, 0.24, 0, 0.020, -0.24, 0.24, 'cloth', d, skip='b')
        L.box(-0.13, 0.13, 0, 0.023, -0.13, 0.13, 'cloth', c * 0.8, skip='b')
        g.join(L, mv(0, 0, z, ry=math.pi / 4))
    return g

def mills(seed=0):
    """pair of mill stones in a wooden ring, hopper above"""
    g = G()
    g.lathe([(0.92, 0), (0.92, 0.42), (0, 0.42)], 'ashlar', CSD, 18)
    g.lathe([(0.80, 0.42), (0.82, 0.50), (0.82, 0.72), (0.78, 0.76), (0.12, 0.78), (0, 0.78)], 'ashlar', CST * 0.95, 18)
    for y in (0.10, 0.34):
        g.lathe([(0.92, y), (0.95, y), (0.95, y + 0.06), (0.92, y + 0.06)], 'metal', FER, 18)
    for sx in (-1, 1):
        for sz in (-1, 1):
            B_(g, (sx * 0.62, 0.0, sz * 0.84), (sx * 0.46, 1.9, sz * 0.46), 0.10)
    H = G()
    P = [(0.50, 1.75), (0.14, 1.05)]
    for i in range(4):
        L = G()
        L.quad((-0.14, 1.05, 0.14), (0.14, 1.05, 0.14), (0.52, 1.80, 0.52), (-0.52, 1.80, 0.52), 'wood', BEA * 1.15)
        L.quad((-0.52, 1.80, 0.50), (0.52, 1.80, 0.50), (0.14, 1.05, 0.12), (-0.14, 1.05, 0.12), 'wood', BEA * 0.7)
        H.join(L, mv(0, 0, 0, ry=i * math.pi / 2))
    g.join(H)
    g.box(-0.48, 0.48, 1.55, 1.72, -0.48, 0.48, 'plaster', hx('d8c090'), skip='b')
    g.tube([(0, 0.76, 0), (0, 3.9, 0)], 0.07, 'wood', BEA, 8)
    return g

def gearm(seed=0):
    """big wooden wheel with cogs on an axle along x, middle at y=0"""
    g = G()
    W1 = swheel(0.95, 0.10, 8)
    g.join(W1, mv(0, 0, 0, ry=math.pi / 2))
    for i in range(22):
        a = 6.2832 * i / 22
        L = G()
        L.box(-0.05, 0.05, 0.93, 1.09, -0.045, 0.045, 'wood', BED, 0.0)
        g.join(L, mv(0, 0, 0, rx=a))
    g.tube([(-1.6, 0, 0), (1.1, 0, 0)], 0.10, 'wood', BEA, 8)
    return g

def winch(seed=0):
    """winch of the portcullis: drum with ropes between two trestles"""
    g = G()
    for s in (-1, 1):
        B_(g, (s * 0.95, 0, -0.45), (s * 0.95, 1.12, 0), 0.13)
        B_(g, (s * 0.95, 0, 0.45), (s * 0.95, 1.12, 0), 0.13)
        B_(g, (s * 0.95, 0.10, -0.5), (s * 0.95, 0.10, 0.5), 0.13)
        W1 = swheel(0.52, 0.06, 6)
        g.join(W1, mv(s * 1.12, 1.05, 0, ry=math.pi / 2))
    D = G()
    D.tube([(-0.95, 1.05, 0), (0.95, 1.05, 0)], 0.17, 'wood', BEA, 10)
    for i in range(13):
        x = -0.55 + i * 0.09
        D.tube([(x, 1.05 + 0.2 * math.cos(a), 0.2 * math.sin(a)) for a in np.linspace(0, 6.283, 9)], 0.035, 'cloth', ROPC, 4)
    g.join(D)
    for s in (-0.45, 0.4):
        g.tube([(s, 1.05, -0.2), (s, 0.0, -0.45)], 0.03, 'cloth', ROPC, 5)
    return g

def coalh(seed=0):
    """heap of coal"""
    g = G()
    r = rnd(seed)
    for i in range(26):
        a, q = (r.uniform(0, 6.28), math.sqrt(r.random()))
        x, z = (0.62 * q * math.cos(a), 0.45 * q * math.sin(a))
        s = r.uniform(0.09, 0.17)
        m = trimesh.creation.icosphere(subdivisions=0, radius=s)
        v = m.vertices * [1, 0.8, 1] + [x, 0.30 * (1 - q) + s * 0.4, z]
        g.add(v, m.vertices / s, m.vertices[:, [0, 2]] * 4, m.faces, 'rock', hx('2a2826'), k=0.5)
    return g

def oatb(seed=0):
    """manger with hay"""
    g = G()
    r = rnd(seed)
    for s in (-1, 1):
        g.quad((-1.1, 0.34, s * 0.12), (1.1, 0.34, s * 0.12), (1.1, 0.80, s * 0.34), (-1.1, 0.80, s * 0.34), 'wood', BEA, n=(0, -0.3, s)) if s > 0 else g.quad((1.1, 0.34, s * 0.12), (-1.1, 0.34, s * 0.12), (-1.1, 0.80, s * 0.34), (1.1, 0.80, s * 0.34), 'wood', BEA, n=(0, -0.3, s))
        for x in (-0.9, 0.9):
            B_(g, (x, 0, s * 0.30), (x, 0.86, s * -0.10), 0.09)
        g.box(*sorted((s * 1.1, s * 1.14)), 0.34, 0.80, -0.24, 0.24, 'wood', BEA)
    u = atl('straw')
    for i in range(5):
        x = -0.85 + i * 0.42
        g.quad((x - 0.35, 0.74, 0.32), (x + 0.35, 0.74, 0.32), (x + 0.35, 0.90, -0.30), (x - 0.35, 0.90, -0.30), 'atl', W, uv=u, n=(0, 1, 0.1), k=2.0)
    g.quad((-1.05, 0.70, 0.27), (1.05, 0.70, 0.27), (1.05, 0.70, -0.27), (-1.05, 0.70, -0.27), 'plain', hx('b89a5a'), n=(0, 1, 0))
    return g

def cabl(seed=0, L=3.0):
    """line of small flags"""
    return flags((-L / 2, 0, 0), (L / 2, 0, 0), 0.4, seed, ('8c2420', '2a5a70', 'e4d6b4', 'c9a24a'))
add('mills', lambda q, s: mills(s), [(0, 0, .80, .80, 0, .78), (0, 0, .42, .42, 1.1, 1.85)], 0)
add('winch', lambda q, s: winch(s), [(0, 0, 1.25, .46, 0, 1.25)], 1)
add('coalh', lambda q, s: coalh(s), [(0, 0, .60, .44, 0, .34)], 0)
add('oatb', lambda q, s: oatb(s), [(0, 0, 1.12, .32, 0, .84)], 1)
add('grasf', lambda q, s: cards('grass', 1.0, .62, 3, s, t=np.array([1.15, 1.05, .70])), [], 3)
add('flowf', lambda q, s: cards('flow', .95, .66, 3, s), [], 3)
add('fernf', lambda q, s: tuftf(s), [], 3)

def tuftf(seed=0):
    """dry fern"""
    g = G()
    r = rnd(seed)
    u = atl('fern')
    for i in range(7):
        a = i * 0.9 + r.random() * 0.4
        L = 0.75 + 0.25 * r.random()
        h = np.array([math.cos(a), 0, math.sin(a)])
        n = np.array([-math.sin(a), 0, math.cos(a)]) * 0.17
        P = [np.zeros(3), h * L * 0.5 + [0, 0.42 * L, 0], h * L + [0, 0.30 * L, 0]]
        for j in range(2):
            A, B = P[j], P[j + 1]
            f0, f1 = (j / 2, (j + 1) / 2)
            U = np.array([u[0] * (1 - f0) + u[1] * f0, u[0] * (1 - f1) + u[1] * f1, u[3] * (1 - f1) + u[2] * f1, u[3] * (1 - f0) + u[2] * f0])
            q = [A - n, B - n, B + n, A + n]
            g.add(q, np.tile((h[0] * 0.2, 0.95, h[2] * 0.2), (4, 1)), U, [(0, 1, 2), (0, 2, 3), (0, 2, 1), (0, 3, 2)], 'atl', W * (0.85 + 0.3 * r.random()), k=2.0)
    return g
place.GRP.update({
    'caskG': lambda M, x, z, a, y, r: M.prop('caskr', x, z, a, y=y, seed=I(r, 3)),
    'cask1G': lambda M, x, z, a, y, r: M.prop('cask1', x, z, a + 90 * I(r, 2), y=y, seed=I(r, 3)),
    'wrackG': lambda M, x, z, a, y, r: _p(M, 'wrack', x, z, a, y, 0, -0.17, seed=I(r, 4)),
    'potsfG': lambda M, x, z, a, y, r: M.prop('potsf', x, z, a + 180, y=y, seed=I(r, 4)),
    'baskfG': lambda M, x, z, a, y, r: (M.prop('baskf', x, z, a, y=y, seed=I(r, 6))),
    'cofG': lambda M, x, z, a, y, r: M.prop('coffer', x, z, a, y=y, seed=I(r, 3)),
    'cofOG': lambda M, x, z, a, y, r: M.prop('cofferO', x, z, a, y=y, seed=I(r, 3)),
    'bedfG': lambda M, x, z, a, y, r: M.prop('bedf', x, z, a, y=y, seed=I(r, 3)),
    'wardrG': lambda M, x, z, a, y, r: M.prop('wardr', x, z, a, y=y, seed=I(r, 2)),
    'booksG': lambda M, x, z, a, y, r: M.prop('books', x, z, a, y=y, seed=I(r, 4)),
    'desfG': lambda M, x, z, a, y, r: (M.prop('desf', x, z, a, y=y, seed=I(r, 3)), _p(M, 'chairf', x, z, a, y, 0, 0.62, 180, seed=I(r, 2))),
    'armoG': lambda M, x, z, a, y, r: M.prop('armor', x, z, a, y=y, seed=I(r, 3)),
    'sackwG': lambda M, x, z, a, y, r: (_p(M, 'sackw', x, z, a, y, -0.30, 0, 20, seed=I(r, 5)), _p(M, 'sackw', x, z, a, y, 0.30, 0.02, -30, seed=I(r, 5))),
    'crateG': lambda M, x, z, a, y, r: M.prop('crate', x, z, a + float(r.uniform(-6, 6)), y=y, seed=I(r, 3)),
    'crate2G': lambda M, x, z, a, y, r: M.prop('crate2', x, z, a + float(r.uniform(-4, 4)), y=y, seed=I(r, 3)),
    'wbarG': lambda M, x, z, a, y, r: (_p(M, 'wbarrel', x, z, a, y, -0.33, 0), _p(M, 'wbarrel', x, z, a, y, 0.34, 0.02, 40)),
    'applG': lambda M, x, z, a, y, r: (_p(M, 'applb', x, z, a, y, -0.30, 0, seed=I(r, 12)), _p(M, 'applb', x, z, a, y, 0.31, 0, seed=I(r, 12))),
    'chairG': lambda M, x, z, a, y, r: M.prop('chairf', x, z, a, y=y, seed=I(r, 2)),
    'candG': lambda M, x, z, a, y, r: M.prop('candst', x, z, a, y=y, seed=I(r, 3)),
})
CEL = [('caskG', 1.22, 0.46), ('crate2G', 0.86, 0.86), ('wbarG', 0.72, 0.36), ('potsfG', 0.62, 0.56), ('crateG', 0.70, 0.70), ('sackwG', 0.62, 0.34), ('baskfG', 0.30, 0.28), ('cask1G', 0.42, 0.46)]
STO = [('crate2G', 0.86, 0.86), ('sackwG', 0.62, 0.34), ('wbarG', 0.72, 0.36), ('crateG', 0.70, 0.70), ('applG', 0.62, 0.30), ('baskfG', 0.30, 0.28), ('cask1G', 0.42, 0.46), ('potsfG', 0.62, 0.56)]
BEDR = [('bedfG', 0.86, 1.12), ('wardrG', 0.66, 0.32), ('cofG', 0.60, 0.36), ('desfG', 0.90, 0.50), ('candG', 0.2, 0.2), ('chairG', 0.3, 0.3), ('baskfG', 0.30, 0.28)]
ARMS = [('wrackG', 1.06, 0.24), ('armoG', 0.36, 0.32), ('crateG', 0.70, 0.70), ('wrackG', 1.06, 0.24), ('cofG', 0.60, 0.36), ('wbarG', 0.72, 0.36)]
GRD = [('wrackG', 1.06, 0.24), ('crateG', 0.70, 0.70), ('chairG', 0.3, 0.3), ('cofG', 0.60, 0.36), ('sackwG', 0.62, 0.34), ('baskfG', 0.30, 0.28)]
HALLF = [('armoG', 0.36, 0.32), ('candG', 0.2, 0.2), ('cofG', 0.60, 0.36), ('wrackG', 1.06, 0.24), ('chairG', 0.3, 0.3)]

def roofs(M):
    import map5 as m
    for i, q in enumerate(m.HOUSES):
        b = q.get('big', 0)
        w, d, h = (q['w'], q['d'], q['h'])
        M.put(('big', 'roof', i, w, d, h, q['s'], q.get('chim', 1), q.get('dorm', 0), q.get('gab', 3), str(q['t'])), lambda q=q, b=b: house(q['w'], q['d'], q['h'], q['s'], hx(q['t']) if isinstance(q['t'], str) else q['t'], 0.55 if not b else 0.45, 0.45, q.get('chim', 1), q.get('dorm', 0), q.get('gab', 3)), mv(q['x'], q['y'], q['z'], ry=R_(q['ry'])))
        n = 3
        for j in range(n):
            y0, y1 = (h * j / n, h * (j + 1) / n)
            e = d / 2 * (1 - (j + 0.62) / n)
            a, c = (w / 2, e) if q['ry'] == 0 else (e, w / 2)
            M.col.append(dict(x=q['x'], z=q['z'], hx=a, hz=c, a=0.0, y0=q['y'] + y0 + (0.25 if j == 0 else 0), y1=q['y'] + y1, m=0, f=2))
        if q.get('truss') or q['s'] == 11:
            W_, L_ = (20.0, 28.0) if q.get('truss') else (10.6, 20.8)
            M.put(('big', 'ceil', i, W_, L_, h), lambda W_=W_, L_=L_, h=h: ceilw(W_, L_, h * 0.9, 1), mv(q['x'], q['y'] - 0.06, q['z'] - (1.0 if q.get('truss') else -0.4)))
            n = 6 if q.get('truss') else 5
            for j in range(n):
                z = (-29 + 28.0 * (j + 0.5) / n) if q.get('truss') else (-46 + 20.8 * (j + 0.5) / n)
                M.put(('truss', W_, h), lambda W_=W_, h=h: truss(W_, h * 0.9 - 0.1, 0, 2.4 if W_ > 15 else 1.9, 1, 0.38 if W_ > 15 else 0.30), mv(q['x'], q['y'] - 0.06, z))

def windows(M):
    import map5 as m
    for i, (x, y, z, a, w, h, c) in enumerate(M.wfr):
        M.put(('framW', w, h, i % 3, c), lambda w=w, h=h, i=i, c=c: framW(w, h, i % 3, hx(c) if c else None), mv(x, y, z, ry=a))
    for x0, z0, x1, z1, y, h, ar, k, lit, gl in m.GLZ:
        if not gl:
            continue
        a = (x1 - x0) if (x1 - x0) > (z1 - z0) - 1e-6 and (z1 - z0) < 2.2 and not (x1 - x0 < 1.45 and z1 - z0 > 1.45) else None
        # the narrow side of the opening is the wall: windows are never wider than 1.8 m, walls 1 to 3 m
        ex = m.arch_ax((x0, z0, x1, z1), y, h, M)
        w = (x1 - x0) if ex == 'z' else (z1 - z0)
        w = round(w, 3)
        xc, zc = ((x0 + x1) / 2, (z0 + z1) / 2)
        if ex == 'z' and z1 - z0 > 2:
            zc = z0 + 0.5
        A = mv(xc, y, zc, ry=0 if ex == 'z' else math.pi / 2)
        if gl == 1:
            M.put(('glaz', w, h, ar, k, lit), lambda w=w: glaz(w, h, ar, k, 0, lit), A)
        else:
            M.put(('wbars', w, h), lambda w=w: wbars(w, h), A)
        t = 0.05
        M.col.append(dict(x=xc, z=zc, hx=w / 2 if ex == 'z' else t, hz=t if ex == 'z' else w / 2, a=0.0, y0=y, y1=y + h, m=1, f=3 if gl == 1 else 1))

def props(M):
    import map5 as m5
    P = M.prop
    put = M.put
    E = M.edge
    T_ = lambda x, y, z, s, p=2.8: M.lamp(x, y, z, s, kind='torch', p=p)
    LW = lambda x, y, z, s, p=2.4: M.lamp(x, y, z, s, kind='lantw', p=p)
    LF = lambda x, y, z, p=2.6: M.lamp(x, y, z, None, kind='lantf', p=p)
    CH = lambda x, y, z, p=4.0: M.lamp(x, y, z, None, kind='wheel', p=p)
    CS = lambda x, y, z, p=3.0: M.lamp(x, y, z, None, kind='wheelS', p=p)
    r = np.random.default_rng(5)
    _mp.land(M)
    roofs(M)
    windows(M)
    # ------------------------------------------------------------ limits
    E(-55.6, 8, -55.4, 40, 1.0, 14.0)
    E(-57, 8, -55.2, 8.2, 1.0, 14.0)
    E(-22, 59.4, 22, 59.6, 0.0, 14.0)
    E(-53.2, 58.0, -22, 58.2, 2.4, 14.0)
    E(22, 58.0, 51.2, 58.2, 2.4, 14.0)
    E(-53.2, 46, -53.0, 58, 2.4, 14.0)
    E(51.0, 46, 51.2, 58, 2.4, 14.0)
    E(-56, 45.6, 53.4, 45.8, 4.8 + 1.6, 14.0)
    E(-56, 40, -55.8, 46, 4.8, 14.0)
    E(53.2, 40, 53.4, 46, 4.8, 14.0)
    E(53.4, 8, 53.6, 40, 4.0, 14.0)
    E(-52.2, -24, -52.0, 2, 2.6, 14.0)
    E(-52.2, -46, -52.0, -26, 3.0, 14.0)
    E(-52.2, -58, -52.0, -48, 3.0, 14.0)
    E(-52, -58.2, 52, -58.0, 5.0, 14.0)
    E(52.0, -58, 52.2, -47, 4.0, 14.0)
    for q in ((-52, 2, -51.4, 8), (42.6, 2, 44, 8), (-51.4, 7.6, 42.6, 7.8)):
        E(*q, 7.6, 14.0)
    E(-20.4, -24.2, -16, -24.0, 6.0, 14.0)
    # ------------------------------------------------------------ wall walks
    for a, b in ((-54.2, -33.4), (-26.6, -20.6), (-14.4, -10.8), (10.8, 26.6), (33.4, 53.4)):
        run(M, a, 46, b, 46, 4.8, 'c')
    run(M, -20.6, 44.8, -14.4, 44.8, 4.8, 'w')
    run(M, -14.4, 43.2, -20.6, 43.2, 4.8, 'w')
    for a, b in ((-43.4, -56), (-26.6, -20.6), (-14.4, -8.6), (8.6, 26.6), (43.4, 53.4)):
        a, b = max(a, b), min(a, b)
        run(M, a, 40, b, 40, 4.8, 'w') if not (a > 28 and b < 31 and 0) else None
    run(M, 53.4, 46, 53.4, 40, 4.8, 'c')
    run(M, -20.6, 40.0, -20.6, 43.2, 4.8, 'w')
    run(M, -20.6, 44.8, -20.6, 45.5, 4.8, 'l')
    run(M, -14.4, 43.2, -14.4, 40.0, 4.8, 'w')
    run(M, -14.4, 45.5, -14.4, 44.8, 4.8, 'l')
    run(M, -52, -20.4, -52, -4.0, 2.5, 'c')
    for a, b in ((-51.4, 0.2), (13.8, 42.6)):
        run(M, a, 8, b, 8, 6.0, 'c')
    for a, b in ((0.2, -13.6), (-20.4, -34.4), (-43.6, -51.4), (22, 13.8)):
        run(M, a, 2, b, 2, 6.0, 'w')
    run(M, -20.4, 2, -20.4, -24, 6.0, 'l')
    run(M, -16, -24, -16, -18.1, 6.0, 'w')
    run(M, -16, -16.1, -16, 2, 6.0, 'w')
    # donjon bridges
    for z, a in ((-18.1, 1), (-16.1, -1)):
        run(M, *((-16, z, 2, z) if a < 0 else (2, z, -16, z)), 6.0, 'w')
    for z, a in ((-22.8, 1), (-20.8, -1)):
        run(M, *((15, z, 22, z) if a < 0 else (22, z, 15, z)), 6.0, 'w')
    for x in (-11.5, -7.0, -2.5):
        for s in (-1, 1):
            put(('brg', s), lambda: G().join(brg_()), mv(x, 6.0, -17.1, ry=0 if s > 0 else math.pi))
    # stairs to the walls: rails on the open side
    # ------------------------------------------------------------ round towers
    for q in _mp.TOWERS:
        rtw(M, *q[:7], **q[7])
    for x, z, s in ((2.2, -25.8, 0), (14.8, -25.8, 1), (2.2, -10.2, 2), (14.8, -10.2, 3)):
        big(M, 'dtur%d' % s, lambda s=s: turr(s), x, z, 0, 10.4)
    # ------------------------------------------------------------ camp of the besiegers
    P('treb', 15.6, 51.4, 60, y=0, seed=0)
    pm(M, [('tentR', -14.8, 54.4, 120, 0), ('tentR', 3.0, 57.2, 180, 1), ('tentRs', -7.6, 57.4, 170, 2), ('tentRs', 17.6, 57.2, -150, 1), ('wagonc', -19.4, 47.6, 4, 0), ('wagonc', 9.6, 57.6, 88, 1), ('cartf', 6.6, 49.0, 30, 1), ('mantl', -4.6, 48.2, 10, 0), ('mantl', 4.4, 47.0 + 2.4, -14, 1), ('mantl', -12.4, 48.4, -8, 0), ('cfireK', -3.0, 53.4, 0, 0), ('noticeb', 7.4, 54.2, 200, 0), ('wrack', -10.6, 52.0, 60, 1), ('wrack', 12.6, 55.0, -100, 2),
           ('crate2', -20.8, 50.4, 8, 0), ('crate', -20.9, 52.0, -5, 1), ('crateS', -19.5, 51.4, 30), ('wbarrel', 0.4, 47.6), ('wbarrel', 1.1, 47.9), ('sackw', -5.2, 54.8, 20, 1), ('sackw', -5.7, 54.2, 70, 2), ('sackw', -5.2, 54.8, 50, 3, 0.42), ('logsK', -0.6, 55.0, 14, 0), ('hay', 20.6, 54.0, 90, 0), ('barrel', 20.9, 55.6) if 0 else ('wbarrel', 20.9, 55.6), ('chev', -17.4, 50.6, 70, 1), ('grinds', 14.6, 47.6, 30, 0), ('flagp', -12.2, 57.4, 0, 0), ('flagp', 6.0, 58.2, 0, 0), ('ballsC', 13.0, 48.8), ('basf', -1.4, 49.0, 0, 0), ('basf', 20.6, 52.2, 0, 1)], y=0)
    n = 15
    for i in range(n):
        x = -22 + 44.0 * (i + 0.5) / n
        put(('palisL', i % 4), lambda i=i: palis(44.0 / n, 2.7, i % 4), mv(x, 0, 60.1))
    M.col.append(dict(x=0, z=60.1, hx=22, hz=0.17, a=0.0, y0=0, y1=2.7, m=1, f=3))
    pm(M, [('auttB', -18.0, 58.4 - 1.2, 0, 0), ('autt', 21.0, 58.6, 0, 1)], y=0)
    # orchard
    for i, (x, z) in enumerate(((-50.4, 55.4), (-45.4, 54.6), (-40.0, 55.6), (-34.6, 54.8), (-29.2, 55.4), (-48.2, 49.8), (-42.4, 50.6), (-36.6, 49.4), (-32.4, 50.4), (-27.4, 48.6))):
        P(('autt', 'birch', 'autt', 'auttS', 'autt', 'autt', 'auttS', 'autt', 'birch', 'autt')[i], x, z, i * 47 % 360, seed=i % 6, y=0)
    pm(M, [('hayrk', -51.0, 47.6, 0, 0), ('scarec', -38.4, 52.8, 20, 0), ('applb', -44.0, 52.9, 0, 0), ('applb', -43.4, 53.3, 0, 1), ('applb', -30.6, 53.0, 0, 5), ('ladderK', -45.0, 54.9, 0, 0), ('cartf', -33.8, 47.4, 80, 0), ('beeh', -52.1, 51.2, 90, 0), ('beeh', -52.1, 53.4, 90, 1), ('fenw', -39.4, 47.2, 10, 0), ('fenw', -42.4, 47.7, 10, 1), ('fenw', -29.0, 51.6, -20, 2), ('pumpk', -47.0, 47.4, 0, 1), ('pumpk', -30.4, 57.2, 0, 2), ('crate', -25.6, 51.2, 4, 1), ('crate2', -26.0, 46.0 + 1.0, 0, 2), ('bushF', -51.4, 57.2, 0, 1), ('bushF', -36.8, 57.0, 0, 0), ('woodst', -41.8, 57.5, 180, 0)], y=0)
    # paddock
    pm(M, [('hayrk', 48.4, 55.6, 0, 1), ('hayrk', 33.4, 55.8, 0, 0), ('fenr', 32.0, 50.6, 0, 0), ('fenr', 35.1, 50.6, 0, 1), ('fenr', 38.2, 50.6, 0, 2), ('fenr', 39.75, 52.2, 90, 0), ('fenr', 39.75, 55.3, 90, 1), ('oatb', 36.4, 56.9, 180, 0), ('oatb', 44.2, 57.3, 180, 0), ('wagonc', 44.6, 49.4, 24, 0), ('tentRs', 28.0, 56.4, 180, 0), ('cartf', 37.4, 48.0, -100, 1), ('crate2', 49.6, 47.4, 6, 1), ('crate', 48.0, 47.2, -8, 2), ('wbarrel', 46.4, 47.0), ('sheaf', 30.8, 47.4, 0, 0), ('sheaf', 31.8, 47.6, 0, 1), ('sheaf', 31.2, 48.3, 0, 2), ('hay', 41.6, 56.8, 0, 0), ('hay', 43.0, 47.4, 90, 1), ('trough5', 34.2, 53.2, 0), ('autt', 26.2, 52.4, 0, 3), ('auttB', 47.4, 52.8, 0, 2), ('birch', 41.4, 53.6, 0, 1), ('bushF', 50.2, 57.2, 0, 2), ('chev', 26.6, 55.0, 90, 0)], y=0)
    # ------------------------------------------------------------ breach and rooms in the wall
    big(M, 'brchA', lambda: rubbr(0), -17.5, 43.0, 0, 0.0)
    pm(M, [('rubble', -19.6, 38.9, 30, 1), ('rubble', -15.0, 47.0, 80, 2), ('rubble', -20.0, 47.2, 0, 3)], y=0)
    for s in (-1, 1):
        x = s * 30.0
        pm(M, [('crate', x + 1.6 * s, 44.9, 6, 0), ('sackw', x - 1.8 * s, 41.1, 30, 1), ('wbarrel', x - 1.9 * s, 45.4)], y=0)
        pm(M, [('wrack', x, 45.2 - 4.45, 0, 0) if s > 0 else ('wrack', x, 45.2 - 4.45, 0, 1), ('ballsC', x + 1.9 * s, 41.0), ('crateS', x + 1.7 * s, 45.3, 20)], y=4.8)
        T_(x - 2.4 * s, 1.75, 43.2, 'e' if s > 0 else 'w', 2.8)
        LF(x, 8.2, 43.2, 2.6)
    P('winch', 0.0, 44.4, 0, y=4.8)
    pm(M, [('wrack', -5.6, 40.17, 0, 2), ('crate', 6.4, 41.0, 5, 1), ('cofferO', -6.7, 44.6, 90, 1), ('ballsC', 5.6, 45.2), ('ballsC', 4.8, 45.4), ('tabr', 4.6, 42.4, 0, 1)], y=4.8)
    CS(-3.6, 8.8, 43.0)
    CS(3.8, 8.8, 43.0)
    for z, a in ((45.2, 0),):
        big(M, 'portA', lambda: portc(5.2, 4.3), 0.0, z, 0, 2.62)
    T_(-2.6, 2.2, 42.8, 'e', 3.0)
    T_(2.6, 2.2, 41.2, 'w', 3.0)
    for x, s in ((-6.6, 0), (6.6, 1)):
        big(M, 'gban%d' % s, lambda s=s: banw(1.3, 3.2, 'ban0', s), x - (0.7 if s else -0.7), 47.4 + 0.12, 0, 8.6)
    # wall walk
    pm(M, [('cannI', -47.0, 44.5, 180, 0), ('cannI', -38.2, 44.5, 180, 1), ('cannI', 40.6, 44.5, 180, 0), ('cannI', 18.4, 44.5, 180, 1), ('ballsC', -45.4, 44.9), ('ballsC', -36.6, 44.8), ('ballsC', 42.2, 44.9), ('ballsC', 20.0, 44.8), ('crateS', -50.8, 41.1, 20), ('wbarrel', -51.6, 41.0), ('basf', -41.4, 45.0, 0, 0), ('basf', 14.2, 45.0, 0, 1), ('basf', 47.0, 45.0, 0, 0), ('crate', 49.6, 44.6, 4, 2), ('crateS', 12.0, 40.9, 10), ('basf', -11.6, 45.0, 0, 1), ('crate', 23.2, 41.1, 0, 1)], y=4.8)
    pm(M, [('cann', -30.6, 6.2, 180, 0), ('ballsC', -28.8, 6.8), ('basf', -46.4, 7.0, 0, 0), ('crateS', -36.0, 7.0, 20), ('cannI', -9.4, 6.6, 180, 1), ('ballsC', -7.8, 6.9), ('basf', -14.8, 7.0, 0, 1), ('basf', 18.4, 7.0, 0, 0), ('cannI', 27.6, 6.6, 180, 0), ('ballsC', 29.2, 6.9), ('crate', 36.6, 6.6, 6, 0), ('wbarrel', 38.0, 6.8), ('basf', 34.0, 7.0, 0, 1)], y=6.0)
    pm(M, [('crate', -18.2, -22.6, 8, 1), ('basf', -19.6, -13.0, 0, 0), ('wbarrel', -19.6, -3.0)], y=6.0)
    # ------------------------------------------------------------ market
    P('wellr', -3.0, 28.6, 20, y=0)
    P('auttB', 5.6, 24.8, 0, y=0, seed=0)
    big(M, 'ring5', lambda: ringb(1.5), 5.6, 24.8, 0, 0.0)
    M.col.append(dict(x=5.6, z=24.8, hx=1.35, hz=1.35, a=0.4, y0=0, y1=0.5, m=0, f=3))
    pm(M, [('stallK', -8.6, 22.2, 90, 0), ('stallK', -8.8, 34.4, 90 - 6, 1), ('stallK', 3.0, 33.4, 180, 2), ('stallK', 7.0, 32.4, 176, 3), ('stallK', -1.6, 20.6, 0, 1), ('noticeb', -6.6, 25.4, 60, 1), ('stocks', 0.2, 24.4, 30, 0), ('stallK', 4.4, 20.6, 0, 3), ('cartf', 9.6, 20.4, 24, 0), ('stallK', 17.2, 20.8, 6, 2), ('cartf', -4.6, 32.0, 100, 1), ('applb', -7.0, 23.9, 0, 0), ('applb', -6.4, 23.6, 0, 5), ('applb', -7.2, 32.9, 0, 9), ('pumpk', 0.9, 33.2, 0, 0), ('pumpk', 5.1, 32.6, 0, 3), ('baskf', -10.9, 24.4, 0, 2), ('baskf', 9.4, 32.8, 0, 3), ('crate', 10.7, 25.0, 6, 1), ('crate2', 10.5, 23.2, -4, 0), ('wbarrel', 11.2, 27.0), ('wbarrel', -11.2, 28.6), ('wbarrel', -11.3, 29.4), ('crateS', -10.8, 20.0, 20), ('crate2', 0.8, 15.6, 6, 2), ('crate', 0.6, 17.1, -10, 0), ('lantp', -10.8, 26.4, 90, 0), ('lantp', 10.9, 21.4, -90, 1), ('lantp', 2.0, 29.4, 0, 0), ('sackw', 9.9, 34.8, 0, 2), ('sackw', 10.4, 34.4, 60, 1), ('pots5', 8.7, 35.0, 180, 1)], y=0)
    for a, b, h0, h1, s in (((-12.2, 27.0), (3.2, 25.6), 7.0, 5.0, 0), ((8.0, 25.2), (11.9, 28.0), 5.2, 5.8, 1), ((-11.9, 34.4), (6.0, 40.0), 6.8, 6.2, 2), ((-12.0, 35.6), (-8.0, 40), 7.2, 4.9, 3)):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        M.world(('uniq', 'flg', s), lambda a=a, b=b, h0=h0, h1=h1, s=s: flags((a[0], h0, a[1]), (b[0], h1, b[1]), 0.8, s, ('8c2420', '2a5a70', 'e4d6b4', 'c9a24a')))
    # ------------------------------------------------------------ tavern
    P('barc', -26.9, 30.4, 90, y=0, seed=0)
    pm(M, [('caskr', -28.0, 30.4 - 0.4, 90, 0), ('tabf', -17.0, 29.6, 0, 0), ('tabf', -16.6, 33.5, 4, 1), ('tabr', -22.9, 33.4, 0, 1), ('tabr', -23.6, 29.6, 40, 2), ('postw', -20.7, 31.5, 0, 0), ('postw', -25.2, 31.5, 0, 1), ('postw', -16.2, 31.5, 0, 2), ('heartf', -14.9, 27.8, 0, 0), ('cask1', -25.9, 34.6, 0, 1), ('baskf', -28.1, 32.0, 0, 1)], y=0)
    CH(-23.0, 4.0, 31.5, 4.4)
    CH(-17.0, 4.0, 31.5, 4.4)
    for x, z, a, s in ((-24.6, 27.8, 0, 0), (-22.9 + 6.9, 35.2, 180, 1), (-24.4, 35.2, 180, 2)):
        big(M, 'tro%d' % s, lambda s=s: trophy(s, s), x, z, a, 2.75)
    pm(M, [('caul', -31.8, 20.4, 0, 0), ('tabf5', -29.8, 22.9, 90, 2), ('potsf', -26.5, 19.6, -60, 1), ('shelf', -26.1, 24.4, -90, 0), ('baskf', -33.6, 25.4, 0, 0), ('baskf', -33.0, 25.7, 0, 3), ('sackw', -26.5, 21.4, 0, 1), ('wbarrel', -33.7, 19.3)], y=0)
    big(M, 'hams0', lambda: hams(2.0, 0), -28.4, 19.15, 0, 2.9)
    big(M, 'hams1', lambda: hams(2.0, 1), -31.0, 25.9, 180, 2.9)
    LF(-30.0, 4.0, 22.6, 3.0)
    T_(-29.4, 2.0, 30.4, 'w', 2.8)
    LF(-31.6, 7.7, 31.0, 2.8)
    pm(M, [('cofferO', -29.9, 28.6, -90, 0), ('sackw', -30.0, 34.7, 20, 3)], y=0)
    fr(M, BEDR, [(-20.0, 31.0, 4.4)], seed=4, dens=0.62, lampd=1000.0)
    fr(M, BEDR, [(-30.0, 22.0, 4.4)], seed=9, dens=0.6, lampd=1000.0)
    P('screenK', -20.6, 33.4, 0, y=4.4)
    for x, z, a, s in ((-23.6, 31.0, 90, 0), (-16.0, 31.4, 90, 1), (-30.0, 22.4, 0, 2)):
        big(M, 'carp%d' % s, lambda s=s: carp(2.0, 3.4, s), x, z, a, 4.4)
    LF(-24.4, 7.7, 31.5, 3.0)
    LF(-16.6, 7.7, 31.5, 3.0)
    LF(-30.0, 7.7, 22.4, 3.0)
    # cellar
    fr(M, CEL, [(-20.0, 29.0, -2.5)], seed=3, dens=0.72, lampd=1000.0)
    P('tabr', -21.4, 31.2, 0, y=-2.5, seed=3)
    P('crate2', -16.6, 26.6, 20, y=-2.5, seed=1)
    for x, z, s in ((-24.1, 29.1, 's'), (-17.7, 28.2, 'n'), (-28.0, 31.0, 'e'), (-13.2, 27.2, 'w'), (-19.4, 18.4, 'e')):
        T_(x, -1.0, z, s, 2.6)
    # beer garden
    pm(M, [('tabfB', -21.0, 21.4, 90, 3), ('tabfB', -16.6, 21.6, 90, 4), ('hedgf', -13.0, 18.6, 0, 0), ('hedgf', -15.0, 18.6, 0, 1), ('hedgf', -17.0, 18.6, 0, 2), ('auttS', -13.4, 21.4, 0, 0), ('lantp', -18.8, 19.4, 0, 0), ('lantp', -13.0, 24.0 - 0.2, 180, 1), ('cask1', -20.9, 26.2, 90, 0), ('caskr', -23.4, 25.9, 0, 1) if 0 else ('wbarrel', -21.0, 25.4), ('bushF', -12.7, 20.0, 0, 1)], y=0)
    # yard with the stable
    P('stab5', -39.8, 34.1, 180, y=0)
    pm(M, [('oatb', -41.6, 35.3, 180, 0), ('hay', -38.0, 34.8, 0, 0), ('hay', -36.4, 35.0, 90, 1), ('wagonc', -40.6, 22.4, 84, 1), ('woodst', -35.75, 26.0, -90, 0), ('wbarrel', -35.6, 20.2), ('wbarrel', -35.7, 19.4), ('crate2', -42.3, 26.2, 5, 1), ('crate', -42.5, 24.8, -8, 2), ('cartf', -37.4, 29.2, 40, 0), ('pumpk', -36.0, 24.0, 0, 0), ('sheaf', -42.6, 32.8 - 5, 0, 1), ('chopK', -37.0, 26.6, 0, 0), ('auttS', -42.4, 19.2, 0, 2), ('lantp', -38.8, 19.0, 0, 0)], y=0)
    # ------------------------------------------------------------ smithy, armoury
    P('forge', 21.4, 26.8, 0, y=0)
    pm(M, [('bellow', 19.3, 27.5, 180, 0) if 0 else ('bellow', 19.0, 27.6, 180, 0), ('anvil', 20.4, 30.2, 20, 0), ('anvil', 16.8, 29.4, -30, 1), ('grinds', 14.0, 34.2, 0, 0), ('coalh', 22.5, 29.4, 90, 0), ('workbK', 17.0, 34.75, 180, 0), ('wrack', 22.98, 34.0 - 0.2, -90, 0), ('wbarrel', 22.6, 32.8 - 0.4), ('crate', 14.2, 31.0, 6, 1), ('postw6', 18.0, 31.0, 0, 0)], y=0)
    CS(15.6, 6.1, 30.4, 3.4)
    CS(20.4, 6.1, 31.6, 3.4)
    T_(12.8, 2.1, 34.6, 'e', 2.4)
    pm(M, [('wrack', 29.8, 27.8 + 0.02, 0, 1), ('wrack', 34.18, 34.2, -90, 2) if 0 else ('armor', 33.7, 34.6, -140, 0), ('armor', 33.7, 28.4, -60, 1), ('wrack', 29.4, 35.18, 180, 3), ('crate2', 26.0, 34.2, 4, 0), ('tabr', 29.2, 31.6, 0, 1), ('crate', 25.7, 28.7, -6, 1), ('wbarrel', 27.6, 34.7)], y=0)
    CS(29.4, 4.0, 31.6, 3.4)
    for x, z, a, s in ((27.0 + 5.6, 35.2, 180, 0), (24.8, 28.9 + 4.6, 90, 1), (32.0, 27.8, 0, 2)):
        big(M, 'shw%d' % s, lambda s=s: shieldw(0.66, s), x, z, a, 2.1)
    fr(M, ARMS + BEDR[:3], [(29.5, 31.5, 4.4)], seed=6, dens=0.6, lampd=1000.0)
    LF(27.4, 7.7, 31.4, 3.0)
    LF(32.0, 7.7, 31.4, 3.0)
    big(M, 'carp1', lambda: carp(2.0, 3.4, 1), 29.4, 31.6, 90, 4.4)
    pm(M, [('crate', 25.6, 19.6, 5, 2), ('sackw', 30.9, 19.5, 40, 2), ('cofferO', 25.4, 25.6 - 0.2, 90, 2), ('wbarrel', 30.8, 25.0 + 1.3)], y=0)
    T_(24.8, 2.0, 24.6, 'e', 2.8)
    LF(29.0, 7.7, 21.6, 2.8)
    pm(M, [('cofferO', 25.5, 26.4, 90, 0), ('crateS', 28.9, 25.3, 10)], y=4.4)
    run(M, 29.6, 24.6, 24.8, 24.6, 4.4, 'w')
    run(M, 32.0, 25.4, 29.6, 25.4, 4.4, 'w')
    run(M, 29.6, 25.4, 29.6, 24.6, 4.4, 'w')
    run(M, 32.0, 26.96, 32.0, 25.4, 4.4, 'w')
    # corner yard of the smith, yard behind the armoury
    pm(M, [('woodst', 23.5, 24.6, -90, 1), ('cartf', 20.6, 20.4, 30, 1), ('crate2', 14.2, 19.6, 6, 1), ('wbarrel', 23.2, 19.4), ('wbarrel', 23.3, 20.2), ('crate', 15.9, 19.2, -6, 0), ('auttS', 13.4, 24.2, 0, 1) if 0 else ('bushF', 13.2, 24.8, 0, 0), ('mantl', 18.0, 23.4, 20, 0), ('lantp', 22.8, 18.6, 0, 1)], y=0)
    pm(M, [('hayrk', 41.6, 20.4, 0, 0), ('crate2', 36.2, 20.0, 4, 2), ('crate', 36.4, 21.8, -8, 0), ('cartf', 39.6, 28.6, -70, 0), ('woodst', 35.75, 26.4, 90, 2), ('chopK', 37.4, 26.0, 0, 1), ('wbarrel', 42.5, 25.4), ('wbarrel', 42.6, 26.2), ('auttS', 42.0, 30.0, 0, 3), ('pumpk', 36.0, 34.6, 0, 1), ('sheaf', 42.6, 23.2, 0, 0), ('tabr', 38.4, 33.2, 0, 2), ('lantp', 38.0, 19.0, 0, 0), ('wellr', 38.8, 23.6, 0, 1)], y=0)
    # ------------------------------------------------------------ lanes
    pm(M, [('wbarrel', -10.4, 38.9), ('wbarrel', -11.1, 38.6), ('crate2', -24.0, 38.6, 4, 0), ('crate', -25.6, 38.8, -6, 1), ('cartf', -32.0, 37.6, 95, 1) if 0 else ('hay', -27.8, 36.9, 0, 1), ('sackw', -12.8, 37.0, 0, 1), ('crate2', 17.0, 38.8, -4, 1), ('crate', 18.5, 39.1, 8, 2), ('wbarrel', 23.6, 36.9), ('wbarrel', 24.4, 36.8), ('woodst', 10.6, 39.4, 180, 2) if 0 else ('crateS', 15.8, 36.7, 14), ('lantp', -14.2, 39.6, 180, 0), ('lantp', 14.0, 39.6, 180, 1), ('bushF', -9.6, 39.2, 0, 1) if 0 else ('baskf', -17.0, 36.6, 0, 1), ('wagonc', -6.5, 37.2, 84, 2)], y=0)
    pm(M, [('crate2', -31.0, 15.6, 6, 2), ('crate', -32.6, 15.4, -8, 1), ('wbarrel', -23.4, 15.4) if 0 else ('wbarrel', -22.8, 17.2), ('cartf', -12.6, 16.2, 84, 0), ('hay', -8.4, 15.3, 0, 1), ('crate2', 13.4, 15.6, -4, 0), ('crate', 15.0, 15.4, 10, 2), ('crateS', 13.6, 17.0, 0), ('wbarrel', 24.6, 15.4), ('wbarrel', 25.3, 15.7), ('cartf', 31.4, 16.0, 98, 1), ('lantp', -26.0 + 2.4, 17.4, 180, 0), ('lantp', 20.4, 17.6, 180, 1), ('pots5', 34.4, 17.2, 0, 1), ('bushF', -34.6, 14.9, 0, 0) if 0 else ('baskf', -36.4, 16.8, 0, 2)], y=0)
    M.put(('cbrid',), lambda: cbrid(), mv(7.0, 0, 11.8, ry=math.pi / 2))
    for x in (4.52, 9.48):
        M.col.append(dict(x=x, z=11.8, hx=0.12, hz=2.6, a=0.0, y0=-0.3, y1=2.75, m=1, f=3))
    M.col.append(dict(x=7.0, z=11.8, hx=2.9, hz=2.7, a=0.0, y0=3.0, y1=4.2, m=1, f=2))
    # moat
    pm(M, [('cartf', -14.4, 11.2, 140, 0), ('chev', -30.6, 11.0, 80, 0), ('chev', 20.2, 11.4, 100, 1), ('crate2', 27.6, 9.6, 8, 1), ('crate', 29.0, 9.4, -6, 0), ('wbarrel', -6.4, 9.0), ('rock', -10.2, 12.6, 30, 1) if 0 else ('rubble', -8.8, 12.6, 20, 1), ('rubble', 15.6, 9.0, 0, 2), ('bushF', -22.0, 9.2, 0, 1), ('bushF', 24.0, 13.0, 0, 0), ('bushF', -3.0, 13.1, 0, 2), ('auttS', -33.0, 13.0, 0, 2) if 0 else ('fernf', -32.8, 13.2, 0, 1), ('hay', 1.6, 9.2, 0, 0)], y=-2.5)
    for x, z, s in ((-28.2, 8.0, 's'), (-19.4 + 3.2, 8.0, 's'), (3.0, 8.0, 's'), (12.0, 8.0, 's')):
        T_(x, -0.8, z, s, 2.4)
    for x in (5.2, 8.8):
        big(M, 'chain%d' % (x > 7), lambda x=x: drawb(1 if x < 7 else 1, 5.0, 4.6), x, 9.2, 0, 0.0) if 0 else None
    # ------------------------------------------------------------ mill
    P('mills', -51.8, 26.0, 20, y=0)
    pm(M, [('sackw', -50.6, 24.2, 0, 0), ('sackw', -50.6, 23.5, 40, 1), ('sackw', -50.7, 24.0, 80, 2, 0.45), ('crate', -53.0, 23.4, 4, 0) if 0 else ('baskf', -52.6, 23.4, 0, 1), ('sackw', -52.4, 30.4 + 0.3, 20, 3)], y=0)
    big(M, 'gear', gearm, -53.0, 28.6, 0, 6.0) if 0 else None
    LF(-52.0, 4.05, 28.6, 2.6)
    LF(-52.4, 7.7, 27.0, 2.8)
    pm(M, [('sackw', -50.6, 30.6, 0, 0), ('sackw', -51.3, 30.7, 40, 1), ('sackw', -50.6, 26.6, 80, 2), ('crate', -50.8, 23.6, 4, 1), ('wbarrel', -52.9, 23.4)], y=4.4)
    run(M, -53.6, 31.2, -53.6, 23.8, 4.4, 'w')
    big(M, 'millw', lambda: millw(2.3, 0.95), -57.7, 27.0, 0, 0.9)
    big(M, 'flume', flume, -57.7, 16.9, 0, 3.35)
    # mill lane
    pm(M, [('crate2', -46.0, 36.4, 4, 0), ('crate', -44.6, 36.0, -10, 1), ('wbarrel', -45.0, 26.6), ('wbarrel', -45.0, 25.8), ('sackw', -47.6, 25.0, 0, 1) if 0 else ('sackw', -48.4, 30.6, 10, 1), ('cartf', -46.8, 21.0, 10, 0), ('crate2', -53.8, 17.6, -5, 2), ('crate', -53.6, 19.1, 8, 0), ('auttS', -45.0, 12.0, 0, 0), ('birch', -53.8, 35.4, 0, 2), ('bushF', -53.6, 38.6, 0, 1), ('lantp', -47.6, 33.6, 0, 1), ('lantp', -45.0, 20.2 - 1.4, 90, 0), ('fenw', -47.0, 13.4, 90, 0) if 0 else ('pumpk', -46.0, 9.4, 0, 2), ('woodst', -44.75, 23.2 + 5, 90, 1) if 0 else ('hay', -52.2, 10.0, 0, 1), ('chev', -50.6, 37.6 - 3, 20, 1) if 0 else ('baskf', -48.3, 24.2, 0, 1)], y=0)
    # ------------------------------------------------------------ bakery, east lane
    P('oven5', 50.6, 20.8, 0, y=0)
    pm(M, [('tabfB', 50.4, 26.0, 90, 5) if 0 else ('tabk5', 51.0, 26.2, 90, 1), ('sackw', 49.0, 21.6, 0, 0), ('sackw', 49.0, 22.3, 40, 1), ('shelf', 48.72, 27.6, 90, 1), ('baskf', 52.4, 28.8, 0, 5), ('baskf', 52.4, 23.6, 0, 3)], y=0)
    LF(50.6, 4.0, 25.0, 3.2)
    pm(M, [('cabbr', 50.4, 34.0, 0, 0), ('cabbr', 50.4, 35.2, 0, 1), ('cabbr', 50.4, 36.4, 0, 2), ('fenw', 48.2, 34.4, 90, 0), ('fenw', 48.2, 37.4 - 0.1, 90, 1), ('scarec', 52.4, 33.0, -30, 1), ('auttS', 52.2, 38.4, 0, 3), ('crate2', 45.4, 37.2, 5, 1), ('crate', 45.4, 38.8, -8, 2), ('wbarrel', 46.8, 21.0), ('wbarrel', 46.9, 21.8), ('woodst', 47.15, 28.4, -90, 0), ('cartf', 47.0, 12.6 + 2, 20, 0), ('birch', 52.0, 16.6, 0, 1), ('autt', 51.8, 11.0, 0, 3), ('hay', 45.2, 23.0, 90, 1), ('crate2', 51.8, 13.8 + 0.6, 0, 0), ('lantp', 45.0, 18.6, 90, 0), ('lantp', 47.0, 31.2, 0, 1), ('bushF', 45.0, 12.0, 0, 2) if 0 else ('bushF', 52.6, 18.4, 0, 1)], y=0)
    # ------------------------------------------------------------ gate of the inner wall
    big(M, 'portB', lambda: portc(5.2, 4.3), 7.0, 6.6, 0, 3.0)
    T_(4.4, 2.6, 4.6, 'e', 3.0)
    T_(9.6, 2.6, 3.4, 'w', 3.0)
    P('winch', 7.0, 6.0, 0, y=6.0)
    pm(M, [('wrack', 6.8, 2.38, 0, 1), ('crate', 11.6, 3.0, 5, 0), ('ballsC', 2.4, 7.0), ('chairf', 3.2, 3.6, 200, 0)], y=6.0)
    CS(4.6, 9.8, 5.0)
    CS(9.6, 9.8, 5.0)
    # ------------------------------------------------------------ mid court
    pm(M, [('cann', -12.4, -3.6, 0, 0) if 0 else ('cann', 17.4, -4.2, 180, 1), ('ballsC', 18.6, -3.2), ('wagonc', -10.6, -4.6, 60, 1), ('wagonc', 13.4, -7.4, 86, 0), ('crate2', -14.6, -3.8, 5, 0), ('crate', -14.4, -5.4, -8, 1), ('crateS', -13.2, -4.4, 20), ('knigh', -4.6, -6.4, 0, 0), ('auttB', -9.0, -24.4, 0, 2), ('autt', 18.8, -26.4, 0, 0), ('crate2', 19.6, -10.6, 6, 1), ('crate', 20.6, -12.2 + 3.0, -10, 2), ('wbarrel', 16.2, -11.4), ('wbarrel', 16.3, -12.3), ('woodst', 16.0, -17.6, 90, 1), ('mantl', -3.4, -13.4, 60, 0), ('mantl', -8.8, -14.8, -20, 1), ('wrack', 1.7, -20.4, -90, 0), ('chev', -13.0, -20.6, 80, 0), ('hay', -15.0, -27.4, 90, 0), ('hay', -14.8, -25.9, 90, 1), ('cartf', -5.4, -27.8, 80, 0), ('crate2', 7.0, -28.6, 0, 2), ('wbarrel', 12.6, -27.2), ('basf', 0.9, -9.4, 0, 0), ('basf', 15.9, -9.2, 0, 1), ('lantp', -2.6, 0.9, 180, 0), ('lantp', 16.4, 0.9, 180, 1), ('bushF', -10.9, -26.4, 0, 1), ('bushF', 20.6, -28.4, 0, 0), ('flagp', -4.4, 0.9 - 1.6, 0, 1) if 0 else ('grinds', -1.4, -22.8, 90, 0), ('sackw', -14.8, -14.6, 20, 1), ('sackw', -14.9, -15.4, 60, 2)], y=1.6)
    big(M, 'ring5', lambda: ringb(1.5), -9.0, -24.4, 0, 1.6)
    M.col.append(dict(x=-9.0, z=-24.4, hx=1.35, hz=1.35, a=0.4, y0=1.6, y1=2.1, m=0, f=3))
    # donjon
    pm(M, [('tabf', 7.0, -20.6, 0, 4), ('wrack', 5.6, -24.58, 0, 2), ('armor', 3.9, -23.0 - 0.4, 60, 0), ('armor', 12.9, -23.8, -30, 1), ('crate', 4.2, -13.0 + 0.9, 0, 0) if 0 else ('coffer', 10.6, -12.0, 180, 1), ('postw4', 8.6, -17.6, 0, 0), ('sackw', 10.7, -23.9, 0, 1)], y=1.6)
    CH(8.6, 5.65, -20.0, 4.2)
    CS(8.4, 5.65, -14.6, 3.2)
    big(M, 'tapA', lambda: tapw(3.4), 13.6, -21.8, -90, 3.0) if 0 else None
    pm(M, [('desf5', 6.6, -16.8, 90, 0), ('chairf', 5.3, -16.6, 90, 1), ('books', 5.0, -24.4, 0, 1), ('books', 10.6 + 1.2, -24.4, 0, 2), ('coffer', 3.95, -13.0, 90, 0), ('armor', 10.8, -12.0, 180, 2), ('wrack', 7.7, -11.42, 180, 3) if 0 else ('candst', 3.9, -20.2, 0, 0), ('tabr', 8.6, -21.0, 0, 3)], y=6.0)
    CH(7.4, 9.8, -17.6, 4.4)
    LF(12.5, 9.8, -21.6, 2.6)
    big(M, 'carp2', lambda: carp(2.0, 3.4, 2), 7.2, -17.4, 0, 6.0)
    run(M, 11.4, -11.4, 11.4, -19.8, 6.0, 'w')
    # cellar of the donjon
    fr(M, CEL + ARMS[:2], [(8.0, -18.0, -2.5)], seed=12, dens=0.6, lampd=1000.0)
    P('stocks', 9.8, -17.4, 80, y=-2.5, seed=1)
    for x, z, s, y in ((12.8, -16.6, 'w', -0.8), (8.4, -23.8, 's', -0.8), (10.8, -4.0, 'w', -1.0), (8.6, 3.0, 'e', -1.0), (15.4, -23.8, 's', -1.0), (19.0, -26.0, 'w', -1.0), (22.0, -28.8, 's', -1.0)):
        T_(x, y, z, s, 2.6)
    # ------------------------------------------------------------ cannon yard (A)
    for z, s in ((-17.4, 0), (-12.4 + 3.6, 1), (-5.6, 0)):
        P('cann', -50.7, z, 90, y=2.5, seed=s)
    pm(M, [('ballsC', -48.6, -16.4), ('ballsC', -48.4, -7.0), ('crateS', -47.8, -5.0, 20), ('wbarrel', -47.8, -18.6)], y=2.5)
    pm(M, [('crate2', -39.2, -7.0, 8, 0), ('crate2', -37.6, -6.8, -3, 1), ('crate', -38.4, -5.4, 20, 0), ('wagonc', -31.6, -4.4, 70, 0), ('mantl', -41.8, -14.6, 80, 0), ('mantl', -33.8, -13.2, -70, 1), ('cann', -36.4, -16.6, 130, 1), ('wbarrel', -33.4, -17.0), ('wbarrel', -32.7, -17.6), ('wbarrel', -33.5, -17.9), ('crate2', -23.4, -20.6 - 1.8, 4, 2) if 0 else ('crate2', -22.2, -13.6, 4, 2), ('crate', -21.8, -15.2, -8, 1), ('hay', -23.8, -22.6, 0, 0), ('autt', -45.4, -22.0, 0, 3), ('auttB', -24.6, -3.8, 0, 0), ('chev', -43.2, -5.4, 60, 1), ('knigh', -38.4, -21.6, 0, 1) if 0 else ('basf', -40.0, -22.6, 0, 0), ('basf', -44.4, -9.0, 0, 1), ('lantp', -37.6, -22.9 + 0.2, 0, 0) if 0 else ('crateS', -30.9, -13.6, 14), ('sackw', -29.4, -13.6, 0, 1), ('sackw', -28.7, -13.8, 40, 2), ('woodst', -21.1, -2.0, -90, 2) if 0 else ('wbarrel', -21.2, -0.2), ('crate2', -49.6, 0.2, 5, 1) if 0 else ('bushF', -51.0, -0.2, 0, 1), ('ballsC', -35.0, -15.6), ('cartf', -47.4 + 2.0, -1.2, 80, 1) if 0 else ('grasf', -51.2, -2.6, 0, 1)], y=1.6)
    big(M, 'ring5', lambda: ringb(1.5), -24.6, -3.8, 0, 1.6)
    M.col.append(dict(x=-24.6, z=-3.8, hx=1.35, hz=1.35, a=0.4, y0=1.6, y1=2.1, m=0, f=3))
    pm(M, [('wbarrel', -29.2, -16.4), ('wbarrel', -28.5 + 2.6, -19.6), ('wbarrel', -26.7, -19.6), ('wbarrel', -26.0, -18.8), ('ballsC', -29.2, -16.4 - 0.1) if 0 else ('ballsC', -26.0, -16.5), ('crate', -28.0 + 0.6, -19.4, 4, 1)], y=1.6)
    LF(-27.6, 4.9, -18.0, 2.8)
    # ------------------------------------------------------------ chapel
    for z in (-34.0, -32.0, -30.0):
        for x in (-29.6, -24.2):
            P('pewf', x, z, 0, y=1.6, seed=int(-z) % 3)
    P('altarf', -29.8, -44.6 + 0.5, 0, y=1.6)
    pm(M, [('tombf', -30.9, -39.8, 0, 0), ('tombf', -22.9, -42.4, 0, 1), ('knigh', -31.4, -36.6, 90, 1), ('knigh', -22.4, -34.8, -90, 2) if 0 else ('candst', -31.5, -43.8, 0, 0), ('candst', -28.0, -44.4, 0, 1), ('candst', -31.6, -26.2, 0, 2), ('candst', -22.2, -26.2, 0, 0)], y=1.6)
    CH(-26.9, 8.6, -30.5, 4.6)
    CH(-26.9, 8.6, -40.4, 4.6)
    big(M, 'carpL', lambda: carp(1.5, 11.0, 0), -26.9, -33.4, 0, 1.6)
    for x, z, a, s in ((-32.2, -35.6 + 4.4, 90, 0), (-21.6, -31.2 - 5.0, -90, 1), (-32.2, -41.4, 90, 2), (-21.6, -41.5, -90, 0)):
        big(M, 'banI%d' % s, lambda s=s: banw(1.2, 3.0, 'ban%d' % s, s), x + (0.12 if a > 0 else -0.12), z, a, 6.6)
    # herb garden
    pm(M, [('hedgf', -48.0, -31.0, 0, 0), ('hedgf', -46.0, -31.0, 0, 1), ('hedgf', -40.0, -31.0, 0, 2), ('hedgf', -38.0, -31.0, 0, 3), ('hedgf', -48.0, -40.6, 0, 1), ('hedgf', -46.0, -40.6, 0, 2), ('hedgf', -40.0, -40.6, 0, 3), ('hedgf', -38.0, -40.6, 0, 0), ('hedgf', -49.4, -32.4, 90, 2), ('hedgf', -49.4, -39.2, 90, 0), ('hedgf', -36.6, -32.4, 90, 1), ('hedgf', -36.6, -39.2, 90, 3), ('wellr', -43.0, -35.8, 0, 1), ('autt', -50.4, -27.8, 0, 2), ('auttB', -35.6, -28.2, 0, 3), ('birch', -50.2, -44.0, 0, 0), ('autt', -36.0, -44.0, 0, 0), ('beeh', -51.2, -35.0, 90, 0), ('beeh', -51.2, -37.0, 90, 1), ('beeh', -51.2, -39.0, 90, 0), ('cabbr', -46.8, -33.2, 0, 0), ('cabbr', -46.8, -34.6, 0, 1), ('cabbr', -39.2, -33.2, 0, 3), ('cabbr', -46.8, -38.4, 0, 2), ('cabbr', -39.2, -38.4, 0, 1), ('cabbr', -39.2, -37.0, 0, 4), ('bench5', -34.3, -36.0, -90, 0), ('cartf', -40.8, -44.6, 80, 0), ('crate', -49.0, -27.4, 6, 1), ('wbarrel', -34.3, -31.0), ('bushF', -51.0, -30.6, 0, 1), ('bushF', -35.0, -41.4, 0, 0), ('bushF', -39.0, -27.0, 0, 2)], y=1.6)
    # ------------------------------------------------------------ cloister
    n = 8
    for i in range(n):
        x = -12.6 + 25.2 * (i + 0.5) / n
        for z in (-41.2, -34.8):
            if abs(x) < 1.7 and 0:
                continue
            put(('garcA', i % 2), lambda i=i: garch(25.2 / n, 2.9, 3.46, 0.42, i % 2), mv(x, 1.6, z))
    for i in range(2):
        z = -41.2 + 6.4 * (i + 0.5) / 2
        for x in (-12.6, 12.6):
            put(('garcB', i % 2), lambda i=i: garch(3.2, 2.9, 3.46, 0.42, i % 2), mv(x, 1.6, z, ry=math.pi / 2))
    for i in range(n + 1):
        x = -12.6 + 25.2 * i / n
        for z in (-41.2, -34.8):
            put(('gcolA', 0), lambda: gcol(2.06, 0.16, 0, 0.42, 1), mv(x, 1.6, z))
            low_ = 0 if i in (3, 4, 5) or i in (0, n) else 1
            M.col.append(dict(x=x, z=z, hx=0.24, hz=0.30, a=0.0, y0=1.6, y1=3.7, m=0, f=3))
            if i < n and i not in (3, 4):
                L = 25.2 / n - 0.5
                put(('kerb5', round(L, 2)), lambda L=L: kerb5(L), mv(x + 25.2 / n / 2, 1.6, z))
                M.col.append(dict(x=x + 25.2 / n / 2, z=z, hx=L / 2, hz=0.17, a=0.0, y0=1.6, y1=2.12, m=0, f=3))
            M.col.append(dict(x=x + 25.2 / n / 2, z=z, hx=25.2 / n / 2, hz=0.21, a=0.0, y0=4.45, y1=5.2, m=0, f=2)) if i < n else None
    for x in (-12.6, 12.6):
        put(('gcolA', 0), lambda: gcol(2.06, 0.16, 0, 0.42, 1), mv(x, 1.6, -38.0, ry=math.pi / 2))
        M.col.append(dict(x=x, z=-38.0, hx=0.30, hz=0.24, a=0.0, y0=1.6, y1=3.7, m=0, f=3))
    pm(M, [('knigh', 0.0, -38.0, 0, 0), ('auttB', -7.6, -37.6, 0, 3), ('autt', 8.0, -38.6, 0, 1), ('hedgf', -3.4, -40.0, 0, 0), ('hedgf', 3.4, -40.0, 0, 1), ('hedgf', -3.4, -36.0, 0, 2), ('hedgf', 3.4, -36.0, 0, 3), ('bench5', -14.9 - 0.6, -36.4, 90, 0), ('bench5', 15.5, -40.4, -90, 0), ('crate2', 4.0, -43.4, 5, 1), ('crate', 5.6, -43.6, -5, 0), ('wbarrel', -4.6, -32.4), ('wbarrel', -3.8, -32.3), ('bushF', -10.6, -40.2, 0, 1), ('bushF', 10.8, -36.0, 0, 0), ('crate2', 1.4, -32.6, 4, 2), ('tabf5', -1.0, -43.4, 0, 1)], y=1.6)
    for x, z, s in ((-15.0, -44.4, 's'), (-4.0, -44.4, 's'), (8.0, -44.4, 's'), (-12.0, -31.6, 'n'), (0.0, -31.6, 'n'), (9.4, -31.6, 'n'), (-16.0, -34.0, 'e'), (16.0, -41.8, 'w')):
        LW(x, 3.9, z, s, 2.4)
    # ------------------------------------------------------------ yard of the defenders
    pm(M, [('wagonc', -13.4, -48.6, 20, 0), ('crate2', 14.4, -56.4, 4, 0), ('crate', 12.8, -56.8, -8, 1), ('crate2', 14.6, -54.6, -3, 1), ('crate2', 14.4, -56.4, 10, 2, 3.2), ('wrack', -6.0, -57.9, 0, 0), ('wrack', 6.4, -57.9, 0, 1), ('cann', 9.4, -48.2, 160, 1), ('ballsC', 10.8, -47.6), ('flagp', -7.6, -48.0, 0, 1), ('flagp', 7.0, -48.0, 0, 1), ('hay', -2.0, -47.0, 0, 0), ('hay', 0.0, -47.0, 0, 1), ('hay', -1.0, -47.0, 0, 0, 2.1), ('knigh', -14.6, -51.0, 90, 2), ('knigh', 12.6, -46.9, 180, 1), ('wbarrel', 2.4, -47.1), ('sackw', -3.0, -46.8, 0, 1), ('tabr', -12.0, -56.4, 0, 1), ('basf', -3.6, -57.0, 0, 0), ('basf', 3.6, -57.0, 0, 1), ('lantp', -14.9, -50.8 - 0.4, 90, 0) if 0 else ('coffer', 9.6, -57.4, 0, 1)], y=1.6)
    for x, s in ((-10.6, 1), (10.6, 1), (0.0, 1)):
        big(M, 'banP', lambda: banw(1.6, 4.2, 'ban1', 1), x, -57.86, 0, 9.6)
    for x, k in ((-7.4, 'ban1'), (7.4, 'ban2')):
        big(M, ('banQ', k), lambda k=k: banw(1.35, 3.3, k, 2), x, -46.14, 180, 5.95)
    big(M, 'troQ', lambda: trophy(1, 1), 0.2, -46.05, 180, 4.35)
    pm(M, [('wrack', -4.6, -46.5, 180, 1), ('wrack', 4.9, -46.5, 180, 0), ('basf', -6.4, -47.3, 0, 1), ('basf', 6.6, -47.3, 0, 0), ('tabr', 2.2, -49.0, 20, 0)], y=1.6)
    # lanes in the north
    pm(M, [('crate2', -21.2, -51.4, 5, 1), ('crate', -21.4, -53.0, -8, 0), ('wagonc', -34.4, -56.2, 92, 1), ('cartf', -47.6, -56.4, 100, 0), ('woodst', -38.0, -48.7, 0, 1), ('hayrk', -50.0, -50.2, 0, 1), ('autt', -41.0, -56.4, 0, 1), ('birch', -30.6, -50.4, 0, 2), ('crate2', -21.6, -49.2, 3, 0), ('wbarrel', -23.2, -48.8), ('wbarrel', -40.6, -49.0), ('crate2', -35.8, -50.6 + 1.4, 10, 2) if 0 else ('hay', -34.0, -48.9, 0, 1), ('chev', -44.6, -53.2, 70, 0), ('mantl', -30.2, -53.6, 80, 1), ('bushF', -51.0, -57.0, 0, 0), ('bushF', -29.0, -57.2, 0, 2), ('crate', -50.8, -52.6, 0, 1)], y=1.6)
    pm(M, [('cabbr', 30.4, -56.6, 0, 0), ('cabbr', 30.4, -55.3, 0, 1), ('cabbr', 33.8, -56.6, 0, 2), ('cabbr', 33.8, -55.3, 0, 4), ('cabbr', 37.2, -56.6, 0, 1), ('cabbr', 37.2, -55.3, 0, 3), ('fenw', 30.4, -54.2, 0, 0), ('fenw', 33.5, -54.2, 0, 1), ('fenw', 36.6, -54.2, 0, 2), ('scarec', 32.2, -56.0, 0, 0), ('beeh', 48.6, -57.2, 0, 0), ('beeh', 50.4, -57.2, 0, 1), ('wellr', 41.0, -51.8, 0, 0), ('autt', 45.0, -55.6, 0, 0), ('auttB', 24.2, -56.0, 0, 1), ('birch', 50.6, -50.0, 0, 3), ('woodst', 30.6, -48.1, 0, 2), ('woodst', 33.4, -48.1, 0, 0), ('crate2', 21.4, -53.4, 5, 2), ('crate', 21.3, -55.0, -7, 1), ('wbarrel', 28.2, -48.0), ('wbarrel', 27.6, -48.4), ('cartf', 38.4, -49.0, 78, 1), ('chopK', 32.6, -50.0, 0, 1), ('applb', 42.6, -48.2, 0, 0), ('applb', 42.0, -48.3, 0, 8), ('pumpk', 48.6, -48.4, 0, 0), ('bushF', 51.2, -54.0, 0, 1), ('crate2', 47.4, -53.6, 8, 0), ('mantl', 26.6, -52.4, 80, 0) if 0 else ('hay', 27.4, -53.4, 90, 1)], y=1.6)
    # ------------------------------------------------------------ kitchen of the castle
    P('heartL', 29.6, -46.0, 0, y=1.6, seed=0)
    pm(M, [('tabfK', 25.6, -39.4, 90, 0), ('tabfK', 29.4, -38.6, 90, 1), ('caul', 20.0, -44.6, 0, 0), ('shelf', 33.72, -44.0, -90, 0), ('shelf', 33.72, -35.4, -90, 1), ('potsf', 18.2, -45.2, 140, 1), ('potsf', 32.6, -32.2, -20, 2), ('wbarrel', 18.0, -42.0), ('wbarrel', 18.0, -41.2), ('sackw', 24.6, -32.0, 0, 1), ('sackw', 25.4, -32.1, 40, 2), ('applb', 27.0, -32.0, 0, 0), ('applb', 27.6, -32.1, 0, 5), ('baskf', 18.0, -34.2, 0, 0), ('crate', 18.4, -35.6, 5, 0), ('postw4', 23.2, -39.0, 0, 0), ('postw4', 31.6, -40.8, 0, 1) if 0 else ('cask1', 22.9, -45.4, 0, 0)], y=1.6)
    big(M, 'hams2', lambda: hams(2.0, 2), 25.6, -39.4, 90, 1.6 + 3.3)
    big(M, 'hams3', lambda: hams(2.0, 3), 33.4, -40.0 + 3.0, 90, 1.6 + 2.7) if 0 else None
    CH(21.4, 5.8, -38.6, 4.2)
    CH(28.6, 5.8, -35.0, 4.2)
    T_(34.0, 3.6, -42.2, 'w', 2.8)
    # store
    fr(M, STO, [(44.0, -38.0, 1.6)], seed=8, dens=0.72, lampd=1000.0)
    pm(M, [('caskr', 40.0, -38.6, 90, 0), ('caskr', 40.0, -41.4, 90, 1), ('crate2', 45.2, -39.0, 4, 1), ('crate2', 46.9, -39.2, -6, 2), ('crate', 46.0, -39.1, 20, 0, 3.2), ('crate', 49.4, -36.0, 4, 1), ('postw4', 43.0, -38.7, 0, 0), ('postw4', 49.0, -38.7, 0, 1)], y=1.6)
    for x, z in ((39.0, -35.4), (46.2, -35.0), (50.4, -41.6), (41.6, -43.6)):
        LF(x, 5.8, z, 3.0)
    # ------------------------------------------------------------ great hall (B)
    for x in (29.8, 36.4):
        for z in (-21.0, -12.6):
            P('tabfL', x, z, 90, y=1.6, seed=int(x + z) % 3)
    P('thronef', 33.0, -1.75, 180, y=2.2)
    pm(M, [('armor', 30.4, -1.6, 180, 0), ('armor', 35.6, -1.6, 180, 1), ('candst', 29.0, -2.0, 0, 0), ('candst', 37.0, -2.0, 0, 1), ('coffer', 28.8, -4.6, 90, 0), ('cofferO', 37.3, -4.4, -90, 1)], y=2.2)
    P('heartL', 43.0, -4.0, -90, y=1.6, seed=1) if 0 else P('heartL', 43.0, -15.2, -90, y=1.6, seed=1)
    pm(M, [('crate2', 24.0, -27.8, 4, 0), ('crate', 24.1, -26.2, -6, 1), ('wbarrel', 26.2, -25.4), ('knigh', 40.4, -2.0, 180, 0), ('knigh', 26.2, -2.0, 180, 1) if 0 else ('coffer', 41.9, -7.2, -90, 2), ('crate2', 33.2, -16.8, 6, 2), ('crate', 33.0, -9.6, 8, 0), ('cask1', 23.7, -12.6, 90, 1), ('caskr', 24.0, -10.2, 90, 0)], y=1.6)
    for i, z in enumerate((-23.6, -14.8, -8.2 + 0.4)):
        put(('Lbig',), lambda: wheelc(1.55, 3, 14, 2.6), mv(33.0, 10.6, z))
        M.lamps.append(((33.0, 7.9, z), (1.0, 0.72, 0.40), 5.6))
    big(M, 'carpH', lambda: carp(1.8, 17.0, 0), 33.0, -16.6, 0, 1.6)
    for x, z, a, s in ((43.0, -9.9 + 1.9, -90, 0), (43.0, -22.6, -90, 2), (28.0, -1.0, 180, 1), (38.4, -1.0, 180, 1), (43.0, -26.2 + 7.7 - 1.3, -90, 0) if 0 else (30.9, -1.0, 180, 0)):
        big(M, 'banI%d' % s, lambda s=s: banw(1.2, 3.0, 'ban%d' % s, s), x + {-90: -0.12, 180: 0}[a], z + (-0.12 if a == 180 else 0), a, 6.6)
    for z, s in ((-10.6, 0), (-19.6, 1)):
        big(M, 'tapw', lambda: tapw(3.4), 23.0, z, 90, 3.3)
    big(M, 'tapw', lambda: tapw(3.4), 43.0, -4.0, -90, 3.2)
    big(M, 'troL', lambda: trophy(1, 0), 43.0, -11.9 + 0.0, -90, 5.0) if 0 else None
    # gallery
    run(M, 25.6, -26.2, 25.6, -1.0, 6.0, 'w')
    run(M, 40.8, -26.2, 25.6, -26.2, 6.0, 'w')
    run(M, 40.8, -18.8, 40.8, -26.2, 6.0, 'w') if 0 else None
    for z in (-24.0, -19.0, -13.6, -8.2, -3.0):
        put(('postg',), lambda: postw(4.05, 0.24, 1, 0.8), mv(25.3, 1.6, z, ry=math.pi / 2))
        M.col.append(dict(x=25.3, z=z, hx=0.14, hz=0.14, a=0.0, y0=1.6, y1=5.65, m=1, f=3))
    for x in (29.4, 34.2, 39.0):
        put(('postg',), lambda: postw(4.05, 0.24, 1, 0.8), mv(x, 1.6, -26.5))
        M.col.append(dict(x=x, z=-26.5, hx=0.14, hz=0.14, a=0.0, y0=1.6, y1=5.65, m=1, f=3))
    pm(M, [('crateS', 23.6, -5.2, 10), ('coffer', 23.4, -14.6, 90, 1), ('wrack', 30.4, -28.98, 0, 0), ('crate', 38.0, -28.2, 5, 1), ('chairf', 23.6, -10.4, 90, 0)], y=6.0)
    for x, z, s in ((23.0, -13.6, 'e'), (23.0, -3.4, 'e'), (43.0, -20.6 + 3.4, 'w') if 0 else (43.0, -12.4, 'w'), (27.0, -29.0, 's'), (33.4, -29.0, 's')):
        T_(x, 3.5, z, s, 3.2)
    # guard room, treasury
    pm(M, [('tabr', 51.6, -4.0, 0, 1), ('wrack', 53.98, -7.6, -90, 1), ('wrack', 48.8 + 3.8, -10.78, 0, 2), ('crate', 45.8, -1.0 + 0.9 - 0.4, 0, 1) if 0 else ('coffer', 45.5, -5.6 - 0.6, 90, 0), ('armor', 53.4, 0.2, -150, 2), ('bedf', 52.7, -1.6 + 0.2, 0, 1) if 0 else ('crate', 45.9, -0.2, 4, 1), ('sackw', 53.4, -9.9, 0, 1)], y=1.6)
    CS(49.4, 5.8, -5.0, 3.6)
    pm(M, [('cofferO', 45.6, -15.0, 90, 0), ('coffer', 45.6, -16.6, 90, 1), ('cofferO', 45.6, -18.2, 90, 2), ('coffer', 45.6, -16.6, 90, 2, 2.24) if 0 else ('coffer', 45.6, -20.4, 90, 0), ('armor', 53.4, -14.0, -90, 0), ('armor', 53.4, -17.0, -90, 1), ('armor', 53.4, -20.0, -90, 2), ('knigh', 53.2, -27.6, -45, 1), ('desf', 49.6, -21.6, 0, 0), ('chairf', 49.6, -22.5, 0, 1), ('cofferO', 53.3, -24.0, -90, 1), ('coffer', 45.6, -26.0, 90, 2), ('candst', 51.6, -21.8, 0, 0), ('tabr', 50.6, -16.4, 0, 0) if 0 else ('coffer', 50.8, -15.6, 20, 1)], y=1.6)
    big(M, 'carp3', lambda: carp(2.0, 3.4, 3), 49.6, -19.0, 0, 1.6)
    CS(49.4, 5.8, -16.6, 3.6)
    CS(49.4, 5.8, -24.6, 3.6)
    # ------------------------------------------------------------ lanterns on the walls of the streets
    for x, y, z, s in ((-12.0, 2.9, 33.6, 'e'), (12.0, 3.0, 27.2, 'w'), (24.0, 2.7, 19.8, 'w'), (-35.0, 2.7, 24.6, 'w'), (35.0, 2.7, 29.4, 'e'), (-24.4 - 0.6, 2.7, 22.4, 'e'), (-30.0, 2.7, 18.0, 'n'), (31.4, 2.7, 18.0, 'n'), (47.6, 2.6, 26.4, 'w'), (-49.2, 2.6, 24.6, 'e'), (0.2 + 3.2, 4.1, 0.8, 'n'), (10.6, 4.1, 0.8, 'n'), (2.0, 4.6, -15.4, 'w'), (5.6, 4.6, -10.0, 's'), (10.8, 4.6, -10.0, 's'), (-23.6, 4.8, -24.0, 's'), (22.0, 4.8, -4.2, 'w'), (22.0, 4.8, -13.8, 'w'), (-16.0, 4.6, -24.0, 'e'), (-20.4, 4.6, -6.2, 'w')):
        LW(x, y, z, s, 2.2)
    bushes5(M, r)

def indoor5(M, x, y, z):
    """inside a room of a house"""
    return y > -1 and any(q['a'] and q['y1'] < 20 and q['b'][0] - .2 < x < q['b'][2] + .2 and q['b'][1] - .2 < z < q['b'][3] + .2 and q['y0'] - .3 < y + .1 < q['y1'] for q in M.ops)


def bushes5(M, r):
    """grass, flowers and leaves on the ground"""
    n = 0
    zones = [(-52.6, 46.6, -24.8, 57.6, 0, 46), (24.8, 46.6, 50.6, 57.6, 0, 40), (-21.4, 46.8, 21.4, 59.6, 0, 26), (-33.6, 8.4, 33.6, 13.6, -2.5, 44), (-51.6, -45.6, -33.8, -26.4, 1.6, 34), (-12.0, -40.8, 12.0, -35.2, 1.6, 26), (20.4, -57.6, 51.6, -50.0, 1.6, 26), (-51.6, -57.6, -20.4, -48.4, 1.6, 22), (-54.6, 8.4, -44.4, 39.6, 0, 22), (44.6, 8.4, 53.0, 39.6, 0, 22)]
    for x0, z0, x1, z1, y, m in zones:
        for i in range(m * 3):
            if m <= 0:
                break
            x, z = (float(r.uniform(x0, x1)), float(r.uniform(z0, z1)))
            if not solid_(M, x, y, z) or indoor5(M, x, y, z):
                continue
            k = ('grasf', 'grasf', 'flowf', 'fernf', 'grasf', 'leaff')[I(r, 6)]
            if k == 'leaff':
                M.fdec(x, z, 1.5, 1.1, 'fallen', float(r.uniform(0, 360)), y)
            else:
                M.prop(k, x, z, float(r.uniform(0, 360)), y=y, seed=I(r, 3))
            m -= 1
    for x, z, y in ((5.6, 27.2, 0), (3.6, 23.4, 0), (8.0, 23.0, 0), (6.4, 21.8, 0), (-8.0, -22.0, 1.6), (-11.4, -23.0, 1.6), (-7.0, -26.4, 1.6), (-6.4, -23.2, 1.6), (-23.0, -5.6, 1.6), (-26.6, -5.2, 1.6), (-22.8, -2.4, 1.6), (-25.6, -1.2, 1.6), (17.6, -24.4, 1.6), (19.8, -24.0, 1.6), (-13.8, 23.4, 0), (-15.2, 20.4, 0), (-19.4, 55.0, 0), (-16.6, 57.4, 0)):
        M.fdec(x, z, 1.7, 1.25, 'fallen', float(r.uniform(0, 360)), y)

def solid_(M, x, y, z):
    from fac import solid_at as S
    return S(M, (x, y - 0.05, z)) and not S(M, (x, y + 0.3, z)) and all(S(M, (x + a, y - 0.05, z + b)) and not S(M, (x + a, y + 0.3, z + b)) for a, b in ((0.4, 0), (-0.4, 0), (0, 0.4), (0, -0.4))) and not any(abs((x - c['x']) * math.cos(c['a']) - (z - c['z']) * math.sin(c['a'])) < c['hx'] + 0.3 and abs((x - c['x']) * math.sin(c['a']) + (z - c['z']) * math.cos(c['a'])) < c['hz'] + 0.3 and c['y0'] < y + 0.6 and c['y1'] > y + 0.05 for c in M.col)

def brg_():
    """pair of struts under a wooden bridge"""
    g = G()
    bar(g, (0, -0.32, -1.0), (0, -0.32, 1.0), 0.16, 0.2, 'wood', BED)
    bar(g, (-2.2, -0.24, 0.8), (2.2, -0.24, 0.8), 0.16, 0.2, 'wood', BED)
    return g

def turr(seed=0):
    """small round turret on the corner of the keep, on a corbel; y=0 the foot of its wall"""
    g = G()
    r = rnd(seed)
    R = 1.35
    g.lathe([(0.12, -2.6), (0.5, -1.9), (0.62, -1.75), (0.95, -1.0), (1.05, -0.85), (1.3, -0.15), (R + 0.06, 0), (R + 0.06, 0.12), (R, 0.2), (R, 6.0), (R + 0.12, 6.12), (R + 0.12, 6.3), (0.4, 6.3)], 'castle', CST, 16)
    for a in (0.4, 2.0, 3.6, 5.2):
        onr(g, loop_(1.0, 0, 0.4), R - 0.02, a, 2.6)
    g.join(cone_(R + 0.42, 3.9, 6.3, seed, n=16, flag=('27556a', 0.8)))
    return g

def ringb(R=1.5):
    """ring of stones round a tree with earth inside"""
    g = G()
    n = 14
    for i in range(n):
        a = 6.2832 * i / n
        L = G()
        w = 6.2832 * R / n
        L.box(-w / 2 + 0.01, w / 2 - 0.01, 0, 0.48, -0.16, 0.16, 'ashlar', CSD * (0.9 + 0.16 * ((i * 7) % 5) / 5), 0.025, skip='b')
        g.join(L, mv(R * math.sin(a), 0, R * math.cos(a), ry=a))
    g.lathe([(R, 0.38), (0.02, 0.46)], 'mud', W, n)
    return g

def rubbr(seed=0):
    """broken stones of the breach on both sides of the way"""
    g = G()
    r = rnd(seed + 4)
    for sg in (-1, 1):
        for i in range(26):
            z = r.uniform(-3.3, 3.3)
            x = sg * (3.05 - abs(r.normal()) * 0.55)
            y0 = 1.0 * max(0, 1 - abs(z) / 3.6)
            s = r.uniform(0.16, 0.46)
            m = trimesh.creation.icosphere(subdivisions=1, radius=1.0)
            v = m.vertices * [s * r.uniform(0.8, 1.2), s * r.uniform(0.55, 0.9), s] * (1 + 0.22 * (r.random((len(m.vertices), 1)) - 0.5))
            a = r.uniform(0, 3.14)
            c, q = (math.cos(a), math.sin(a))
            v = np.stack([v[:, 0] * c - v[:, 2] * q, v[:, 1], v[:, 0] * q + v[:, 2] * c], 1) + [x, y0 + s * 0.2 + r.random() * 0.5 * max(0, abs(x) - 2.2), z]
            n = m.vertices / 1.0
            g.add(v, n, v[:, [0, 1]] * 0.6 + v[:, 2:3] * 0.4, m.faces, 'castle' if i % 3 else 'rubble', CST * r.uniform(0.75, 1.0))
    return g

def kerb5(L=2.6):
    """low wall between the columns of the cloister"""
    g = G()
    g.box(-L / 2 - 0.02, L / 2 + 0.02, 0, 0.42, -0.14, 0.14, 'castle', CST, skip='blr')
    g.box(-L / 2 - 0.02, L / 2 + 0.02, 0.42, 0.53, -0.20, 0.20, 'ashlar', CST, 0.015, skip='lr')
    return g

def tapw(w=3.4):
    """tapestry on a rod; z=0 the wall, y=0 the lower edge"""
    g = G()
    h = w * 160 / 256
    n = 9
    X = np.linspace(-w / 2, w / 2, n)
    u = atl('tap')
    u0, u1, v0, v1 = (u[:, 0].min(), u[:, 0].max(), u[:, 1].min(), u[:, 1].max())
    P = np.array([[(x, y, 0.07 + 0.025 * math.sin(x * 5.3 + 1)) for x in X] for y in (0, h * 0.5, h)])
    uv = np.array([[(u0 + (u1 - u0) * (x / w + 0.5), v0 + (v1 - v0) * y / h) for x in X] for y in (0, h * 0.5, h)])
    g.sheet(P, 'atl', W, uv=uv, flip=False)
    g.fin()
    if g.N[:, 2].mean() < 0:
        g.N = -g.N
        g.F = g.F[:, ::-1]
    o = G()
    o.join(g)
    o.tube([(-w / 2 - 0.15, h + 0.03, 0.08), (w / 2 + 0.15, h + 0.03, 0.08)], 0.025, 'wood', BED, 6)
    for s in (-1, 1):
        o.box(s * (w / 2 + 0.05) - 0.02, s * (w / 2 + 0.05) + 0.02, h - 0.03, h + 0.08, 0, 0.09, 'metal', FER, skip='k')
    return o

def cbrid(L=5.2, w=5.2, h=2.75, seed=0):
    """covered wooden bridge along x: closed sides of boards between posts, tiled roof"""
    g = G()
    r = rnd(seed + 60)
    for s in (-1, 1):
        z = s * (w / 2 - 0.12)
        for i in range(5):
            x = -L / 2 + 0.10 + (L - 0.20) * i / 4
            g.box(x - 0.10, x + 0.10, -0.42, h, z - 0.12, z + 0.12, 'wood', var(BED, r, 0.1), 0.012, skip='')
            bar(g, (x, h - 0.75, z - s * 0.08), (x, h + 0.02, z - s * 0.85), 0.11, 0.12, 'wood', var(BEA, r))
        m = round(L / 0.19)
        for i in range(m):
            x = -L / 2 + L * i / m
            y1 = 2.02 + 0.05 * r.random()
            g.plank(x + 0.004, x + L / m - 0.004, -0.36 - 0.10 * r.random(), y1, z - 0.03, z + 0.03, r, BEA * (0.72 + 0.42 * r.random()))
        for i in range(4):
            x0 = -L / 2 + 0.10 + (L - 0.20) * i / 4
            x1 = x0 + (L - 0.20) / 4
            for a, b in (((x0, 2.06), (x1, h - 0.12)), ((x0, h - 0.12), (x1, 2.06))):
                bar(g, (a[0], a[1], z), (b[0], b[1], z), 0.07, 0.10, 'wood', var(BEA, r))
        for y in (0.42, 1.98):
            g.box(-L / 2, L / 2, y, y + 0.13, z - 0.075, z + 0.075, 'wood', var(BED, r), skip='lr')
        g.box(-L / 2 - 0.05, L / 2 + 0.05, h - 0.12, h + 0.06, z - 0.10, z + 0.10, 'wood', BED, skip='')
    for i in range(5):
        x = -L / 2 + 0.10 + (L - 0.20) * i / 4
        bar(g, (x, h + 0.08, -w / 2), (x, h + 0.08, w / 2), 0.16, 0.18, 'wood', var(BED, r))
        bar(g, (x, h + 0.1, 0), (x, h + 1.9, 0), 0.12, 0.12, 'wood', BEA)
    g.join(roofg(L, w, 2.2, 0.55, 0.12, seed + 3), mv(0, h + 0.1, 0))
    return g

def flume():
    """wooden channel on posts that brings the water to the mill wheel; along z, y=0 its bottom"""
    g = G()
    L = 15.6
    r = rnd(2)
    for i in range(6):
        z0, z1 = (-L / 2 + L * i / 6, -L / 2 + L * (i + 1) / 6)
        g.box(-0.42, 0.42, -0.05, 0.0, z0, z1, 'wood', var(BEA, r), skip='')
        for s in (-1, 1):
            g.box(*sorted((s * 0.36, s * 0.42)), 0.0, 0.42, z0, z1 - 0.01, 'wood', var(BEA, r), skip='b')
        B_(g, (-0.5, -0.12, z0 + 0.2), (0.5, -0.12, z0 + 0.2), 0.12)
        if i % 2 == 0:
            for s in (-1, 1):
                B_(g, (s * 0.44, -0.1, z0 + 0.2), (s * 0.62, -9.0, z0 + 0.2), 0.15)
            B_(g, (-0.5, -2.4, z0 + 0.2), (0.5, -1.2, z0 + 0.2), 0.08)
    g.quad((-0.36, 0.26, L / 2), (0.36, 0.26, L / 2), (0.36, 0.26, -L / 2), (-0.36, 0.26, -L / 2), 'water', hx('8fb0b0'), n=(0, 1, 0), k=0.9)
    return g
def tabk5(seed=0):
    """working table of the baker with bread and flour"""
    from kitoa import bread
    g = G()
    r = rnd(seed)
    g.box(-1.0, 1.0, 0.74, 0.82, -0.42, 0.42, 'wood', BEA * 1.25, 0.01)
    for x in (-0.88, 0.88):
        for z in (-0.32, 0.32):
            g.box(x - 0.05, x + 0.05, 0, 0.74, z - 0.05, z + 0.05, 'wood', BEA, skip='tb')
    g.box(-0.9, 0.9, 0.2, 0.26, -0.34, 0.34, 'wood', BEA)
    for i in range(9):
        x, z = (-0.8 + 0.2 * i, 0.22 * math.sin(i * 2.1))
        g.lathe([(0.0, 0.82), (0.10, 0.825), (0.12, 0.86), (0.10, 0.905), (0.04, 0.93), (0, 0.93)], 'plaster', hx(('c98a42', 'b8742e', 'd9a45a')[i % 3]), 9, c=(x, z))
    return g
def oven5(seed=0):
    """baker's oven of field stones: arch with fire; the front is +z"""
    g = G()
    g.box(-1.5, 1.5, 0, 0.92, 0, 1.25, 'rubble', hx('d8cbb4'), 0.02, skip='bk')
    g.box(-1.58, 1.58, 0.92, 1.02, 0, 1.34, 'ashlar', CSD, 0.015, skip='bk')
    w, h, ar = (0.95, 0.72, 0.42)
    xs, ys = arcpts(w, 1.02 + h - ar, ar, 10, 0.0)
    X = [-1.4, -w / 2] + list(xs[1:-1]) + [w / 2, 1.4]
    z = 1.12
    for x0, x1 in ((-1.4, -w / 2), (w / 2, 1.4)):
        g.quad((x0, 1.02, z), (x1, 1.02, z), (x1, 2.2, z), (x0, 2.2, z), 'rubble', hx('d8cbb4'))
    for i in range(len(xs) - 1):
        g.quad((xs[i], ys[i], z), (xs[i + 1], ys[i + 1], z), (xs[i + 1], 2.2, z), (xs[i], 2.2, z), 'rubble', hx('d8cbb4'), n=(0, 0, 1))
    V_ = G()
    voussoir(V_, w, 1.02 + h - ar, ar, 0, 0.06, 0.20, 9, 0.0, 'ashlar', CST, legs=0, seed=1)
    g.join(V_, mv(0, 0, z))
    L = G()
    intrados(L, w, 1.02 + h - ar, ar, z - 0.9, z, 'rubble', hx('6a5a4a'), 10, 0.0)
    g.join(L)
    for s in (-1, 1):
        a, b = ((s * w / 2, 1.02), (s * w / 2, 1.02 + h - ar))
        q = [(a[0], 1.02, z), (a[0], 1.02, z - 0.9), (a[0], b[1], z - 0.9), (a[0], b[1], z)]
        g.quad(*(q if s < 0 else q[::-1]), 'rubble', hx('6a5a4a'), n=(-s, 0, 0))
    g.quad((-w / 2, 1.03, z), (w / 2, 1.03, z), (w / 2, 1.03, z - 0.9), (-w / 2, 1.03, z - 0.9), 'rubble', hx('5a4a3a'), n=(0, 1, 0))
    g.quad((-w / 2, 1.02, z - 0.9), (w / 2, 1.02, z - 0.9), (w / 2, 1.8, z - 0.9), (-w / 2, 1.8, z - 0.9), 'plain', hx('2a1408'), n=(0, 0, 1), k=-1.0)
    g.join(flames(0.22, 0.42, seed, 5), mv(0.08, 1.05, z - 0.55))
    for s in (-1, 1):
        g.quad(*[(s * 1.4, y, zz) for y, zz in ((1.02, z), (1.02, 0), (2.2, 0), (2.2, z))][::(1 if s > 0 else -1)], 'rubble', hx('d8cbb4'), n=(s, 0, 0))
    g.box(-1.45, 1.45, 2.2, 2.32, 0, z + 0.08, 'ashlar', CSD, 0.015, skip='k')
    g.quad((-0.9, 2.32, 0.9), (0.9, 2.32, 0.9), (0.45, 3.95, 0.45), (-0.45, 3.95, 0.45), 'plaster', PLC, n=(0, 0.3, 0.95))
    for s in (-1, 1):
        q = [(s * 0.9, 2.32, 0.9), (s * 0.9, 2.32, 0), (s * 0.45, 3.95, 0), (s * 0.45, 3.95, 0.45)]
        g.quad(*(q if s > 0 else q[::-1]), 'plaster', PLC * 0.95, n=(s, 0.3, 0))
    B_(g, (1.2, 0, 1.45), (0.9, 2.5, 1.2), 0.04)
    g.box(0.72, 1.08, 2.42, 2.45, 1.0, 1.4, 'wood', BEA)
    return alive(g)
def stab5(L=5.6, d=2.3):
    """stable: lean-to roof on posts with two boxes; the back wall is z=0, the front +z"""
    g = G()
    r = rnd(3)
    for i in range(3):
        x = -L / 2 + 0.12 + (L - 0.24) * i / 2
        g.box(x - 0.09, x + 0.09, 0, 2.35, d - 0.18, d, 'wood', var(BEA, r), 0.01, skip='b')
        bar(g, (x, 3.12, 0.0), (x, 2.325, d + 0.3), 0.12, 0.14, 'wood', BED)
        bar(g, (x, 1.75, d - 0.09), (x + (0.55 if i < 2 else -0.55), 2.32, d - 0.09), 0.09, 0.10, 'wood', BEA)
    g.box(-L / 2, L / 2, 2.32, 2.48, d - 0.18, d, 'wood', BEA)
    P = np.array([[(x, 3.22 - 0.31 * z, z) for x in np.linspace(-L / 2 - 0.25, L / 2 + 0.25, 4)] for z in (0.0, (d + 0.45) / 2, d + 0.45)])
    uv = np.array([[(x, 3 - z * 1.05) for x in np.linspace(-L / 2 - 0.25, L / 2 + 0.25, 4)] for z in (0.0, (d + 0.45) / 2, d + 0.45)])
    g.sheet(P, 'rooft', TIL, uv=uv, flip=True)
    g.sheet(P - [0, 0.05, 0], 'wood', BED * 0.9, flip=False)
    g.box(-L / 2 - 0.25, L / 2 + 0.25, 2.28, 2.42, d + 0.42, d + 0.46, 'wood', BED)
    for i in range(1, 2):
        x = -L / 2 + L * i / 2
        for y in (0.35, 0.8, 1.2):
            g.box(x - 0.03, x + 0.03, y, y + 0.16, 0.05, d - 0.2, 'wood', var(BEA, r, 0.14))
    u = atl('straw')
    for i in range(6):
        x, z = (-L / 2 + 0.7 + i * 0.85, 0.7 + 0.8 * (i % 2))
        g.quad((x - 0.8, 0.02 + 0.004 * i, z + 0.4), (x + 0.8, 0.02 + 0.004 * i, z + 0.4), (x + 0.8, 0.02 + 0.004 * i, z - 0.4), (x - 0.8, 0.02 + 0.004 * i, z - 0.4), 'atl', W, uv=u, n=(0, 1, 0), k=2.0)
    return g
def chopk(seed=0):
    """block with an axe and split wood"""
    g = G()
    g.lathe([(0.30, 0), (0.28, 0.46), (0, 0.46)], 'wood', BEA * 1.1, 12)
    B_(g, (0.06, 0.46, 0), (0.48, 0.92, 0.10), 0.035)
    g.box(-0.07, 0.10, 0.42, 0.58, -0.02, 0.03, 'metal', STLM if 'STLM' in globals() else FER * 1.6, 0.0)
    r = rnd(seed)
    for i in range(7):
        a = r.uniform(0, 6.28)
        x, z = (0.62 * math.cos(a), 0.62 * math.sin(a))
        L = G()
        L.box(-0.22, 0.22, 0, 0.09, -0.05, 0.05, 'wood', BEA * r.uniform(0.9, 1.4))
        g.join(L, mv(x, 0, z, ry=r.uniform(0, 6.28)))
    return g
def bench5(seed=0, L=1.8):
    """stone bench"""
    g = G()
    g.box(-L / 2, L / 2, 0.40, 0.50, -0.24, 0.24, 'ashlar', CST, 0.02)
    for s in (-1, 1):
        g.box(s * L * 0.36 - 0.12, s * L * 0.36 + 0.12, 0, 0.40, -0.18, 0.18, 'ashlar', CSD, 0.01, skip='tb')
    return g
def desf5(seed=0):
    """table with a map of the castle, candles and small figures"""
    g = G()
    g.join(tabf(2.6, 3, 1.3, 0, 0)) if 0 else None
    g.box(-1.3, 1.3, 0.74, 0.82, -0.72, 0.72, 'oak', OAK * 1.1, 0.012)
    for x in (-1.1, 1.1):
        for z in (-0.55, 0.55):
            g.box(x - 0.07, x + 0.07, 0, 0.74, z - 0.07, z + 0.07, 'wood', BED, 0.01, skip='tb')
    g.box(-1.1, 1.1, 0.14, 0.24, -0.06, 0.06, 'wood', BED)
    g.quad((-0.9, 0.826, 0.55), (0.9, 0.826, 0.55), (0.9, 0.826, -0.55), (-0.9, 0.826, -0.55), 'cloth', hx('e0cfa0'), n=(0, 1, 0))
    r = rnd(seed)
    g.box(-0.25, 0.25, 0.826, 0.90, -0.2, 0.2, 'ashlar', CST)
    for sx in (-1, 1):
        for sz in (-1, 1):
            g.lathe([(0.05, 0.826), (0.05, 0.98), (0.0, 1.04)], 'ashlar', CST, 8, c=(sx * 0.27, sz * 0.22))
    for i in range(12):
        x, z = (r.uniform(-0.85, 0.85), r.uniform(-0.5, 0.5))
        if abs(x) < 0.36 and abs(z) < 0.3:
            continue
        g.lathe([(0.022, 0.826), (0.016, 0.87), (0.02, 0.89), (0, 0.905)], 'plain', hx(('8c2420', '27556a')[i % 2]), 6, c=(x, z))
    g.join(candl(4, 2, 1.0), mv(1.05, 0.82, 0.4))
    return alive(g)
def screenk(seed=0):
    """folding screen of cloth between rooms"""
    g = G()
    for i in range(3):
        L = G()
        L.box(-0.55, 0.55, 0.12, 1.82, -0.012, 0.012, 'cloth', hx(('a8583a', 'c9a86a', 'a8583a')[i]), skip='')
        for x in (-0.57, 0.57):
            L.box(x - 0.03, x + 0.03, 0, 1.9, -0.03, 0.03, 'wood', BEA, skip='b')
        for y in (0.10, 1.82):
            L.box(-0.55, 0.55, y - 0.03, y + 0.03, -0.025, 0.025, 'wood', BEA)
        a = (0.35, -0.35, 0.35)[i]
        g.join(L, mv(-1.1 + 1.1 * i, 0, 0, ry=a))
    return g
def trough5(seed=0):
    """stone trough with water"""
    g = G()
    g.box(-1.0, 1.0, 0, 0.58, -0.36, 0.36, 'ashlar', CSD, 0.02, skip='bt')
    for q in ((-1.0, 1.0, -0.36, -0.26), (-1.0, 1.0, 0.26, 0.36), (-1.0, -0.88, -0.26, 0.26), (0.88, 1.0, -0.26, 0.26)):
        g.box(q[0], q[1], 0.56, 0.60, q[2], q[3], 'ashlar', CST, skip='b')
    g.quad((-0.88, 0.50, 0.26), (0.88, 0.50, 0.26), (0.88, 0.50, -0.26), (-0.88, 0.50, -0.26), 'water', hx('5c6a58'), n=(0, 1, 0), k=0.9)
    return g
add('tabk5', lambda q, s: tabk5(s), [(0, 0, 1.0, .42, 0, .82)], 1)
add('oven5', lambda q, s: oven5(s), [(0, .62, 1.5, .62, 0, 1.02), (0, .56, 1.42, .56, 1.02, 2.3), (0, .3, .7, .4, 2.3, 4.0)], 0)
add('stab5', lambda q, s: stab5(), [(-2.68, 2.21, .10, .10, 0, 2.4), (0, 2.21, .10, .10, 0, 2.4), (2.68, 2.21, .10, .10, 0, 2.4), (0, 1.1, .05, 1.0, .3, 1.36), (0, 1.3, 3.0, 1.4, 2.6, 3.1)], 1)
add('chopK', lambda q, s: chopk(s), [(0, 0, .28, .28, 0, .46)], 1)
add('bench5', lambda q, s: bench5(s), [(0, 0, .9, .24, 0, .5)], 0)
add('desf5', lambda q, s: desf5(s), [(0, 0, 1.3, .72, .1, .84)], 1)
add('screenK', lambda q, s: screenk(s), [(0, 0, 1.6, .22, 0, 1.9)], 1)
add('trough5', lambda q, s: trough5(s), [(0, 0, 1.0, .36, 0, .58)], 0)
add('tabf5', lambda q, s: tabf(2.4, s, .80, 1., 0), [(0, 0, 1.2, .40, .1, .78)], 1)
add('tabfB', lambda q, s: tabf(2.8, s, .80, .5), [(0, 0, 1.4, .40, .10, .78), (0, .73, 1.3, .15, 0, .45), (0, -.73, 1.3, .15, 0, .45)], 1)
add('tabfK', lambda q, s: tabf(3.4, s + 9, 1.0, 1., 0), [(0, 0, 1.7, .50, .1, .78)], 1)
def stal5(s=0):
    """market stall; the seller of cloth has a tapestry behind"""
    import kit2
    o = kit2.carp
    kit2.carp = lambda k, w, h, *b: tapw(w * 1.3)
    try:
        return stall(2.6, 1.6, ('8c2420', '2a5a70', '5a6a3a', 'a8803c')[s % 4], 'e4d6b4', s % 4, s)
    finally:
        kit2.carp = o
add('stallK', lambda q, s: stal5(s), 'box', 1)
add('ladderK', lambda q, s: ladder(3.0), [], 1)
add('cfireK', lambda q, s: cfire(s), [(0, 0, .42, .42, 0, .4)], 0)
add('logsK', lambda q, s: logs(s), 'box', 1)
add('workbK', lambda q, s: workb(s), 'box', 1)
add('pots5', lambda q, s: pots(s % 4), [(.05, .15, .56, .44, 0, .60)], 0)
add('postw6', lambda q, s: postw(6.05, .30, s % 3, 1.0), [(0, 0, .17, .17, 0, 6.)], 1)
add('postw4', lambda q, s: postw(4.05, .28, s % 3, .8), [(0, 0, .16, .16, 0, 4.)], 1)
