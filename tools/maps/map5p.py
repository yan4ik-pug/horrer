"""«Фортеця»: signs, more kinds, lake, mountains, autumn forest, village and second castle far away"""
from facf import *
from kitw import VN, ss, fbm, ridge, rocky, rockwall, vnorm
from kit3 import *
from place import groundy
import place, arch

def R_(a):
    return math.radians(a)
C_ = lambda *a: [a]

def _p(M, k, x, z, a, y, dx, dz, da=0.0, **kw):
    c, s = (math.cos(R_(a)), math.sin(R_(a)))
    return M.prop(k, x + dx * c + dz * s, z - dx * s + dz * c, a + da, y=y, **kw)
I = lambda r, n: int(r.integers(n))

# round towers: x, z, radius, height, foot, kind of roof, number, more
TOWERS = [(-9.6, 48.0, 2.5, 12.6, 0, 1, 0, {}), (9.6, 48.0, 2.5, 12.6, 0, 1, 1, {}), (-57.0, 43.4, 3.4, 11.5, 0, 1, 2, {}), (56.0, 43.4, 3.4, 11.5, 0, 1, 3, {}), (-53.9, 5.0, 3.0, 12.6, 0, 1, 4, {}), (44.6, 9.2, 2.6, 13.4, 0, 1, 5, {}), (-0.6, 9.4, 1.9, 13.6, 0, 2, 6, dict(foot=0.25)), (14.6, 9.4, 1.9, 13.6, 0, 2, 7, dict(foot=0.25)),
          (-54.0, -25.0, 3.2, 12.0, 1.6, 1, 8, {}), (-54.0, -47.0, 3.2, 12.0, 1.6, 1, 9, {}), (54.0, -60.0, 3.2, 14.0, 1.6, 1, 10, {}), (-18.0, -60.0, 3.0, 17.0, 1.6, 1, 11, {}), (18.0, -60.0, 3.0, 17.0, 1.6, 1, 12, {})]

def tres(M):
    """nothing is hung on the walls where a round tower stands"""
    M.towers = [q[:3] for q in TOWERS]
    for p in M.panels:
        if p.kind != 'w':
            continue
        for x, z, R, *_ in TOWERS:
            c = np.array([x - p.O[0], 0, z - p.O[2]])
            d = c[0] * p.Nn[0] + c[2] * p.Nn[2]
            u = c[0] * p.R[0] + c[2] * p.R[2]
            q = R + 0.55
            if abs(d) < q:
                h = math.sqrt(q * q - d * d) + 0.1
                if u + h > p.us[0] and u - h < p.us[-1]:
                    p.det.append((u - h, u + h, p.vs[0] - 1, p.vs[-1] + 1))

def wfrm(M):
    """open windows of the houses: place of the frame outside, reserved on the wall"""
    import map5 as m
    M.wfr = []
    A = [q['y1'] >= arch.SKY - 1 and q['tag'] != 'hall' if q['a'] else False for q in M.ops]
    def out(x, y, z):
        i, j, k = (int(np.searchsorted(a, v)) - 1 for a, v in ((M.X, x), (M.Y, y), (M.Z, z)))
        if not (0 <= i < M.nx and 0 <= j < M.ny and 0 <= k < M.nz):
            return True
        return not M.sol[i, j, k] and (M.air_[i, j, k] < 0 or A[M.air_[i, j, k]])
    for x0, z0, x1, z1, y, h, ar, k, lit, gl in m.GLZ:
        if gl == 1 or ar:
            continue
        ex = m.arch_ax((x0, z0, x1, z1), y, h, M)
        xc, zc = ((x0 + x1) / 2, (z0 + z1) / 2)
        w = round((x1 - x0) if ex == 'z' else (z1 - z0), 3)
        for sg in (-1, 1):
            f = ((z0, z1) if ex == 'z' else (x0, x1))[sg > 0]
            P = (xc, y + h / 2, f + sg * .2) if ex == 'z' else (f + sg * .2, y + h / 2, zc)
            if not out(*P):
                continue
            for p in M.panels:
                if p.kind != 'w' or p.sg != sg or p.ax != (2 if ex == 'z' else 0) or abs(p.at - f) > 1e-3 or p.s.st not in ('timb', 'town'):
                    continue
                d = np.array([(xc if ex == 'z' else f) - p.O[0], 0, (f if ex == 'z' else zc) - p.O[2]])
                u = float(d @ p.R)
                if not (p.us[0] < u < p.us[-1] and p.vs[0] - .1 < y + h / 2 < p.vs[-1] + .1):
                    continue
                p.det.append((u - w - .16, u + w + .16, y - .3, y + h + .2))
                M.wfr.append((xc if ex == 'z' else f, y, f if ex == 'z' else zc, {('z', 1): 0., ('z', -1): math.pi, ('x', 1): math.pi / 2, ('x', -1): -math.pi / 2}[(ex, sg)], w, h, p.s.shut))
                break

