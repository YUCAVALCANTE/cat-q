// Cat.q: a bancada de circuitos. A pessoa desenha o histograma que espera, monta o circuito, mede uma vez, depois mil, e compara.
// Três visões do mesmo circuito: as linhas com as portas, as setas das amplitudes (só existem no simulador) e o histograma das medidas.
// modo 'montar'  o circuito é da pessoa; valem as metas     modo 'prever'  o circuito está pronto; vale o histograma desenhado
import { t, tx, L } from './i18n.js';
import { h, s, rico, limpar, anunciar } from './ui.js';
import { estado, distribuicao, pura, medir, sorteio, rotulo, partes, diferenca } from './quantica.js';

let serie = 0;
const pct = x => `${(x * 100).toFixed(x > 0 && x < .01 || x > .99 && x < 1 ? 1 : 0).replace('.', L(',', '.'))}%`;
const num = x => (x < 0 ? '−' : '+') + Math.abs(x).toFixed(2).replace('.', L(',', '.'));
export const textoAmp = ([a, b]) => (Math.abs(b) < 1e-9 ? (Math.abs(a) < 1e-9 ? '0' : num(a)) : Math.abs(a) < 1e-9 ? `${num(b)}i` : `${num(a)} ${num(b)}i`);
const ket = (i, n) => `|${rotulo(i, n)}⟩`;
// como cada porta aparece: símbolo curto e o que ela faz, em palavras
export const PORTAS = {
  X: ['X', () => L('inverte: 0 vira 1, 1 vira 0', 'flips: 0 becomes 1, 1 becomes 0')], H: ['H', () => L('divide a amplitude em duas', 'splits the amplitude in two')], Z: ['Z', () => L('troca o sinal do 1', 'flips the sign of 1')],
  S: ['S', () => L('gira a seta do 1 em 90°', 'turns the arrow of 1 by 90°')], T: ['T', () => L('gira a seta do 1 em 45°', 'turns the arrow of 1 by 45°')], 'S†': ['S†', () => L('desfaz a S', 'undoes S')], 'T†': ['T†', () => L('desfaz a T', 'undoes T')], Y: ['Y', () => L('inverte e troca fase', 'flips and shifts phase')],
  CX: ['CX', () => L('inverte o alvo quando o controle é 1', 'flips the target when the control is 1')], CZ: ['CZ', () => L('troca o sinal quando os dois são 1', 'flips the sign when both are 1')], CCZ: ['CCZ', () => L('troca o sinal quando os três são 1', 'flips the sign when all three are 1')], SWAP: ['⇄', () => L('troca as duas linhas', 'swaps the two lines')],
  M: ['M', () => L('mede no meio do caminho', 'measures midway')], D: ['D', () => L('reflete todas as setas em torno da média', 'reflects every arrow about the average')], QFT: ['QFT', () => L('transforma ritmo em picos', 'turns rhythm into peaks')],
};
export function descricao(g) {
  if (PORTAS[g]) return PORTAS[g][1]();
  if (/^RY/.test(g)) return L(`inclina a divisão: gira ${g.slice(2)}°`, `tilts the split: turns ${g.slice(2)}°`);
  if (/^P/.test(g)) return L(`gira a seta do 1 em ${g.slice(1)}°`, `turns the arrow of 1 by ${g.slice(1)}°`);
  if (g[0] === 'V') return L(`prepara um ritmo de ${g.slice(1).split('+')[0]} em ${g.slice(1).split('+')[0]}`, `prepares a rhythm, one in ${g.slice(1).split('+')[0]}`);
  return L('caixa fechada: troca o sinal do que procura', 'closed box: flips the sign of what it looks for');
}
const simbolo = g => PORTAS[g]?.[0] || (/^RY/.test(g) ? `R${g.slice(2)}` : /^P/.test(g) ? g : g[0] === 'V' ? '♪' : '?');
const onde = q => (!q.length ? L('em todas as linhas', 'on every line') : q.length === 1 ? L(`em q${q[0]}`, `on q${q[0]}`) : q.length === 2 ? L(`controle q${q[0]}, alvo q${q[1]}`, `control q${q[0]}, target q${q[1]}`) : L(`em q${q.join(', q')}`, `on q${q.join(', q')}`));
export const nomePasso = op => { const { g, q } = partes(op); return `${simbolo(g) === '?' ? L('caixa', 'box') : simbolo(g) === '♪' ? L('ritmo', 'rhythm') : /^RY/.test(g) ? simbolo(g) : g} ${onde(q)}`; };

