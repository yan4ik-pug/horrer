"""«Фортеця»: castle over a mountain lake in autumn: camp of the besiegers, town at the foot of the wall, moat, great hall, chapel, cannon yard"""
import themec
themec.use()
from facf import *
from kitw import VN, ss, fbm, ridge, rocky, rockwall, hfield, vnorm
import place
from map5p import pre, SOFT, SEA
from map5q import props
DOORS = {}
CLO = 'old'
MUD = spec('mud', 'ffffff')
GRS = spec('grass', 'ffffff')
CBG = spec('cobble', 'ffffff', b='grass')
CBM = spec('cobble', 'f2ebe0', b='mud')
MDG = spec('mud', 'fffaf0', b='grass')
FLG = spec('ashlar', 'cdc4b2')
CSF = spec('castle', 'bdb5a4')
WDF = spec('wood', 'b59a7a')
PLW = spec('wood', '9c8468')
STN = spec('ashlar', 'd6cebd')
CAS = spec('castle', CST, b='rubble', dmg=0.42, st='cast', pdoor=0.12)
CAG = spec('castle', 'e6dfcf', b='rubble', dmg=0.5, st='cast', corb=1, pdoor=0, pwin=0.05, ploop=0.4, pban=0.2, pg=0.15)
DON = spec('castle', 'f6efdf', b='rubble', dmg=0.4, st='cast', corb=1, pwin=0.1, pban=0.14, pg=0.35)
HAL = spec('castle', 'f3ead8', b='rubble', dmg=0.4, st='cast', cr=0, pwin=0.12, pban=0.16, pg=0.3)
PAL = spec('plaster', 'ead9b8', b='castle', dmg=0.7, st='cast', cr=0, pdoor=0.24, pwin=0.36, ploop=0, pban=0.14, pg=0.2)
CAO = spec('castle', 'd9d2c2', b='rubble', dmg=0.4, st='cast', cr=0, pdoor=0.12)
MOW = spec('rubble', 'cfc6b2', st='cast', pdoor=0, pwin=0, ploop=0, pban=0, pg=0.25, cr=0)
RUB = spec('rubble', 'ebe1cf', st='low')
CAB = spec('castle', 'e6dfcf', b='rubble', dmg=0.5, st='cast', cr=0, pdoor=0, pwin=0.05, ploop=0.4, pban=0.3, pg=0.3)
BRK = spec('rubble', 'd8cbb4')
HS1 = spec('plaster', PLC, b='rubble', dmg=0.86, st='town', shut='6d7a4a', pdoor=0.3)
HS2 = spec('plaster', PLO, b='rubble', dmg=0.86, st='town', shut='4a6a72', pdoor=0.3)
HS3 = spec('plaster', PLR, b='rubble', dmg=0.9, st='town', shut='7a5a3a', pdoor=0.34)
HS4 = spec('rubble', 'f0e6d4', st='town', shut='8a4a32', pdoor=0.34)
TM1 = spec('plaster', 'f0e4ca', b='rubble', dmg=0.62, st='timb', shut='6d7a4a')
TM2 = spec('plaster', 'e6c592', b='rubble', dmg=0.62, st='timb', shut='4a6a72')
TM3 = spec('plaster', 'd9a98a', b='rubble', dmg=0.62, st='timb', shut='7a5a3a')
TM5 = spec('plaster', 'e8d8b4', b='rubble', dmg=0.62, st='timb', shut='8a4a32')
TM4 = spec('plaster', 'e8e0cc', b='rubble', dmg=0.62, st='timb', shut='8a4a32', foot=1, pdoor=0.12)
IWP = spec('plaster', 'eadfc8', b='rubble', dmg=0.8, bands=(1.1, '9a6a48', '5a4030'))
IWT = spec('plaster', 'e6d3ae', b='rubble', dmg=0.74)
IWC = spec('castle', 'd2cab9')
IWH = spec('castle', 'e2d9c6')
IWR = spec('rubble', 'c6bba8')
CLB = spec('wood', '8f7458', beam='x')
CLY = spec('wood', '8f7458', beam='y')
CLV = spec('castle', 'b3ab9a')
CLR = spec('rubble', 'a59b8a')
RFT = spec('rooft', 'ffffff')
TF = dict(wood=(0.96, 1.01, 1.07))
near_of = None

def near_of(M):
    B = np.array([q['b'] for q in M.play])

    def near(p):
        a = p.O + p.R * p.us[0] + (p.Up * p.vs[0] if p.kind != 'w' else 0)
        b = p.O + p.R * p.us[-1] + (p.Up * p.vs[-1] if p.kind != 'w' else 0)
        x0, x1 = sorted((a[0], b[0]))
        z0, z1 = sorted((a[2], b[2]))
        d = np.hypot(np.maximum(np.maximum(B[:, 0] - x1, x0 - B[:, 2]), 0), np.maximum(np.maximum(B[:, 1] - z1, z0 - B[:, 3]), 0)).min()
        return 1 - d / 9.0
    return near
CR = []
GLZ = []
HOUSES = []