def pre(M):
    tres(M)
    wfrm(M)
    F = M.fix
    dc = lambda k, w, h=None, t=None, r=0: lambda s, p, u, v: (s.decal(p, u, v, w, h or w, k, None, hx(t) if t else W, rot=r), p.det.append((u - w / 2 - 0.1, u + w / 2 + 0.1, v - 0.1, v + (h or w) + 0.1)))
    # letters of the two places
    for x, z, y, sd, k, w in ((-30.6, -16.4, 3.2, 'w', 'A', 1.5), (-20.4, -14.6, 3.3, 'w', 'A', 1.7), (-20.4, 11.0, 2.4, 'n', 'A', 1.7), (-16.0, -3.6, 3.4, 'e', 'A', 1.7), (-43.4, 21.4, 1.3, 'w', 'A', 1.2), (-36.4, -46.0, 2.9, 's', 'A', 1.6), (-22.6, -46.0, 2.9, 'n', 'A', 1.6),
                              (22.0, -11.6, 3.3, 'w', 'B', 1.7), (15.0, -13.4, 3.4, 'e', 'B', 1.7), (39.6, -29.0, 3.2, 's', 'B', 1.5), (44.2, 28.2, 1.3, 'e', 'B', 1.2), (45.0, -7.2, 3.0, 'e', 'B', 1.5), (16.0, -35.0, 3.0, 'w', 'B', 1.5)):
        F(x, z, y, sd, dc(k, w))
    # boards over the doors
    sg = lambda k, w=2.3: lambda s, p, u, v: (s.put(('brd', k, w), lambda: brd(k, w), onw(p, u, v, 0.02), lm=0), p.det.append((u - w / 2 - 0.1, u + w / 2 + 0.1, v - 0.1, v + w * 0.3 + 0.1)))
    for x, z, y, sd, k in ((-12.0, 31.4, 2.92, 'e', 's_kor'), (-19.2, 36.0, 3.0, 's', 's_kor'), (12.0, 31.1, 3.62, 'w', 's_kuz'), (29.4 - 0.9, 18.0, 2.92, 'n', 's_zbr'), (47.6, 24.2, 3.0, 'w', 's_pek'), (-49.2, 27.2, 3.0, 'e', 's_mly')):
        F(x, z, y, sd, sg(k))

def brd(k, w=2.3):
    """painted board on a wall"""
    g = G()
    h = w * 52 / 176
    g.box(-w / 2 - 0.05, w / 2 + 0.05, -0.05, h + 0.05, 0, 0.05, 'wood', BEA, 0.012, skip='k')
    g.quad((-w / 2, 0, 0.056), (w / 2, 0, 0.056), (w / 2, h, 0.056), (-w / 2, h, 0.056), 'atl', W, uv=atl(k), k=0.1)
    return g
# ---------------------------------------------------------------- land around
SITE = (-57.0, -70.0, 56.0, 62.0)
N_ = [VN(51 + i) for i in range(8)]

def shore(z):
    z = np.asarray(z, float)
    return -59.6 - 0.62 * np.maximum(-76 - z, 0) - 1.2 * np.maximum(z - 66, 0) + 3.0 * N_[0](z / 11.0, z * 0 + 2.2) * ss(72, 88, np.abs(z + 4))

