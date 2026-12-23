"""TUSAS AKSUNGUR insansiz hava araci - 1:144 basilabilir maket.
Olculer: aciklik 24 m, boy 12.5 m, yukseklik 3.84 m (TUSAS). Oranlar TUSAS galerisi ve basin
fotograflarindan goz karari alindi. s: burun ucundan geriye metre, y: merkezden sola, z: yerden yukari.
Calistirma: python aksungur.py <klasor>"""
import os, sys
import numpy as np
from ortak import *

S = 1000.0 / 144.0
X = lambda s: (6.25 - s) * S
m_ = lambda v: v * S                        # metre -> mm
P_ = lambda pts: [(X(s), z*S) for s, z in pts]
BUYUK = 200.0

ZB = 1.92                                   # kanat alt yuzu
YN = 1.78                                   # motor ekseni
ZN = 1.74
YI = 1.46                                   # kolun ic (duz) yuzu
YF = m_(YI) + 1.3                           # dikey kuyrugun dis yuzu


def yan(pts, y0, y1):                       # yandan gorunus (s,z) -> kati, y mm
    return prism_xz(P_(pts), y0, y1)


def yari(m, k):                             # k=+1 sol, -1 sag
    return m ^ box([-BUYUK, 0, -BUYUK], [BUYUK, BUYUK*k, BUYUK])


def cizgi(pts, en=0.4):
    kare = lambda p: CrossSection.square([en, en]).translate([p[0] - en/2, p[1] - en/2])
    c = [CrossSection.batch_hull([kare(a), kare(b)]) for a, b in zip(pts, pts[1:])]
    out = c[0]
    for q in c[1:]:
        out = out + q
    return out


def yan_cizgi(pts, en=0.4):                 # (s,z) cizgisi, iki yuze
    return cizgi(P_(pts), en).extrude(120).rotate([90, 0, 0]).translate([0, 60, 0])


def ust_cizgi(pts, en=0.4):                 # (s,y) metre
    return cizgi([(X(s), y*S) for s, y in pts], en).extrude(60).translate([0, 0, 0])


def daire_sy(s, y, rs, ry, n=20):
    return [(s + rs*np.cos(t), y + ry*np.sin(t)) for t in np.linspace(0, 2*np.pi, n)]


# ------------------------------------------------------------ orta govde
ST = [(0.00, .07, 1.40, 1.58, 2.0), (0.14, .21, 1.24, 1.84, 2.2), (0.42, .34, 1.08, 2.09, 2.3),
      (0.90, .43, 1.04, 2.26, 2.4), (1.40, .47, 1.04, 2.37, 2.4), (2.05, .47, 1.04, 2.33, 2.6),
      (2.75, .45, 1.04, 2.14, 2.8), (3.45, .45, 1.04, 1.99, 3.0), (5.30, .44, 1.04, 1.99, 3.0),
      (5.90, .39, 1.08, 1.90, 2.6), (6.70, .28, 1.18, 1.80, 2.3), (7.50, .05, 1.40, 1.56, 2.0)]


def loft(tablo, d=0.0, n=150, seg=72):
    """d: yuzeyden iceri (mm)"""
    return govde([(X(s), w*S - d, a*S + d, b*S - d, e) for s, w, a, b, e in tablo], n, seg)


GOV = loft(ST) - box([X(5.40), -20, m_(ZB)], [X(3.35), 20, 60])      # kanat oturma yuzu
kabuk = GOV - loft(ST, 0.25)
# kamera kuresi ve boynu
XK, ZK, RK = X(0.55), m_(0.81), m_(0.27)
KAMERA = ball((XK, 0, ZK), RK, 48) + cyl((XK, 0, ZK), (XK, 0, m_(1.12)), m_(0.17))
LENS = [(np.array((XK + RK*np.cos(a)*np.cos(b), RK*np.cos(a)*np.sin(b), ZK + RK*np.sin(a))), r)
        for a, b, r in ((0.0, 0.55, .55), (0.0, -0.55, .55), (-0.55, 0.0, .38))]
# burun ucundaki kisa prob
PROB = cyl((X(0.05), 0, m_(1.50)), (X(-0.16), 0, m_(1.50)), 0.55, 0.48, 24)
# ustteki direk anten (basi yuvarlak)
DIREK = yan([(5.82, 1.75), (6.08, 1.75), (6.06, 2.55), (5.84, 2.55)], -0.8, 0.8)
tepe = [(5.95 + .23*np.cos(t), 2.60 + .19*np.sin(t)) for t in np.linspace(0, np.pi, 14)]
DIREK += yan([(5.72, 2.46), (6.18, 2.46)] + tepe, -0.9, 0.9)
# karin altindaki mantar anten ve iki pala anten
ALT = yan([(6.22, 1.25), (6.42, 1.25), (6.42, .84), (6.22, .84)], -0.7, 0.7)
ALT += yan([(6.05, .84), (6.15, .93), (6.50, .93), (6.62, .84), (6.52, .72), (6.14, .72)], -1.1, 1.1)
PALA = yan([(3.00, 1.10), (3.22, 1.10), (3.30, .74), (3.18, .74)], -0.48, 0.48)
PALA += yan([(5.35, 1.10), (5.55, 1.10), (5.63, .82), (5.52, .82)], -0.48, 0.48)
# burun inis takimi: tamami sag yarida, duz yuzu kesim duzleminde
XBT, RBT = X(1.35), m_(0.23)
BT = yan([(1.20, 1.15), (1.32, 1.15), (1.35, .23), (1.25, .23)], -1.3, 0.0)        # cift dikme
BT += yan([(1.40, 1.15), (1.52, 1.15), (1.47, .23), (1.37, .23)], -1.3, 0.0)
for a_, b_ in (((1.46, .92), (1.76, .68)), ((1.76, .68), (1.44, .42))):              # makas
    BT += yan([(a_[0], a_[1] + .055), (b_[0], b_[1] + .055), (b_[0], b_[1] - .055), (a_[0], a_[1] - .055)], -1.0, 0.0)
