"""A Cat: gata doméstica frajola (Felis catus, pelagem preta e branca), olhos verdes. Metade do corpo é tinta cheia; a outra metade é só listra."""
import numpy as np, sys
from PIL import Image, ImageDraw
from relevo import *
VERDE, QUEDA = (46, 158, 96), .19
# cada humor é um corpo: inclinação da cabeça (graus) e quanto ela desce
POSE = {"feliz": (7, .0), "preocupa": (-15, .06), "normal": (0, 0), "pisca": (0, 0)}
NUCA = np.array([.0, 1.02, .14])
def cabeca(humor):
    """Ponto da cabeça reta → ponto da cabeça inclinada."""
    g, d = POSE[humor]; R = rot(6 if humor == "preocupa" else 0, 0, g); return R, np.array([0, -d, 0])
def vira(r, p): R, d = r["cab"]; return NUCA + R @ (np.asarray(p, float) - NUCA) + d

def corpo(humor="normal"):
    M = Modelo(); pb = "pelo"
    # quadril, tronco e peito
    M.elip((.10, .38, -.24), (.40, .38, .44), pb); M.elip((-.25, .29, -.04), (.165, .27, .31), pb, .10); M.elip((.40, .29, -.04), (.165, .27, .31), pb, .10)
    M.caps((.07, .50, -.16), (.03, .90, .08), .325, .225, pb, .16); M.elip((.02, .78, .16), (.215, .25, .19), pb, .12)
    # patas da frente (separadas) e de trás
    for x, m in ((-.115, "pernaE"), (.155, "pernaD")):
        if humor == "feliz" and x > 0:      # a pata levantada, em saudação
            b = [np.array(q) for q in ((.11, .80, .20), (.40, .56, .48), (.45, .96, .54))]; M.fio([b[0] * (1 - t) ** 2 + 2 * b[1] * t * (1 - t) + b[2] * t * t for t in np.linspace(0, 1, 14)], .122, .056, m, .07); M.elip((.463, 1.015, .55), (.092, .094, .070), m, .04); continue
        if humor == "preocupa" and x < 0:   # a pata que hesita, dobrada no ar
            M.caps((x, .66, .24), (x - .03, .40, .44), .104, .080, m, .05); M.caps((x - .03, .40, .44), (x + .01, .235, .50), .076, .062, m, .04); M.elip((x + .015, .185, .53), (.080, .070, .085), m, .03); continue
        M.caps((x, .66, .24), (x * 1.02, .11, .40), .104, .066, m, .05); M.elip((x * 1.02, .058, .465), (.086, .058, .118), m, .03)
    for x, m in ((-.37, "peE"), (.47, "peD")): M.elip((x, .060, .27), (.090, .060, .19), m, .02)
    cab = len(M.P)
    # pescoço e cabeça
    M.caps((.02, 1.03, .10), (0, 1.27, .16), .225, .215, pb, .10)
    M.elip((0, 1.42, .19), (.300, .255, .265), pb, .06)
    for x in (-.135, .135): M.elip((x, 1.34, .30), (.145, .125, .15), pb, .06)          # bochechas
    for x in (-.052, .052): M.elip((x, 1.315, .447), (.072, .056, .060), pb, .03)       # focinho
    M.elip((0, 1.268, .415), (.056, .036, .05), pb, .02)                                 # queixo
    M.caps((0, 1.47, .40), (0, 1.375, .485), .052, .030, pb, .05)                        # ponte do nariz
    # orelhas: cone achatado, escavado na frente
    ab = {"preocupa": 26, "feliz": 8}.get(humor, 0)
    for s in (-1, 1):
        R = rot(-8, s * 16, -s * (20 + ab)); c = np.array([s * (.172 + ab * .0014), 1.60 - ab * .0016, .16]); topo = c + R @ np.array([0, .225, -.01])
        M.caps(c, topo, .120, .008, pb, .05)
        M.caps(c + R @ np.array([0, .012, .088]), c + R @ np.array([0, .188, .034]), .072, .008, "orelha", .012, menos=True)
    # olhos e nariz
    for s in (-1, 1): M.elip((s * .118, 1.432, .378), (.074, .072 if humor != "preocupa" else .079, .070), "olho")
    M.elip((0, 1.357, .507), (.031, .020, .016), "nariz", .006)
    for p in M.P[cab:]:
        p[2] -= QUEDA
        if p[0] == 1: p[14] -= QUEDA
        g, (R, d) = np.array(p[1:4]), cabeca(humor); p[1:4] = list(NUCA + R @ (g - NUCA) + d); p[4:13] = list((R @ np.array(p[4:13]).reshape(3, 3)).ravel())
        if p[0] == 1: p[13:16] = list(NUCA + R @ (np.array(p[13:16]) - NUCA) + d)
    # rabo: sai de trás do quadril, longe das patas, e muda com o humor
    q = {"feliz": [(-.05, .16, -.56), (-.26, .24, -.62), (-.44, .48, -.62), (-.48, .82, -.58), (-.40, 1.10, -.56), (-.50, 1.34, -.56)],
         "preocupa": [(.30, .13, -.52), (.58, .10, -.44), (.78, .085, -.26), (.86, .08, -.02), (.82, .08, .20), (.70, .08, .34)]}.get(humor, [(.30, .14, -.52), (.62, .10, -.46), (.88, .15, -.34), (.99, .40, -.26), (.88, .62, -.22), (.74, .56, -.20)])
    q = np.array([2 * np.array(q[0]) - q[1]] + q + [2 * np.array(q[-1]) - q[-2]], float); pts = [.5 * ((2 * b) + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3) for a, b, c, d in zip(q, q[1:], q[2:], q[3:]) for u in np.linspace(0, 1, 5)[:-1]] + [q[-2]]
    M.fio(pts, .088, .070, "rabo", .04); M.rabo = np.array(pts)
    return M