// ---------- o circuito desenhado: uma linha por qubit (no celular, o circuito corre na vertical) ----------
function desenharPasso(op, n) {
  const { g, q } = partes(op), dois = q.length > 1, cel = [];
  for (let k = 0; k < n; k++) {
    const i = q.indexOf(k), todo = !q.length;
    const ctr = dois && i >= 0 && (i < q.length - 1 || g === 'CZ' || g === 'CCZ') && g !== 'SWAP';
    cel.push(h('span', { class: 'cel' }, todo ? (k === 0 ? null : null) : i < 0 ? null : ctr ? h('i', { class: 'ponto' }) : g === 'SWAP' ? h('i', { class: 'cruz' }, '✕') : g === 'CX' ? h('i', { class: 'mais' }, '+') : h('b', { class: `porta p-${g[0]}` }, simbolo(g))));
  }
  const el = h('span', { class: `passo${dois ? ' liga' : ''}${q.length ? '' : ' bloco'}`, 'aria-hidden': 'true' }, cel, q.length ? null : h('b', { class: `porta larga p-${g[0]}` }, simbolo(g)));
  el.style.setProperty('--n', n); if (dois) { el.style.setProperty('--a', Math.min(...q)); el.style.setProperty('--b', Math.max(...q)); }
  return el;
}
export function desenharCircuito(n, ops, { escolhido = null, aoEscolher, fixos = 0 } = {}) {
  const linhas = h('span', { class: 'cq-nomes', 'aria-hidden': 'true' }, Array.from({ length: n }, (_, k) => h('span', { class: 'cel' }, `q${k}`)));
  linhas.style.setProperty('--n', n);
  const lista = h('ol', { class: 'cq-passos' }, ops.map((o, i) => h('li', {}, aoEscolher && i >= fixos ? h('button', { type: 'button', class: 'cq-bt', 'aria-pressed': String(escolhido === i), 'aria-label': L(`Passo ${i + 1}: ${nomePasso(o)}`, `Step ${i + 1}: ${nomePasso(o)}`), onclick: () => aoEscolher(i) }, desenharPasso(o, n))
    : h('span', { class: 'cq-bt fixo' }, h('span', { class: 'visualmente-oculto' }, L(`Passo ${i + 1}: ${nomePasso(o)}`, `Step ${i + 1}: ${nomePasso(o)}`)), desenharPasso(o, n)))),
    h('li', { class: 'cq-fim' }, h('span', { class: 'visualmente-oculto' }, L('Fim: medida de todas as linhas', 'End: every line is measured')), (() => { const e = h('span', { class: 'passo', 'aria-hidden': 'true' }, Array.from({ length: n }, () => h('span', { class: 'cel' }, h('i', { class: 'medidor' })))); e.style.setProperty('--n', n); return e; })()));
  return h('div', { class: 'cq', tabindex: '0', role: 'group', 'aria-label': L('Circuito', 'Circuit') }, linhas, lista);
}

