"""A cena da abertura: morros listrados, o Observatório e a lua de anéis. As listras do chão são largas e claras (modo calmo)."""
import sys, numpy as np
from PIL import Image, ImageDraw
import scipy.ndimage as nd
from relevo import *
from salas import observatorio
def morros(larg=1500, alt=760, ss=2, liso=False):
    M = Modelo(); H_ = [((-3.1, -2.86, -3.2), (3.4, 2.0, .6)), ((1.15, -1.62, -2.4), (2.6, 1.82, 1.5)), ((-1.5, -2.74, -.6), (3.9, 2.02, .8)), ((2.6, -2.75, .6), (4.6, 2.1, .9))]
    for i, (c, q) in enumerate(H_): M.elip(c, q, f"m{i}")
    D = np.array([.28, .20, -1.75]); observatorio(M, D, .74); M.caps(D + (-.08, -.16, .50), D + (-.08, .0, .50), .08, .08, "vao")
    r = M.render(larg, alt, 265, (.0, .30), 0, -9, ss); P = r["pos"]; x, y, z = (P[..., i] for i in range(3)); m = r["mat"]; m = nd.median_filter(m, 9 if ss == 1 else 15); dentro = m >= 0; nome = np.array(M.mats + ["-"], object)[m]; l = luz(r); Pp = np.array(PAPEL, np.float32); T = np.array(TINTA, np.float32); cor = np.array(ATO[1], np.float32)
    C = np.zeros((*m.shape, 3), np.float32); C[:] = Pp; ch = np.char.startswith(nome.astype(str), "m")
    C[ch] = np.array([240, 235, 228], np.float32)
    for i, (c, q) in enumerate(H_):
        k = nome == f"m{i}"; fx = [x * 1.1 + y * 1.1, np.arctan2(x - c[0], y - c[1] + .8) * 5.2, y * 3.0 - x * .55, np.arctan2(x - c[0], y - c[1] + .3) * 6.0][i]; C[k] = np.array([[236, 230, 226], [244, 239, 231], [238, 232, 226], [245, 240, 232]][i], np.float32)
        if not liso: C[k & onda(fx, .48)] = np.array([[222, 215, 219], [222, 207, 202], [212, 205, 214], [205, 197, 209]][i], np.float32)
    f = (y - .16) * 10 + (x * .8 + z * .5); a = np.clip(.86 - l * .8, .1, .6)
    C[nome == "a"] = cor; C[nome == "c"] = Pp; C[nome == "b"] = cor * .45 + Pp * .55; C[nome == "vao"] = T
    if not liso: C[(nome == "a") & onda(f, a)] = T; C[(nome == "c") & onda(f, a + .15)] = T
    C[(nome == "b") & (l < .45)] = cor; ct = contorno(r, 1.8, .2); C[ct & dentro & ~ch] = T; bd = np.zeros(m.shape, bool); bd[:, 1:] |= m[:, 1:] != m[:, :-1]; bd[1:] |= m[1:] != m[:-1]; C[(gaussian(bd.astype(np.float32), 1.3 * ss) > .10) & ch] = T
    p = nome == "c"; b = gaussian(p.astype(np.float32), 1.3 * ss); C[(b > .22) & (b < .6) & ch] = T
    alfa = dentro.astype(np.float32)
    # lua de anéis, atrás de tudo
    j, i = np.indices(m.shape); q = np.hypot(i - 1012 * ss, j - 150 * ss) / (92 * ss); lua = (q < 1) & ~dentro; C[lua] = np.array([246, 214, 150]); alfa[lua] = 1
    if not liso: C[lua & onda(q * 3.5 + .25, .40)] = np.array([232, 176, 84])
    C[lua & (q > .965)] = T
    # some para a esquerda, onde fica o texto, e embaixo
    return serigrafia(C, alfa, ss, .7)
if __name__ == "__main__": im = morros(ss=1); bg = Image.new("RGB", im.size, (243, 239, 231)); bg.paste(im, (0, 0), im); bg.save(sys.argv[1])
