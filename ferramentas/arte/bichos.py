"""Os vizinhos da Cat, na mesma técnica. Professora Coruja: coruja-buraqueira (Athene cunicularia), que vive no chão e tem pernas compridas.
Lagartixa: lagartixa-de-parede (Hemidactylus mabouia), a das casas brasileiras, com as faixas do rabo."""
import sys, numpy as np
from PIL import Image, ImageDraw
from relevo import *
CASTANHO, AREIA = (106, 78, 62), (222, 206, 178)

def coruja(larg=420, alt=560, escala=330, ss=3, humor="normal", liso=False):
    M = Modelo(); g = "corpo"
    M.elip((0, .74, 0), (.300, .40, .27), g); M.elip((0, 1.17, .03), (.285, .235, .25), g, .10)
    for s in (-1, 1):
        M.elip((s * .245, .72, -.05), (.105, .36, .20), "asa", .02, rot(0, 0, s * 7)); M.elip((s * .125, 1.185, .185), (.140, .150, .075), "disco", .02, rot(0, s * 20))
        M.elip((s * .122, 1.195, .252), (.070, .070, .040), "olho", 0, rot(0, s * 16))
        M.caps((s * .035, 1.265, .262), (s * .215, 1.315, .195), .034, .020, "sobr", .015)
        M.caps((s * .115, .42, .04), (s * .118, .07, .07), .046, .030, "perna", .02)
        for a in (-26, 0, 26): v = rot(0, a) @ np.array([0, 0, .12]); M.caps((s * .118, .032, .07), (s * .118 + v[0], .022, .07 + v[2]), .026, .016, "perna", .01)
        M.caps((s * .118, .030, .07), (s * .118, .022, -.03), .024, .014, "perna", .01)
    M.caps((0, 1.165, .265), (0, 1.075, .315), .036, .010, "bico", .01); M.elip((0, .40, -.20), (.13, .22, .05), "asa", .03, rot(24))
    r = M.render(larg, alt, escala, (0, .705), 20, -7, ss); P = r["pos"]; x, y, z = (P[..., i] for i in range(3)); m = r["mat"]; dentro = m >= 0; nome = np.array(M.mats + ["-"], object)[m]; l = luz(r)
    C = np.zeros((*m.shape, 3), np.float32); C[:] = PAPEL; T = np.array(TINTA, np.float32)
    costas = (nome == "asa") | ((nome == "corpo") & ((y > 1.09) | (z < .02)))
    C[costas] = T
    # pintas: fileiras deslocadas que acompanham o volume e crescem na luz
    ang = np.arctan2(x, z + .3); u, v = ang * 7.2, y * 10.5; v0 = np.floor(v); uu = u + .5 * (v0 % 2); raio = np.clip(.13 + .30 * (l - .3), .10, .36)
    pinta = ((uu - np.floor(uu) - .5) ** 2 + (v - v0 - .5) ** 2) < raio ** 2
    if not liso: C[costas & pinta] = PAPEL
    peito = (nome == "corpo") & ~costas; C[peito] = PAPEL
    if not liso: C[peito & onda(y * 8.6 + .30 * np.cos(ang * 9), np.clip(.62 - l * .28, .2, .6)) & (y < .92)] = CASTANHO
    C[peito & (y > .97)] = PAPEL; C[peito & (y > .92) & (y < .975)] = T
    d = nome == "disco"; C[d] = AREIA
    if not liso:
        for s in (-1, 1): q = np.sqrt((x - s * .125) ** 2 + (y - 1.190) ** 2); C[d & (x * s > 0) & onda(q * 25, .34) & (q > .085)] = CASTANHO
    C[nome == "sobr"] = PAPEL; C[nome == "perna"] = AREIA; C[(nome == "perna") & onda(y * 26, np.clip(.6 - l * .5, .1, .5))] = CASTANHO if not liso else AREIA; C[nome == "bico"] = (196, 178, 120)
    C[contorno(r, 1.7, .25) & dentro] = T
    im = Image.fromarray(np.clip(C, 0, 255).astype(np.uint8)); D = ImageDraw.Draw(im); S = r["esc"]
    for s in (-1, 1):
        cx, cy = projeta(r, (s * .126, 1.196, .292)); q = .066 * S; D.ellipse([cx - q * 1.14, cy - q * 1.14, cx + q * 1.14, cy + q * 1.14], fill=TINTA); D.ellipse([cx - q, cy - q, cx + q, cy + q], fill=(240, 182, 44)); D.ellipse([cx - q * .52, cy - q * .52, cx + q * .52, cy + q * .52], fill=TINTA); D.ellipse([cx - q * .42, cy - q * .46, cx - q * .08, cy - q * .12], fill=PAPEL)
        D.pieslice([cx - q * 1.14, cy - q * 1.14, cx + q * 1.14, cy + q * 1.14], 196 + s * 8, 344 + s * 8, fill=None); D.chord([cx - q * 1.16, cy - q * 1.16, cx + q * 1.16, cy + q * 1.16], 212 + s * 10, 328 + s * 10, fill=TINTA)
    return serigrafia(np.asarray(im), dentro.astype(np.float32), ss)

