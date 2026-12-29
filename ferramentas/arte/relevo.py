"""Cat.q: o ateliê de relevo. Cada desenho nasce de um modelo de volumes simples (elipsoides, cápsulas, caixas…), visto de um ponto fixo.
A cor não vem de luz pintada: vem de LISTRAS que acompanham o volume, mais grossas na sombra e mais finas na luz. É a técnica do jogo (op art)
em serigrafia: uma tinta escura, uma cor por parte do jogo e o papel. Precisa de numpy, numba e Pillow."""
import numpy as np, numba as nb
from PIL import Image, ImageFilter
from skimage.filters import gaussian
F = nb.float32
TINTA, PAPEL = (29, 27, 38), (250, 247, 240)
ATO = {1: (200, 72, 38), 2: (36, 78, 172), 3: (12, 122, 92), 4: (142, 44, 120)}

def rot(rx=0, ry=0, rz=0):
    a, b, c = np.radians([rx, ry, rz]); X = np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]]); Y = np.array([[np.cos(b), 0, np.sin(b)], [0, 1, 0], [-np.sin(b), 0, np.cos(b)]]); Z = np.array([[np.cos(c), -np.sin(c), 0], [np.sin(c), np.cos(c), 0], [0, 0, 1]])
    return Y @ X @ Z

class Modelo:
    """Lista de volumes. mat = nome do material; k = o quanto o volume se funde ao anterior; menos=True escava."""
    def __init__(s): s.P, s.mats, s.cent = [], [], []
    def _p(s, tipo, c, R, a, mat, k, menos, grupo):
        if mat not in s.mats: s.mats.append(mat)
        s.P.append([tipo, *c, *np.asarray(R).ravel(), *(list(a) + [0] * 7)[:7], s.mats.index(mat), k, -1 if menos else 1, grupo]); return s
    def elip(s, c, r, mat, k=0, R=None, menos=False, g=0): return s._p(0, c, np.eye(3) if R is None else R, r, mat, k, menos, g)
    def caps(s, a, b, ra, rb, mat, k=0, menos=False, g=0): return s._p(1, a, np.eye(3), [*b, ra, rb], mat, k, menos, g)
    def caixa(s, c, m, mat, r=.02, k=0, R=None, menos=False, g=0): return s._p(2, c, np.eye(3) if R is None else R, [*m, r], mat, k, menos, g)
    def disco(s, c, h, r, mat, q=.01, k=0, R=None, menos=False, g=0): return s._p(3, c, np.eye(3) if R is None else R, [h, r, q], mat, k, menos, g)
    def aro(s, c, r, t, mat, k=0, R=None, menos=False, g=0): return s._p(4, c, np.eye(3) if R is None else R, [r, t], mat, k, menos, g)
    def fio(s, pts, r0, r1, mat, k=.02, g=0):
        n = len(pts) - 1
        for i in range(n): s.caps(pts[i], pts[i + 1], r0 + (r1 - r0) * i / n, r0 + (r1 - r0) * (i + 1) / n, mat, k if i else 0, g=g)
        return s
    def render(s, larg, alt, escala, centro=(0, 0), yaw=0, pitch=12, ss=2):
        """escala: pixels por unidade. Devolve um dicionário de camadas já na resolução ss×."""
        P = np.array(s.P, np.float32); W, H = larg * ss, alt * ss
        V = rot(pitch, yaw).astype(np.float32)
        pos, nor, mat, dep = _marcha(P, W, H, np.float32(1 / (escala * ss)), np.float32(centro[0]), np.float32(centro[1]), V)
        return dict(pos=pos, nor=nor, mat=mat, dep=dep, mats=s.mats, V=V, esc=escala * ss, cen=centro, W=W, H=H, ss=ss)

@nb.njit(cache=True)
def _sdf(P, x, y, z):
    d = 1e3; m = -1
    for i in range(P.shape[0]):
        p = P[i]; t = p[0]; qx, qy, qz = x - p[1], y - p[2], z - p[3]
        if t != 1:
            lx = p[4] * qx + p[7] * qy + p[10] * qz; ly = p[5] * qx + p[8] * qy + p[11] * qz; lz = p[6] * qx + p[9] * qy + p[12] * qz
        if t == 0:
            a, b, c = p[13], p[14], p[15]
            k0 = np.sqrt((lx / a) ** 2 + (ly / b) ** 2 + (lz / c) ** 2); k1 = np.sqrt((lx / a / a) ** 2 + (ly / b / b) ** 2 + (lz / c / c) ** 2)
            e = k0 * (k0 - 1) / k1 if k1 > 1e-6 else -min(a, b, c)
        elif t == 1:
            bx, by, bz = p[13] - p[1], p[14] - p[2], p[15] - p[3]; L = bx * bx + by * by + bz * bz
            h = max(0., min(1., (qx * bx + qy * by + qz * bz) / L)); e = np.sqrt((qx - bx * h) ** 2 + (qy - by * h) ** 2 + (qz - bz * h) ** 2) - (p[16] + (p[17] - p[16]) * h)
        elif t == 2:
            r = p[16]; ax, ay, az = abs(lx) - p[13] + r, abs(ly) - p[14] + r, abs(lz) - p[15] + r
            e = np.sqrt(max(ax, 0.) ** 2 + max(ay, 0.) ** 2 + max(az, 0.) ** 2) + min(max(ax, ay, az), 0.) - r
        elif t == 3:
            r = p[15]; a = np.sqrt(lx * lx + lz * lz) - p[14] + r; b = abs(ly) - p[13] + r
            e = np.sqrt(max(a, 0.) ** 2 + max(b, 0.) ** 2) + min(max(a, b), 0.) - r
        else:
            a = np.sqrt(lx * lx + lz * lz) - p[13]; e = np.sqrt(a * a + ly * ly) - p[14]
        k = p[21]
        if p[22] > 0:
            if e < d: m = int(p[20])
            if k > 0:
                h = max(k - abs(d - e), 0.) / k; d = min(d, e) - h * h * k * .25
            else: d = min(d, e)
        else:
            e = -e
            if e > d: m = int(p[20])
            if k > 0:
                h = max(k - abs(d - e), 0.) / k; d = max(d, e) + h * h * k * .25
            else: d = max(d, e)
    return d, m