def pelagem(r):
    """Frajola: onde o pelo é branco. Máscara na testa em V, focinho, peito, luvas e pés."""
    x, y, z = (r["pos"][..., i].copy() for i in range(3)); alto = y > .98; yc = y + QUEDA; nome = np.array(r["mats"] + ["-"], object)[r["mat"]]
    R, g = r["cab"]; q = (r["pos"] - (NUCA + g).astype(np.float32)) @ R.astype(np.float32) + NUCA.astype(np.float32); x, y, z = (np.where(alto, q[..., i], v) for i, v in enumerate((x, y, z))); yc = y + QUEDA
    d = np.full(x.shape, 9., np.float32); ju = lambda a, b, k: np.minimum(a, b) - np.maximum(k - np.abs(a - b), 0) ** 2 / (4 * k)
    frente = np.where(z > .24, 0, 9)
    d = ju(d, np.where((yc > 1.2), np.abs(x) - (.050 + np.clip(1.47 - yc, 0, .4) * .75), 9) + np.maximum(0, yc - 1.60 + np.abs(x)) * 2 + frente, .02)   # V da testa
    d = ju(d, np.sqrt((x / .245) ** 2 + ((yc - 1.265) / .105) ** 2) * .12 - .12 + frente, .05)                                                    # focinho e bochechas
    d = ju(d, np.sqrt(((x - .01) / .175) ** 2 + ((y - .82) / .30) ** 2) * .17 - .17 + .010 * np.sin(y * 34 + x * 14) + np.where(z > .05, 0, 9), .06)   # peitilho
    mao = {"feliz": ("pernaD", .86 - y), "preocupa": ("pernaE", y - .30)}.get(r["humor"])
    for k in ("pernaE", "pernaD"): d = np.where(nome == k, mao[1] if mao and mao[0] == k else y - .215 - .014 * np.sin(x * 46), d)                    # luvas da frente
    d = np.where((nome == "peE") | (nome == "peD"), np.minimum(y - .14, .05 - z), d)                                                                # pés de trás
    b = d < 0; k = nome == "rabo"; b[k] = r["fio"][k] > .86
    return b

