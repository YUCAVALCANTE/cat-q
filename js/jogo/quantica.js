// Cat.q: o simulador. Contas exatas de circuitos pequenos, no aparelho, sem servidor. Dois modos:
//   estado(n, ops)            as amplitudes de um circuito sem medida no meio e sem ruído (até 10 linhas)
//   distribuicao(n, ops, r)   a chance exata de cada resultado, com medida no meio e ruído (matriz densidade, até 4 linhas)
// Convenção do Qiskit: q0 é o algarismo da DIREITA. Em |10⟩, q1 = 1 e q0 = 0.
// Um passo é um texto: "H 0", "CX 0 1" (controla q0, muda q1), "M 0"… A lista completa está em NOMES.
// ferramentas/conferir_circuitos.py compara todos os circuitos do jogo com o Qiskit.
const R = Math.SQRT1_2, rad = g => g * Math.PI / 180;
const ry = g => { const c = Math.cos(rad(g) / 2), s = Math.sin(rad(g) / 2); return [[c, 0], [-s, 0], [s, 0], [c, 0]]; };
const f1 = g => [[1, 0], [0, 0], [0, 0], [Math.cos(rad(g)), Math.sin(rad(g))]];
const UMA = { X: [[0, 0], [1, 0], [1, 0], [0, 0]], Y: [[0, 0], [0, -1], [0, 1], [0, 0]], H: [[R, 0], [R, 0], [R, 0], [-R, 0]], Z: f1(180), S: f1(90), T: f1(45), 'S†': f1(-90), 'T†': f1(-45) };
const matriz = g => UMA[g] || (/^RY-?\d+$/.test(g) ? ry(+g.slice(2)) : /^P-?\d+$/.test(g) ? f1(+g.slice(1)) : null);
export const partes = op => { const [g, ...q] = op.split(' '); return { g, q: q.map(Number) }; };

// aplica um passo a um vetor de amplitudes [re, im]
function aplicar(op, re, im, n) {
  const { g, q } = partes(op), N = 1 << n;
  if (g === 'M' || g === 'I') return;
  const m = matriz(g) || (/^C[XZ]$/.test(g) || g === 'CCZ' || g === 'CCX' ? UMA[g.at(-1)] : null);
  if (m) {
    const alvo = q.at(-1), ctr = q.slice(0, -1).reduce((a, x) => a | 1 << x, 0), b = 1 << alvo;
    for (let i = 0; i < N; i++) if (!(i & b) && (i & ctr) === ctr) {
      const j = i | b, a = re[i], c = im[i], d = re[j], e = im[j];
      re[i] = m[0][0] * a - m[0][1] * c + m[1][0] * d - m[1][1] * e; im[i] = m[0][0] * c + m[0][1] * a + m[1][0] * e + m[1][1] * d;
      re[j] = m[2][0] * a - m[2][1] * c + m[3][0] * d - m[3][1] * e; im[j] = m[2][0] * c + m[2][1] * a + m[3][0] * e + m[3][1] * d;
    }
    return;
  }
  if (g === 'SWAP') { for (let i = 0; i < N; i++) if ((i >> q[0] & 1) && !(i >> q[1] & 1)) { const j = i ^ (1 << q[0]) ^ (1 << q[1]); [re[i], re[j]] = [re[j], re[i]]; [im[i], im[j]] = [im[j], im[i]]; } return; }
  if (g[0] === 'O') { const k = parseInt(g.slice(1), 10); re[k] = -re[k]; im[k] = -im[k]; return; } // caixa que troca o sinal do item k
  if (g === 'D') { for (const v of [re, im]) { let s = 0; for (let i = 0; i < N; i++) s += v[i]; s *= 2 / N; for (let i = 0; i < N; i++) v[i] = s - v[i]; } return; } // reflete em torno da média
  if (g[0] === 'F') { // caixa de Deutsch em q0: F00, F11 (constantes), F01, F10 (equilibradas): troca o sinal onde f vale 1
    for (let i = 0; i < N; i++) if (g[1 + (i >> q[0] & 1)] === '1') { re[i] = -re[i]; im[i] = -im[i]; } return; }
  if (g[0] === 'V') { // ritmo: |0…0⟩ vira a soma dos números que dão o mesmo resto (desvio) na divisão por r. "V2+1"
    const [r, d] = g.slice(1).split('+').map(Number), a = re[0], b = im[0], k = []; for (let i = d || 0; i < N; i += r) k.push(i);
    re.fill(0); im.fill(0); for (const i of k) { re[i] = a / Math.sqrt(k.length); im[i] = b / Math.sqrt(k.length); } return; }
  if (g === 'QFT') { const r0 = Float64Array.from(re), i0 = Float64Array.from(im); for (let k = 0; k < N; k++) { let a = 0, b = 0; for (let j = 0; j < N; j++) { const w = 2 * Math.PI * (j * k % N) / N, c = Math.cos(w), s = Math.sin(w); a += r0[j] * c - i0[j] * s; b += r0[j] * s + i0[j] * c; } re[k] = a / Math.sqrt(N); im[k] = b / Math.sqrt(N); } return; }
  throw new Error(`passo desconhecido: ${op}`);
}
const limpo = v => (Math.abs(v) < 1e-12 ? 0 : v);