BT += yan([(1.02, 1.10), (1.16, 1.10), (1.36, .66), (1.34, .50)], -1.0, 0.0)   # capraz
BT += cyl((XBT, -1.6, RBT), (XBT, 0, RBT), RBT, seg=48)
BT += yan([(1.20, .66), (1.52, .66), (1.52, .54), (1.20, .54)], -1.4, 0.0)
BT += yan([(1.20, 1.00), (1.52, 1.00), (1.52, .90), (1.20, .90)], -1.4, 0.0)
BT -= cyl((XBT, -2.6, RBT), (XBT, -1.3, RBT), RBT*.64, seg=48) - cyl((XBT, -3, RBT), (XBT, -1, RBT), RBT*.32, seg=32)
BT_GOBEK = cyl((XBT, -2.0, RBT), (XBT, .1, RBT), RBT*.64, seg=48)

# panel cizgileri: burun radomu, servis kapaklari, ek yerleri
oluk = union([
    yan_cizgi([(0.30, 1.62), (0.75, 1.68), (1.60, 1.78), (2.55, 1.86), (3.35, 1.90)]),
    yan_cizgi([(3.0, 2.08), (2.6, 1.88)]),
    yan_cizgi([(0.62, 1.20), (0.62, 1.66)]),
    yan_cizgi([(1.15, 1.30), (1.55, 1.30), (1.55, 1.58), (1.15, 1.58), (1.15, 1.30)]),
    yan_cizgi([(5.45, 1.20), (5.45, 1.85)]),
    yan_cizgi([(6.55, 1.28), (6.55, 1.74)]),
    yan_cizgi([(4.2, 1.22), (4.9, 1.22), (4.9, 1.62), (4.2, 1.62), (4.2, 1.22)]),
    # burun ustundeki iki kucuk kare kapak
    yan_cizgi([(0.78, 1.82), (1.00, 1.82), (1.00, 2.02), (0.78, 2.02), (0.78, 1.82)]),
    yan_cizgi([(1.30, 1.92), (1.52, 1.92), (1.52, 2.12), (1.30, 2.12), (1.30, 1.92)]),
])
oluk ^= kabuk
# serit ve pervane uyarilarinin altinda oluk acilmaz: yazilar kesintisiz boyanir
for s0, s1, z0, z1 in ((2.30, 2.50, 1.05, 2.35), (2.48, 2.92, 1.66, 2.07), (1.80, 2.32, 1.25, 1.68)):
    oluk -= yan([(s0, z0), (s1, z0), (s1, z1), (s0, z1)], -60, 60)

def iki_yan(c, sm, z):
    """(0,0) ortali yazi; iki yanda (sm, z) noktasinda disaridan duz okunur"""
    q = lambda d: d.translate([X(sm), m_(z)]).extrude(30.0).rotate([90, 0, 0])
    x0, y0, x1, y1 = c.bounds()
    d = c.translate([-(x0 + x1)/2, -(y0 + y1)/2])
    sol = q(d.mirror([1, 0])).translate([0, 30 + m_(.25), 0])
    return sol + q(d).translate([0, -m_(.25), 0])


# ustte arkaya dogru iki kare havalandirma
kare = [box([X(6.55), a, 0], [X(6.33), b, 40]) for a, b in ((.35, 1.55), (-1.55, -.35))]
MENFEZ = union(kare) ^ (GOV - GOV.translate([0, 0, -.3]))
# horgucun arkasindaki kucuk pala anten
UST_PALA = yan([(2.93, 1.98), (3.17, 1.98), (3.20, 2.33), (3.09, 2.33)], -0.48, 0.48)

# kanada giren iki dil (iki yaridan yarisar)
DIL = [[(3.68, ZB - .05), (4.38, ZB - .05), (4.38, ZB + .12), (4.34, ZB + .16), (3.68, ZB + .16)],
       [(4.51, ZB - .05), (4.79, ZB - .05), (4.79, ZB + .12), (4.51, ZB + .12)]]
DIL_M = union([yan(p, -1.1, 1.1) for p in DIL])

GOVDE = GOV - oluk - MENFEZ + KAMERA + PROB + DIREK + ALT + PALA + UST_PALA + DIL_M
for c, r in LENS:
    GOVDE -= ball(c, r, 24)


# ------------------------------------------------------------ kanat
def kesit(y, sle, veter, t):
    return (X(sle), veter*S, y*S, m_(ZB), t*S)


YU = 11.92
KANAT_K = [kesit(0, 3.45, 1.90, .34), kesit(1.2, 3.45, 1.90, .32), kesit(5.6, 3.45, 1.88, .29),
           kesit(YU, 4.52, .76, .15)]
