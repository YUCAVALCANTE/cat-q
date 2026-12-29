"""Uma versão pequena do Qiskit, feita para o Cat.q. NÃO é o Qiskit.

Traz só os nomes que as missões usam, com o mesmo comportamento: QuantumCircuit, StatevectorSampler e Statevector.
Existe porque o Qiskit de verdade não roda no navegador. ferramentas/conferir_codigo.py roda cada exercício com esta
versão e com o Qiskit instalado, e as respostas têm de ser iguais. Um circuito de até 16 linhas cabe aqui.
"""
import sys
import types
from collections import Counter

import numpy as np

_R = 1 / np.sqrt(2)
_LIMITE = 16


class CircuitError(Exception):
    pass


def _fase(a):
    return np.array([[1, 0], [0, np.exp(1j * a)]], dtype=complex)


def _ry(a):
    return np.array([[np.cos(a / 2), -np.sin(a / 2)], [np.sin(a / 2), np.cos(a / 2)]], dtype=complex)


def _rx(a):
    return np.array([[np.cos(a / 2), -1j * np.sin(a / 2)], [-1j * np.sin(a / 2), np.cos(a / 2)]], dtype=complex)


def _rz(a):
    return np.array([[np.exp(-1j * a / 2), 0], [0, np.exp(1j * a / 2)]], dtype=complex)


_X = np.array([[0, 1], [1, 0]], dtype=complex)
_Z = _fase(np.pi)
_H = np.array([[_R, _R], [_R, -_R]], dtype=complex)


class QuantumCircuit:
    def __init__(self, n, m=0, name=None):
        if not isinstance(n, (int, np.integer)) or n < 0:
            raise CircuitError("o número de linhas precisa ser um inteiro / the number of lines must be an integer")
        if n > _LIMITE:
            raise CircuitError(f"aqui cabem até {_LIMITE} linhas / up to {_LIMITE} lines fit here")
        self.num_qubits, self.num_clbits, self.name = int(n), int(m), name or "circuit"
        self._ops, self._medidas, self._registro = [], [], "c"

    def _linhas(self, q):
        qs = list(range(self.num_qubits)) if q is None else list(q) if hasattr(q, "__iter__") else [q]
        for x in qs:
            if not isinstance(x, (int, np.integer)) or not -self.num_qubits <= x < self.num_qubits:
                raise CircuitError(f"a linha {x} não existe / line {x} does not exist")
        return [int(x) % self.num_qubits for x in qs]

    def _por(self, nome, matriz, alvo, controles=()):
        alvos, ctr = self._linhas(alvo), [self._linhas(c)[0] for c in controles]
        for a in alvos:
            if a in ctr or len(set(ctr)) < len(ctr):
                raise CircuitError("controle e alvo não podem ser a mesma linha / control and target must differ")
            self._ops.append((nome, matriz, a, tuple(ctr)))
        return self

    def x(self, q): return self._por("x", _X, q)
    def y(self, q): return self._por("y", np.array([[0, -1j], [1j, 0]]), q)
    def z(self, q): return self._por("z", _Z, q)
    def h(self, q): return self._por("h", _H, q)
    def s(self, q): return self._por("s", _fase(np.pi / 2), q)
    def sdg(self, q): return self._por("sdg", _fase(-np.pi / 2), q)
    def t(self, q): return self._por("t", _fase(np.pi / 4), q)
    def tdg(self, q): return self._por("tdg", _fase(-np.pi / 4), q)
    def id(self, q): return self._por("id", np.eye(2, dtype=complex), q)
    def p(self, a, q): return self._por("p", _fase(a), q)
    def rx(self, a, q): return self._por("rx", _rx(a), q)
    def ry(self, a, q): return self._por("ry", _ry(a), q)
    def rz(self, a, q): return self._por("rz", _rz(a), q)
    def cx(self, c, q): return self._por("cx", _X, q, (c,))
    def cz(self, c, q): return self._por("cz", _Z, q, (c,))
    def cp(self, a, c, q): return self._por("cp", _fase(a), q, (c,))
    def ccx(self, a, b, q): return self._por("ccx", _X, q, (a, b))
    def ccz(self, a, b, q): return self._por("ccz", _Z, q, (a, b))

    def swap(self, a, b):
        for c, q in ((a, b), (b, a), (a, b)):
            self._por("_swap", _X, q, (c,))
        return self

    def barrier(self, *q): return self

    def measure_all(self):
        self._registro, self._medidas = "meas", [(q, q) for q in range(self.num_qubits)]
        self.num_clbits = self.num_qubits

    def measure(self, q, c):
        qs, cs = self._linhas(q), list(c) if hasattr(c, "__iter__") else [c]
        for a, b in zip(qs, cs):
            if not 0 <= b < self.num_clbits:
                raise CircuitError(f"o bit {b} não existe / bit {b} does not exist")
            self._medidas.append((a, int(b)))

    def copy(self):
        o = QuantumCircuit(self.num_qubits, self.num_clbits, self.name)
        o._ops, o._medidas, o._registro = list(self._ops), list(self._medidas), self._registro
        return o

    def compose(self, outro):
        o = self.copy()
        o._ops += outro._ops
        o._medidas = o._medidas or list(outro._medidas)
        return o

    def _portas(self):
        sai, pula = [], 0
        for op in self._ops:
            if op[0] == "_swap":
                pula += 1
                if pula % 3:
                    continue
                op = ("swap",) + op[1:]
            sai.append(op)
        return sai

    def count_ops(self):
        c = Counter(o[0] for o in self._portas())
        if self._medidas:
            c["measure"] = len(self._medidas)
        return dict(c.most_common())

    def size(self):
        return len(self._portas()) + len(self._medidas)

    def depth(self):
        d = [0] * self.num_qubits
        for _, _, q, ctr in self._portas():
            t = max(d[k] for k in (q, *ctr)) + 1
            for k in (q, *ctr):
                d[k] = t
        for q, _ in self._medidas:
            d[q] += 1
        return max(d, default=0)

    def __str__(self):
        l = [f"QuantumCircuit: {self.num_qubits} q"]
        l += ["  " + n + " " + ", ".join(f"q{k}" for k in (*c, q)) for n, _, q, c in self._portas()]
        return "\n".join(l + [f"  measure q{q}" for q, _ in self._medidas])

    draw = lambda self, *a, **k: str(self)


