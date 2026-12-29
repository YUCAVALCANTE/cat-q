"""Confere todo o código do conteúdo, nos dois idiomas, com o mesmo programa que roda no navegador (js/python/preludio.py).
- exercício de Python: o código inicial não pode passar e a solução tem de passar;
- código só de leitura (.py): precisa rodar até o fim sem erro;
- tudo é conferido duas vezes: com a versão pequena do Qiskit que o jogo usa (js/python/qiskit_pequeno.py) e com o Qiskit de verdade.
Uso: python3 ferramentas/conferir_codigo.py [pequeno|qiskit]   (pede numpy e, para a segunda parte, qiskit)"""
import contextlib, io, json, os, runpy, subprocess, sys, tempfile
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
if len(sys.argv) < 2: # cada versão num processo separado: as duas usam o mesmo nome de módulo
    sys.exit(max(subprocess.call([sys.executable, __file__, m]) for m in ("pequeno", "qiskit")))
MODO = sys.argv[1]
C = json.loads((RAIZ / "conteudo/jogo.json").read_text(encoding="utf-8"))
if MODO == "pequeno": runpy.run_path(str(RAIZ / "js/python/qiskit_pequeno.py"), run_name="qiskit_pequeno")
rodar = runpy.run_path(str(RAIZ / "js/python/preludio.py"))["rodar"]
tx = lambda o, l: o if isinstance(o, str) else o[l]
falhas = []; n = {"python": 0, "leitura": 0}

def python(onde, ex):
    n["python"] += 1
    for l in ("pt", "en"):
        ped = lambda src: json.loads(rodar(json.dumps({"codigo": src, "casos": [{"antes": tx(c["antes"], l), "depois": tx(c["depois"], l), "espera": c["espera"]} for c in ex["casos"]]})))
        if ped(tx(ex["inicial"], l))["ok"]: falhas.append(f"{onde} [{l}]: o código inicial já passa")
        r = ped(tx(ex["solucao"], l))
        if not r["ok"]: falhas.append(f"{onde} [{l}]: a solução não passa: {[c for c in r['casos'] if not c['ok']]}")
def ver(onde, ex):
    if ex["tipo"] == "codigo": python(onde, ex)
    if ex["tipo"] == "cacar" and not ex["alvos"]: falhas.append(f"{onde}: sem alvo")
    ctx = ex.get("contexto", [])
    for k, c in enumerate(ctx):
        if c["tipo"] == "codigo" and tx(c["arquivo"], "pt").endswith(".py"):
            n["leitura"] += 1
            for l in ("pt", "en"):
                s = io.StringIO()
                try:
                    with contextlib.redirect_stdout(s): exec(compile(tx(c["codigo"], l), "leitura.py", "exec"), {"__name__": "leitura"})
                except Exception as e: falhas.append(f"{onde} [{l}]: o código de leitura quebra: {e!r}"); continue
                # se o quadro seguinte é a saída do programa, ela precisa ser a que ele escreve (as contagens sorteadas ficam de fora)
                if k + 1 < len(ctx) and ctx[k + 1]["tipo"] == "saida" and "shots" not in tx(c["codigo"], l) and s.getvalue().strip() != tx(ctx[k + 1]["texto"], l).strip():
                    falhas.append(f"{onde} [{l}]: a saída mostrada não é a do programa: {s.getvalue()!r}")
for mid, m in C["missoes"].items():
    for k, ex in enumerate(m["etapas"] + [m["transf"]] + m["revisao"]): ver(f"{mid}.{k + 1}", ex)
P = C.get("projeto") or {}
for cam in P.get("caminhos", []):
    for k, d in enumerate(cam["decisoes"]): ver(f"projeto.{cam['id']}.{k + 1}", {"tipo": "escolha", **(d.get("lab") or {}), "contexto": d.get("contexto", [])})
print(f"[{MODO}] " + ", ".join(f"{v} {k}" for k, v in n.items()))
if falhas: print("FALHOU:\n  " + "\n  ".join(falhas)); sys.exit(1)
print("ok: todo o código confere nos dois idiomas")