SOL_K = kanat(KANAT_K)
KANAT = SOL_K + SOL_K.mirror([0, 1, 0])
kabuk_k = KANAT.translate([0, 0, .1]) - KANAT.translate([0, 0, -0.25])
ek = []
for k in (1, -1):
    u = lambda pts: ust_cizgi([(s, k*y) for s, y in pts])
    ek += [u([(4.82, .55), (4.82, 1.35)]), u([(4.82, 2.25), (4.82, 5.75)]),          # flap
           u([(4.82, .55), (5.36, .55)]), u([(4.82, 1.35), (5.36, 1.35)]),
           u([(4.82, 2.25), (5.36, 2.25)]), u([(4.82, 5.75), (5.36, 5.75)]),
           u([(4.90, 6.05), (5.05, 11.35)]), u([(4.90, 6.05), (5.36, 6.05)]), u([(5.05, 11.35), (5.36, 11.35)]),  # kanatcik
           u([(3.45, 5.62), (5.36, 5.62)])]                                          # dis panel eki
    for y in (.75, 1.15, 2.4, 3.1, 3.8):                                            # oval bakim kapaklari
        ek.append(u(daire_sy(4.25, y, .09, .24)))
    for y in (1.75, 4.95):                                                  # kose kapaklar
        ek.append(u([(3.95, y - .17), (4.45, y - .17), (4.45, y + .17), (3.95, y + .17), (3.95, y - .17)]))
    for y in (7.0, 8.6, 10.2):
        ek.append(u(daire_sy(4.75 if y < 9 else 4.9, y, .06, .09, 10)))
KANAT -= union(ek) ^ kabuk_k


def ust_z(y):                               # kanat ust yuzunun yaklasik en yuksek noktasi (mm)
    t = np.interp(abs(y), [0, 1.2, 5.6, YU], [.34, .32, .29, .15])
    return m_(ZB + t)


def fairing(k):
    """motorun kanat ustune tasan sirti"""
    y = k*m_(YN)
    st = [(3.46, .15, 2.02), (3.66, .27, 2.29), (4.10, .27, 2.31), (4.60, .17, 2.27), (5.00, .06, 2.14)]
    f = govde([(X(s), w*S, m_(ZB), z*S, 2.2) for s, w, z in st], 60, 40).translate([0, y, 0])
    return f


KANAT += fairing(1) + fairing(-1)
# kanatcik/flap kumanda cikintilari ve uc levhalari
for k in (1, -1):
    for y in (1.9, 4.0):                                                    # flap menteseleri
        m = yan([(4.66, ZB), (5.02, ZB), (5.02, ZB + .34), (4.66, ZB + .34)], k*m_(y) - .3, k*m_(y) + .3)
        KANAT += m ^ KANAT.translate([0, 0, .35])
    for y in (6.35, 8.9):
        z = ust_z(y)
        KANAT += hull_pts([(X(s), k*m_(y) + dy, zz) for s, zz in ((4.55, m_(ZB) + .25), (5.12, m_(ZB) + .25),
                                                                   (4.98, z + .45)) for dy in (-.3, .3)])
    tepe_ = [(4.55, ZB), (5.32, ZB), (5.38, ZB + .50), (5.05, ZB + .50)]
    KANAT += yan(tepe_, k*m_(YU) - .5, k*m_(YU) + .5)


# ------------------------------------------------------------ motor + kuyruk kolu (ic yuzu duz)
NST = [(2.50, .27, 1.47, 2.01, 2.0), (2.68, .34, 1.33, 2.10, 2.8), (3.15, .35, 1.22, 2.13, 3.0),
       (3.35, .35, 1.32, 2.13, 3.0), (4.30, .34, 1.34, 2.10, 3.0), (5.05, .28, 1.40, 2.05, 2.8),
       (5.70, .12, 1.55, 1.95, 2.4)]


def motor():
    """sol motor kaportasi: dis yari yuvarlak, ic yari duz yuze kadar prizma"""
    dis = govde([(X(s), w*S, a*S, b*S, e) for s, w, a, b, e in NST], 120, 72)
    ss = np.linspace(2.50, 5.70, 90)
    tab = np.array(NST, float)
    alt = pchip(tab[:, 0], tab[:, 2], ss); ust = pchip(tab[:, 0], tab[:, 3], ss)
    sil = list(zip(ss, alt)) + list(zip(ss[::-1], ust[::-1]))
    m = (dis ^ box([-BUYUK, 0, -BUYUK], [BUYUK, BUYUK, BUYUK])).translate([0, m_(YN), 0])
    m += yan(sil, m_(YI), m_(YN) + .01)
    # kanat alti: hucum kenarinin arkasinda ust yuz duz
    m -= yan([(3.45, ZB), (6.0, ZB), (6.0, 3.0), (3.22, 3.0), (3.22, 2.15)], -BUYUK, BUYUK)
    return m


MOT = motor()


# (s, merkez z, dusey yari olcu m, yatay yari olcu mm)
KOL_S = [(5.20, 1.64, .25, 1.70), (5.75, 1.70, .27, 1.55), (6.40, 1.79, .235, 1.28), (7.20, 1.82, .20, 1.10),
         (9.50, 1.85, .19, 1.05), (10.80, 1.87, .21, 1.05), (11.45, 1.88, .23, 1.00), (12.00, 1.84, .17, .70)]


