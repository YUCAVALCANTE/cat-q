"""Gera todas as imagens de img/. Uso: python montar.py [parte]  (partes: bichos salas cena pecas). Precisa de numpy, numba, scikit-image e Pillow."""
import os; os.environ.setdefault("NUMBA_NUM_THREADS", "1")
import sys, numpy as np
from pathlib import Path
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont
from relevo import *
I = Path(__file__).resolve().parents[2] / "img"; FN = Path(__file__).resolve().parents[2] / "fontes"
CLARO = (243, 239, 231)
def salva(im, nome, larg=None, q=86):
    if larg and larg != im.width: im = im.resize((larg, round(im.height * larg / im.width)), Image.LANCZOS)
    (I / nome).parent.mkdir(parents=True, exist_ok=True); im.save(I / nome, quality=q, method=6)
def fonte(tam, arq="syne-latin-800-normal"):
    from fontTools.ttLib import TTFont
    p = Path("/tmp") / f"{arq}.ttf"
    if not p.exists(): f = TTFont(FN / f"{arq}.woff2"); f.flavor = None; f.save(p)
    return ImageFont.truetype(str(p), tam)

def f_gata(a):
    from gata import gata
    humor, liso = a; im = gata(humor, liso=liso); suf = "" if humor == "normal" else f"-{humor}"; sf = "-liso" if liso else ""; salva(im, f"cat{suf}{sf}.webp")
    if humor != "pisca": cx = {"feliz": 338, "preocupa": 344}.get(humor, 318); retrato(im.crop((cx - 200, 0, cx + 200, 400)), f"retrato-cat{suf}{sf}.webp", (246, 214, 150))
def retrato(im, nome, cor):
    """Cabeça num disco de cor, com anel de tinta."""
    n = 400; ss = 2; b = Image.new("RGBA", (n * ss, n * ss)); D = ImageDraw.Draw(b); D.ellipse([8, 8, n * ss - 8, n * ss - 8], fill=cor + (255,)); im = im.convert("RGBA").resize((int(n * ss * .94),) * 2, Image.LANCZOS); m = Image.new("L", b.size); ImageDraw.Draw(m).ellipse([8, 8, n * ss - 8, n * ss - 8], fill=255)
    c = Image.new("RGBA", b.size); c.paste(im, (int(n * ss * .03), int(n * ss * .07)), im); b.paste(c, (0, 0), Image.fromarray((np.asarray(c.split()[3], float) * np.asarray(m, float) / 255).astype(np.uint8))); D.ellipse([8, 8, n * ss - 8, n * ss - 8], outline=TINTA + (255,), width=14); salva(b, nome, 240)
def f_vizinho(a):
    from bichos import coruja, lagartixa
    q, liso = a; sf = "-liso" if liso else ""; im = coruja(liso=liso) if q == "coruja" else lagartixa(liso=liso); salva(im, f"{q}{sf}.webp")
    if q == "coruja": retrato(im.crop((70, 30, 350, 310)), f"retrato-coruja{sf}.webp", (190, 214, 206))
    else: retrato(im.rotate(-14, Image.BICUBIC, center=(210, 80)).crop((70, 0, 350, 280)), f"retrato-lagartixa{sf}.webp", (222, 190, 214))
def f_sala(n):
    from salas import sala, SALAS, Modelo as Mo
    M = Mo(); SALAS[n - 1](M); r = M.render(620, 446, 205, (0, .24), 0, -40, 3)
    for e in ("pronto", "traco", "tracejado"):
        for liso in (False, True): salva(sala(n, e, liso, r=r), f"sala-{n:02d}-{e}{'-liso' if liso else ''}.webp")