def lagartixa(larg=440, alt=600, escala=218, ss=3, liso=False):
    """Vista de cima, grudada na parede: corpo achatado em curva, dedos com lamelas, faixas no rabo."""
    M = Modelo(); g = "corpo"; esp = lambda t: np.array([.16 * np.sin(t * 5.6 + .4) * (1 - .15 * t), 0, 1.12 - 2.25 * t])
    larguras = [(.150, 0), (.140, .10), (.205, .20), (.225, .30), (.190, .42), (.115, .50), (.140, .56), (.115, .68), (.078, .80), (.042, .92), (.014, 1.0)]
    r0 = np.interp(np.linspace(0, 1, 44), [b for _, b in larguras], [a for a, _ in larguras]); ts = np.linspace(0, 1, 44)
    ch = lambda p: (p[0], p[2], p[1])  # plano da parede = xy
    for i in range(43): M.caps(ch(esp(ts[i])), ch(esp(ts[i + 1])), r0[i], r0[i + 1], g, .04)
    c = esp(0); d = esp(0) - esp(.05); a0 = np.degrees(np.arctan2(d[0], d[2])); R = rot(0, 0, -a0); cab = np.array(ch(c))
    M.elip(cab + R @ np.array([0, .10, .01]), (.195, .225, .125), g, .06, R); M.elip(cab + R @ np.array([0, .24, 0]), (.115, .11, .08), g, .06, R)
    for s in (-1, 1): M.elip(cab + R @ np.array([s * .150, .150, .080]), (.062, .074, .055), "olho", .01, R)
    for t, s, a1, a2 in [(.20, -1, 150, 100), (.20, 1, 38, 96), (.47, -1, 208, 262), (.47, 1, -28, -84)]:
        p = np.array(ch(esp(t))); u = lambda g_: np.array([np.cos(np.radians(g_)), np.sin(np.radians(g_)), 0]); o = p + u(0 if s > 0 else 180) * .14; q = o + u(a1) * .25; w = q + u(a2) * .19 + np.array([0, 0, -.05]); M.caps(o, q, .078, .058, g, .05); M.caps(q, w, .058, .040, g, .02)
        for k in range(5): v = u(a2 + (k - 2) * 38); M.caps(w, w + v * .095, .020, .020, g, .01); M.elip(w + v * .112, (.036, .036, .020), "dedo", .008)
    r = M.render(larg, alt, escala, (.0, .10), 0, 0, ss); P = r["pos"]; x, y, z = (P[..., i] for i in range(3)); m = r["mat"]; dentro = m >= 0; nome = np.array(M.mats + ["-"], object)[m]; l = luz(r, np.array([-.4, .45, .8]))
    C = np.zeros((*m.shape, 3), np.float32); C[:] = (238, 206, 132); t = np.clip((1.12 - y) / 2.25, 0, 1); T = np.array(TINTA, np.float32); cen = .16 * np.sin(t * 5.6 + .4) * (1 - .15 * t)
    fx = y * 9.2 + .55 * np.abs(x - cen) / .16 * np.where(t < .5, 1, .25); corpo = (nome == "corpo") | (nome == "dedo")
    if not liso: C[corpo & onda(fx, np.where(t > .5, .50, np.clip(.62 - l * .5, .16, .5))) & (np.abs(x - cen) < .27) & (y < 1.10)] = T; C[corpo & (np.abs(x - cen) >= .27) & onda((x + y * .6) * 13, np.clip(.72 - l * .75, .05, .5))] = CASTANHO
    C[contorno(r, 2.8, .25) & dentro] = T; C[nome == "olho"] = (212, 140, 46); im = Image.fromarray(np.clip(C, 0, 255).astype(np.uint8)); D = ImageDraw.Draw(im); S = r["esc"]
    for s in (-1, 1):
        cx, cy = projeta(r, cab + R @ np.array([s * .152, .152, .1])); cam = Image.new("RGBA", (int(.22 * S),) * 2); E = ImageDraw.Draw(cam); k = .11 * S; E.ellipse([k - .068 * S, k - .080 * S, k + .068 * S, k + .080 * S], fill=TINTA + (255,)); E.ellipse([k - .055 * S, k - .067 * S, k + .055 * S, k + .067 * S], fill=(238, 172, 60, 255)); E.ellipse([k - .013 * S, k - .052 * S, k + .013 * S, k + .052 * S], fill=TINTA + (255,)); E.ellipse([k - .032 * S, k - .036 * S, k - .010 * S, k - .012 * S], fill=PAPEL + (255,)); cam = cam.rotate(-a0, Image.BICUBIC); im.paste(cam, (int(cx - k), int(cy - k)), cam)
    pt = [projeta(r, cab + R @ np.array([.13 * np.cos(a), .14 + .185 * np.sin(a), .1])) for a in np.radians(np.linspace(38, 142, 30))]
    return serigrafia(np.asarray(im), dentro.astype(np.float32), ss)
if __name__ == "__main__":
    from gata import gata
    ims = [gata(ss=2), coruja(ss=2), lagartixa(ss=2)]; W = sum(i.width for i in ims); bg = Image.new("RGB", (W, 660), (232, 226, 214)); x = 0
    for i in ims: bg.paste(i, (x, 10), i); x += i.width
    bg.save(sys.argv[1])