def kol_govdesi():
    t = np.array(KOL_S, float)
    ss = np.linspace(t[0, 0], t[-1, 0], 70)
    zc, rz, ry = (pchip(t[:, 0], t[:, i], ss) for i in (1, 2, 3))
    a = np.linspace(0, 2*np.pi, 40, endpoint=False)
    halka = []
    for s_, z_, h, w in zip(ss, zc, rz, ry):
        h = m_(h)
        yc = m_(YI) + w*w/np.hypot(w, h)          # alt duzlugun kenari 45 derece olsun
        halka.append(np.column_stack([np.full(40, X(s_)), yc + w*np.cos(a), m_(z_) + h*np.sin(a)]))
    m = union([hull_pts(np.vstack(p)) for p in zip(halka, halka[1:])])
    return m ^ box([-BUYUK, m_(YI), -BUYUK], [BUYUK, BUYUK, BUYUK])


_z = np.linspace(2.00, 3.80, 40)
FIN_ON = list(zip(pchip(np.array([2.00, 2.12, 2.28, 2.50, 2.80, 3.20, 3.80]),
                        np.array([10.55, 10.95, 11.22, 11.46, 11.66, 11.82, 11.99]), _z), _z))
FIN_P = FIN_ON + [(12.06, 3.84), (12.40, 3.84), (12.50, 2.10), (12.48, 1.45), (12.36, 1.24), (11.98, 1.22),
                  (11.45, 1.68), (10.9, 1.74)]
XAT, RAT = X(5.05), m_(0.30)
GEAR_Y = (m_(YI), m_(YI) + 1.8)
KOL = MOT + kol_govdesi() + yan(FIN_P, m_(YI), YF)
# ana inis takimi (ayni duz yuzden baslar): cift dikme, capraz kol, makas
KOL += yan([(4.77, 1.45), (4.91, 1.45), (5.02, .30), (4.90, .30)], *GEAR_Y)
KOL += yan([(5.00, 1.45), (5.14, 1.45), (5.16, .30), (5.04, .30)], *GEAR_Y)
KOL += yan([(4.31, 1.40), (4.49, 1.40), (4.98, .84), (4.92, .68)], m_(YI), m_(YI) + 1.3)     # capraz
for z0, z1 in ((1.10, 1.00), (.72, .62)):
    KOL += yan([(4.84, z0), (5.14, z0), (5.14, z1), (4.84, z1)], m_(YI), m_(YI) + 1.6)
for a_, b_ in (((5.10, 1.04), (5.48, .80)), ((5.48, .80), (5.10, .50))):                 # makas
    KOL += yan([(a_[0], a_[1] + .06), (b_[0], b_[1] + .06), (b_[0], b_[1] - .06), (a_[0], a_[1] - .06)],
               m_(YI), m_(YI) + 1.2)
KOL += cyl((XAT, m_(YI), RAT), (XAT, m_(YI) + 2.0, RAT), RAT, seg=56)
jy = m_(YI) + 2.0                                       # jant: dis yuzde halka oluk
KOL -= cyl((XAT, jy - .3, RAT), (XAT, jy + 1, RAT), RAT*.62, seg=48) - cyl((XAT, jy - .4, RAT), (XAT, jy + 2, RAT), RAT*.30, seg=32)
# cene hava agzi ve egzoz
KOL -= box([X(2.63), m_(YN) - .2, m_(1.27)], [X(2.40), m_(YN) + 1.6, m_(1.52)])
EGZOZ = np.array((X(3.75), m_(YN + .34), m_(1.72)))
KOL -= ball(EGZOZ + (0, .35, 0), .85, 28)
kabuk_m = KOL - KOL.translate([0, -.25, 0])
halka_e = cyl(EGZOZ - (0, 2, 0), EGZOZ + (0, 2, 0), 1.3, seg=40) - cyl(EGZOZ - (0, 3, 0), EGZOZ + (0, 3, 0), .82, seg=40)
EGZ_HALKA = halka_e ^ (KOL.translate([0, .3, 0]) - KOL)
KOL += EGZ_HALKA
KOL -= (yan_cizgi([(2.82, 1.30), (2.82, 2.12)]) + yan_cizgi([(2.82, 1.86), (3.40, 1.86), (5.10, 1.78)])
        + yan_cizgi([(4.35, 1.45), (4.35, 1.88)]) + yan_cizgi([(7.6, 1.66), (7.6, 2.02)])
        + yan_cizgi([(12.17, 1.38), (12.17, 3.15)]) + yan_cizgi([(12.17, 3.55), (12.17, 3.80)])  # dumen, bayrakta kesik
        + yan_cizgi([(12.17, 2.55), (12.45, 2.55)]) + yan_cizgi([(12.17, 3.15), (12.45, 3.15)])) ^ kabuk_m
# dumen mentese cikintilari
for z in (2.45, 2.95):
    KOL += yan([(12.06, z), (12.30, z), (12.30, z + .09), (12.06, z + .09)], YF - .3, YF + .45)

# kanat yuvasina giren dil (sol ve sag farkli boyda), dil duz yuzden baslar
KDIL = {1: ([(3.72, ZB - .05), (4.40, ZB - .05), (4.40, ZB + .11), (4.34, ZB + .16), (3.72, ZB + .16)], 2.6),
        -1: ([(3.92, ZB - .05), (4.68, ZB - .05), (4.68, ZB + .13), (4.00, ZB + .13), (3.92, ZB + .08)], 2.0)}


def kdil_y(k):
    a, b = k*m_(YI), k*(m_(YI) + KDIL[k][1])
    return min(a, b), max(a, b)


# pervane pimi: motor on yuzunden one; ic tarafi 45 derece (desteksiz)
XP0, ZP = X(2.50), m_(ZN)
PL = 1.2