// ---------- as setas ----------
export function setas(n, ops) {
  if (!pura(ops)) return h('p', { class: 'small' }, L('Há uma medida no meio. Depois dela não existe mais uma lista única de setas: cada resultado segue o seu caminho.', 'There is a measurement midway. After it there is no single list of arrows any more: each result follows its own path.'));
  const A = estado(n, ops);
  return h('ul', { class: `setas n${n}` }, A.map(([a, b], i) => { const m = Math.hypot(a, b), x = 24 + a * 19, y = 24 - b * 19;
    return h('li', { class: m < 1e-6 ? 'zero' : a < -1e-6 && Math.abs(b) < 1e-6 ? 'neg' : '' }, s('svg', { viewBox: '0 0 48 48', 'aria-hidden': 'true' }, s('circle', { cx: 24, cy: 24, r: 21, class: 'st-c' }), s('circle', { cx: 24, cy: 24, r: Math.max(.01, 19 * m), class: 'st-m' }), m > 1e-6 ? [s('line', { x1: 24, y1: 24, x2: x, y2: y, class: 'st-l' }), s('circle', { cx: x, cy: y, r: 3.6, class: 'st-p' })] : null), h('b', {}, ket(i, n)), h('span', { class: 'st-v' }, textoAmp([a, b]))); }));
}
export function leitura(n, ops) {
  const L_ = [h('li', {}, L(`Começo: ${ket(0, n)} com amplitude +1.`, `Start: ${ket(0, n)} with amplitude +1.`))];
  ops.forEach((o, i) => { const ate = ops.slice(0, i + 1), { g } = partes(o); let fim;
    if (pura(ate)) fim = estado(n, ate).map((a, k) => [a, k]).filter(([a]) => Math.hypot(...a) > 1e-9).map(([a, k]) => `${ket(k, n)} ${textoAmp(a)}`).join('; ');
    else fim = L('chances: ', 'chances: ') + distribuicao(n, ate).map((p, k) => [p, k]).filter(([p]) => p > 1e-9).map(([p, k]) => `${ket(k, n)} ${pct(p)}`).join('; ');
    L_.push(h('li', {}, h('b', {}, nomePasso(o)), ` (${descricao(g)}): ${fim}.`)); });
  return h('ol', { class: 'cq-leitura' }, L_);
}

// ---------- o histograma: o que a pessoa desenhou e o que saiu ----------
export function histograma(n, { rotulos, aoMudar, previsao, travado } = {}) {
  const N = 1 << n, id = ++serie, linhas = [], soma = h('p', { class: 'hg-soma', role: 'status' });
  const total = () => previsao.reduce((a, b) => a + b, 0);
  const pintaSoma = () => { const x = total(); soma.textContent = x === 100 ? L('Soma: 100% ✓', 'Total: 100% ✓') : L(`Soma: ${x}%. Precisa dar 100%.`, `Total: ${x}%. It must be 100%.`); soma.classList.toggle('ok', x === 100); };
  const el = h('div', { class: `hist${N > 4 ? ' muitos' : ''}` }, Array.from({ length: N }, (_, i) => {
    const barra = h('i'), certo = h('span', { class: 'hg-exato', hidden: true }), saiu = h('span', { class: 'hg-saiu' }), v = h('output', { class: 'hg-v' }), lid = `hg${id}-${i}`;
    let faixa = null;
    if (previsao) { faixa = h('input', { type: 'range', id: lid, min: '0', max: '100', step: N > 4 ? '5' : '5', value: String(previsao[i]), 'aria-label': L(`Previsão para ${rotulo(i, n)}`, `Prediction for ${rotulo(i, n)}`), oninput: () => { previsao[i] = +faixa.value; v.textContent = `${previsao[i]}%`; faixa.style.setProperty('--v', `${previsao[i]}%`); pintaSoma(); aoMudar?.(); } }); faixa.style.setProperty('--v', `${previsao[i]}%`); v.textContent = `${previsao[i]}%`; if (travado) faixa.disabled = true; }
    linhas.push({ barra, certo, saiu, faixa, v });
    return h('div', { class: 'hg-l' }, h('b', { class: 'hg-k' }, rotulo(i, n)), previsao ? h('div', { class: 'hg-prev' }, faixa, v) : null, h('div', { class: 'hg-real' }, h('span', { class: 'hg-trilho', 'aria-hidden': 'true' }, barra, certo), saiu));
  }), previsao ? soma : null);
  if (previsao) pintaSoma();
  return { el, total,
    mostrar(cont, P) { const T = cont.reduce((a, b) => a + b, 0); linhas.forEach((l, i) => { const f = T ? cont[i] / T : 0; l.barra.style.width = `${f * 100}%`; l.saiu.textContent = T ? L(`saiu ${cont[i].toLocaleString('pt-BR')} (${pct(f)})`, `came up ${cont[i].toLocaleString('en-GB')} (${pct(f)})`) : ''; l.certo.hidden = !P || T < 1000; if (P) l.certo.style.left = `${P[i] * 100}%`; }); el.classList.toggle('mediu', !!T); },
    travar() { linhas.forEach(l => { if (l.faixa) l.faixa.disabled = true; }); }, por(p) { p.forEach((x, i) => { previsao[i] = x; linhas[i].faixa.value = x; linhas[i].v.textContent = `${x}%`; linhas[i].faixa.style.setProperty('--v', `${x}%`); }); pintaSoma(); } };
}

