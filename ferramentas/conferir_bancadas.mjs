// Confere bancadas e circuitos com as contas do próprio jogo: a solução escrita cumpre as metas, e o que a tela pede cabe no caderno.
// A comparação dos circuitos com o Qiskit fica em ferramentas/conferir_circuitos.py. Uso: node ferramentas/conferir_bancadas.mjs [--ver]
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { experimento } from '../js/jogo/laboratorios.js';
import { distribuicao, estado, pura, diferenca, partes, rotulo } from '../js/jogo/quantica.js';
const R = path.join(path.dirname(fileURLToPath(import.meta.url)), '..'), C = JSON.parse(fs.readFileSync(path.join(R, 'conteudo/jogo.json'), 'utf8'));
const falhas = [], n = { bancadas: 0, montar: 0, prever: 0 }, ver = process.argv.includes('--ver');
const cumpre = (r, m) => m.op === '>=' ? r[m.m] >= m.x - 1e-9 : r[m.m] <= m.x + 1e-9;

function bancada(onde, ex) {
  n.bancadas++; const ids = ex.campos.map(c => c.id), visto = {}; let u;
  for (const v0 of ex.solucao) {
    const v = { ...Object.fromEntries(ex.campos.map(c => [c.id, c.ini ?? c.ops[0].v])), ...v0 };
    for (const c of ex.campos) { if (!c.ops.some(o => o.v === v[c.id])) falhas.push(`${onde}: ${c.id}=${v[c.id]} não existe`); (visto[c.id] ||= new Set()).add(v[c.id]); }
    u = experimento(ex.lab, { ...ex.fixos, ...v }); if (ver) console.log(onde, JSON.stringify(v), JSON.stringify(u));
    for (const k of ex.colunas) if (u[k] === undefined || Number.isNaN(u[k])) falhas.push(`${onde}: coluna ${k} sem valor`);
  }
  if (Object.keys(ex.solucao[0]).some(k => !ids.includes(k))) falhas.push(`${onde}: campo desconhecido na solução`);
  for (const m of ex.metas) if (!cumpre(u, m)) falhas.push(`${onde}: a solução não cumpre ${m.m} ${m.op} ${m.x} (deu ${u[m.m]})`);
  for (const [k, vs] of Object.entries(ex.cobrir || {})) for (const x of vs) if (!visto[k]?.has(x)) falhas.push(`${onde}: a solução não passa por ${k}=${x}`);
  if (ex.solucao.length > 9) falhas.push(`${onde}: mais rodadas do que o caderno guarda`);
  if (ex.prever && !ex.prever.ops[ex.prever.certa]) falhas.push(`${onde}: previsão sem certa`);
}
const alvo = (m, q) => { const a = new Array(1 << q).fill(0); for (const [k, v] of Object.entries(m)) { if (k.length !== q) throw new Error(`rótulo ${k}`); a[parseInt(k, 2)] = v; } return a; };
function meta(m, ex, ops) {
  const D = distribuicao(ex.n, ops, ex.ruido);
  if (m.k === 'dist') return alvo(m.alvo, ex.n).every((a, i) => Math.abs(a - D[i]) <= (m.tol ?? .02) + 1e-9);
  if (m.k === 'estado') return pura(ops) && diferenca(estado(ex.n, ops), estado(ex.n, m.ops)) < 1e-6;
  if (m.k === 'max') return ops.length <= m.x;
  if (m.k === 'usa') return ops.filter(o => partes(o).g === m.g).length >= (m.x || 1);
  if (m.k === 'fim') { const i = ops.findIndex(o => o[0] === 'M'); return i > 0 && i < ops.length - 1; }
  return false;
}
function circuito(onde, ex) {
  if (ex.modo === 'prever') {
    n.prever++; const D = distribuicao(ex.n, ex.inicial, ex.ruido); if (ver) console.log(onde, ex.inicial.join(', '), D.map((p, i) => `${rotulo(i, ex.n)}=${p.toFixed(3)}`).join(' '));
    if (ex.folga && ex.folga < 1) falhas.push(`${onde}: folga em pontos, não em fração`);
    for (const e of ex.erros || []) { const a = alvo(e.se, ex.n); if (Math.abs(a.reduce((x, y) => x + y, 0) - 1) > .02) falhas.push(`${onde}: erro previsto não soma 1`); if (a.every((x, i) => Math.abs(x - D[i]) * 100 <= (ex.folga || 10))) falhas.push(`${onde}: um "erro comum" seria aceito como certo`); }
    return;
  }
  n.montar++; const ini = ex.inicial || [], sol = ex.solucao;
  if (ini.slice(0, ex.fixos || 0).some((o, i) => sol[i] !== o)) falhas.push(`${onde}: a solução mexe no trecho fixo`);
  if (ex.max && sol.length > ex.max) falhas.push(`${onde}: a solução tem mais passos que o máximo`);
  for (const o of sol) if (!ex.portas.includes(o) && !ini.includes(o)) falhas.push(`${onde}: a porta de ${o} não está na mesa`);
  for (const m of ex.metas) if (!meta(m, ex, sol)) falhas.push(`${onde}: a solução não cumpre "${m.t.pt}"`);
  if (ex.metas.every(m => meta(m, ex, ini))) falhas.push(`${onde}: o circuito inicial já cumpre tudo`);
}
const passar = (onde, ex) => { if (ex.tipo === 'bancada') bancada(onde, ex); if (ex.tipo === 'circuito') circuito(onde, ex); };
for (const m of Object.values(C.missoes)) [...m.etapas, m.transf, ...m.revisao].forEach((e, i) => passar(`${m.id}.${i + 1}`, e));
for (const k of C.projeto.caminhos) k.decisoes.forEach((d, i) => d.lab && passar(`projeto ${k.id}.${i + 1}`, d.lab));
console.log(`${n.bancadas} bancadas, ${n.montar} circuitos para montar, ${n.prever} para prever`);
if (falhas.length) { console.log('FALHOU:\n  ' + falhas.join('\n  ')); process.exit(1); }
console.log('ok: toda bancada e todo circuito têm solução, com as contas do jogo');