def layout():
    M = Map(23, base=-4.0)
    Z = M.zone
    A = M.air
    S = M.solid
    DOORS.clear()
    CR.clear()
    GLZ.clear()
    HOUSES.clear()

    def D(x0, z0, x1, z1, y, h, fl=STN, wl=None, **k):
        k.setdefault('fr', 1 if k.get('arch') else 2)
        return M.door(x0, z0, x1, z1, y, h, fl, wl, **k)

    def DW(x0, z0, x1, z1, y, h, c='6a4a30', v=0, fr=2, st=0, fl=STN, **k):
        M.door(x0, z0, x1, z1, y, h, fl, None, fr=fr, **k)
        DOORS[len(M.arches) - 1] = dict(k='W', c=c, v=v, st=st)

    def WN(x0, z0, x1, z1, y, h, ar=0.0, k='lead', lit=0, gl=1, fr=None):
        """window through the wall, with glass (1), a wooden cross (2) or open (0)"""
        M.door(x0, z0, x1, z1, y, h, STN, None, arch=ar, pt=0.0, win=1, fr=(1 if ar else 0) if fr is None else fr)
        GLZ.append((x0, z0, x1, z1, y, h, ar, k, lit, gl))

    def ST(x0, z0, x1, z1, y0, y1, ax, fl=STN, sd=CAS, steps=1, wall=1, bot=None):
        """stairs; what is under their high end is filled"""
        k = {} if bot is None else dict(bot=bot)
        M.ramp(x0, z0, x1, z1, y0, y1, ax, fl, steps=steps, side=sd, **k)
        if not wall:
            return
        lo, hi = min(y0, y1), max(y0, y1)
        a, b = (x0, x1) if ax == 'x' else (z0, z1)
        g = (hi - lo) / (b - a)
        d = round(1.0 / g, 2)
        for u, v, t in ((0.06, d, hi - 1.1), (0, 0.06, hi - 0.35)):
            p, q = (a + u, a + v) if y0 > y1 else (b - v, b - u)
            S(*((p, z0, q, z1) if ax == 'x' else (x0, p, x1, q)), lo, t, sd)

    def low(x0, z0, x1, z1, y=0.0, h=0.62, w=RUB, t=STN):
        S(x0, z0, x1, z1, y, y + h, w, t)
    # ---------------------------------------------------------------- ground
    Z(-57, 2, 56, 62, 0, CAO, MUD)
    Z(-55, -62, 56, 2, 1.6, CAO, CBG)
    # orchard, camp, paddock
    Z(-57, 46, -53, 62, 2.8, RUB, GRS)
    Z(-53, 58, -22, 62, 2.8, RUB, GRS)
    Z(-24.4, 46, -22, 62, 2.8, RUB, GRS)
    Z(22, 46, 24.4, 62, 2.8, RUB, GRS)
    Z(22, 58, 56, 62, 2.8, RUB, GRS)
    Z(51, 46, 56, 62, 2.8, RUB, GRS)
    A(-22, 46, 22, 60.6, 0, None, MUD)
    A(-53, 46, -24.4, 58, 0, None, GRS)
    A(24.4, 46, 51, 58, 0, None, GRS)
    D(-24.4, 54.0, -22, 57.0, 0, 2.45, MUD)
    D(22, 47.0, 24.4, 50.0, 0, 2.45, MUD)
    # south wall
    Z(-57, 40, 56, 46, 4.8, CAS, CBG)
    A(-56, 40, 53.4, 46, 4.8, None, CBG, tag='roofw')
    # town
    Z(53.4, 8, 56, 40, 4.6, CAS, CBG)
    Z(-57, 8, -55, 40, 1.1, CAO, STN)
    A(-55, 8, 53.4, 40, 0, None, CBG)
    A(-34, 8, 34, 14, -2.5, None, MDG, MOW)
    S(-44.2, 14, -43.4, 40, 0, 2.8, RUB)
    S(43.4, 14, 44.2, 40, 0, 2.8, RUB)
    S(-43.4, 17.4, -35, 18, 0, 2.6, RUB)
    S(35, 17.4, 43.4, 18, 0, 2.6, RUB)
    D(-44.2, 14.6, -43.4, 17.2, 0, 2.4, CBG)
    D(-44.2, 29.4, -43.4, 32.4, 0, 2.4, CBG)
    D(-41.2, 17.4, -38.2, 18, 0, 2.3, CBG)
    D(43.4, 14.6, 44.2, 17.2, 0, 2.4, CBG)
    D(43.4, 32.0, 44.2, 35.0, 0, 2.4, CBG)
    D(38.2, 17.4, 41.2, 18, 0, 2.3, CBG)
    # wall towers with rooms, stairs to the wall walk
    for s_ in (-1, 1):
        x0, x1 = sorted((s_ * 33.4, s_ * 26.6))
        a0, a1 = sorted((s_ * 32.4, s_ * 27.6))
        S(x0, 39.2, x1, 47.2, 0, 8.9, CAG)
        A(a0, 40.4, a1, 46.0, 0, 3.7, CSF, IWC, CLB, tag='twr')
        A(a0, 40.4, a1, 46.0, 4.8, 8.2, WDF, IWC, CLB, tag='twr')
        c = s_ * 30.0
        D(c - 1.2, 39.2, c + 1.2, 40.4, 0, 2.8, arch=0.7)
        D(c - 1.3 + 0.2 * s_, 46, c + 1.1 + 0.2 * s_, 47.2, 0, 2.8, MUD, arch=0.7)
        o0, o1 = sorted((s_ * 33.4, s_ * 32.4))
        i0, i1 = sorted((s_ * 27.6, s_ * 26.6))
        D(o0, 43.4, o1, 45.4, 4.8, 2.3)
        D(i0, 40.9, i1, 42.9, 4.8, 2.3)
        WN(c - 0.6, 46, c + 0.6, 47.2, 5.9, 1.4, gl=2)
        WN(c - 0.6, 39.2, c + 0.6, 40.4, 5.9, 1.4, gl=2)
    ST(-43.2, 37.6, -35.1, 40, 0.0, 4.8, 'x')
    S(-35.1, 37.6, -33.4, 40, 0, 4.8, CAS, CBG)
    ST(35.1, 37.6, 43.2, 40, 4.8, 0.0, 'x')
    S(33.4, 37.6, 35.1, 40, 0, 4.8, CAS, CBG)
    # main gate with the chamber above
    S(-8.6, 38.4, 8.6, 47.4, 0, 9.8, CAG)
    D(-2.6, 38.4, 2.6, 47.4, 0, 4.35, CBG, CAS, arch=1.5)
    A(-7.4, 40, 7.4, 46, 4.8, 8.8, WDF, IWP, CLB, tag='gate')
    D(-8.6, 41.0, -7.4, 43.0, 4.8, 2.3)
    D(7.4, 43.2, 8.6, 45.2, 4.8, 2.3)
    for x in (-5.4, 4.2):
        WN(x, 38.4, x + 1.2, 40, 5.9, 1.5, gl=2)
    for x in (-3.4, 2.2):
        WN(x, 46, x + 1.2, 47.4, 5.9, 1.5, gl=0)
    # breach
    A(-20.6, 40, -14.4, 46, 0, None, MUD, BRK, tag='brch', bare=1)
    M.ramp(-20.6, 43, -14.4, 46.6, 1.0, 0.0, 'z', MUD)
    M.ramp(-20.6, 39.4, -14.4, 43, 0.0, 1.0, 'z', MUD)
    S(-20.6, 43.2, -14.4, 44.8, 4.66, 4.8, PLW)
    # posterns at the ends of the wall
    D(-50.2, 40, -46.6, 46, 0, 3.3, CBG, CAS, arch=1.2)
    D(45.6, 40, 49.2, 46, 0, 3.3, CBG, CAS, arch=1.2)
    # ---------------------------------------------------------------- tavern
    S(-35, 27, -12, 36, 0, 4.2, HS1)
    S(-35, 18, -25, 27, 0, 4.2, HS1)
    S(-35.3, 26.7, -11.65, 36.35, 4.2, 8.0, TM1, None, PLW)
    S(-35.3, 17.65, -24.65, 26.7, 4.2, 8.0, TM1, None, PLW)
    HOUSES.append(dict(x=-23.475, z=31.525, y=8.0, w=23.65, d=9.65, h=5.6, ry=0, dorm=3, t=PLC, s=1))
    HOUSES.append(dict(x=-29.975, z=24.6, y=8.0, w=13.9, d=10.65, h=5.2, ry=90, dorm=1, t=PLC, s=2, gab=2))
    A(-28.6, 27.8, -12.8, 35.2, 0, 4.0, FLG, IWP, CLB, tag='tav')
    A(-34.2, 27.8, -29.4, 35.2, 0, 7.7, FLG, IWP, CLB, tag='st', bare=1)
    A(-34.2, 18.8, -25.8, 26.2, 0, 4.0, FLG, IWP, CLB, tag='kit')
    A(-28.6, 27.8, -12.8, 35.2, 4.4, 7.7, WDF, IWT, CLB, tag='tav2')
    A(-34.2, 18.8, -25.8, 26.2, 4.4, 7.7, WDF, IWT, CLB, tag='kit2')
    ST(-34.2, 27.8, -32.0, 35.2, 4.4, 0.0, 'z', WDF, IWP, steps=0)
    DW(-12.8, 30.2, -12, 32.6, 0, 2.6, '5a6a3c', 1)
    D(-20.4, 35.2, -18.0, 36, 0, 2.7)
    D(-22.4, 27, -19.8, 27.8, 0, 2.8)
    D(-29.4, 32.6, -28.6, 34.8, 0, 2.7)
    D(-31.6, 26.2, -29.6, 27.8, 0, 2.7)
    DW(-35, 20.8, -34.2, 23.2, 0, 2.6, '5a6a3c', 0)
    D(-29.6, 18, -27.2, 18.8, 0, 2.7)
    D(-34.2, 26.2, -32.0, 27.8, 4.4, 2.5, WDF)
    D(-28.4, 26.2, -26.2, 27.8, 4.4, 2.5, WDF)
    D(-22.4, 26.7, -20.2, 27.8, 4.4, 2.4, WDF)
    for x in (-26.4, -17.0, -14.8):
        WN(x, 35.2, x + 1.1, 36.35, 5.3, 1.4, gl=2)
    WN(-17.4, 26.7, -16.2, 27.8, 5.3, 1.4, gl=2)
    for z in (28.6, 33.0):
        WN(-12.8, z, -11.65, z + 1.2, 5.3, 1.4, gl=2)
    WN(-31.4, 17.65, -30.2, 18.8, 5.3, 1.4, gl=2)
    WN(-28.4, 17.65, -27.2, 18.8, 5.3, 1.4, gl=2)
    WN(-35.3, 21.4, -34.2, 22.6, 5.3, 1.4, gl=2)
    # wooden stairs from the upper floor into the garden
    S(-22.6, 24.4, -20.0, 26.7, 4.2, 4.4, PLW)
    ST(-20.0, 24.4, -12.6, 26.7, 4.4, 0.0, 'x', PLW, PLW, steps=0, wall=0, bot=-0.3)
    S(-20.0, 24.4, -18.2, 26.7, 0, 3.3, HS4)
    S(-20.06, 24.4, -20.0, 26.7, 0, 4.1, PLW)
    # cellar: from the garden under the tavern and to the moat
    A(-24.4, 19.2, -22.2, 23.6, -2.5, 0.0, STN, IWR, None, tag='can', bare=1)
    M.ramp(-24.4, 19.2, -22.2, 23.6, 0.0, -2.5, 'z', STN, steps=1)
    A(-28.0, 23.6, -13.2, 34.6, -2.5, -0.35, CSF, IWR, CLR, tag='cel', bare=1)
    A(-19.4, 14, -17.2, 23.6, -2.5, -0.35, CSF, IWR, CLR, tag='tun', bare=1)
    for q in ((-24.8, 18.8, -24.4, 24.0), (-22.2, 18.8, -21.8, 24.0), (-24.4, 23.6, -22.2, 24.0)):
        low(*q, 0, 0.7)
    for x in (-24.6, -18.2):
        S(x, 28.2, x + 0.9, 29.1, -2.5, -0.35, IWR)
    # ---------------------------------------------------------------- smithy and armoury
    S(12, 26, 24, 36, 0, 6.4, TM4)
    HOUSES.append(dict(x=17.9, z=31.0, y=6.4, w=11.8, d=10, h=4.9, ry=0, dorm=0, t='e8e0cc', s=4, gab=2, chim=0))
    A(12.8, 26.8, 23.2, 35.2, 0, 6.1, CSF, IWR, CLB, tag='smi')
    D(12, 28.2, 12.8, 34.0, 0, 3.5, CBG)
    D(14.4, 26, 18.6, 26.8, 0, 3.3, CBG)
    D(18.8, 35.2, 21.2, 36, 0, 2.8)
    S(24, 18, 35, 36, 0, 4.2, HS2)
    S(23.7, 17.65, 35.35, 36.35, 4.2, 8.0, TM2, None, PLW)
    HOUSES.append(dict(x=29.525, z=27.0, y=8.0, w=18.7, d=11.65, h=5.8, ry=90, dorm=2, t='e6c592', s=5))
    A(24.8, 27.8, 34.2, 35.2, 0, 4.0, FLG, IWP, CLB, tag='arm')
    A(24.8, 18.8, 34.2, 27.0, 0, 7.7, FLG, IWP, CLB, tag='st', bare=1)
    A(24.8, 27.8, 34.2, 35.2, 4.4, 7.7, WDF, IWT, CLB, tag='arm2')
    ST(32.0, 19.6, 34.2, 27.0, 0.0, 4.4, 'z', WDF, IWP, steps=0)
    S(24.8, 24.6, 29.6, 27.0, 4.05, 4.4, PLW, WDF, CLB)
    S(29.6, 25.4, 32.0, 27.0, 4.05, 4.4, PLW, WDF, CLB)
    D(32.0, 27.0, 34.2, 27.8, 4.4, 2.5, WDF)
    D(26.0, 27.0, 28.2, 27.8, 4.4, 2.5, WDF)
    D(23.2, 30.0, 24.8, 32.4, 0, 2.7)
    DW(34.2, 30.4, 35, 32.8, 0, 2.6, '3e5a66', 1)
    D(26.0, 27.0, 28.4, 27.8, 0, 2.7)
    D(24, 21.0, 24.8, 23.6, 0, 2.8)
    DW(27.0, 18, 29.4, 18.8, 0, 2.6, '3e5a66', 0)
    D(28.2, 35.2, 30.4, 36.35, 4.4, 2.4, WDF)
    M.ramp(28.2, 36.35, 30.4, 40, 4.4, 4.8, 'z', PLW, steps=0, bot=4.2)
    for x in (25.4, 32.2):
        WN(x, 35.2, x + 1.2, 36.35, 5.3, 1.4, gl=2)
    for z in (20.0, 23.0, 29.0, 33.2):
        WN(23.7, z, 24.8, z + 1.2, 5.3, 1.4, gl=2)
    for z in (29.4, 32.4):
        WN(34.2, z, 35.35, z + 1.2, 5.3, 1.4, gl=2)
    WN(27.6, 17.65, 28.8, 18.8, 5.3, 1.4, gl=2)
    # ---------------------------------------------------------------- mill
    S(-56.6, 22, -49.2, 32, 0, 4.2, HS4)
    S(-56.8, 21.65, -48.85, 32.35, 4.2, 8.0, TM3, None, PLW)
    HOUSES.append(dict(x=-52.825, z=27.0, y=8.0, w=10.7, d=7.95, h=5.0, ry=90, dorm=1, t='d9a98a', s=7, chim=0))
    A(-55.8, 22.8, -50.0, 31.2, 0, 7.7, CSF, IWP, CLB, tag='st', bare=1)
    S(-53.6, 22.8, -50.0, 31.2, 4.05, 4.4, PLW, WDF, CLB)
    S(-55.8, 22.8, -53.6, 23.8, 0, 4.4, IWP, WDF)
    ST(-55.8, 23.8, -53.6, 31.2, 4.4, 0.0, 'z', WDF, IWP, steps=0)
    D(-50.0, 26.0, -49.2, 28.4, 0, 2.7)
    DW(-53.0, 31.2, -50.6, 32, 0, 2.6, '6a4a30', 0)
    WN(-50.0, 24.6, -48.85, 25.8, 5.3, 1.4, gl=2)
    WN(-50.0, 28.6, -48.85, 29.8, 5.3, 1.4, gl=0)
    WN(-52.6, 31.2, -51.4, 32.35, 5.3, 1.4, gl=2)
    # ---------------------------------------------------------------- bakery
    S(47.6, 20, 53.4, 30, 0, 4.4, HS3)
    HOUSES.append(dict(x=50.5, z=25.0, y=4.4, w=10, d=5.8, h=4.2, ry=90, dorm=1, t='d9a98a', s=9))
    A(48.4, 20.8, 52.8, 29.2, 0, 4.0, FLG, IWP, CLB, tag='bak')
    D(47.6, 23.0, 48.4, 25.4, 0, 2.7)
    D(49.4, 29.2, 51.8, 30, 0, 2.7)
    # ---------------------------------------------------------------- moat, bridges
    ST(-38.6, 8.6, -34, 10.8, 0.0, -2.5, 'x', wall=0)
    ST(34, 8.6, 38.6, 10.8, -2.5, 0.0, 'x', wall=0)
    A(-38.6, 8.6, -34, 10.8, -2.5, None, STN, MOW, tag='can', bare=1)
    A(34, 8.6, 38.6, 10.8, -2.5, None, STN, MOW, tag='can', bare=1)
    for s_ in (-1, 1):
        for a, b, c, d in ((34, 8, 38.6, 8.6), (34, 10.8, 38.6, 11.2), (34, 11.2, 34.4, 14.4)):
            x0, x1 = sorted((s_ * a, s_ * c))
            low(x0, b, x1, d, 0, 0.7)
    S(-27.2, 8, -25.0, 14.4, -0.2, 0, PLW)
    for a, b in ((-34, -27.2), (-25.0, 4.2), (9.8, 34)):
        low(a, 14, b, 14.4, 0, 0.7)
    # ---------------------------------------------------------------- inner wall and its gate
    Z(-57, 2, 44, 8, 6.0, CAS, CBG)
    A(-51.4, 2, 42.6, 8, 6.0, None, CBG, tag='roofw')
    S(0.2, 0.8, 13.8, 9.2, -3, 10.8, CAG)
    D(4.4, 0.8, 9.6, 9.2, 0, 4.7, CBG, CAS, arch=1.6)
    M.ramp(4.4, 0.8, 9.6, 9.2, 1.6, 0.0, 'z', CBG, bot=-0.34)
    S(4.4, 9.2, 9.6, 14.4, -0.3, 0, PLW)
    # town gate at the outer end of the bridge: cuts the lane in two
    S(2.0, 14.4, 12.0, 18.4, 0, 5.0, CAB)
    S(1.7, 14.1, 12.3, 18.7, 5.0, 7.9, TM5, None, PLW)
    HOUSES.append(dict(x=7.0, z=16.4, y=7.9, w=10.6, d=4.6, h=3.6, ry=0, dorm=0, chim=0, t='e8e0cc', s=21))
    D(4.4, 14.4, 9.6, 18.4, 0, 4.1, CBG, CAS, arch=1.5)
    A(1.6, 2.2, 12.4, 7.8, 6.0, 9.8, WDF, IWP, CLB, tag='gate')
    D(0.2, 2.6, 1.6, 4.6, 6.0, 2.3)
    D(12.4, 5.4, 13.8, 7.4, 6.0, 2.3)
    for x in (3.4, 9.4):
        WN(x, 7.8, x + 1.2, 9.2, 7.1, 1.5, gl=0)
        WN(x, 0.8, x + 1.2, 2.2, 7.1, 1.5, gl=2)
    D(-27.2, 2, -25.0, 8, 0, 4.3, CBG, CAS, arch=0.8)
    M.ramp(-27.2, 2, -25.0, 8, 1.6, 0.0, 'z', CBG)
    D(-50.8, 2, -47.2, 8, 0, 4.5, CBG, CAS, arch=1.2)
    M.ramp(-50.8, 2, -47.2, 8, 1.6, 0.0, 'z', CBG)
    # ---------------------------------------------------------------- mid court, donjon
    A(-16, -30, 22, 2, 1.6, None, CBG)
    S(0.2, 0.8, 13.8, 2, 1.6, 10.8, CAG)
    D(4.4, 0.8, 9.6, 2, 1.6, 3.1, CBG, CAS, arch=1.3)
    A(1.6, 2.2, 12.4, 7.8, 6.0, 9.8, WDF, IWP, CLB, tag='gate')
    Z(-20.4, -30, -16, 2, 6.0, CAS, CBG)
    A(-20.4, -24, -16, 2, 6.0, None, CBG, tag='roofw')
    D(-20.4, -11.4, -16, -7.6, 1.6, 3.6, CBG, CAS, arch=1.2)
    D(-20.4, -22.4, -16, -19.6, 1.6, 3.1, CBG, CAS, arch=0.9)
    ST(-13.6, -0.2, -6.2, 2, 6.0, 1.6, 'x')
    S(-15.4, -0.2, -13.6, 2, 1.6, 6.0, CAS, CBG)
    S(2, -26, 15, -10, 1.6, 15.0, DON)
    A(3.4, -24.6, 13.6, -11.4, 1.6, 9.8, FLG, IWC, CLB, tag='st', bare=1)
    S(3.4, -24.6, 11.4, -11.4, 5.65, 6.0, WDF, WDF, CLB)
    S(11.4, -24.6, 13.6, -19.8, 5.65, 6.0, WDF, WDF, CLB)
    ST(11.4, -19.8, 13.6, -12.4, 6.0, 1.6, 'z', STN, IWC, bot=1.3)
    D(6.6, -11.4, 9.4, -10, 1.6, 3.2, arch=0.8)
    D(7.8, -26, 10.4, -24.6, 1.6, 3.0, arch=0.7)
    D(2, -14.2, 3.4, -11.8, 1.6, 2.9, arch=0.7)
    D(2, -18.2, 3.4, -16.0, 6.0, 2.5)
    D(13.6, -22.9, 15, -20.7, 6.0, 2.5)
    for x in (4.4, 8.6):
        WN(x, -11.4, x + 1.4, -10, 7.0, 1.7, gl=2)
    WN(6.4, -26, 7.8, -24.6, 7.0, 1.7, gl=2)
    WN(2, -22.6, 3.4, -21.2, 7.0, 1.7, gl=2)
    WN(13.6, -16.6, 15, -15.2, 7.0, 1.7, gl=2)
    S(-16, -18.1, 2, -16.1, 5.8, 6.0, PLW)
    S(15, -22.8, 22, -20.8, 5.8, 6.0, PLW)
    # cellar of the donjon and the way from the moat
    A(4.2, -23.8, 12.8, -12.6, -2.5, 0.5, CSF, IWR, CLV, tag='cel', bare=1)
    M.ramp(4.2, -22, 6.4, -15, -2.5, 1.6, 'z', STN, steps=1)
    S(4.2, -16.7, 6.4, -15.0, -2.5, 0.3, IWR)
    A(4.2, -20.2, 6.4, -15, 0.5, 1.6, STN, IWC, None, tag='can', bare=1, fill=0)
    low(6.4, -20.6, 6.75, -15, 1.6, 0.8, IWC)
    low(4.2, -20.6, 6.4, -20.2, 1.6, 0.8, IWC)
    low(3.4, -20.6, 4.2, -14.6, 1.6, 0.8, IWC)
    A(8.6, -12.6, 10.8, 9.2, -2.5, -0.35, CSF, IWR, CLR, tag='tun', bare=1)
    A(12.8, -23.8, 19.0, -21.6, -2.5, -0.35, CSF, IWR, CLR, tag='tun', bare=1)
    A(16.8, -28.8, 19.0, -23.8, -2.5, -0.35, CSF, IWR, CLR, tag='tun', bare=1)
    A(19.0, -28.8, 25.6, -26.6, -2.5, -0.35, CSF, IWR, CLR, tag='tun', bare=1)
    # ---------------------------------------------------------------- cannon yard (A)
    Z(-55, -26, -52, 2, 2.5, CAO, CBG)
    A(-52, -24, -20.4, 2, 1.6, None, CBG)
    ST(-43.6, -0.2, -36.2, 2, 1.6, 6.0, 'x')
    S(-36.2, -0.2, -34.4, 2, 1.6, 6.0, CAS, CBG)
    S(-52, -20.4, -47, -4.0, 1.6, 2.5, CAS, CBG)
    M.ramp(-47, -14.6, -45.0, -10.4, 2.5, 1.6, 'x', STN, steps=1, side=CAS)
    M.ramp(-51.2, -22.4, -48.2, -20.4, 1.6, 2.5, 'z', STN, steps=1, side=CAS)
    S(-30.6, -21.0, -24.6, -15.0, 1.6, 5.4, HS4)
    A(-29.8, -20.2, -25.4, -15.8, 1.6, 4.9, CSF, IWR, CLB, tag='pow')
    D(-28.8, -15.8, -26.4, -15.0, 1.6, 2.6)
    D(-30.6, -19.4, -29.8, -17.2, 1.6, 2.6)
    # ---------------------------------------------------------------- chapel, garden
    Z(-55, -26, -33, -24, 4.8, CAS, CBG)
    Z(-55, -48, -33, -46, 4.8, CAS, CBG)
    Z(-33.4, -48, -20.4, -24, 9.8, HAL, CBG)
    A(-32.2, -46, -21.6, -25.2, 1.6, None, FLG, IWT, tag='hall', bare=1)
    HOUSES.append(dict(x=-26.9, z=-36.0, y=9.8, w=24, d=13.0, h=7.6, ry=90, dorm=0, chim=0, t='d9d2c2', s=11, big=1))
    D(-28.4, -25.2, -25.4, -24, 1.6, 3.5, FLG, arch=1.2)
    D(-28.6, -48, -25.6, -46, 1.6, 3.3, FLG, arch=1.1)
    Z(-20.4, -46, -16, -30, 6.6, CAS, CBG)
    D(-21.6, -39.6, -16, -37.0, 1.6, 3.1, FLG, arch=0.9)
    for z in (-43.6, -39.4, -33.2, -29.4):
        WN(-33.4, z, -32.2, z + 1.5, 4.0, 4.0, 0.75, 'glassc', 1)
    for z in (-43.6, -33.2, -29.4):
        WN(-21.6, z, -20.4, z + 1.5, 6.7, 2.5, 0.75, 'glassc', 1)
    A(-52, -46, -33.4, -26, 1.6, None, GRS)
    D(-46.0, -48, -42.8, -46, 1.6, 3.1, CBG, CAS, arch=1.0)
    D(-44.4, -26, -41.2, -24, 1.6, 3.1, CBG, CAS, arch=1.0)
    # ---------------------------------------------------------------- cloister
    Z(-16, -46, 16, -44.4, 6.6, HAL, CBG)
    Z(-16, -31.6, 16, -30, 6.6, HAL, CBG)
    A(-16, -44.4, 16, -31.6, 1.6, None, CBG)
    A(-12.6, -41.2, 12.6, -34.8, 1.6, None, GRS)
    D(-12.8, -46, -9.8, -44.4, 1.6, 3.2, arch=0.9)
    D(9.8, -46, 12.8, -44.4, 1.6, 3.2, arch=0.9)
    D(-8.6, -31.6, -5.6, -30, 1.6, 3.2, arch=0.9)
    D(11.4, -31.6, 14.2, -30, 1.6, 3.2, arch=0.9)
    for q in ((-16, -44.4, 16, -41.2), (-16, -34.8, 16, -31.6), (-16, -41.2, -12.6, -34.8), (12.6, -41.2, 16, -34.8)):
        S(*q, 5.2, 5.5, CAS, RFT, CLB)
    # ---------------------------------------------------------------- yard of the defenders
    Z(-20, -62, -16, -46, 6.0, CAS, CBG)
    Z(16, -62, 20, -46, 6.0, CAS, CBG)
    Z(-20, -70, 20, -58, 12.6, PAL, CBG)
    HOUSES.append(dict(x=0, z=-64.0, y=12.6, w=40, d=12, h=7.4, ry=0, dorm=5, t='ead9b8', s=13, big=1))
    A(-16, -58, 16, -46, 1.6, None, CBG)
    D(-20, -57.3, -16, -53.7, 1.6, 3.8, CBG, CAS, arch=1.3)
    D(16, -51.5, 20, -47.9, 1.6, 3.8, CBG, CAS, arch=1.3)
    Z(-55, -62, -20, -58, 6.0, CAS, CBG)
    A(-52, -58, -20, -48, 1.6, None, CBG)
    Z(20, -62, 56, -58, 6.0, CAS, CBG)
    Z(52, -58, 56, -46, 5.4, CAS, CBG)
    A(20, -58, 52, -47.4, 1.6, None, CBG)
    # ---------------------------------------------------------------- kitchens
    Z(16, -47.4, 56, -30, 6.8, CAS, CBG)
    A(17.4, -46.0, 34, -31.4, 1.6, 5.8, FLG, IWP, CLB, tag='kitB')
    A(35, -46.0, 54, -31.4, 1.6, 5.8, FLG, IWP, CLB, tag='store')
    HOUSES.append(dict(x=36, z=-38.7, y=6.8, w=40, d=17.4, h=7.0, ry=0, dorm=0, t='d9d2c2', s=15, big=1))
    D(34, -40.4, 35, -37.8, 1.6, 2.9)
    D(18.4, -31.4, 21.0, -30, 1.6, 3.0, arch=0.7)
    D(16, -39.6, 17.4, -37.0, 1.6, 3.0, FLG, arch=0.7)
    D(24.0, -47.4, 26.6, -46.0, 1.6, 3.0, arch=0.7)
    DW(43.6, -47.4, 46.2, -46.0, 1.6, 2.8, '6a4a30', 0)
    # ---------------------------------------------------------------- great hall (B)
    Z(22, -30, 44, 2, 10.6, HAL, CBG)
    A(23, -29, 43, -1, 1.6, None, FLG, IWH, tag='hall', bare=1)
    HOUSES.append(dict(x=33, z=-14.0, y=10.6, w=32, d=22, h=8.2, ry=90, dorm=0, chim=0, t='d9d2c2', s=17, big=1, truss=1))
    S(23, -29, 25.6, -1, 5.65, 6.0, WDF, WDF, CLB)
    S(25.6, -29, 43, -26.2, 5.65, 6.0, WDF, WDF, CLB)
    ST(40.8, -26.2, 43, -18.8, 6.0, 1.6, 'z', WDF, IWH, steps=0)
    S(28, -6.6, 38, -1, 1.6, 2.2, STN, WDF)
    M.ramp(30.4, -7.8, 35.6, -6.6, 1.6, 2.2, 'z', STN, steps=1, side=STN)
    D(22, -8.4, 23, -5.4, 1.6, 3.2, FLG, arch=1.0)
    D(22, -17.6, 23, -15.0, 1.6, 3.1, FLG, arch=0.9)
    D(35.4, -31.4, 38.2, -29, 1.6, 3.1, FLG, arch=0.9)
    D(43, -11.4, 45, -8.8, 1.6, 3.0, FLG)
    D(23.2, -1, 25.4, 2, 6.0, 2.5, WDF)
    D(22, -23.0, 23, -20.6, 6.0, 2.6, WDF)
    A(25.6, -28.8, 32, -26.6, -2.5, 1.6, STN, IWR, None, tag='can', bare=1)
    M.ramp(25.0, -28.8, 32, -26.6, -2.5, 1.6, 'x', STN, steps=1)
    low(25.6, -26.6, 32, -26.25, 1.6, 0.8, IWH)
    for z in (-27.8, -18.6, -13.2, -8.4, -4.2):
        WN(22, z, 23, z + 1.7, 7.0, 3.0, 0.85, 'lead', 1)
    for z in (-24.4, -20.4, -5.8):
        WN(43, z, 44, z + 1.7, 7.0, 3.0, 0.85, 'lead', 1)
    for x in (28.6, 32.1, 35.6):
        WN(x, -1, x + 1.8, 2, 6.9, 3.2, 0.9, 'glassc', 1)
    # ---------------------------------------------------------------- rooms east of the hall, gate to the east lane
    Z(44, -30, 56, 2, 6.8, CAS, CBG)
    Z(44, 2, 56, 8, 5.6, CAS, CBG)
    A(45, -10.8, 54, 0.8, 1.6, 5.8, FLG, IWP, CLB, tag='guard')
    A(45, -28.8, 54, -12.0, 1.6, 5.8, FLG, IWC, CLY, tag='treas')
    HOUSES.append(dict(x=50, z=-14.0, y=6.8, w=32, d=12, h=5.6, ry=90, dorm=0, chim=0, t='d9d2c2', s=19, big=1))
    D(48.2, -12.0, 50.6, -10.8, 1.6, 2.9)
    D(47.0, 0.8, 50.4, 8, 0, 4.5, CBG, CAS, arch=1.2)
    M.ramp(47.0, 0.8, 50.4, 8, 1.6, 0.0, 'z', CBG)
    D(46.0, -31.4, 48.6, -28.8, 1.6, 2.9)
    M.play = [q for q in M.ops if q['a'] and q['y1'] >= SKY and (not q['f'] < 0)]
    M.near = near_of(M)
    M.far = lambda p: p.kind == 'w' and M.near(p) < -3
    return M