// com 5 linhas ou mais há resultados demais para uma barra cada: aparecem os 16 que mais saíram
function histCurto(n) {
  const el = h('div', { class: 'hist muitos' });
  return { el, total: () => 100, travar() {}, mostrar(cont, P) { const T = cont.reduce((a, b) => a + b, 0), l = cont.map((c, i) => [c, i]).filter(([c]) => c).sort((a, b) => b[0] - a[0]), v = l.slice(0, 16).sort((a, b) => a[1] - b[1]);
    limpar(el).append(T ? [v.map(([c, i]) => { const b = h('i'); b.style.width = `${c / T * 100}%`; return h('div', { class: 'hg-l' }, h('b', { class: 'hg-k' }, rotulo(i, n)), h('div', { class: 'hg-real' }, h('span', { class: 'hg-trilho', 'aria-hidden': 'true' }, b), h('span', { class: 'hg-saiu' }, `${c} (${pct(c / T)})`))); }), h('p', { class: 'small' }, l.length > 16 ? L(`Saíram ${l.length} resultados diferentes, de ${1 << n} possíveis. Aqui estão os 16 mais frequentes.`, `${l.length} different results came up, out of ${1 << n} possible. These are the 16 most frequent.`) : L(`${l.length} de ${1 << n} resultados possíveis apareceram.`, `${l.length} of ${1 << n} possible results came up.`))] : h('p', { class: 'small' }, L('Meça para ver as barras.', 'Measure to see the bars.'))); el.classList.toggle('mediu', !!T); } };
}