def pim_xy(k, pay=0.0):
    wy, wz = 1.09, 0.7          # 1,4 mm kalin; gobek cidari en az 0,6 kaliyor
    y = k*m_(YN)
    pts = [(XP0 - .4, y - k*wy), (XP0, y - k*wy), (XP0 + PL, y - k*(wy - PL)), (XP0 + PL, y + k*wy),
           (XP0 - .4, y + k*wy)]
    return pts, wz


def pim(k):
    pts, wz = pim_xy(k)
    return prism_xy(pts, ZP - wz, ZP + wz)


def pim_yuva(k):
    pts, wz = pim_xy(k)
    return yuva(pts, ZP - wz, ZP + wz, "xy")


# ------------------------------------------------------------ yatay kuyruk
ZS0 = 2.12
TS = 1.2
ST_TAB = {1: (11.42, 11.90), -1: (11.62, 11.98)}          # sol ve sag uc dili farkli


def st_tab(k):
    a, b = ST_TAB[k]
    return [(X(b), m_(ZS0)), (X(a), m_(ZS0)), (X(a), m_(ZS0) + TS), (X(b), m_(ZS0) + TS)]


def stab():
    y = m_(YI)
    z = m_(ZS0)
    m = prism_xz([(X(12.08), z), (X(11.18), z), (X(11.18), z + TS*.35), (X(11.30), z + TS),
                  (X(11.85), z + TS), (X(12.08), z + .5)], -y + BOSLUK, y - BOSLUK)
    for k in (1, -1):
        a, b = sorted((k*(y - BOSLUK - .2), k*YF))
        m += prism_xz(st_tab(k), a, b)
    kab = m - m.translate([0, 0, -.25])
    m -= (ust_cizgi([(11.86, -1.40), (11.86, 1.40)]) + ust_cizgi([(11.86, -.9), (12.1, -.9)])
          + ust_cizgi([(11.86, .9), (12.1, .9)])) ^ kab
    return m


STAB = stab()

# ------------------------------------------------------------ pervane (3 pala)
RP, TP = m_(1.15), 1.0
RS = m_(0.31)


def pervane(k):
    y = m_(YN)*k
    hub = cyl((XP0 + .001, y, ZP), (X(2.36), y, ZP), RS, seg=64)
    sp = union([cyl((X(a), y, ZP), (X(b), y, ZP), m_(ra), m_(rb), 48)
                for a, b, ra, rb in ((2.36, 2.22, .31, .285), (2.22, 2.10, .285, .20), (2.10, 1.99, .20, .05))])
    # ince uzun, ucu geriye kivrik pala: (orta cizgi kaymasi, yaricap, veter)
    iz = [(0.0, 1.2, 1.0), (.10, 2.8, 1.35), (.18, 4.4, 1.45), (.05, 5.8, 1.30), (-.28, 6.9, 1.10), (-.62, RP - .25, .85),
          (-.80, RP, .55)]
    pala = [(c - w/2, q) for c, q, w in iz] + [(c + w/2, q) for c, q, w in iz[::-1]]
    b = Manifold()
    for i in range(3):
        a = np.radians(120*i)
        q = [(y + v*np.cos(a) + q_*np.sin(a), ZP - v*np.sin(a) + q_*np.cos(a)) for v, q_ in pala]
        b += prism_yz(q, XP0 + .001, XP0 + TP)
    return hub + sp + b - pim_yuva(k)


PERV = {1: pervane(1), -1: pervane(-1)}

# ------------------------------------------------------------ bos askilar (kanat altina gomulen serit)
ASKI_Y = (2.62, 3.48, 4.34)
SER_D = 0.7


def serit_poly(k):
    pts = [(3.78, 2.40), (4.70, 2.40), (4.70, 4.56), (3.95, 4.56), (3.78, 4.40)]
    return [(X(s), k*m_(y)) for s, y in pts]


def aski(k):
    z = m_(ZB)
    m = prism_xy(serit_poly(k), z, z + SER_D)
    for y in ASKI_Y:
        y = k*m_(y)
        m += prism_xz(P_([(3.80, ZB + .01), (4.68, ZB + .01), (4.55, ZB - .20), (3.98, ZB - .20)]), y - .55, y + .55)
        m += prism_xz(P_([(3.86, ZB - .17), (4.64, ZB - .17), (4.58, ZB - .27), (3.90, ZB - .27)]), y - .7, y + .7)
        for s in (4.05, 4.40):          # kanca disleri
            m += cyl((X(s), y, m_(ZB - .25)), (X(s), y, m_(ZB - .34)), .55, .48, 20)
    return m


ASKI = aski(1) + aski(-1)

# ------------------------------------------------------------ parcalar
KOL_M = {}
for k in (1, -1):
    q = KOL if k > 0 else KOL.mirror([0, 1, 0])
    q += yan(KDIL[k][0], *kdil_y(k))
    q += pim(k)
    q -= yuva(st_tab(k), min(k*(m_(YI) - 1), k*(YF + 1)), max(k*(m_(YI) - 1), k*(YF + 1)), agiz=(1, k*m_(YI), k))
    KOL_M[k] = q

ALTTAN = (2, m_(ZB), 1)
for p in DIL:
    KANAT -= yuva(P_(p), -1.1, 1.1, agiz=ALTTAN)
for k in (1, -1):
    KANAT -= yuva(P_(KDIL[k][0]), *kdil_y(k), agiz=ALTTAN)
    KANAT -= yuva(serit_poly(k), m_(ZB) - 1, m_(ZB) + SER_D, "xy", agiz=ALTTAN)


