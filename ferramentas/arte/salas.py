"""As doze salas do Observatório Listrado, vistas de cima e de lado como numa maquete. O piso é um padrão; o objeto da sala empurra o padrão
para cima e as listras contam o volume. Cada sala sai em três estados (pronto, traco, tracejado) e numa versão lisa, sem padrão."""
import sys, numpy as np
from PIL import Image, ImageDraw
from relevo import *
W, H, ESC = 620, 446, 205

def base(M, forma="disco"):
    """Piso fino, sempre por dentro de uma parede baixa e grossa: nada do piso aparece do lado de fora."""
    if forma == "disco": M.disco((0, -.012, 0), .012, 1.17, "piso", .005); M.aro((0, .0, 0), 1.18, .062, "parede")
    elif forma == "quadro": M.caixa((0, -.012, 0), (1.12, .012, .92), "piso", .005); [M.caps(a, b, .062, .062, "parede") for a, b in [((-1.12, 0, -.92), (1.12, 0, -.92)), ((1.12, 0, -.92), (1.12, 0, .92)), ((1.12, 0, .92), (-1.12, 0, .92)), ((-1.12, 0, .92), (-1.12, 0, -.92))]]
    else:  # oitavado: a união de quatro faixas giradas
        p = [(1.2 * np.cos(np.radians(22.5 + 45 * i)), 0, 1.2 * np.sin(np.radians(22.5 + 45 * i))) for i in range(9)]; [M.caixa((0, -.012, 0), (1.2 * np.cos(np.pi / 8), .012, 1.2 * np.sin(np.pi / 8)), "piso", .005, R=rot(0, 45 * i)) for i in range(4)]; [M.caps(p[i], p[i + 1], .062, .062, "parede") for i in range(8)]
G = lambda a: rot(0, a)
MOEDA = np.array([0, .56, .05]); RM = rot(0, -38) @ rot(80)
def s01(M):  # moeda em pé
    base(M); M.disco(MOEDA, .075, .50, "a", .02, R=RM); M.aro(MOEDA + RM @ np.array([0, .075, 0]), .43, .022, "b", R=RM)
def s02(M):  # porta giratória
    base(M); M.caps((0, 0, 0), (0, 1.0, 0), .05, .05, "b")
    for a in (20, 110, 200, 290): v = G(a) @ np.array([.36, .48, 0]); M.caixa(v, (.34, .46, .035), "a" if a in (20, 200) else "c", .02, R=G(a))
    M.elip((0, 1.05, 0), (.10, .10, .10), "b")
def s03(M):  # duas fontes de anéis
    base(M, "oito")
    for s in (-1, 1): M.elip((s * .56, .16, 0), (.17, .34, .17), "a", .06); M.elip((s * .56, .50, 0), (.07, .07, .07), "b")
def s04(M):  # duas esferas ligadas
    base(M, "quadro")
    for s in (-1, 1): M.elip((s * .56, .40, 0), (.40, .40, .40), "a" if s < 0 else "c")
    M.fio([(-.56 + 1.12 * t, .80 + .30 * np.sin(np.pi * t), 0) for t in np.linspace(0, 1, 12)], .035, .035, "b", .01)
def s05(M):  # tira de papel que sai da máquina
    base(M, "quadro"); M.caixa((-.50, .34, -.10), (.42, .32, .36), "c", .06); M.caixa((-.07, .36, -.10), (.03, .05, .27), "vao", .01)
    q = [np.array([-.08 + 1.0 * t, .36 - .26 * t + .17 * np.sin(t * 8.4), -.10]) for t in np.linspace(0, 1, 40)]
    for a, b in zip(q, q[1:]): d = b - a; L = np.hypot(d[0], d[1]); M.caixa((a + b) / 2, (L / 2 + .012, .016, .22), "a", .008, R=rot(0, 0, np.degrees(np.arctan2(d[1], d[0]))))
    for k in range(3): M.elip((-.76 + .26 * k, .66, .06), (.07, .05, .07), "b")
def s06(M):  # arco e envelope que atravessa
    base(M); 
    for s in (-1, 1): M.caps((s * .62, 0, -.1), (s * .62, .60, -.1), .12, .12, "c")
    M.fio([(.62 * np.cos(a), .60 + .50 * np.sin(a), -.1) for a in np.linspace(0, np.pi, 18)], .12, .12, "c", .02); R = rot(-12, 24, 6); M.caixa((0, .52, .30), (.42, .27, .045), "a", .02, R=R)
    for s in (-1, 1): M.caps(np.array([0, .52, .30]) + R @ np.array([s * .40, .24, .05]), np.array([0, .52, .30]) + R @ np.array([0, -.03, .06]), .018, .018, "b")