def _vetor(qc):
    v = np.zeros(2 ** qc.num_qubits, dtype=complex)
    v[0] = 1
    i = np.arange(len(v))
    for _, m, q, ctr in qc._ops:
        ok = (i >> q & 1) == 0
        for c in ctr:
            ok &= (i >> c & 1) == 1
        a = i[ok]
        b = a | 1 << q
        va, vb = v[a], v[b]
        v[a], v[b] = m[0, 0] * va + m[0, 1] * vb, m[1, 0] * va + m[1, 1] * vb
    return v


class Statevector:
    def __init__(self, dados, dims=None):
        self.data = _vetor(dados) if isinstance(dados, QuantumCircuit) else np.array(dados, dtype=complex)
        self.num_qubits = int(np.log2(len(self.data)))

    @classmethod
    def from_instruction(cls, qc):
        if qc._medidas:
            raise CircuitError("tire a medida antes de pedir o estado / remove the measurement before asking for the state")
        return cls(qc)

    from_label = classmethod(lambda cls, r: cls(np.eye(2 ** len(r))[int(r, 2)]))

    def probabilities(self):
        return np.abs(self.data) ** 2

    def probabilities_dict(self, decimals=None):
        p = self.probabilities()
        return {format(k, f"0{self.num_qubits}b"): (np.round(x, decimals) if decimals is not None else x) for k, x in enumerate(p) if x > 1e-15}

    def __len__(self): return len(self.data)
    def __getitem__(self, k): return self.data[int(k, 2) if isinstance(k, str) else k]
    def __array__(self, dtype=None, copy=None): return np.array(self.data, dtype=dtype)
    def __repr__(self): return f"Statevector({np.round(self.data, 4)})"


class _Bits:
    def __init__(self, amostras, n):
        self._a, self.num_bits, self.num_shots = amostras, n, len(amostras)

    def get_counts(self):
        return dict(Counter(self.get_bitstrings()))

    def get_bitstrings(self):
        return [format(k, f"0{self.num_bits}b") for k in self._a]


class StatevectorSampler:
    def __init__(self, *, default_shots=1024, seed=None):
        self._vezes, self._rng = default_shots, np.random.default_rng(seed)

    def run(self, pubs, *, shots=None):
        if isinstance(pubs, QuantumCircuit):
            raise ValueError("run recebe uma lista: run([qc]) / run takes a list: run([qc])")
        sai = []
        for qc in pubs:
            qc = qc[0] if isinstance(qc, tuple) else qc
            if not qc._medidas:
                raise ValueError("o circuito não mede nada: falta qc.measure_all() / the circuit measures nothing: qc.measure_all() is missing")
            p = np.abs(_vetor(qc)) ** 2
            k = self._rng.choice(len(p), size=int(shots or self._vezes), p=p / p.sum())
            a = np.zeros_like(k)
            for q, c in qc._medidas:
                a |= (k >> q & 1) << c
            dados = types.SimpleNamespace(**{qc._registro: _Bits(a.tolist(), qc.num_clbits)})
            sai.append(types.SimpleNamespace(data=dados))
        return types.SimpleNamespace(result=lambda: sai)


def instalar():
    def mod(nome, **k):
        m = types.ModuleType(nome)
        m.__dict__.update(k)
        sys.modules[nome] = m
        return m
    q = mod("qiskit", QuantumCircuit=QuantumCircuit, __version__="cat-q", __path__=[])
    q.primitives = mod("qiskit.primitives", StatevectorSampler=StatevectorSampler)
    q.quantum_info = mod("qiskit.quantum_info", Statevector=Statevector)
    q.circuit = mod("qiskit.circuit", CircuitError=CircuitError, QuantumCircuit=QuantumCircuit)


instalar()