# ------------------------------------------------------------ agirlik merkezi ve stand
def merkez(m):
    T = tris(m)
    a, b, c = T[:, 0], T[:, 1], T[:, 2]
    v = np.einsum("ij,ij->i", a, np.cross(b, c)) / 6
    return (v[:, None]*(a + b + c)/4).sum(0)/v.sum(), v.sum()


UCAK = [GOVDE, BT, KANAT, KOL_M[1], KOL_M[-1], STAB, PERV[1], PERV[-1], ASKI]
tm = [merkez(m) for m in UCAK]
CG = sum(c*v for c, v in tm)/sum(v for _, v in tm)
S_CG = 6.25 - CG[0]/S

# ayak: agirlik merkezinin altinda, govdeye giren dil
AS = (4.31, 5.03)                            # dil, agirlik merkezine (s 4,67) ortali
TAB_P = [(AS[0] + .06, .90), (AS[1] - .06, .90), (AS[1] - .06, 1.30), (AS[1] - .14, 1.38), (AS[0] + .06, 1.38)]
TAB_M = yan(TAB_P, -1.0, 1.0)
GOVDE -= yuva(P_(TAB_P), -1.0, 1.0, agiz=(2, m_(1.04), 1))

ZEM = 0.6                                   # taban ust yuzu (tekerler yuvaya oturur)
TL, TW, TH = 96.0, 46.0, 7.0
XT = X(4.3)
TAB = taban("AKSUNGUR", TL, TW, TH).translate([XT, 0, ZEM])
AYAK = yan([(AS[0], .05), (AS[1], .05), (AS[1], 1.04), (AS[0], 1.04)], -1.4, 1.4)
STAND = TAB + AYAK + TAB_M
# teker yuvalari
tekerler = [(XBT, -1.6, 0.0, RBT), (XAT, m_(YI), m_(YI) + 2.0, RAT), (XAT, -m_(YI) - 2.0, -m_(YI), RAT)]
for x, y0, y1, r in tekerler:
    h = float(np.sqrt(r*r - (r - ZEM)**2)) + BOSLUK
    STAND -= box([x - h, y0 - BOSLUK, 0.0], [x + h, y1 + BOSLUK, ZEM + 5])

GL = GOVDE ^ box([-BUYUK, 0, -BUYUK], [BUYUK, BUYUK, BUYUK])
GR = (GOVDE ^ box([-BUYUK, -BUYUK, -BUYUK], [BUYUK, 0, BUYUK])) + BT

# govde yarilarini hizalayan iki ayri kama (kesim yuzunde; bir kosesi pahli, boylari farkli)
KD = 1.5                                    # her yariya giren boy
KAMALAR = []
for s_, z_, w, h in ((1.60, 1.65, 2.4, 2.0), (5.40, 1.50, 2.0, 2.0)):
    x, z, a, b = X(s_), m_(z_), w/2, h/2
    pts = [(x - a, z - b), (x + a, z - b), (x + a, z + b - .8), (x + a - .8, z + b), (x - a, z + b)]
    GL -= yuva(pts, 0, KD, agiz=(1, 0, 1))
    GR -= yuva(pts, -KD, 0, agiz=(1, 0, -1))
    KAMALAR.append(prism_xz(pts, -KD + .1, KD - .1))
KAMA = union(KAMALAR)

P = {"1_govde_sol": GL, "2_govde_sag": GR, "3_kanat": KANAT, "4_motor_kol_sol": KOL_M[1],
     "5_motor_kol_sag": KOL_M[-1], "6_yatay_kuyruk": STAB, "7_pervane_sol": PERV[1], "8_pervane_sag": PERV[-1],
     "9_askilar": ASKI, "10_stand": STAND, "11_govde_kamalari": KAMA}

# ------------------------------------------------------------ boya
GRI, ACIK, KOYU, SIYAH, BEYAZ, KIRMIZI, ANTRASIT = "gri", "acik", "koyu", "siyah", "beyaz", "kirmizi", "antrasit"
KIZIL = "kizil"
renkler = {GRI: (0.30, 0.34, 0.38), ACIK: (0.42, 0.45, 0.48), KOYU: (0.085, 0.095, 0.11), SIYAH: (0.012, 0.012, 0.014),
           BEYAZ: (0.80, 0.81, 0.82), KIRMIZI: (0.55, 0.015, 0.012), ANTRASIT: (0.05, 0.055, 0.065), KIZIL: (0.20, 0.028, 0.022)}


dis_kabuk = loft(ST, -0.2) - loft(ST, 0.35)   # yuzeyle cakisik yuz kalmasin diye disa tasar
# kuyruk numarasi ve pervane uyarilari (yalniz renk). Serit pervane duzleminde,
# ustteki ok geriden, alttaki onden seridi gosterir.
SS = 2.40


def yazisi(metin, boy, sm, z, don=0, dar=1.0):
    return iki_yan(yazi(metin, boy, .05)[0].scale([dar, 1]).rotate(don), sm, z)


def ok(uc, z, yon):                         # yon=+1: ok burna bakar
    govde_ = yan([(uc + .10*yon, z - .025), (uc + .34*yon, z - .025), (uc + .34*yon, z + .025), (uc + .10*yon, z + .025)], -60, 60)
    return govde_ + yan([(uc, z), (uc + .12*yon, z + .065), (uc + .12*yon, z - .065)], -60, 60)