def pinta(r, humor="normal", cor=VERDE, liso=False):
    P = r["pos"]; x, y, z = P[..., 0], P[..., 1], P[..., 2]; m = r["mat"]; dentro = m >= 0; nome = np.array(r["mats"] + ["-"], object)[m]
    l = luz(r); C = np.zeros((*m.shape, 3), np.float32); C[:] = PAPEL; T = np.array(TINTA, np.float32); W_ = np.array(PAPEL, np.float32)
    bra = pelagem(r); pelo = np.isin(nome, ("pelo", "rabo", "pernaE", "pernaD", "peE", "peD")); perna = np.isin(nome, ("pernaE", "pernaD"))
    # listras do volume: fatias inclinadas; a tinta cheia se abre em listras da cabeça para o quadril
    fase = (y * .86 + z * .42 + .10 * np.sin(x * 4.2)) * 10.5
    solto = np.clip((x - .16) * 2.2 + (.62 - y) * .55 - .08, 0, .85)              # 0 = tinta cheia, 1 = só listra: a coxa direita e o rabo
    solto = np.where((y > .92) | perna | (x < .16), 0, solto); k = nome == "rabo"; fase = np.where(k, r["fio"] * 9.5, fase); solto = np.where(k, .75, solto)
    duty = np.clip(1.06 - solto * .60 - (l - .55) * .6 * np.clip(solto * 4, 0, 1), .30, 1.0)
    preto = onda(fase, duty) if not liso else np.ones_like(bra)
    brilho = onda(fase * 1.0, np.clip((l - .84) * 2.0, 0, .24)) & (y > 1.05) if not liso else np.zeros_like(bra)
    C[pelo & ~bra & preto] = T; C[pelo & ~bra & brilho] = np.array([92, 88, 108])
    som = onda(fase, np.clip((.50 - l) * 1.05, 0, .42)) if not liso else l < .30
    C[pelo & bra & som] = np.array([150, 146, 158])
    C[nome == "orelha"] = (205, 150, 150); C[(nome == "orelha") & (l < .45)] = (150, 100, 108)
    C[nome == "nariz"] = (214, 120, 118)
    ct = contorno(r, 2.0, .22); C[ct & dentro] = T
    fora = dentro & (gaussian(dentro.astype(np.float32), 3.4 * r["ss"]) < .84); C[fora] = T          # contorno cheio: a pata e o rabo brancos não somem no papel claro
    pata = np.zeros(m.shape, bool); mb = np.isin(nome, ("pernaE", "pernaD", "peE", "peD", "rabo"))
    pata = dentro & bra & (gaussian(mb.astype(np.float32), 3.0 * r["ss"]) > .14) & (gaussian(mb.astype(np.float32), 3.0 * r["ss"]) < .5) & ~mb; C[pata] = T
    # linha clara entre dois volumes pretos, para o olho separar pata, coxa e cabeça
    d = r["dep"]; S = r["ss"]
    sulco = np.zeros(d.shape, bool)
    for ax in (0, 1):
        a = np.diff(d, axis=ax); sl = [slice(None)] * 2; sl[ax] = slice(0, -1); sulco[tuple(sl)] |= (np.abs(a) > .03) & (np.abs(a) < 5)
        g = np.array([{"pernaE": 1, "pernaD": 2, "peE": 3, "peD": 4, "rabo": 5}.get(n, 0) for n in r["mats"]] + [-1])[m]; sulco[tuple(sl)] |= (np.diff(g, axis=ax) != 0) & (np.minimum(np.take(g, range(0, g.shape[ax] - 1), ax), np.take(g, range(1, g.shape[ax]), ax)) >= 0) & (np.take(y, range(1, g.shape[ax]), ax) < .60)
    sulco &= ~((y > 1.02) & (nome == "pelo") & (np.abs(x) < .30))
    sulco = gaussian(sulco.astype(np.float32), 1.5 * S) > .10
    C[sulco & pelo & ~bra & (gaussian((C[..., 0] < 60).astype(np.float32), 5 * S) > .6)] = np.array([206, 200, 206])
    # dedos: dois traços curtos em cada pata
    for q in r["dedos"]: 
        a, b_ = (projeta(r, p) for p in q); tr = Image.new("L", (C.shape[1], C.shape[0]), 0); ImageDraw.Draw(tr).line([a, b_], 255, int(.016 * r["esc"])); C[(np.asarray(tr) > 0) & dentro] = T
    im = Image.fromarray(np.clip(C, 0, 255).astype(np.uint8)); D = ImageDraw.Draw(im)
    olhos(r, im, D, humor, cor); bigodes(r, D)
    boca(r, D, humor)
    return serigrafia(np.asarray(im), dentro_mais(im, dentro), S)

def dentro_mais(im, dentro):
    """Alfa: o corpo mais os bigodes que saem dele."""
    a = np.asarray(im).astype(np.float32); return np.where(dentro | (np.abs(a - np.array(PAPEL)).sum(-1) > 20), 1., 0.)