def lake(x, z):
    """>0 in the lake: metres to its shore"""
    x = np.asarray(x, float)
    z = np.asarray(z, float)
    w = x + 186 + 11 * N_[1](z / 34, z * 0 + 3.3)
    s = 132 + 9 * N_[1](x / 30, x * 0 + 8.1) - z
    n = z + 206 + 10 * N_[2](x / 28, x * 0 + 1.7)
    return np.minimum(np.minimum(shore(z) - x, w), np.minimum(s, n))

def dsite(x, z):
    return np.hypot(np.maximum(np.maximum(SITE[0] - x, x - SITE[2]), 0), np.maximum(np.maximum(SITE[1] - z, z - SITE[3]), 0))
HILLS = [(128.0, 104.0, 15.0, 30.0), (150.0, -70.0, 21.0, 36.0), (62.0, 152.0, 9.0, 34.0)]
WL = -6.0

def height(x, z):
    """meadows at the castle, hills in the east and south, high mountains in the north and behind the lake"""
    x = np.asarray(x, float)
    z = np.asarray(z, float)
    ds = dsite(x, z)
    L = lake(x, z)
    h = (4.2 * (0.5 + 0.5 * N_[3](x / 38, z / 38)) + 1.2 * N_[4](x / 13, z / 13)) * ss(5, 42, ds) + ds * 0.028
    q = z * 0.92 + 0.22 * np.abs(x - 10)
    mN = ss(-96, -216, z + 10 * N_[6](x / 45, z * 0 + 0.7)) * ss(-190, -120, x + 0.25 * z)
    hN = mN * (30 + 118 * ridge(N_[5], x / 88 + 0.3, z / 88, 4) ** 1.25)
    mW = ss(-184, -244, x + 7 * N_[6](z / 33, z * 0 + 4.4))
    hW = mW * (20 + 100 * ridge(N_[5], x / 84 + 5.0, z / 84, 4) ** 1.15)
    mE = ss(74, 240, x)
    hE = mE * (12 + 40 * (0.5 + 0.5 * fbm(N_[6], x / 80, z / 80, 3)) + 26 * ss(-20, -160, z))
    mS = ss(100, 244, z)
    hS = mS * (8 + 20 * (0.5 + 0.5 * fbm(N_[7], x / 70, z / 70, 3)))
    h = h + np.maximum(np.maximum(hN, hW), np.maximum(hE, hS)) + 0.35 * np.minimum(np.maximum(hN, hW), np.maximum(hE, hS))
    for a, b, e, r in HILLS:
        h = h + e * np.exp(-(((x - a) / r) ** 2 + ((z - b) / r) ** 2) * 1.6)
    k = ss(0, 30, -L)
    b = WL - 0.5 + 0.9 * ss(0, 3, -L) + 6.0 * ss(2, 20, -L)
    h = np.where(L > 0, WL - 0.6 - np.minimum(L * 0.3, 3.0), h * k + np.minimum(b, h + 3) * (1 - k))
    return h - 0.32

def road(x, z):
    """metres to the middle of the road that leads south from the camp, and of the one to the village"""
    a = np.abs(x - 7 * np.sin((z - 60) / 26.0)) + 50 * (z < 60)
    return a

def grid_(a, b, n0, n1, st, g=1.14, mx=11.0):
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