numara = yazisi("TCB884", .85, 2.95, 1.55) ^ dis_kabuk
serit = yan([(SS - .08, 1.10), (SS + .08, 1.10), (SS + .08, 2.28), (SS - .08, 2.28)], -60, 60) ^ dis_kabuk
serit_yazi = yazisi("PROPELLER", .75, SS, 1.69, -90) ^ dis_kabuk
isaret = ok(SS + .14, 1.86, 1) + ok(SS - .14, 1.46, -1)
for metin, sm, z in (("TEHL\u0130KE", SS + .26, 2.01), ("DANGER", SS + .26, 1.72),
                     ("TEHL\u0130KE", SS - .34, 1.61), ("DANGER", SS - .34, 1.32)):
    isaret += yazisi(metin, .4, sm, z, dar=.85)
isaret = (isaret ^ dis_kabuk) + serit
ucgen = union([yan([(.95, 1.62), (1.20, 1.54), (1.20, 1.70)], -60, 60)]) ^ dis_kabuk
kam_m = ball((XK, 0, ZK), RK + .3, 40) - box([-BUYUK, -BUYUK, m_(1.05)], [BUYUK, BUYUK, BUYUK])
lens_m = union([ball(c, r + .25, 24) for c, r in LENS])
lastik_b = cyl((XBT, -3, RBT), (XBT, 3, RBT), RBT + .1) - cyl((XBT, -4, RBT), (XBT, 4, RBT), RBT*.5)
takim_b = box([X(1.85), -3, -1], [X(0.90), 3, m_(1.02)])
govde_boya = [(GRI, None), (SIYAH, lens_m), (ACIK, kam_m), (BEYAZ, serit_yazi), (KIRMIZI, isaret), (SIYAH, numara), (KOYU, ucgen), (SIYAH, box([X(6.58), -1.6, m_(1.6)], [X(6.30), 1.6, 40]) - loft(ST, .05))]
P_boya = {"1_govde_sol": govde_boya,
          "2_govde_sag": govde_boya + [(SIYAH, lastik_b), (BEYAZ, BT_GOBEK), (KOYU, takim_b)]}

kanat_uc = box([-BUYUK, m_(YU) - .6, m_(ZB) + .9], [BUYUK, BUYUK, 60])
kanat_uc += kanat_uc.mirror([0, 1, 0])
P_boya["3_kanat"] = [(GRI, None), (KOYU, kanat_uc)]


def boya_kol(k):
    y = lambda a, b: (min(k*a, k*b), max(k*a, k*b))
    lastik = cyl((XAT, -BUYUK, RAT), (XAT, BUYUK, RAT), RAT + .1) - cyl((XAT, -BUYUK, RAT), (XAT, BUYUK, RAT), RAT*.64)
    lastik = lastik ^ box([X(5.45), -BUYUK, -1], [X(4.65), BUYUK, m_(.62)])
    gobek = cyl((XAT, -BUYUK, RAT), (XAT, BUYUK, RAT), RAT*.64)
    takim = box([X(5.60), -BUYUK, -1], [X(4.28), BUYUK, m_(1.20)])
    agiz = box([X(2.72), -BUYUK, m_(1.24)], [X(2.40), BUYUK, m_(1.54)])
    egz = ball(EGZOZ*(1, k, 1) + (0, .35*k, 0), 1.1, 24)
    egz_halka = cyl(EGZOZ*(1, k, 1) - (0, 2, 0), EGZOZ*(1, k, 1) + (0, 2, 0), 1.34, seg=40) - egz
    egz_halka ^= box([-BUYUK, min(k*(m_(YN) + 1), k*40), -BUYUK], [BUYUK, max(k*(m_(YN) + 1), k*40), BUYUK])
    # bayrak: dikey kuyrugun dis yuzunde
    fy = y(YF - .35, YF + 2)
    s0, s1, z0, z1 = 12.00, 12.42, 3.20, 3.50
    al = yan([(s0, z0), (s1, z0), (s1, z1), (s0, z1)], *fy)
    cx, cz, R = X((s0 + s1)/2), m_((z0 + z1)/2), m_(.105)
    u = 1 if k > 0 else -1              # ay yildiz disaridan bakinca duz
    daire = lambda x, z, r: CrossSection.circle(r, 40).translate([x, z])
    ay = daire(cx + u*R*.35, cz, R) - daire(cx + u*R*.35 - u*R*.28, cz, R*.8)
    yld = cs([(cx + u*R*.35 - u*R*1.25 + R*(.52 if i % 2 == 0 else .2)*np.cos(np.radians(90 + 36*i)),
               cz + R*(.52 if i % 2 == 0 else .2)*np.sin(np.radians(90 + 36*i))) for i in range(10)])
    ayyildiz = (ay + yld).extrude(fy[1] - fy[0]).rotate([90, 0, 0]).translate([0, fy[1], 0])
    # kokart: kolun dis yuzunde
    ry = y(m_(YI) + 1.0, m_(YI) + 6)
    halka = lambda r: cyl((X(6.55), ry[0], m_(1.80)), (X(6.55), ry[1], m_(1.80)), m_(r), seg=40)
    return [(GRI, None), (SIYAH, lastik), (BEYAZ, gobek ^ box([X(5.45), -BUYUK, -1], [X(4.65), BUYUK, m_(.62)])), (KOYU, takim), (SIYAH, agiz), (KOYU, egz), (KIZIL, egz_halka),
            (BEYAZ, ayyildiz), (KIRMIZI, al), (BEYAZ, halka(.10) - halka(.055)), (KIRMIZI, halka(.15))]