def olhos(r, im, D, humor, cor):
    S = r["esc"]
    for s in (-1, 1):
        cx, cy = projeta(r, vira(r, (s * .118, 1.430 - QUEDA, .445))); w, h = .066 * S, .060 * S
        if humor in ("pisca", "feliz"):
            # pálpebra fechada: arco
            D.ellipse([cx - w * 1.12, cy - h * 1.15, cx + w * 1.12, cy + h * 1.15], fill=TINTA)
            y0 = cy + (h * .15 if humor == "feliz" else -h * .55); D.arc([cx - w * .82, y0 - h * .55, cx + w * .82, y0 + h * .95], *((195, 345) if humor == "feliz" else (15, 165)), fill=PAPEL, width=int(.016 * S)); continue
        # amêndoa: interseção de dois círculos, inclinada para fora
        n = 60; t = np.linspace(0, np.pi, n); up = [(np.cos(a), -np.sin(a) ** .9) for a in t]; lo = [(-np.cos(a), np.sin(a) ** .9 * .86) for a in t]; ang = -s * .20 - np.radians(POSE[humor][0])
        k = 1.0 if humor != "preocupa" else 1.1
        pt = [(cx + (a * np.cos(ang) - b * np.sin(ang)) * w * 1.0, cy + (a * np.sin(ang) + b * np.cos(ang)) * h * k) for a, b in up + lo]
        borda = [(cx + (p - cx) * 1.20, cy + (q - cy) * 1.22) for p, q in pt]; D.polygon(borda, fill=TINTA); D.polygon(pt, fill=cor)
        # íris com anéis (o motivo do Eco), pupila em fenda e brilho
        mas = Image.new("L", im.size, 0); ImageDraw.Draw(mas).polygon(pt, fill=255); cam = Image.new("RGB", im.size, cor); E = ImageDraw.Draw(cam)
        claro = tuple(int(c + (255 - c) * .38) for c in cor)
        E.ellipse([cx - w * .98, cy - h * .2, cx + w * .98, cy + h * 1.5], fill=claro); E.ellipse([cx - w * .62, cy - h * .82, cx + w * .62, cy + h * .82], fill=cor)
        pw = w * (.24 if humor != "preocupa" else .56); E.ellipse([cx - pw, cy - h * .86, cx + pw, cy + h * .86], fill=TINTA)
        E.ellipse([cx - w * .46, cy - h * .62, cx - w * .12, cy - h * .22], fill=PAPEL); im.paste(cam, (0, 0), mas)

def bigodes(r, D):
    S = r["esc"]
    for s in (-1, 1):
        for k, (dy, q) in enumerate([(.055, .06), (.005, .0), (-.055, -.05)]):
            a = np.array([s * .085, 1.318 + q * .35, .48]); b = np.array([s * .235, 1.335 + dy * 1.0, .47]); c = np.array([s * .41, 1.315 + dy * 2.0, .40]); pts = [projeta(r, vira(r, np.array([0, -QUEDA, 0]) + a * (1 - t) ** 2 + 2 * b * t * (1 - t) + c * t * t)) for t in np.linspace(0, 1, 24)]
            for i in range(23): D.line([pts[i], pts[i + 1]], fill=(84, 80, 96), width=max(1, int(.0095 * S * (1 - i / 30))))

def boca(r, D, humor):
    S = r["esc"]; x, y = projeta(r, vira(r, (0, 1.335 - QUEDA, .52))); q = .046 * S; w = max(2, int(.011 * S)); D.line([(x, y), (x, y + q * .55)], fill=TINTA, width=w)
    for s in (-1, 1): D.arc([x - (q if s < 0 else 0), y + q * (.0 if humor != "preocupa" else .35), x + (0 if s < 0 else q), y + q * 1.0], *((15, 165) if humor != "preocupa" else (195, 345)), fill=TINTA, width=w)

def gata(humor="normal", larg=640, alt=640, escala=352, yaw=-24, pitch=-10, centro=(.10, .70), ss=3, liso=False):
    if humor == "feliz": centro = (centro[0] - .10, centro[1])
    M = corpo(humor); r = M.render(larg, alt, escala, centro, yaw, pitch, ss); r["cab"] = cabeca(humor); r["humor"] = humor
    from scipy.spatial import cKDTree
    f = np.array([M.rabo[i] + (M.rabo[i + 1] - M.rabo[i]) * u for i in range(len(M.rabo) - 1) for u in np.linspace(0, 1, 24, False)]); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(f, axis=0), axis=1))]; r["fio"] = np.zeros(r["dep"].shape, np.float32); k = r["mat"] == r_mat(M, "rabo"); r["fio"][k] = (L / L[-1])[cKDTree(f).query(r["pos"][k])[1]]
    pes = [(-.37, .27, .19), (.47, .27, .19)] + [(x * 1.02, .465, .118) for x in (-.115, .155) if not (humor == "feliz" and x > 0 or humor == "preocupa" and x < 0)]
    r["dedos"] = [((x + s, .085, z + c * .90), (x + s, .030, z + c * 1.0)) for x, z, c in pes for s in (-.028, .028)] + ([((.463 + s, 1.105, .585), (.463 + s, 1.05, .615)) for s in (-.030, .030)] if humor == "feliz" else [(((-.10 + s), .175, .62), ((-.10 + s), .125, .60)) for s in (-.026, .026)] if humor == "preocupa" else [])
    return pinta(r, humor, liso=liso)
def r_mat(M, n): return M.mats.index(n)
if __name__ == "__main__":
    ims = [gata(h, ss=1, liso=l) for h, l in (("normal", 0), ("feliz", 0), ("preocupa", 0), ("normal", 1))]; bg = Image.new("RGB", (1280, 1280), (232, 226, 214)); [bg.paste(im, (640 * (i % 2), 640 * (i // 2)), im) for i, im in enumerate(ims)]; bg.save(sys.argv[1])