START = (3.0, 53.0)

def arch_ax(b, y, h, M):
    """'z' when the opening goes through the wall along z, else 'x'"""
    from fac import solid_at
    x0, z0, x1, z1 = b
    ym = y + h * 0.4
    zc, xc = ((z0 + z1) / 2, (x0 + x1) / 2)
    f = lambda P: not solid_at(M, P)
    a = f((xc, ym, z0 - 0.05)) + f((xc, ym, z1 + 0.05))
    b_1 = f((x0 - 0.05, ym, zc)) + f((x1 + 0.05, ym, zc))
    return 'z' if a >= b_1 else 'x'

def head(M, N):
    return dict(st=dict(A=[-37.0, 1.6, -11.0, 8.5], B=[33.0, 1.6, -15.0, 8.5]), sp=dict(T=[[-8.0, 50.0], [-4.0, 51.4], [0.0, 50.4], [4.0, 51.6], [8.0, 50.2], [11.0, 52.6], [-11.0, 53.6], [-2.0, 55.6], [4.0, 55.6], [8.0, 55.4]], CT=[[-8.0, -52.0], [-4.0, -50.6], [0.0, -51.8], [4.0, -50.6], [8.0, -52.0], [-10.0, -55.6], [-5.0, -56.2], [1.0, -55.8], [6.0, -56.2], [11.0, -55.6]]), bz=dict(T=[-22, 46, 22, 60], CT=[-16, -58, 16, -46]), sun=LOOK['dir'])
LOOK = dict(sun=np.array([1.0, 0.80, 0.54]) * 2.9, zen=np.array([0.26, 0.42, 0.72]) * 1.0, hor=np.array([0.92, 0.80, 0.66]) * 0.95, gnd=np.array([0.36, 0.32, 0.2]) * 0.6, amb=np.array([0.1, 0.1, 0.1]), dir=(-0.62, 0.5, 0.36), lt=(1.0, 0.82, 0.60))
if __name__ == '__main__':
    import time, sys
    t = time.time()
    M = layout()
    M.build()
    print('build', round(time.time() - t, 2), len(M.panels), M.sol.shape)
    pre(M)
    M.dress(3)
    print('dress', round(time.time() - t, 2), 'inst', len(M.inst), 'charts', len(M.charts))
    props(M)
    print('props', round(time.time() - t, 2))
    M.g.fin()
    k = {}
    for q in M.inst:
        n = q['k'][:2] if q['k'][0] in ('big', 'uniq') else q['k'][0]
        k[n] = k.get(n, 0) + len(M.lib[q['k']].F)
    print('arch', len(M.g.F), 'props', sum(k.values()), sorted(k.items(), key=lambda x: -x[1])[:40])
    import arch
    arch.libsave()