def f_padrao(n):
    """O padrão do piso da sala n, esticado numa faixa: o alto e a margem das telas daquele mundo."""
    from salas import piso_ink
    L_, A_ = 2400, 330; j, i = np.indices((A_, L_)); x = np.abs(((i / 300 + 0) % 4) - 2) - 1; z = (j - A_ / 2) / 300; cor = np.array(ATO[(n - 1) // 3 + 1], np.float32); Pp = np.array(PAPEL, np.float32)
    C = np.zeros((A_, L_, 3), np.float32); C[:] = cor * .10 + Pp * .90; C[piso_ink(n, x, z, None)] = cor * .62 + Pp * .38; im = serigrafia(C, np.ones((A_, L_), np.float32), 3, .7).convert("RGB"); salva(im, f"padrao/{n:02d}.webp"); salva(im.crop((0, 0, 400, 110)).transpose(Image.ROTATE_90), f"padrao/{n:02d}-v.webp", 60)
def f_cena(liso):
    from paisagem import morros
    im = morros(liso=liso); sf = "-liso" if liso else ""; salva(im, f"cena{sf}.webp", q=82)
def objeto(k):
    """Os seis objetos da entrada das salas de trabalho."""
    M = Modelo(); G = lambda a: rot(0, a)
    if k == "oficina":
        M.caixa((0, .10, 0), (.92, .10, .55), "c", .05)
        for z in (-.25, .05): M.caps((-.80, .22, z), (.80, .22, z), .022, .022, "b")
        for x, z, m in [(-.45, -.25, "a"), (.05, .05, "a"), (.45, -.25, "a")]: M.caixa((x, .30, z), (.13, .12, .13), m, .03)
    elif k == "revisao":
        for i, t in enumerate((.62, .42, .22)): M.aro((0, .12 + .13 * i, 0), t, .10, "ac"[i % 2])
        M.elip((0, .52, 0), (.13, .13, .13), "b")
    elif k == "diario":
        M.caixa((0, .13, 0), (.66, .13, .50), "c", .03, R=G(-14)); M.caixa((0, .275, 0), (.68, .028, .52), "a", .02, R=G(-14)); M.caixa(np.array([0, .31, 0]) + G(-14) @ np.array([.10, 0, -.10]), (.34, .012, .16), "b", .005, R=G(-14))
        e = lambda t: np.array([.02, .37, .30]) + G(24) @ np.array([t, 0, 0]); M.caps(e(-.50), e(.34), .055, .055, "b"); M.caps(e(.34), e(.50), .055, .008, "vao"); M.caps(e(-.62), e(-.52), .058, .058, "a")
    elif k == "selos":
        for s in (-1, 1): M.caixa((s * .20, .20, .02), (.13, .30, .025), "b", .015, R=rot(-18, 0, s * 16))
        M.disco((0, .66, .06), .07, .50, "a", .04, R=rot(72)); M.disco((0, .67, .13), .05, .24, "c", .03, R=rot(72)); M.disco((0, .02, .10), .02, .46, "c", .01)
    elif k == "ja-sei": M.caixa((0, .03, .05), (.62, .03, .42), "c", .01); M.caixa((0, .56, -.1), (.46, .54, .08), "c", .03); M.caixa((0, .52, -.05), (.34, .47, .06), "vao", .02); M.caixa(np.array([-.32, .55, .0]) + G(-52) @ np.array([.30, 0, 0]), (.30, .50, .03), "a", .02, R=G(-52)); M.elip(np.array([-.32, .55, .0]) + G(-52) @ np.array([.50, 0, .06]), (.045, .045, .045), "b")
    else: M.caixa((0, .06, .05), (.66, .05, .50), "a", .02); M.caixa((0, .12, .05), (.52, .012, .36), "b", .005); M.disco((0, .17, -.46), .68, .13, "c", .02, R=rot(0, 0, 90)); M.disco((.32, .16, .26), .035, .16, "c", .01)
    return M
def f_objeto(a):
    k, ato, liso = a; r = objeto(k).render(320, 320, 150, (0, .34), -8, -34, 3); P = r["pos"]; x, y, z = (P[..., i] for i in range(3)); m = r["mat"]; nome = np.array(r["mats"] + ["-"], object)[m]; l = luz(r); cor = np.array(ATO[ato], np.float32); T = np.array(TINTA, np.float32); Pp = np.array(PAPEL, np.float32); C = np.zeros((*m.shape, 3), np.float32); C[:] = Pp
    f = y * 8 + (x * .8 + z * .5); pl = np.abs(r["nor"][..., 1]) < .97
    if k == "selos": f = np.sqrt(x * x + (y - .5) ** 2 + z * z) * 9.5
    C[nome == "a"] = cor; C[nome == "vao"] = T
    if not liso: C[(nome == "a") & pl & onda(f, np.clip(.86 - l * .8, .1, .6))] = T; C[(nome == "c") & pl & onda(f, np.clip(1.0 - l * .8, .2, .75))] = T
    else: C[(nome == "c") & (l < .5)] = np.array([190, 184, 196]); C[(nome == "a") & (l < .45)] = cor * .72
    b = nome == "b"; C[b] = cor * .45 + Pp * .55; C[b & (l < .42)] = cor; C[contorno(r, 2.4, .2) & (m >= 0)] = T; salva(serigrafia(C, (m >= 0).astype(np.float32), 3), f"mesa/{k}{'-liso' if liso else ''}.webp")

def disco(nome, f, cor, larg=200, liso=False, miolo=None):
    """Emblema redondo: um padrão sobre uma calota."""
    n = larg * 4; j, i = np.indices((n, n)); x = (i - n / 2) / (n * .47); y = (n / 2 - j) / (n * .47); r = np.hypot(x, y); b = np.clip(1 - r ** 2, 0, 1) ** .5; X, Y = x / (.55 + .45 * b), y / (.55 + .45 * b); C = np.zeros((n, n, 3), np.float32); C[:] = np.array(cor, np.float32)
    if not liso: C[f(X, Y, np.hypot(X, Y), np.arctan2(Y, X)) > 0] = PAPEL
    C[(r > .90)] = TINTA
    if miolo: miolo(C, x, y, r)
    salva(serigrafia(C, (r < 1).astype(np.float32), 4), nome)
xadrez = lambda a, b: ((np.floor(a) + np.floor(b)) % 2 == 0).astype(float)
P2 = lambda f, d=.5: (np.abs((f % 1) - .5) * 2 > 1 - d).astype(float)
SELOS = {"primeira": (1, lambda x, y, r, a: P2(x * 2.4)), "ato-1": (1, lambda x, y, r, a: P2(r * 2.6)), "ato-2": (2, lambda x, y, r, a: xadrez(x * 2.6, y * 2.6)), "ato-3": (3, lambda x, y, r, a: P2(y * 2.4 + .3 * np.sin(x * 5))), "ato-4": (4, lambda x, y, r, a: P2((x + y) * 2.0)),
  "circuitos": (2, lambda x, y, r, a: P2(np.maximum(abs(x), abs(y)) * 2.9)), "provas": (2, lambda x, y, r, a: P2(np.where(y > 0, x, x + .21) * 2.4)), "transferir": (3, lambda x, y, r, a: P2(a / np.pi * 4 + r * .9)), "calibrado": (1, lambda x, y, r, a: P2(a / np.pi * 6)),
  "revisao": (3, lambda x, y, r, a: P2(r * 2.4 + a / np.pi)), "sequencia": (1, lambda x, y, r, a: P2(y * 2.2 - abs(x) * 1.3)), "projeto": (4, lambda x, y, r, a: P2(np.hypot(x - .45, y) * 2.4) * 1. != P2(np.hypot(x + .45, y) * 2.4)), "oficina": (4, lambda x, y, r, a: xadrez(r * 2.6, a / np.pi * 5))}
def f_selo(a): k, liso = a; ato, f = SELOS[k]; disco(f"selos/{k}{'-liso' if liso else ''}.webp", f, ATO[ato], liso=liso)

def letreiro(txt, tam, liso=False, cor=TINTA, ss=3):
    """O nome em tinta cheia que se abre em listras, da esquerda para a direita, como o corpo da Cat."""
    F_ = fonte(tam * ss); x0, y0, x1, y1 = F_.getbbox(txt); W, H = x1 - x0 + 12 * ss, y1 - y0 + 12 * ss; W, H = W // ss * ss, H // ss * ss; m = Image.new("L", (W, H)); ImageDraw.Draw(m).text((6 * ss - x0, 6 * ss - y0), txt, 255, F_); a = np.asarray(m, np.float32) / 255; j, i = np.indices(a.shape); u = i / W; h = H / 7
    C = np.zeros((*a.shape, 3), np.float32); C[:] = np.array(cor, np.float32); duty = np.clip(1.12 - (u - .30) * .95, .46, 1.0); tinta = np.abs(((j / h + .30 * np.sin(u * 9)) % 1) - .5) * 2 < duty
    if not liso: a = a * tinta
    return serigrafia(C, a, ss, .7)
def f_pecas(_):
    for liso in (False, True):
        sf = "-liso" if liso else ""; salva(letreiro("Cat.q", 250, liso), f"logo{sf}.webp")
        eco = lambda x, y, r, a: P2(np.hypot(x - .5, y) * 2.6) != P2(np.hypot(x + .5, y) * 2.6); disco(f"eco{sf}.webp", eco, ATO[3], 220, liso)
    from gata import gata
    im = gata(); q = im.crop((143, 0, 493, 350)); ic = Image.new("RGB", (512, 512), (246, 214, 150)); q = q.resize((490, 490), Image.LANCZOS); ic.paste(q, (11, 34), q)
    for n, f in ((512, "icone-512.png"), (192, "icone-192.png"), (180, "apple-touch-icon.png"), (32, "favicon-32.png")): ic.resize((n, n), Image.LANCZOS).save(I / f)
def f_capa(_):
    """A imagem de compartilhamento, montada com a cena e a gata já prontas."""
    c = Image.open(I / "cena.webp").convert("RGBA").resize((1360, 689), Image.LANCZOS); og = Image.new("RGB", (1200, 630), CLARO); og.paste(c, (-40, -10), c); g = Image.open(I / "cat.webp").convert("RGBA").resize((446, 446), Image.LANCZOS); og.paste(g, (690, 176), g); lo = letreiro("Cat.q", 112); og.paste(lo, (58, 150), lo); D = ImageDraw.Draw(og); f = fonte(33, "syne-latin-700-normal"); D.text((64, 292), "Computação quântica,", TINTA, f); D.text((64, 334), "sem mágica", TINTA, f); og.save(I / "og.jpg", quality=88)
def _r(t): f, a = t; globals()[f](a); return t
if __name__ == "__main__":
    T = {"bichos": [("f_gata", (h, l)) for h in ("normal", "pisca", "feliz", "preocupa") for l in (False, True)] + [("f_vizinho", (q, l)) for q in ("coruja", "lagartixa") for l in (False, True)], "salas": [("f_sala", n) for n in range(1, 13)], "padroes": [("f_padrao", n) for n in range(1, 13)], "cena": [("f_cena", False), ("f_cena", True)],
         "pecas": [("f_objeto", (k, a, l)) for k, a in (("oficina", 2), ("revisao", 3), ("diario", 1), ("selos", 1), ("ja-sei", 3), ("certificado", 4)) for l in (False, True)] + [("f_selo", (k, l)) for k in SELOS for l in (False, True)] + [("f_pecas", 0)], "capa": [("f_capa", 0)]}
    q = sys.argv[1:] or list(T);
    with Pool(4) as p:
        for t in p.imap_unordered(_r, [t for k in q for t in T[k]]): pass
    print("pronto", *q)
