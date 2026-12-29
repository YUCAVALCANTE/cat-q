"""Margens e faixas listradas em SVG (repetem sem emenda). Listras de largura variável: o papel parece encher e esvaziar. Uso: python faixas.py"""
import math
from pathlib import Path
I = Path(__file__).resolve().parents[2] / "img"; T, P = "#1d1b26", "#fcfaf5"; ATO = {1: "#c84826", 2: "#244eac", 3: "#0c7a5c", 4: "#8e2c78"}
def margem(cor):
    """30 x 260: seis listras deitadas e curvas, mais grossas no meio."""
    H, n = 260, 6; ys = []; y = 0; pesos = [1 + .75 * math.sin(math.pi * 2 * (k + .5) / n - math.pi / 2) for k in range(n)]; s = sum(pesos); d = []
    for p in pesos:
        h = H * p / s; a, b = y + h * .22, y + h * .78; c = 5; d.append(f"M0 {a:.1f}Q15 {a + c:.1f} 30 {a:.1f}V{b:.1f}Q15 {b + c:.1f} 0 {b:.1f}Z"); y += h
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 260" preserveAspectRatio="none" width="30" height="260"><path fill="{P}" d="M0 0h30v260H0z"/><path fill="{cor}" d="{"".join(d)}"/></svg>'
def faixa(cor):
    """240 x 34: listras em pé que ondulam."""
    W, H, n = 240, 34, 10; X = lambda u, v: W * (u + .035 * math.sin(2 * math.pi * u) + .02 * math.sin(2 * math.pi * (u + v / 3))); d = []
    for k in range(n + 1):
        for lado, us in ((0, (k / n, (k + .5) / n)),):
            e = [(X(us[0], v / 8), H * v / 8) for v in range(9)]; r = [(X(us[1], v / 8), H * v / 8) for v in range(8, -1, -1)]; d.append("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in e + r) + "Z")
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><path fill="{P}" d="M0 0h{W}v{H}H0z"/><path fill="{cor}" d="{"".join(d)}"/></svg>'
if __name__ == "__main__":
    for k, c in ATO.items(): (I / f"margem-{k}.svg").write_text(margem(c) + "\n"); (I / f"faixa-{k}.svg").write_text(faixa(c) + "\n")