def field(X, Z, keep, tile=8, seed=3):
    x, z = np.meshgrid(X, Z, indexing='ij')
    r = np.random.default_rng(seed)
    jx = np.minimum(np.diff(X, prepend=X[0] - 9)[:, None], np.diff(X, append=X[-1] + 9)[:, None])
    jz = np.minimum(np.diff(Z, prepend=Z[0] - 9)[None], np.diff(Z, append=Z[-1] + 9)[None])
    x = np.clip(x + r.uniform(-0.22, 0.22, x.shape) * jx, -248, 248)
    z = np.clip(z + r.uniform(-0.22, 0.22, x.shape) * jz, -248, 248)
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
    H = V[:, 1]
    P = V[:, [0, 2]]
    # grass by slope and height; snow on the tops
    nz_ = N_[2](P[:, 0] / 17, P[:, 1] / 17)
    gr = np.clip(ss(0.55, 0.86, vn[:, 1]) * ss(64, 40, H + 9 * nz_) + 0.25 * ss(30, 12, H), 0, 1)
    sn = ss(44, 60, H + 6 * nz_ + 22 * (vn[:, 1] - 0.62))
    L = lake(P[:, 0], P[:, 1])
    gr = gr * ss(-1.0, -7.0, L)
    t = 0.90 + 0.13 * N_[1](P[:, 0] / 23, P[:, 1] / 23)
    au = 0.5 + 0.5 * N_[4](P[:, 0] / 31 + 9, P[:, 1] / 31)
    tg = np.stack([t * (1.10 + 0.22 * au), t * (1.0 + 0.02 * au), t * (0.66 - 0.10 * au)], 1)
    rd = ss(3.2, 1.6, road(P[:, 0], P[:, 1]))[:, None]
    tg = tg * (1 - rd) + np.array([1.25, 0.98, 0.72]) * rd
    tr = np.stack([t * 0.80, t * 0.78, t * 0.76], 1)
    T_ = tr * (1 - gr[:, None]) + tg * gr[:, None]
    T_ = T_ * (1 - sn[:, None]) + np.array([1.30, 1.30, 1.30]) * sn[:, None]
    gr = gr * (1 - sn)
    K = np.concatenate([I_ // tile * 1000 + J // tile] * 2)
    fs = sn[F].min(1) > 0.72
    o = []
    for k in np.unique(K):
        for s_ in (0, 1):
            f = F[(K == k) & (fs == s_)]
            if not len(f):
                continue
            c0 = V[f].mean((0, 1))
            far = max(abs(c0[0]), abs(c0[2])) > 95
            if s_:
                g = G()
                u, j = np.unique(f, return_inverse=True)
                g.add(V[u], vn[u], V[u][:, [0, 2]] * 0.10, j.reshape(-1, 3), 'plaster', np.tile([1.22, 1.26, 1.30], (len(u), 1)))
                g.fin()
            else:
                g = rocky(V, f, gr, flat=0.45 if far else 0.12, wide=far)
                q = f[np.linalg.norm(np.cross(V[f[:, 1]] - V[f[:, 0]], V[f[:, 2]] - V[f[:, 0]]), axis=1) > 1e-6]
                g.T = T_[q].reshape(-1, 3)
            o.append(g)
    return o, len(F)
TRE = ('trM', 'trB', 'trO', 'trR', 'fir1', 'fir2')

def ftree(k=0, seed=0):
    """tree of the far forest, 1 m high: two pictures crossed, seen from both sides"""
    g = G()
    r = rnd(seed + 60)
    u = atl(TRE[k])
    w = 0.80 if k < 4 else 0.62
    w *= 0.86 if k == 1 else 1.0
    a0 = r.random() * 3.14
    for i in range(2):
        a = a0 + i * 1.5708
        h = np.array([math.cos(a), 0, math.sin(a)]) * w / 2
        P = [-h, h, h + [0, 1, 0], -h + [0, 1, 0]]
        n = np.array([math.sin(a), 0, -math.cos(a)])
        U = u if (seed + i) % 2 else u[[1, 0, 3, 2]]
        for sg in (1, -1):
            N = np.array([n * sg * 0.55 + [0, 0.55, 0]] * 2 + [n * sg * 0.45 + [0, 0.9, 0]] * 2)
            N /= np.linalg.norm(N, axis=1)[:, None]
            g.add(P, N, U, [(0, 1, 2), (0, 2, 3)] if sg < 0 else [(0, 2, 1), (0, 3, 2)], 'atl', np.array([(0.72, 0.72, 0.72)] * 2 + [(1.06, 1.06, 1.06)] * 2), k=2.0)
    return g

def fhouse(seed=0):
    """house of the far village: 8 x 5.6 m"""
    g = G()
    r = rnd(seed + 5)
    w, d, h, q = (r.uniform(6.5, 10), r.uniform(5, 6.4), r.uniform(2.8, 4.6), r.uniform(3.2, 4.4))
    c = hx((PLC, 'e6c592', 'd9a98a', 'e2d8c4')[seed % 4]) if seed % 4 else np.asarray(PLC, float)
    g.box(-w / 2, w / 2, -3, h, -d / 2, d / 2, 'plaster', c, skip='tb')
    e = 0.5
    for sg in (1, -1):
        P = [(-w / 2 - e, h - 0.3, sg * (d / 2 + e)), (w / 2 + e, h - 0.3, sg * (d / 2 + e)), (w / 2 + e, h + q, 0), (-w / 2 - e, h + q, 0)]
        n = np.array([0, d / 2, sg * q])
        g.quad(*(P if sg > 0 else P[::-1]), 'rooft', TIL * (0.9 + 0.2 * r.random()), n=tuple(n / np.linalg.norm(n)))
    for sg in (-1, 1):
        V = [(sg * w / 2, h, -d / 2), (sg * w / 2, h, d / 2), (sg * w / 2, h + q, 0)]
        g.add(V, np.tile((sg, 0, 0), (3, 1)), [(p[2], p[1]) for p in V], [(0, 2, 1) if sg > 0 else (0, 1, 2)], 'plaster', c)
        for z in (-d * 0.25, d * 0.25):
            g.box(*sorted((sg * w / 2, sg * (w / 2 + 0.05))), 0.9, 2.0, z - 0.4, z + 0.4, 'plain', hx('2c3436'), skip='tb')
    for x in np.linspace(-w / 2, w / 2, 5):
        for sg in (-1, 1):
            g.box(x - 0.10, x + 0.10, 0, h, *sorted((sg * d / 2, sg * (d / 2 + 0.05))), 'wood', BEA, skip='tb')
    for x in np.linspace(-w / 2, w / 2, 5)[:-1] + w / 8:
        for sg in (-1, 1):
            r.random() < 0.7 and g.box(x - 0.42, x + 0.42, h - 1.9, h - 0.8, *sorted((sg * d / 2, sg * (d / 2 + 0.06))), 'plain', hx('2c3436'), skip='tb')
    g.box(w * 0.2, w * 0.2 + 0.8, h, h + q + 0.9, -0.9, -0.1, 'rubble', W * 0.9, skip='b')
    return g

def fkeep(seed=0):
    """second castle on a hill: keep, three round towers with cones, walls"""
    g = G()
    c = np.asarray(CST, float) * 0.94

    def mer(x0, z0, x1, z1, y, w=0.7):
        L = math.hypot(x1 - x0, z1 - z0)
        n = max(2, int(L / 2.0))
        for i in range(n):
            t = (i + 0.5) / n
            x, z = (x0 + (x1 - x0) * t, z0 + (z1 - z0) * t)
            g.box(x - 0.55, x + 0.55, y, y + 1.3, z - 0.55, z + 0.55, 'castle', c, skip='b')
    g.box(-6, 6, -6, 19, -5, 5, 'castle', c, skip='b')
    [mer(*q, 19) for q in ((-5.4, -4.4, 5.4, -4.4), (-5.4, 4.4, 5.4, 4.4), (-5.4, -4.4, -5.4, 4.4), (5.4, -4.4, 5.4, 4.4))]
    P = [(-17, -12), (15, -14), (19, 9), (-3, 16), (-19, 7)]
    for i, (x, z) in enumerate(P):
        H = (15, 19, 14, 16, 21)[i]
        R = (3.4, 3.0, 3.6, 3.2, 3.0)[i]
        g.lathe([(R * 1.12, -8), (R, 1), (R, H - 1.6), (R * 1.16, H - 0.8), (R * 1.16, H + 0.8), (R * 0.9, H + 0.8)], 'castle', c, 12, c=(x, z))
        g.lathe([(R * 1.32, H + 0.7), (0.02, H + R * 2.9)], 'rooft', TIL, 12, c=(x, z))
        a, b = P[(i + 1) % 5]
        L = math.hypot(a - x, b - z)
        an = math.atan2(-(b - z), a - x)
        W_ = G()
        W_.box(-L / 2, L / 2, -8, 9.5, -0.8, 0.8, 'castle', c * 0.97, skip='b')
        n = int(L / 2.2)
        for j in range(n):
            q = -L / 2 + L * (j + 0.5) / n
            W_.box(q - 0.6, q + 0.6, 9.5, 10.8, -0.8, -0.2, 'castle', c, skip='b')
        g.join(W_, mv((x + a) / 2, 0, (z + b) / 2, ry=an))
    for x, z, s in ((-2.5, 5.02, 1), (2.5, 5.02, 1), (-2.5, -5.02, -1), (2.5, -5.02, -1)):
        for y in (7, 13):
            g.box(x - 0.4, x + 0.4, y, y + 1.9, min(z, z + 0.04 * s), max(z, z + 0.04 * s), 'plain', hx('14130f'), skip='tb')
    g.lathe([(0.10, 19), (0.10, 27)], 'wood', BEA, 5)
    g.sheet(np.array([[(0.1, 26.6, 0), (3.2, 26.2, 0.4), (5.4, 26.4, -0.2)], [(0.1, 24.4, 0), (3.2, 24.2, 0.4), (5.4, 24.6, -0.2)]]), 'cloth', hx('8c2420'), two=True)
    return g

def windm(seed=0):
    """windmill on a hill"""
    g = G()
    g.lathe([(3.9, -3), (3.7, 0), (2.7, 9), (2.7, 9.3)], 'plaster', PLC, 12)
    g.lathe([(3.1, 9.2), (3.0, 9.8), (2.2, 11.4), (0.02, 12.6)], 'rooft', TIL * 0.9, 12)
    g.box(-0.8, 0.8, 0, 2.3, -3.72, -3.4, 'wood', BEA, skip='b')
    for y, a in ((3.4, 0.5), (6.2, -0.7), (5.0, 2.4)):
        R = 3.7 - y / 9.0
        L = G()
        L.box(-0.35, 0.35, -0.5, 0.5, R - 0.05, R + 0.04, 'plain', hx('2c3436'), skip='tb')
        g.join(L, mv(0, y, 0, ry=a))
    S = G()
    S.tube([(0, 0, 1.6), (0, 0, -0.5)], 0.16, 'wood', BEA, 6)
    for i in range(4):
        L = G()
        L.box(-0.07, 0.07, 0, 7.4, -0.06, 0.06, 'wood', BEA, skip='b')
        L.quad((0.1, 1.2, 0.0), (1.5, 1.2, 0.12), (1.5, 7.2, 0.12), (0.1, 7.2, 0.0), 'cloth', hx('d8c8a4'))
        L.quad((0.1, 7.2, -0.02), (1.5, 7.2, 0.10), (1.5, 1.2, 0.10), (0.1, 1.2, -0.02), 'cloth', hx('b8a884'))
        for y in np.arange(1.2, 7.3, 1.0):
            L.box(-0.02, 1.55, y - 0.04, y + 0.04, -0.03, 0.03, 'wood', BEA, skip='lr')
        S.join(L, mv(0, 0, 0, rz=i * math.pi / 2 + 0.3))
    g.join(S, mv(0, 10.2, -3.4))
    return g

def sailb(seed=0):
    """small boat with a sail"""
    g = G()
    n = 7
    s = np.linspace(0, 1, n)
    b = 0.85 * np.sin(np.pi * np.clip(s * 0.86 + 0.08, 0, 1)) ** 0.7
    P = np.array([[(-b[i], 0.55 + 0.5 * abs(s[i] - 0.45) ** 1.6, -3 + 6 * s[i]), (-b[i] * 0.7, -0.1, -3 + 6 * s[i]), (0, -0.3, -3 + 6 * s[i]), (b[i] * 0.7, -0.1, -3 + 6 * s[i]), (b[i], 0.55 + 0.5 * abs(s[i] - 0.45) ** 1.6, -3 + 6 * s[i])] for i in range(n)])
    g.sheet(P, 'wood', BEA * 1.1, two=True)
    g.tube([(0, 0, -0.4), (0, 6.2, -0.5)], 0.06, 'wood', BEA, 5)
    c = hx(('e6dcc4', 'b8452a')[seed % 2])
    A = np.array([[(0.5 * math.sin(3.14 * v) * u * 0.9, 1.0 + 4.9 * v, -0.4 + u * 3.1 * (1 - v * 0.96)) for u in np.linspace(0, 1, 4)] for v in np.linspace(0, 1, 5)])
    g.sheet(A, 'cloth', c, two=True)
    g.tube([(0, 0.95, -0.4), (0, 0.95, 2.8)], 0.04, 'wood', BEA, 4)
    return g

def ftent(seed=0):
    """tent of the camp behind the fence"""
    g = G()
    c = hx(('8c2420', '2a5a70', 'a8803c', 'd8c8a0')[seed % 4])
    n = 10
    for i in range(n):
        a, b = 6.2832 * i / n, 6.2832 * (i + 1) / n
        P = lambda q, R, y: (R * math.cos(q), y, R * math.sin(q))
        t = c if i % 2 else hx('e4d6b4')
        m = (a + b) / 2
        g.quad(P(b, 2.4, 0), P(a, 2.4, 0), P(a, 2.6, 2.0), P(b, 2.6, 2.0), 'cloth', t, n=(math.cos(m), 0.1, math.sin(m)))
        g.add([P(b, 2.8, 1.9), P(a, 2.8, 1.9), (0, 4.6, 0)], np.tile((math.cos(m) * 0.6, 0.8, math.sin(m) * 0.6), (3, 1)), [(0, 0), (1, 0), (0.5, 2)], [(0, 1, 2)], 'cloth', t * 1.05)
    g.tube([(0, 4.4, 0), (0, 5.6, 0)], 0.05, 'wood', BEA, 4)
    return g

def land(M):
    # rock under the walls at the lake
    path = [(-46.0, -86.0), (-61.4, -74.0), (-61.6, -30.0), (-62.4, 4.0), (-62.0, 40.0), (-61.4, 66.0), (-48.0, 82.0)]
    pcs = rockwall(path, 5.6, 8, step=2.6, piece=14, taper=(10, 12), back=4.0, lean=0.34, amp=1.7, line=0)
    for i, g in enumerate(pcs):
        g.fin()
        g.T = g.T / hx('c6ccd6') * hx('b0aa9c')
        g.U = g.U * 0.5
        M.put(('uniq', 'cliff', i), lambda g=g: g, mv(0, WL - 0.6, 0))
    keep = lambda x, z: ~((x > SITE[0] + 7) & (x < SITE[2] - 7) & (z > SITE[1] + 7) & (z < SITE[3] - 7)) & (lake(x, z) < 14.0)
    T, n = field(grid_(-247, 247, -66, 66, 6.6), grid_(-247, 247, -72, 66, 6.6), keep)
    for i, g in enumerate(T):
        M.put(('uniq', 'field', i), lambda g=g: g, mv())
    H = lambda x, z: float(height(np.array(float(x)), np.array(float(z))))
    big = lambda k, f, x, z, a, dy=0.0, s=1.0: M.put(('uniq',) + k, f, mv(x, H(x, z) + dy, z, ry=R_(a), s=s))
    big(('fkeep',), fkeep, 150.0, -70.0, 24, -2.0)
    big(('windm',), windm, 128.0, 104.0, 118, -0.6)
    big(('windm2',), lambda: windm(1), 62.0, 152.0, 160, -0.6)
    V_ = [(98, 34, 10, 0), (108, 22, 80, 1), (112, 42, 20, 2), (122, 30, -60, 3), (104, 52, 95, 4), (124, 48, 30, 5), (92, 50, 70, 6), (134, 38, 10, 7), (116, 10, 40, 0), (100, 8, -20, 5), (118, 60, 100, 2), (138, 22, 70, 6)]
    for i, (x, z, a, s) in enumerate(V_):
        M.put(('uniq', 'fhouse', s), lambda s=s: fhouse(s), mv(x, H(x, z), z, ry=R_(a)))
    for i, (x, z, s) in enumerate(((-15, 69, 0), (-27, 74, 1), (13, 71, 2), (24, 77, 0), (-4, 82, 3), (33, 70, 1))):
        M.put(('uniq', 'ftent', s), lambda s=s: ftent(s), mv(x, H(x, z), z, ry=i * 1.1))
    for i, (x, z, a) in enumerate(((-104, 8, 40), (-132, -46, 70), (-92, 74, -30))):
        M.put(('uniq', 'sailb', i % 2), lambda i=i: sailb(i % 2), mv(x, WL + 0.1, z, ry=R_(a)))
    # forest
    r = np.random.default_rng(21)
    C = {}
    lib = {(k, i): ftree(k, i).fin() for k in range(6) for i in range(3)}
    m = 0
    Pn = {}
    NT = VN(77)
    n0 = 60000
    R = 66 + 188 * r.random(n0) ** 0.85
    a = r.uniform(0, 6.2832, n0)
    x, z = (R * np.cos(a) * 1.08, R * np.sin(a) * 1.05)
    ds = dsite(x, z)
    L = lake(x, z)
    y = height(x, z)
    sl = np.abs(height(x + 3, z) - height(x - 3, z)) + np.abs(height(x, z + 3) - height(x, z - 3))
    f = NT(x / 26.0, z / 26.0)
    ok = (ds > 6) & (np.maximum(np.abs(x), np.abs(z)) < 243) & (L < -4) & (y < 56) & (road(x, z) > 4) & (sl < np.where(x < -170, 13.0, 9.5)) & (np.hypot(x - 150, z + 70) > 26) & (np.hypot(x - 128, z - 104) > 11) & (np.hypot(x - 62, z - 152) > 11) & ~((z > 60) & (np.abs(x) < 42) & (z < 92))
    for q in V_:
        ok &= np.hypot(x - q[0], z - q[1]) > 9
    ok &= (f > np.where(ds < 60, 0.05, -0.35)) | (r.random(n0) < 0.10)
    con = r.random(n0) < 0.12 + 0.80 * ss(14, 42, y)
    s = r.uniform(6.5, 10.5, n0) * np.where(ds < 60, 1, np.where(ds < 120, 1.2, 1.5)) * np.where(con, 1.25, 1)
    kd = np.where(con, 4 + r.integers(0, 2, n0), np.clip(np.round(1.5 + 2.2 * NT(x / 19.0 + 40, z / 19.0) + r.normal(size=n0) * 0.8), 0, 3)).astype(int)
    for i in np.where(ok)[0]:
        X, Z, S_ = float(x[i]), float(z[i]), float(s[i])
        k = (int(X // 14), int(Z // 14))
        if any((math.hypot(X - p[0], Z - p[1]) < 0.36 * (S_ + p[2]) * (0.72 if con[i] else 1) for a_ in (-1, 0, 1) for b_1 in (-1, 0, 1) for p in Pn.get((k[0] + a_, k[1] + b_1), ()))):
            continue
        Pn.setdefault(k, []).append((X, Z, S_))
        g = C.setdefault((int((X + 400) // 58), int((Z + 400) // 58)), G())
        g.join(lib[(int(kd[i]), I(r, 3))], mv(X, float(y[i]) - S_ * 0.03, Z, ry=float(r.uniform(0, 6.28)), s=S_), t=np.array([1.0, 1.0, 1.0]) * float(r.uniform(0.84, 1.1)) * (0.94 if ds[i] < 80 else 0.86))
        m += 1
        if m >= 1500:
            break
    for k, g in C.items():
        M.put(('uniq', 'forest') + k, lambda g=g: g, mv())
    print('far trees', m, sum((len(g.F) if not isinstance(g.F, list) else 0 for g in C.values())), 'field', n, 'cliff', sum((len(g.F) for g in pcs)))

def _sea():
    X = [-206, -196, -184, -171, -156, -142, -129, -117, -106, -96, -88, -81, -75.5, -71, -67.5, -65, -63, -61.4, -60, -58.6, -57.2, -56.2]
    Z = [-226, -208, -192, -177, -163, -150, -138, -127, -117, -108, -100, -93, -87, -82] + list(np.arange(-78, 72.1, 5.0)) + [76, 81, 87, 94, 102, 111, 121, 132, 144]
    return dict(y=WL, X=X, Z=Z, on=lambda x, z: lake(x, z) > -5.0, clear=lambda x, z: np.zeros(np.shape(x)))

class _L(dict):
    """made when it is asked for the first time"""

    def __getitem__(s, k):
        if not dict.__len__(s):
            dict.update(s, _sea())
        return dict.__getitem__(s, k)

    def __contains__(s, k):
        s['y']
        return dict.__contains__(s, k)
SEA = _L()
SOFT = {'bushf', 'bushF', 'creepw', 'creepu', 'hams', 'cabbr', 'autt', 'auttB', 'auttS', 'birch', 'candl', 'flow', 'gras', 'fernf', 'fall', 'tentR', 'tentRs', 'big', 'pumpk', 'sheaf', 'wheel', 'wheelS'}
