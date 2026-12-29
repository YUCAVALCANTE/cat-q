// Cat.q: a Cat viva. O mesmo desenho em quatro expressões (normal, piscando, feliz, preocupada), empilhadas; o CSS troca uma pela outra
// e faz a respiração. Com "reduzir movimento" só troca a expressão. Ao lado (ou embaixo, no celular), o balão com a fala.
import { h, bicho, img, nomeQuem, BICHOS } from './ui.js';

const [W, H] = BICHOS.cat;
export function catViva(classe = '') {
  const cara = n => img(`cat${n === 'normal' ? '' : `-${n}`}`, W, H, { class: `gv-${n}` });
  const el = h('div', { class: `cat-viva ${classe}`, 'aria-hidden': 'true' }, ['normal', 'pisca', 'feliz', 'preocupa'].map(cara));
  let tempo = null;
  return { el, reagir(tipo) {
    clearTimeout(tempo); el.classList.remove('feliz', 'preocupa');
    if (!tipo) return;
    el.classList.add(tipo);
    if (tipo === 'preocupa') tempo = setTimeout(() => el.classList.remove(tipo), 2600);
  } };
}
// O guia das telas focadas: retrato (celular) ou corpo inteiro (computador) com o balão. dizer(texto) troca a fala.
export function guia(limpar, rico) {
  const vivo = catViva('no-palco'), balao = h('div', { class: 'balao', role: 'status' });
  const ret = h('span', { class: 'guia-ret', 'aria-hidden': 'true' }, ['', '-feliz', '-preocupa'].map(s => img(`retrato-cat${s}`, 240, 240, { class: `gr${s || '-normal'}` })));
  const el = h('div', { class: 'guia' }, h('div', { class: 'guia-fala' }, ret, balao), vivo.el);
  return { el, balao, dizer(txt) { limpar(balao).append(rico(txt)); }, reagir(x) { vivo.reagir(x); el.dataset.humor = x || ''; } };
}
export { bicho, nomeQuem };
