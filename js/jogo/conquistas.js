// Cat.q: selos. Celebram o que o próprio jogo consegue observar (fechar uma parte, resolver situações novas
// sem ajuda, revisar, ter certeza e acertar). Não liberam nada: XP não substitui domínio (GDD).
import { L } from './i18n.js';
import { h, img } from './ui.js';

const feitas = (st, ids) => ids.filter(id => st.missoes[id]?.concluida).length;
// exercícios de um tipo resolvidos sem abrir o raciocínio pronto
const resolvidas = (C, st, tipo) => C.ordem.reduce((n, id) => { const m = st.missoes[id], d = C.missoes[id]; if (!m) return n;
  return n + d.etapas.filter((e, i) => e.tipo === tipo && m.etapas?.[i] && !m.etapas[i].demo).length + (d.transf.tipo === tipo && m.transf && !m.transf.demo ? 1 : 0); }, 0);
const doAto = (n, nome) => ({
  id: `ato-${n}`, nome,
  desc: { pt: `Concluir todas as missões da ala ${n}.`, en: `Complete every mission in wing ${n}.` },
  medir: (C, st) => { const ids = C.mundos.filter(m => m.ato === n).flatMap(m => m.missoes); return [feitas(st, ids), ids.length]; },
});
export const CONQUISTAS = [
  { id: 'primeira', nome: { pt: 'Primeira medida', en: 'First measurement' }, desc: { pt: 'Concluir a primeira missão.', en: 'Complete the first mission.' },
    medir: (C, st) => [Math.min(1, feitas(st, C.ordem)), 1] },
  doAto(1, { pt: 'Ala Listra', en: 'Stripe wing' }),
  doAto(2, { pt: 'Ala Par', en: 'Pair wing' }),
  doAto(3, { pt: 'Ala Padrão', en: 'Pattern wing' }),
  doAto(4, { pt: 'Ala Carta', en: 'Letter wing' }),
  { id: 'circuitos', nome: { pt: 'Mão na porta', en: 'Hand on the gate' }, desc: { pt: 'Resolver 12 circuitos sem ver o raciocínio.', en: 'Solve 12 circuits without seeing the reasoning.' },
    medir: (C, st) => [Math.min(12, resolvidas(C, st, 'circuito')), 12] },
  { id: 'provas', nome: { pt: 'Circuito em código', en: 'Circuit in code' }, desc: { pt: 'Passar em 5 exercícios de Python, sem ver o raciocínio.', en: 'Pass 5 Python exercises without seeing the reasoning.' },
    medir: (C, st) => [Math.min(5, resolvidas(C, st, 'codigo')), 5] },
  { id: 'transferir', nome: { pt: 'Situação nova, sem ajuda', en: 'New situation, no help' }, desc: { pt: 'Resolver 6 situações novas sem pedir dica.', en: 'Solve 6 new situations without a hint.' },
    medir: (C, st) => [Math.min(6, Object.values(st.missoes).filter(m => m.transf && !m.transf.demo && !m.transf.pista).length), 6] },
  { id: 'calibrado', nome: { pt: 'Certeza calibrada', en: 'Calibrated confidence' }, desc: { pt: 'Marcar “Tenho certeza” e acertar 5 vezes.', en: 'Pick “I\'m sure” and be right 5 times.' },
    medir: (C, st) => [Math.min(5, Object.values(st.missoes).flatMap(m => Object.values(m.previsoes || {})).filter(p => p?.certeza === 3 && p.acertou).length), 5] },
  { id: 'revisao', nome: { pt: 'Revisão em dia', en: 'Review up to date' }, desc: { pt: 'Fazer a revisão em 5 dias diferentes.', en: 'Do the review on 5 different days.' },
    medir: (C, st) => [Math.min(5, (st.revisoes || []).length), 5] },
  { id: 'sequencia', nome: { pt: 'Três dias seguidos', en: 'Three days in a row' }, desc: { pt: 'Jogar em 3 dias seguidos.', en: 'Play on 3 days in a row.' },
    medir: (C, st) => { let m = 0, run = 0, ant = null; for (const d of st.dias) { run = ant === d - 1 ? run + 1 : 1; ant = d; m = Math.max(m, run); } return [Math.min(3, m), 3]; } },
  { id: 'projeto', nome: { pt: 'Projeto final aprovado', en: 'Final project passed' }, desc: { pt: 'Abrir o observatório ao público.', en: 'Open the observatory to the public.' },
    medir: (C, st) => [st.missoes['projeto-final']?.concluida ? 1 : 0, 1] },
  { id: 'oficina', nome: { pt: 'Mesa livre', en: 'Free table' }, desc: { pt: 'Levar um circuito ou as medidas da oficina livre.', en: 'Take a circuit or its measurements home from the open workshop.' },
    medir: (C, st) => [Math.min(1, st.ajustes.oficina || 0), 1] },
];

export function calcularConquistas(C, st) {
  return CONQUISTAS.map(c => { const [a, b] = c.medir(C, st); return { ...c, a, b, ganha: b > 0 && a >= b }; });
}
export const idsGanhas = (C, st) => new Set(calcularConquistas(C, st).filter(c => c.ganha).map(c => c.id));
export const novasDesde = (C, st, antes) => calcularConquistas(C, st).filter(c => c.ganha && !antes.has(c.id));

// cada selo é um padrão sobre uma calota (img/selos, de ferramentas/arte/montar.py); o que falta aparece apagado
export const selo = (c, ganha = true) => img(`selos/${c.id}`, 200, 200, { class: `selo${ganha ? ' ganho' : ''}`, loading: 'lazy' });
export function avisoNovas(novas) {
  if (!novas.length) return null;
  return h('div', { class: 'novas' }, h('p', { class: 'retorno-tit' }, L('Selo novo!', 'New badge!')),
    h('ul', { class: 'novas-lista' }, novas.map(c => h('li', {}, h('span', { class: 'carimbo' }, selo(c)), h('span', { class: 'novas-nome' }, h('b', {}, L(c.nome.pt, c.nome.en)), c.desc ? h('small', {}, L(c.desc.pt, c.desc.en)) : null)))));
}