@nb.njit(cache=True)
def _normal(P, x, y, z):
    e = .0015; a = _sdf(P, x + e, y, z)[0] - _sdf(P, x - e, y, z)[0]; b = _sdf(P, x, y + e, z)[0] - _sdf(P, x, y - e, z)[0]; c = _sdf(P, x, y, z + e)[0] - _sdf(P, x, y, z - e)[0]
    l = np.sqrt(a * a + b * b + c * c) + 1e-9; return a / l, b / l, c / l

@nb.njit(parallel=True, cache=True)
def _marcha(P, W, H, u, cx, cy, V):
    pos = np.zeros((H, W, 3), F); nor = np.zeros((H, W, 3), F); mat = -np.ones((H, W), nb.int16); dep = np.full((H, W), np.float32(99), F)
    for j in nb.prange(H):
        for i in range(W):
            sx = (i + .5 - W / 2) * u + cx; sy = (H / 2 - j - .5) * u + cy; t = -6.
            for _ in range(140):
                # câmera ortográfica olhando para -z
                x = V[0, 0] * sx + V[0, 1] * sy - V[0, 2] * t; y = V[1, 0] * sx + V[1, 1] * sy - V[1, 2] * t; z = V[2, 0] * sx + V[2, 1] * sy - V[2, 2] * t
                d, m = _sdf(P, x, y, z)
                if d < .0006 or t > 6: break
                t += d * .82
            if d < .004 and t <= 6:
                n0, n1, n2 = _normal(P, x, y, z)
                pos[j, i, 0] = x; pos[j, i, 1] = y; pos[j, i, 2] = z; nor[j, i, 0] = n0; nor[j, i, 1] = n1; nor[j, i, 2] = n2; mat[j, i] = m; dep[j, i] = t
    return pos, nor, mat, dep

LUZ = np.array([-.45, .72, .53]); LUZ = LUZ / np.linalg.norm(LUZ)
def luz(r, L=LUZ): return np.clip((r["nor"] @ L.astype(np.float32)) * .55 + .45, 0, 1)
def onda(f, duty): 
    """1 onde há tinta. f = fase (1 = uma listra completa); duty = fração escura."""
    return np.abs((f % 1) - .5) * 2 > 1 - duty
def contorno(r, px=2.2, dobra=.35):
    """Linha onde a silhueta ou um volume termina."""
    d, n, m = r["dep"], r["nor"], r["mat"]; E = np.zeros(d.shape, bool)
    for ax in (0, 1):
        dd = np.abs(np.diff(d, axis=ax)); sl = [slice(None)] * 2; sl[ax] = slice(0, -1); E[tuple(sl)] |= dd > .035
        dn = 1 - (np.take(n, range(0, n.shape[ax] - 1), ax) * np.take(n, range(1, n.shape[ax]), ax)).sum(-1); a = np.take(m, range(0, m.shape[ax] - 1), ax) >= 0; b = np.take(m, range(1, m.shape[ax]), ax) >= 0; E[tuple(sl)] |= (dn > dobra) & a & b | (a != b)
    return gaussian(E.astype(np.float32), px * r["ss"] / 2) > .16
def projeta(r, p):
    """Ponto 3D para pixel (já em ss×)."""
    c = r["V"].T @ np.asarray(p, float); return ((c[0] - r["cen"][0]) * r["esc"] + r["W"] / 2, r["H"] / 2 - (c[1] - r["cen"][1]) * r["esc"])

_g = np.random.default_rng(8)
def serigrafia(cor, alfa, ss, grao=1.0, saida=None):
    """Tinta de serigrafia: borda levemente irregular e falhas miúdas onde a tinta não pegou. cor: HxWx3 0-255; alfa: HxW 0-1."""
    H, W = alfa.shape
    ru = gaussian(_g.normal(size=(H, W)).astype(np.float32), 1.6 * ss); ru /= ru.std(); rg = gaussian(_g.normal(size=(H // 2 + 1, W // 2 + 1)).astype(np.float32), 14 * ss / 2); rg = np.kron(rg / rg.std(), np.ones((2, 2), np.float32))[:H, :W]
    esc = cor.astype(np.float32).mean(-1) < 150
    falha = esc & (ru + rg * .55 > 3.25 / max(grao, .01)); c = cor.astype(np.float32); c[falha] = c[falha] * .45 + np.array(PAPEL) * .55
    c = np.clip(c + (ru * 1.1)[..., None], 0, 255)
    im = Image.fromarray(np.dstack([c, alfa * 255]).astype(np.uint8), "RGBA")
    # reduzir com alfa pré-multiplicado, para não sobrar halo
    a = np.asarray(im, np.float32); a[..., :3] *= a[..., 3:] / 255; h, w = H // ss, W // ss; q = a[:h * ss, :w * ss].reshape(h, ss, w, ss, 4).mean((1, 3)); al = q[..., 3:]; q[..., :3] = np.where(al > 0, q[..., :3] * 255 / np.maximum(al, 1e-3), 255)
    return Image.fromarray(np.clip(q, 0, 255).astype(np.uint8), "RGBA")