export function estado(n, ops) {
  const N = 1 << n, re = new Float64Array(N), im = new Float64Array(N); re[0] = 1;
  for (const o of ops) aplicar(o, re, im, n);
  return Array.from(re, (x, i) => [limpo(x), limpo(im[i])]);
}
export const pura = (ops, ruido) => !ruido?.p && !ops.some(o => o[0] === 'M');

export function distribuicao(n, ops, ruido) {
  const N = 1 << n;
  if (pura(ops, ruido) && !ruido?.e) return estado(n, ops).map(([a, b]) => a * a + b * b);
  // matriz densidade: colunas [k][re|im]; U ρ U† = aplicar nas colunas, transpor conjugando, aplicar de novo
  let D = Array.from({ length: N }, () => [new Float64Array(N), new Float64Array(N)]); D[0][0][0] = 1;
  const troca = A => A.map((_, i) => [Float64Array.from(A, c => c[0][i]), Float64Array.from(A, c => -c[1][i])]);
  const passa = (A, op) => { let B = A.map(c => [c[0].slice(), c[1].slice()]); for (let v = 0; v < 2; v++) { for (const c of B) aplicar(op, c[0], c[1], n); B = troca(B); } return B; };
  for (const o of ops) {
    const { g, q } = partes(o);
    if (g === 'M') { const b = 1 << q[0]; D.forEach((c, j) => { for (let i = 0; i < N; i++) if ((i & b) !== (j & b)) c[0][i] = c[1][i] = 0; }); continue; }
    D = passa(D, o);
    if (ruido?.p) for (const x of q.length ? q : Array.from({ length: n }, (_, i) => i)) { const E = ['X', 'Y', 'Z'].map(w => passa(D, `${w} ${x}`)); D = D.map((c, j) => c.map((v, r) => v.map((a, i) => a * (1 - ruido.p) + ruido.p / 3 * (E[0][j][r][i] + E[1][j][r][i] + E[2][j][r][i])))); }
  }
  let P = D.map((c, i) => c[0][i]);
  if (ruido?.e) for (let x = 0; x < n; x++) P = P.map((v, i) => v * (1 - ruido.e) + P[i ^ 1 << x] * ruido.e);
  return P.map(v => Math.max(0, limpo(v)));
}

// sorteio com semente registrada: a mesma semente dá sempre as mesmas medidas
export function sorteio(semente) { let a = semente >>> 0; return () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
export function medir(P, vezes, rnd) { const c = P.map(() => 0); for (let k = 0; k < vezes; k++) { let u = rnd(), i = 0; while (i < P.length - 1 && u >= P[i]) u -= P[i++]; c[i]++; } return c; }
export const rotulo = (i, n) => i.toString(2).padStart(n, '0');

// distância entre dois estados puros, sem contar a fase global (0 = o mesmo estado)
export function diferenca(A, B) { let r = 0, i = 0; A.forEach(([a, b], k) => { const [c, d] = B[k]; r += a * c + b * d; i += a * d - b * c; }); return 1 - Math.hypot(r, i); }

// o mesmo circuito em Qiskit, para rodar no computador
export function emQiskit(n, ops, vezes = 1000, comentario = '') {
  const L = ['# pip install qiskit', 'from qiskit import QuantumCircuit', 'from qiskit.primitives import StatevectorSampler', ''], fim = ops.some(o => o[0] === 'M');
  if (comentario) L.unshift(`# ${comentario}`);
  L.push(`qc = QuantumCircuit(${n})`);
  for (const o of ops) { const { g, q } = partes(o), m = { 'S†': 'sdg', 'T†': 'tdg' }[g] || g.toLowerCase();
    if (/^RY/.test(g)) L.push(`qc.ry(${(rad(+g.slice(2))).toFixed(6)}, ${q[0]})`); else if (/^P-?\d/.test(g)) L.push(`qc.p(${rad(+g.slice(1)).toFixed(6)}, ${q[0]})`); else if (g === 'M') L.push(`# ${comentario ? 'medida no meio' : 'mid-circuit measurement'}: qubit ${q[0]}`); else L.push(`qc.${m}(${q.join(', ')})`); }
  L.push('qc.measure_all()', '', `sampler = StatevectorSampler(seed=7)`, `counts = sampler.run([qc], shots=${vezes}).result()[0].data.meas.get_counts()`, 'print(counts)');
  if (fim) L.splice(1, 0, '# O StatevectorSampler não aceita medida no meio do circuito; use o qiskit-aer para isso. / Mid-circuit measurement needs qiskit-aer.');
  return L.join('\n') + '\n';
}
