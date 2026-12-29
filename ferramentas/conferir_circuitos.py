"""Compara o simulador do jogo (js/jogo/quantica.js) com o Qiskit de verdade: todos os circuitos do conteúdo (soluções, inícios, previsões e metas)
e 200 circuitos sorteados com semente fixa, com e sem ruído. Precisa de Node e de `pip install qiskit`.
Uso: python3 ferramentas/conferir_circuitos.py"""
import json, math, random, subprocess, sys
from pathlib import Path
import numpy as np
from qiskit import QuantumCircuit
from qiskit.circuit.library import QFTGate
from qiskit.quantum_info import DensityMatrix, Kraus, Operator, Statevector
RAIZ = Path(__file__).resolve().parent.parent
J = json.loads((RAIZ / "conteudo" / "jogo.json").read_text(encoding="utf-8"))
casos = []
def junta(onde, e):
    if isinstance(e, dict) and e.get("tipo") == "circuito":
        listas = [e.get("solucao"), e.get("inicial")] + [m.get("ops") for m in e.get("metas") or []]
        for o in listas:
            if o: casos.append((onde, e["n"], o, None)); 
            if o and e.get("ruido"): casos.append((onde, e["n"], o, e["ruido"]))
for m in J["missoes"].values():
    for i, e in enumerate(m["etapas"] + [m["transf"]] + m["revisao"]): junta(f"{m['id']}.{i + 1}", e)
for k in J["projeto"]["caminhos"]:
    for i, d in enumerate(k["decisoes"]): junta(f"projeto {k['id']}.{i + 1}", d.get("lab"))
do_jogo = len(casos)
sorte = random.Random(13)
for c in range(200):
    n = sorte.randint(1, 4); ops = []
    for _ in range(sorte.randint(1, 9)):
        g = sorte.choice(["X", "Y", "H", "Z", "S", "T", "S†", "T†", "RY60", "RY-35", "P30", "QFT", "D"] + (["CX", "CZ", "SWAP"] if n > 1 else []) + (["CCZ"] if n > 2 else []))
        k = 0 if g in ("QFT", "D") else 3 if g == "CCZ" else 2 if g in ("CX", "CZ", "SWAP") else 1
        ops.append(" ".join([g] + [str(x) for x in sorte.sample(range(n), k)]))
    casos.append((f"sorteado {c}", n, ops, {"p": .03, "e": .02} if c % 2 else None))

def porta(n, o, vazio):
    """Um passo do jogo como circuito do Qiskit. As caixas (O, D, F, V) viram a matriz da definição delas."""
    qc = QuantumCircuit(n); g, *q = o.split(" "); q = [int(x) for x in q]; N = 2 ** n
    if g.startswith("RY"): qc.ry(math.radians(int(g[2:])), *q)
    elif g[0] == "P" and len(g) > 1: qc.p(math.radians(int(g[1:])), *q)
    elif g == "QFT": qc.append(QFTGate(n), range(n))
    elif g[0] == "O": d = np.ones(N); d[int(g[1:])] = -1; qc.append(Operator(np.diag(d)), range(n))
    elif g == "D": qc.append(Operator(2 / N * np.ones((N, N)) - np.eye(N)), range(n))
    elif g[0] == "F": qc.append(Operator(np.diag([-1 if g[1 + (i >> q[0] & 1)] == "1" else 1 for i in range(N)])), range(n))
    elif g[0] == "V":
        assert vazio, "a caixa de ritmo só vale no começo"
        r, d = (g[1:].split("+") + ["0"])[:2]; v = np.zeros(N); v[int(d)::int(r)] = 1; qc.initialize(v / np.linalg.norm(v), range(n))
    else: getattr(qc, {"S†": "sdg", "T†": "tdg"}.get(g, g.lower()))(*q)
    return qc

I = np.eye(2); PAULI = [np.array(m) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
MEDE = Kraus([np.diag([1, 0]), np.diag([0, 1])])
def exata(n, ops, ruido):
    p, e = (ruido or {}).get("p", 0), (ruido or {}).get("e", 0)
    rho = DensityMatrix.from_label("0" * n); erro = Kraus([math.sqrt(1 - p) * I] + [math.sqrt(p / 3) * m for m in PAULI]) if p else None
    for i, o in enumerate(ops):
        if o[0] == "M": rho = rho.evolve(MEDE, [int(o.split(" ")[1])]); continue
        qc = porta(n, o, i == 0)
        rho = DensityMatrix(_inicia(qc)) if o[0] == "V" else rho.evolve(qc)
        if erro:
            for x in [int(v) for v in o.split(" ")[1:]] or range(n): rho = rho.evolve(erro, [x])
    v = np.real(np.diag(rho.data)).copy()
    for x in range(n): v = np.array([v[i] * (1 - e) + v[i ^ (1 << x)] * e for i in range(2 ** n)])
    return v
def _inicia(qc): return Statevector(qc.data[0].operation.params)

js = "import {distribuicao} from './js/jogo/quantica.js';import fs from 'fs';const c=JSON.parse(fs.readFileSync(0));console.log(JSON.stringify(c.map(([,n,o,r])=>distribuicao(n,o,r))))"
r = subprocess.run(["node", "--input-type=module", "-e", js], input=json.dumps(casos), capture_output=True, text=True, check=True, cwd=RAIZ)
pior, falhas = 0, []
for (onde, n, ops, ruido), d in zip(casos, json.loads(r.stdout)):
    dif = float(np.abs(exata(n, ops, ruido) - np.array(d)).max()); pior = max(pior, dif)
    if dif > 1e-9: falhas.append(f"{onde}: {', '.join(ops)} difere em {dif:.3g}")
print(f"{do_jogo} circuitos do jogo e {len(casos) - do_jogo} sorteados; maior diferença: {pior:.1e}")
if falhas: sys.exit("FALHOU:\n  " + "\n  ".join(falhas[:30]))
print("ok: o simulador do jogo dá o mesmo que o Qiskit")