def s07(M):  # quatro portas, uma entreaberta
    base(M, "quadro")
    for k in range(4):
        x = -.78 + .52 * k; M.caixa((x, .48, -.32), (.22, .48, .05), "c", .02)
        if k == 2: M.caixa((x, .42, -.27), (.16, .40, .05), "vao", .01); M.caixa(np.array([x - .16, .42, -.24]) + G(-62) @ np.array([.16, 0, 0]), (.16, .40, .025), "b", .015, R=G(-62))
        else: M.caixa((x, .42, -.27), (.16, .40, .03), "a", .015); M.elip((x + .10, .42, -.22), (.028, .028, .028), "b")
def s08(M):  # a mesma onda, repetida
    base(M, "oito")
    for k in range(3): M.fio([(-.70 + 1.40 * t, .27 + .17 * np.cos(t * 6 * np.pi), -.52 + .50 * k) for t in np.linspace(0, 1, 60)], .085, .085, "ac"[k % 2], .01)
def s09(M):  # torre de anéis que balança
    base(M)
    for k, (dx, dz) in enumerate([(0, 0), (.05, .02), (-.07, .04), (.10, -.03), (-.03, .02), (.06, 0)]): M.aro((dx, .11 + .19 * k, dz), .40 - .035 * k, .085, "a" if k % 2 else "c")
def s10(M):  # pilhas de cartas
    base(M, "quadro")
    for i, (x, z, n, a) in enumerate([(-.62, -.05, 7, 8), (.02, .10, 4, -10), (.64, -.02, 9, 5)]):
        for k in range(n): M.caixa((x + .02 * np.sin(k * 2.4), .045 + .088 * k, z), (.25, .034, .34), "ac"[k % 2], .015, R=G(a + 6 * np.sin(k * 1.7)))
        M.elip((x, .05 + .088 * n - .02, z), (.07, .035, .07), "b")
def s11(M):  # jornal enrolado e jornal aberto
    base(M, "oito"); M.caixa((.10, .05, .22), (.62, .035, .42), "a", .02, R=G(-14)); [M.caixa(np.array([.10, .088, .22]) + G(-14) @ np.array([x, 0, z]), (w, .006, d), "b", .004, R=G(-14)) for x, z, w, d in ((0, -.26, .50, .06), (-.28, .0, .22, .025), (-.28, .12, .22, .025), (-.28, .24, .22, .025), (.27, .12, .22, .15))]; R = rot(0, 24) @ rot(0, 0, 90); M.disco((-.18, .30, -.38), .62, .20, "c", .02, R=R); M.aro((-.18, .30, -.38), .205, .022, "b", R=R)
def s12(M):  # cúpula com fenda e luneta
    base(M); observatorio(M, (-.16, 0, -.06), .92, tubo=1.18, fenda=.062); M.caps((-.22, .02, .585), (-.22, .20, .585), .085, .085, "vao")
def observatorio(M, c, e, mat=("a", "c", "b", "vao"), tubo=.95, fenda=.085):
    c = np.array(c, float); M.disco(c + np.array([0, .0, 0]) * e, .34 * e, .70 * e, mat[1], .03 * e); M.elip(c + np.array([0, .32, 0]) * e, (.66 * e, .64 * e, .66 * e), mat[0]); u = np.array([.80, .56, .34]); u = u / np.linalg.norm(u)
    hz = np.array([u[0], 0, u[2]]) / np.hypot(u[0], u[2]); arco = [c + (np.array([0, .32, 0]) + .66 * (hz * np.cos(q) + np.array([0, 1, 0]) * np.sin(q))) * e for q in np.radians(np.linspace(20, 100, 9))]
    for a, b in zip(arco, arco[1:]): M.caps(a, b, fenda * e, fenda * e, mat[3], 0, menos=True)
    o = c + np.array([.10, .42, .06]) * e; M.caps(o, o + u * tubo * e, .07 * e, .10 * e, mat[2]); M.elip(o + u * (tubo + .07) * e, np.array([.08, .08, .08]) * e, mat[3], .0)
SALAS = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12]

def piso(n, x, z):
    """O padrão do chão de cada sala (fase). Largo: poucas listras por desenho."""
    r = np.hypot(x, z)
    if n == 1: return x * 3.2 + .9 * np.exp(-(r / .42) ** 2) * np.sign(x) * .8
    if n == 2: return r * 1.6 + np.arctan2(z, x) / np.pi * 2
    if n == 3: return None
    if n in (4, 7): return None
    if n == 5: return z * 3.0
    if n == 6: return z * 2.6 + .5 * np.cos(x * 3)
    if n == 8: return x * 2.325
    if n == 9: return r * 3.4 + .35 * np.sin(np.arctan2(z, x) * 5)
    if n == 10: return (x + z) * 2.4
    if n == 11: return z * 2.6 + .35 * np.sin(x * 5)
    return r * 3.6