P_boya["4_motor_kol_sol"] = boya_kol(1)
P_boya["5_motor_kol_sag"] = boya_kol(-1)
P_boya["6_yatay_kuyruk"] = [(GRI, None)]
for ad, k in (("7_pervane_sol", 1), ("8_pervane_sag", -1)):
    gobek = cyl((-BUYUK, k*m_(YN), ZP), (BUYUK, k*m_(YN), ZP), RS + .02, seg=64)
    uc = box([-BUYUK]*3, [BUYUK]*3) - cyl((-BUYUK, k*m_(YN), ZP), (BUYUK, k*m_(YN), ZP), RP - 1.3)
    P_boya[ad] = [(SIYAH, None), (BEYAZ, gobek), (BEYAZ, uc)]
P_boya["9_askilar"] = [(GRI, None), (KOYU, box([-BUYUK, -BUYUK, -BUYUK], [BUYUK, BUYUK, m_(ZB) - .05]))]
P_boya["11_govde_kamalari"] = [(GRI, None)]
P_boya["10_stand"] = [(ANTRASIT, None),
                      (BEYAZ, box([-BUYUK, -BUYUK, ZEM - TH - 1], [BUYUK, -TW/2 - .02, ZEM - .2]))]

# ------------------------------------------------------------ baski yonleri ve gorunum
I = np.eye(3)
Rx, Ry = (lambda a: rot((1, 0, 0), a)), (lambda a: rot((0, 1, 0), a))
orient = {"1_govde_sol": Rx(90), "2_govde_sag": Rx(-90), "3_kanat": I, "4_motor_kol_sol": Rx(90),
          "5_motor_kol_sag": Rx(-90), "6_yatay_kuyruk": I, "7_pervane_sol": Ry(-90), "8_pervane_sag": Ry(-90),
          "9_askilar": [Rx(180), Rx(180)], "10_stand": I, "11_govde_kamalari": [I, I]}
patlat = {"1_govde_sol": [0, 14, -14], "2_govde_sag": [0, -14, -14], "3_kanat": [0, 0, 20],
          "4_motor_kol_sol": [-6, 30, -4], "5_motor_kol_sag": [-6, -30, -4], "6_yatay_kuyruk": [-6, 0, -4],
          "7_pervane_sol": [22, 30, -4], "8_pervane_sag": [22, -30, -4], "9_askilar": [0, 0, 6], "10_stand": [0, 0, -44],
          "11_govde_kamalari": [0, 0, -14]}
# montaj kesitleri: (baslik, merkez, kesit normali, yataydaki eksen, yari boy, [pimli, soketliler...])
ex, ey, ez = (1, 0, 0), (0, 1, 0), (0, 0, 1)
kesitler = [
    ("gövde kaması (üstten)", (X(1.60), 0.0, m_(1.65)), ez, ex, 5, ["11_govde_kamalari", "1_govde_sol", "2_govde_sag"]),
    ("gövde dili - kanat (yan)", (X(4.3), .5, m_(ZB)), ey, ex, 9, ["1_govde_sol", "3_kanat"]),
    ("sol motor dili - kanat", (X(4.0), m_(YI) + 1.0, m_(ZB)), ey, ex, 9, ["4_motor_kol_sol", "3_kanat"]),
    ("sağ motor dili - kanat", (X(4.3), -m_(YI) - 1.0, m_(ZB)), ey, ex, 9, ["5_motor_kol_sag", "3_kanat"]),
    ("sol pervane pimi (üstten)", (XP0, m_(YN), ZP), ez, ex, 5, ["4_motor_kol_sol", "7_pervane_sol"]),
    ("sağ pervane pimi (üstten)", (XP0, -m_(YN), ZP), ez, ex, 5, ["5_motor_kol_sag", "8_pervane_sag"]),
    ("yatay kuyruk dili", (X(11.75), m_(YI), m_(ZS0) + .6), ex, ey, 5, ["6_yatay_kuyruk", "4_motor_kol_sol"]),
    ("askı şeridi - kanat", (X(4.2), m_(3.48), m_(ZB)), ex, ey, 9, ["9_askilar", "3_kanat"]),
    ("stand ayağı - gövde", (X(S_CG), 0.0, m_(1.15)), ex, ey, 6, ["10_stand", "1_govde_sol", "2_govde_sag"]),
    ("stand ayağı (yan)", (X(S_CG), .5, m_(1.15)), ey, ex, 7, ["10_stand", "1_govde_sol"]),
]

if __name__ == "__main__":
    kok = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)))
    aktar(kok, dict(model="aksungur", parts=P, orient=orient, boyalar=P_boya, renkler=renkler, patlat=patlat,
                    kesitler=kesitler,
                    gorunum=dict(ad="aksungur", merkez=[0.0, 0.0, 10.0], boy=170.0, stand=["10_stand"],
                                 dosya="0_aksungur_tamami")))
    sm, sa = X(5.05), X(1.35)
    print(f"agirlik merkezi: s={S_CG:.2f} m, y={CG[1]:.2f} mm; burun tekeri s=1.35, ana tekerler s=5.05; "
          f"burun tekerine binen yuk %{100*(CG[0] - sm)/(sa - sm):.0f}")
    hepsi = union(UCAK).bounding_box()
    print(f"aciklik {hepsi[4]-hepsi[1]:.1f} mm, boy {hepsi[3]-hepsi[0]:.1f} mm, yukseklik {hepsi[5]-hepsi[2]:.1f} mm")