// ---------- o exercício ----------
const igual = (P, alvo, tol = .02) => P.every((p, i) => Math.abs(p - (alvo[i] || 0)) <= tol);
export const alvoDe = (m, n) => { const a = new Array(1 << n).fill(0); for (const [k, v] of Object.entries(m)) a[parseInt(k, 2)] = v; return a; };
export function cumpreMeta(m, n, ops, ruido) {
  if (m.k === 'dist') return igual(distribuicao(n, ops, ruido), alvoDe(m.alvo, n), m.tol ?? .02);
  if (m.k === 'estado') return pura(ops) && diferenca(estado(n, ops), estado(n, m.ops)) < 1e-6;
  if (m.k === 'max') return ops.length <= m.x && ops.length > 0;
  if (m.k === 'usa') return ops.filter(o => partes(o).g === m.g).length >= (m.x || 1);
  if (m.k === 'fim') { const i = ops.findIndex(o => o[0] === 'M'); return i > 0 && i < ops.length - 1; }
  return false;
}
export function circuito(ex) {
  const n = ex.n, prever = ex.modo === 'prever', livre = ex.modo === 'livre'; let ops = [...(ex.inicial || [])], escolhido = null, cont = new Array(1 << n).fill(0), vezes = 0, travado = false, semente = ex.semente || 13, rnd = sorteio(semente), mediuVersao = -1, versao = 0, ultimo = null;
  let ruido = ex.ruido || null; const fixos = ex.fixos || 0, max = ex.max || 12, prev = livre ? null : new Array(1 << n).fill(0);
  const palco = h('div', { class: 'cq-palco' }), ferra = h('div', { class: 'cq-ferra' }), setasEl = h('div', { class: 'cq-setas' }), leit = h('div', {}), estadoTx = h('p', { class: 'cd-estado', role: 'status' }), metasEl = h('ul', { class: 'bc-metas' }), comp = h('div', { class: 'cq-comp', role: 'status' });
  const H = livre && n > 4 ? histCurto(n) : histograma(n, { previsao: prev, aoMudar: () => { estadoTx.textContent = ''; } });
  const P = () => distribuicao(n, ops, ruido);
  const ctl = h('div', { class: 'cq-mover' });
  const bt = (rot, fn, cls = 'vazado mini') => h('button', { type: 'button', class: `btn ${cls}`, onclick: fn }, rot);
  function mudar(nova) { ops = nova; versao++; cont.fill(0); vezes = 0; rnd = sorteio(semente); ultimo = null; limpar(comp); desenhar(); ex.aoMudar?.(ops); }
  function mover(d) { const i = escolhido, j = i + d; if (i == null || j < fixos || j >= ops.length) return; const o = [...ops]; [o[i], o[j]] = [o[j], o[i]]; escolhido = j; mudar(o); anunciar(L(`Agora é o passo ${j + 1}`, `Now step ${j + 1}`)); palco.querySelector('[aria-pressed=true]')?.focus(); }
  function tirar() { if (escolhido == null) return; const o = ops.filter((_, k) => k !== escolhido), nome = nomePasso(ops[escolhido]); escolhido = null; mudar(o); anunciar(L(`Tirou ${nome}`, `Removed ${nome}`)); ferra.querySelector('button')?.focus(); }
  function desenhar() {
    limpar(palco).append(desenharCircuito(n, ops, { escolhido, fixos, aoEscolher: prever || travado ? null : i => { escolhido = escolhido === i ? null : i; desenhar(); palco.querySelectorAll('.cq-bt:not(.fixo)')[i - fixos]?.focus(); } }));
    limpar(ctl).append(!prever && escolhido != null ? [bt(L('‹ Antes', '‹ Earlier'), () => mover(-1)), bt(L('Depois ›', 'Later ›'), () => mover(1)), bt(L('Tirar', 'Remove'), tirar)] : null);
    const mostraSetas = !prever || ultimo; // no modo prever, as setas entregariam a resposta
    limpar(setasEl).append(mostraSetas && ex.setas !== false ? [h('p', { class: 'q-tit' }, L('As setas', 'The arrows'), h('small', {}, L('só no simulador', 'simulator only'))), n > 4 ? h('p', { class: 'small' }, L(`São ${1 << n} setas, uma por resultado possível. Aqui só cabem até 16.`, `There are ${1 << n} arrows, one per possible result. Only up to 16 fit here.`)) : setas(n, ops)] : null);
    limpar(leit).append(mostraSetas && n < 5 ? h('details', { class: 'cq-ler' }, h('summary', {}, L('Ler o circuito passo a passo', 'Read the circuit step by step')), leitura(n, ops)) : null);
    H.mostrar(cont, null); pintarMetas();
  }
  function pintarMetas() {
    const li = (ok, x) => h('li', { class: ok ? 'passou' : '' }, h('span', { 'aria-hidden': 'true' }, ok ? '✓ ' : '○ '), h('span', { class: 'visualmente-oculto' }, ok ? L('Cumprido: ', 'Met: ') : L('Falta: ', 'To do: ')), rico(x, 'span'));
    if (prever || livre) return;
    limpar(metasEl).append(ex.metas.map(m => li(mediuVersao === versao && cumpreMeta(m, n, ops, ruido), m.t)), li(vezes >= 1000, { pt: 'Medir pelo menos 1.000 vezes', en: 'Measure at least 1,000 times' }));
  }
  function rodar(q) {
    if (prev && H.total() !== 100) { estadoTx.textContent = L('Primeiro desenhe o histograma que você espera: as barras precisam somar 100%. Errar aqui não conta contra você.', 'First draw the histogram you expect: the bars must add up to 100%. Getting it wrong costs nothing.'); anunciar(estadoTx.textContent); return; }
    const Pr = P(), c = medir(Pr, q, rnd); cont = cont.map((x, i) => x + c[i]); vezes += q; mediuVersao = versao; H.mostrar(cont, Pr); ultimo = Pr; estadoTx.textContent = '';
    if (q === 1) { const i = c.indexOf(1); limpar(comp).append(h('p', {}, L('Uma medida: saiu ', 'One measurement: got '), h('b', { class: 'uma' }, rotulo(i, n)), L('. Um resultado só não mostra a chance.', '. A single result doesn\'t show the chance.'))); }
    else comparar(Pr);
    pintarMetas(); if (prever) { limpar(leit).append(h('details', { class: 'cq-ler' }, h('summary', {}, L('Ler o circuito passo a passo', 'Read the circuit step by step')), leitura(n, ops))); }
    anunciar(cont.map((x, i) => `${rotulo(i, n)}: ${x}`).join('; ')); ex.aoRodar?.({ ops, cont, vezes, semente });
  }
  function comparar(Pr) {
    const d = prev ? Math.max(...Pr.map((p, i) => Math.abs(p * 100 - prev[i]))) : 0;
    limpar(comp).append(prev ? h('p', { class: d <= 10 ? 'bateu' : '' }, h('b', {}, d <= 10 ? L('Seu desenho bateu. ', 'Your drawing held. ') : L('Não foi o que você desenhou. ', 'Not what you drew. ')), d <= 10 ? L('A diferença que sobra é sorte da amostra.', 'What\'s left over is the luck of the sample.') : L('A barra mais longe errou por ', 'The bar furthest off missed by '), d <= 10 ? '' : `${Math.round(d)} ${L('pontos.', 'points.')}`) : null,
      h('p', { class: 'small' }, L(`${vezes.toLocaleString('pt-BR')} medidas, semente ${semente}. O risco fino marca a chance exata.`, `${vezes.toLocaleString('en-GB')} measurements, seed ${semente}. The thin line marks the exact chance.`)));
  }
  function porPasso(o) { if (travado) return false; if (ops.length >= max) { estadoTx.textContent = L(`Cabem ${max} portas aqui. Tire uma antes.`, `${max} gates fit here. Remove one first.`); return false; }
    const p = escolhido == null ? ops.length : escolhido + 1, o2 = [...ops]; o2.splice(p, 0, o); if (escolhido != null) escolhido = p; mudar(o2); anunciar(L(`Pôs ${nomePasso(o)} no passo ${p + 1}`, `Added ${nomePasso(o)} at step ${p + 1}`)); return true; }
  if (!prever && !livre) limpar(ferra).append(h('p', { class: 'q-tit' }, L('Portas', 'Gates')), h('div', { class: 'cq-portas' }, (ex.portas || []).map(o => { const { g, q } = partes(o); return h('button', { type: 'button', class: 'cq-porta', title: descricao(g), 'aria-label': `${L('Pôr', 'Add')} ${nomePasso(o)}: ${descricao(g)}`, onclick: () => porPasso(o) }, h('b', { class: `porta p-${g[0]}`, 'aria-hidden': 'true' }, simbolo(g)), h('small', { 'aria-hidden': 'true' }, n === 1 || !q.length ? '' : q.length > 1 ? `q${q.join(g === 'CX' ? '→q' : '·q')}` : `q${q[0]}`)); })),
  h('p', { class: 'small cq-dica' }, L('A porta entra no fim, ou depois do passo escolhido. Toque num passo para mover ou tirar.', 'The gate goes at the end, or after the chosen step. Tap a step to move or remove it.')));
  desenhar();
  const medidas = h('div', { class: 'cq-medir' }, bt(L('Medir 1 vez', 'Measure once'), () => rodar(1)), bt(L('Medir 1.000 vezes', 'Measure 1,000 times'), () => rodar(1000), 'tinta mini cq-mil'));
  return {
    el: h('div', { class: `cirq${prever ? ' so-prever' : ''} linhas-${n}` }, prever || livre ? null : h('div', { class: 'cq-pedido' }, h('p', { class: 'q-tit' }, L('O que se pede', 'The goal')), metasEl),
      h('div', { class: 'cq-bancada' }, palco, ctl, ferra),
      h('div', { class: 'cq-baixo' }, h('section', { class: 'cq-hist', 'aria-label': L('Histograma', 'Histogram') }, h('p', { class: 'q-tit' }, prev ? L('Desenhe o que você espera', 'Draw what you expect') : L('Histograma', 'Histogram'), ruido ? h('small', {}, L('aparelho com ruído', 'noisy device')) : null), H.el, prever ? null : medidas, estadoTx, comp), setasEl), leit),
    focar: () => (prever ? H.el.querySelector('input') : ferra.querySelector('button')), valores: () => [...ops], por: porPasso, definir: o => { escolhido = null; mudar(o); }, comRuido: r => { ruido = r; mudar([...ops]); }, atual: () => ({ n, ops: [...ops], cont: [...cont], vezes, semente }),
    recomecar: prever ? null : h('button', { type: 'button', class: 'btn vazado', onclick: () => { if (travado) return; escolhido = null; mudar([...(ex.inicial || [])]); } }, L('Recomeçar', 'Start over')),
    conferir() {
      if (prever) {
        if (H.total() !== 100) return { vazio: L('Desenhe o histograma: as barras precisam somar 100%.', 'Draw the histogram: the bars must add up to 100%.') };
        const Pr = P(), d = Pr.map((p, i) => Math.abs(p * 100 - prev[i])), pior = Math.max(...d);
        if (pior <= (ex.folga || 10)) { H.travar(); rodar(1000); desenharFim(); return { ok: true, detalhe: 'previsao' }; }
        const er = (ex.erros || []).find(e => igual(prev.map(x => x / 100), alvoDe(e.se, n), .12));
        return { ok: false, quase: pior <= 20, porque: er?.porque, msg: er ? null : L('O circuito dá outro histograma. Siga as amplitudes porta por porta.', 'The circuit gives a different histogram. Follow the amplitudes gate by gate.'), detalhe: `previsao ${prev.join('/')}` };
      }
      if (mediuVersao !== versao || !vezes) return { vazio: L('Meça o circuito que está montado antes de verificar.', 'Measure the circuit you built before checking.') };
      if (vezes < 1000) return { vazio: L('Amostra pequena demais. Meça 1.000 vezes antes de concluir.', 'The sample is too small. Measure 1,000 times before you conclude.') };
      const f = ex.metas.filter(m => !cumpreMeta(m, n, ops, ruido));
      if (!f.length) return { ok: true, detalhe: `portas ${ops.length}` };
      return { ok: false, quase: f.length === 1 && ex.metas.length > 1, porque: f[0].porque, msg: L('O circuito ainda não é o que se pede. Veja a lista com ○.', 'The circuit isn\'t what was asked yet. See the list with ○.'), detalhe: `metas ${f.length}` };
    },
    travar() { travado = true; H.travar(); escolhido = null; ferra.querySelectorAll('button').forEach(b => { b.disabled = true; }); if (!prever) desenharFim(); },
  };
  function desenharFim() { const c = [...cont], v = vezes, u = ultimo; desenhar(); cont = c; vezes = v; ultimo = u; H.mostrar(cont, ultimo); pintarMetas(); if (!ferra.children.length) return; ferra.hidden = true; }
}