def sala(n, estado="pronto", liso=False, larg=W, alt=H, esc=ESC, ss=3, r=None):
    ato = (n - 1) // 3 + 1; cor = np.array(ATO[ato], np.float32); T = np.array(TINTA, np.float32); Pp = np.array(PAPEL, np.float32)
    if r is None: M = Modelo(); SALAS[n - 1](M); r = M.render(larg, alt, esc, (0, .24), 0, -40, ss)
    P = r["pos"]; x, y, z = (P[..., i] for i in range(3)); m = r["mat"]; dentro = m >= 0; nome = np.array(r["mats"] + ["-"], object)[m]; l = luz(r); no = r["nor"]
    C = np.zeros((*m.shape, 3), np.float32); C[:] = Pp; ct = contorno(r, 2.0, .20)
    # em andamento: a mesma sala, sem a cor da parte; fechada: lisa e apagada
    if estado == "traco": cor = np.array([150, 143, 152], np.float32)
    if estado == "tracejado": liso = True; cor = np.array([176, 168, 172], np.float32); T = np.array([104, 98, 112], np.float32)
    p = nome == "piso"; C[p] = Pp
    if not liso: C[p & piso_ink(n, x, z, l)] = cor * .42 + Pp * .58
    else: C[p] = cor * .16 + Pp * .84
    # respiro: em volta do objeto o piso clareia, para listra não encostar em listra
    ob = np.isin(nome, ("a", "b", "c", "vao")); ha = gaussian(ob.astype(np.float32), 5.5 * ss) > .10; C[p & ha] = cor * .10 + Pp * .90
    C[nome == "parede"] = T; C[nome == "vao"] = T
    # objetos: 'a' na cor da parte, 'c' em tinta, 'b' na cor clara; as listras seguem a altura
    fase = np.sqrt(((P - MOEDA.astype(np.float32)) ** 2).sum(-1)) * 8.6 if n == 1 else x * 5.4 if n == 8 else y * 7.0 + (x * .8 + z * .5); alto = np.clip(.86 - l * .80, .10, .62) * (np.abs(no[..., 1]) < .97)
    if liso: C[nome == "a"] = cor; C[(nome == "a") & (l < .45)] = cor * .72; C[nome == "c"] = np.array([92, 88, 108]) if estado != "tracejado" else np.array([150, 143, 152]); C[(nome == "c") & (l < .45)] = T
    else:
        q = onda(fase, alto); C[nome == "a"] = cor; C[(nome == "a") & q] = T
        q2 = onda(fase + .25, np.clip(1.0 - l * .80, .22, .75) * (np.abs(no[..., 1]) < .97)); C[nome == "c"] = Pp; C[(nome == "c") & q2] = T
    if n == 8 and not liso: # ondas de cor contínua, com sombra só embaixo
        s = l < .36; C[nome == "a"] = cor; C[nome == "c"] = Pp; C[np.isin(nome, ("a", "c")) & s] = T
    b = nome == "b"; C[b] = cor * .45 + Pp * .55; C[b & (l < .42)] = cor
    ct2 = gaussian((ct & ob).astype(np.float32), 1.2 * ss) > .22; C[(ct | ct2) & dentro] = T
    return serigrafia(C, dentro.astype(np.float32), ss)
def piso_ink(n, x, z, l):
    if n == 3: a = np.hypot(x - .56, z); b = np.hypot(x + .56, z); return onda(a * 2.9, .5) ^ onda(b * 2.9, .5)
    if n in (4, 7): k = 2.6; u = x * k + .35 * np.sin(z * 3.0); v = z * k * 1.15 + .35 * np.sin(x * 2.6); return (np.floor(u) + np.floor(v)) % 2 == 0
    return onda(piso(n, x, z), .46)
if __name__ == "__main__":
    q = [int(a) for a in sys.argv[2:]] or range(1, 13); ims = [sala(n, e, ss=2) for n in q for e in (("pronto",) if len(q) > 6 else ("pronto", "traco", "tracejado"))]; bg = Image.new("RGB", (W * 4, H * ((len(ims) + 3) // 4)), (232, 226, 214))
    for i, im in enumerate(ims): bg.paste(im, (W * (i % 4), H * (i // 4)), im)
    bg.resize((bg.width * 2 // 3, bg.height * 2 // 3), Image.LANCZOS).save(sys.argv[1])
