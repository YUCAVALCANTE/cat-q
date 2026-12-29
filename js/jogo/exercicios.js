// Cat.q: os tipos de exercício. Cada um monta a sua área e sabe conferir a própria resposta.
//   escolha     uma opção certa entre três ou quatro (rádio nativo, com o porquê de cada opção)
//   multipla    marcar todas as opções que valem (caixas de marcar)
//   classificar pôr cada item num grupo (um grupo de rádios por item)
//   ordenar     pôr em ordem com Subir e Descer (etapas de um processo)
//   numero      calcular um valor
//   manchete    reescrever uma notícia por partes, com a fonte ao lado
//   circuito, bancada, cacar e codigo têm arquivo próprio
// Contextos (antes das opções): código, saída, tabela e nota.
import { t, tx, L } from './i18n.js';
import { h, rico, numeroBR } from './ui.js';
import { cacar, codigo, quadroSaida, quadroCodigo } from './quadros.js';
import { circuito } from './circuito.js';
import { bancada } from './bancada.js';

// nome do grupo em caixa baixa e sem parêntese: “Projeto (temporário, resultado único)” vira “Projeto: temporário, resultado único”
const nomeGrupo = c => tx(c.nome).replace(/^(.+?)\s*\((.+)\)\s*$/, '$1: $2');
const curtoGrupo = c => tx(c.nome).replace(/\s*[(:].*$/, '');

let serie = 0;
const novoId = p => `${p}-${++serie}`;

// ---------- contextos ----------
export function contexto(c) {
  if (c.tipo === 'codigo') return quadroCodigo(c);
  if (c.tipo === 'saida') return quadroSaida(c.texto, c.titulo);
  if (c.tipo === 'tabela') return tabela(c.colunas, c.linhas, c.legenda);
  if (c.tipo === 'nota') return h('div', { class: 'nota-papel' }, c.titulo ? h('p', { class: 'nota-tit' }, tx(c.titulo)) : null, rico(c.texto));
  return null;
}

function tabela(colunas, linhas, legenda, marcar) {
  return h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': tx(legenda) || L('Tabela', 'Table') },
    h('table', { class: 'tab-papel' },
      legenda ? h('caption', {}, tx(legenda)) : null,
      h('thead', {}, h('tr', {}, colunas.map(c => h('th', { scope: 'col' }, tx(c))))),
      h('tbody', {}, linhas.map((l, i) => {
        const tr = h('tr', {}, l.map(v => v === '' || v == null
          ? h('td', { class: 'vazio' }, h('span', { 'aria-hidden': 'true' }, '—'), h('span', { class: 'visualmente-oculto' }, L('vazio', 'empty')))
          : h('td', { class: typeof v === 'number' ? 'num' : null }, typeof v === 'number' ? numeroBR(v) : tx(v))));
        if (marcar) marcar(tr, i);
        return tr;
      }))));
}

// ---------- fichas (rádio e caixa) ----------
function fichas(tipo, opcoes, nome, rotulo) {
  const lista = h('div', { class: 'fichas', role: tipo === 'radio' ? 'radiogroup' : 'group', 'aria-label': rotulo });
  const inputs = opcoes.map((o, i) => {
    const id = novoId('op');
    const inp = h('input', { type: tipo, id, name: nome, value: String(i), class: 'visualmente-oculto' });
    lista.append(h('label', { class: `ficha ficha-${tipo}`, for: id }, inp, h('span', { class: 'l', 'aria-hidden': 'true' }, 'ABCDEFG'[i]), rico(o.texto, 'span', { class: 'ft' }), h('span', { class: 'marc', 'aria-hidden': 'true' })));
    return inp;
  });
  // a marcação só vira certa (sálvia, ✓) ou errada (terracota, ✕) depois de verificar; mexeu de novo, volta a ser só marcada
  lista.addEventListener('change', () => limparVeredito(lista));
  return { lista, inputs };
}
const fichaDe = inp => inp.closest('.ficha');
function limparVeredito(lista) { lista.querySelectorAll('.ficha').forEach(f => f.classList.remove('certa', 'errada')); }

// ---------- tipos ----------
const TIPOS = {
  escolha(ex) {
    const { lista, inputs } = fichas('radio', ex.opcoes, novoId('esc'), tx(ex.enunciado).replace(/`|\*/g, ''));
    return {
      el: lista, focar: () => inputs[0],
      conferir() {
        const i = inputs.findIndex(x => x.checked);
        if (i < 0) return { vazio: t('escolhaUma') };
        const o = ex.opcoes[i];
        limparVeredito(lista); fichaDe(inputs[i]).classList.add(o.certa ? 'certa' : 'errada');
        return { ok: !!o.certa, porque: o.porque, detalhe: `opcao ${'ABCDEFG'[i]}` };
      },
      travar() { inputs.forEach(x => { x.disabled = true; }); },
    };
  },
  multipla(ex) {
    const { lista, inputs } = fichas('checkbox', ex.opcoes, novoId('mul'), tx(ex.enunciado).replace(/`|\*/g, ''));
    return {
      el: h('div', {}, h('p', { class: 'instrucao' }, L('Marque todas as que valem.', 'Mark every one that applies.')), lista), focar: () => inputs[0],
      conferir() {
        const marc = inputs.map(x => x.checked);
        if (!marc.some(Boolean)) return { vazio: t('escolhaAlgo') };
        const faltam = ex.opcoes.filter((o, i) => o.certa && !marc[i]).length;
        const sobram = ex.opcoes.filter((o, i) => !o.certa && marc[i]).length;
        limparVeredito(lista);
        if (!faltam && !sobram) { inputs.forEach(x => { if (x.checked) fichaDe(x).classList.add('certa'); }); return { ok: true }; }
        inputs.forEach((x, i) => { if (x.checked && !ex.opcoes[i].certa) fichaDe(x).classList.add('errada'); });
        const msg = [faltam ? L(`Falta marcar ${faltam}.`, `${faltam} still unmarked.`) : '', sobram ? L(`${sobram} marcada${sobram > 1 ? 's' : ''} não vale${sobram > 1 ? 'm' : ''}.`, `${sobram} marked one${sobram > 1 ? 's don\'t' : ' doesn\'t'} apply.`) : ''].join(' ').trim();
        return { ok: false, quase: faltam + sobram === 1, msg, detalhe: `faltam ${faltam} sobram ${sobram}` };
      },
      travar() { inputs.forEach(x => { x.disabled = true; }); },
    };
  },
  classificar(ex) {
    const grupos = ex.itens.map((it, i) => {
      const nome = novoId('cl');
      const radios = ex.categorias.map(c => {
        const id = novoId('cat');
        const r = h('input', { type: 'radio', name: nome, id, value: c.id, class: 'visualmente-oculto' });
        return { r, lab: h('label', { class: 'gaveta-op', for: id }, r, h('span', {}, nomeGrupo(c))) };
      });
      const fs = h('fieldset', { class: `item-cl${/^[“"]/.test(tx(it.texto)) ? ' recorte' : ''}` }, h('legend', {}, rico(it.texto, 'span')), h('div', { class: 'gavetas-op' }, radios.map(x => x.lab)));
      return { fs, radios, it };
    });
    return {
      el: h('div', { class: 'classificar' }, grupos.map(g => g.fs)), focar: () => grupos[0].radios[0].r,
      conferir() {
        const esc = grupos.map(g => g.radios.find(x => x.r.checked)?.r.value);
        if (esc.some(v => !v)) return { vazio: t('classifiqueTodos') };
        const erradas = grupos.filter((g, i) => esc[i] !== g.it.cat);
        // o item errado não fica só na cor: ganha o ✕ e o aviso escrito, e o retorno repete quais são
        grupos.forEach((g, i) => {
          const err = esc[i] !== g.it.cat;
          g.fs.classList.toggle('errado', err);
          g.fs.querySelector('.cl-aviso')?.remove();
          if (err) { const c = ex.categorias.find(k => k.id === esc[i]); g.fs.querySelector('legend').append(h('span', { class: 'cl-aviso' }, h('span', { 'aria-hidden': 'true' }, '✕ '), c ? L(`não é ${curtoGrupo(c).toLowerCase()}`, `not ${curtoGrupo(c).toLowerCase()}`) : L('classificação errada', 'wrong group'))); }
        });
        if (!erradas.length) return { ok: true };
        const nomes = erradas.map(g => `“${tx(g.it.texto).replace(/\*/g, '')}”`).join(erradas.length > 2 ? '; ' : L(' e ', ' and '));
        return { ok: false, quase: erradas.length === 1, msg: L(`${erradas.length > 1 ? `${erradas.length} itens estão com a classificação errada` : 'Um item está com a classificação errada'} (marcado${erradas.length > 1 ? 's' : ''} com ✕): ${nomes}.`, `${erradas.length > 1 ? `${erradas.length} items are` : 'One item is'} in the wrong group (marked with ✕): ${nomes}.`), detalhe: `erradas ${erradas.length}` };
      },
      travar() { grupos.forEach(g => { g.fs.classList.remove('errado'); g.fs.querySelector('.cl-aviso')?.remove(); g.radios.forEach(x => { x.r.disabled = true; }); }); },
    };
  },
  ordenar(ex) {
    // embaralha de um jeito fixo (sempre o mesmo para a mesma missão) e nunca deixa já na ordem certa
    const n = ex.itens.length;
    let semente = JSON.stringify(ex.itens).length + n * 7919;
    const sorte = () => { semente = (semente * 1103515245 + 12345) % 2147483648; return semente / 2147483648; };
    const ordem = ex.itens.map((_, i) => i);
    for (let i = n - 1; i > 0; i--) { const j = Math.floor(sorte() * (i + 1)); [ordem[i], ordem[j]] = [ordem[j], ordem[i]]; }
    if (ordem.every((x, i) => x === i)) ordem.reverse();
    const lista = h('ol', { class: 'ordenar' });
    let travado = false;
    const pintar = (foco) => {
      lista.replaceChildren(...ordem.map((idx, pos) => {
        const cima = h('button', { type: 'button', class: 'ord-btn', disabled: pos === 0 || travado, 'aria-label': `${t('ordemCima')}: ${tx(ex.itens[idx]).replace(/[`*]/g, '')}`, onclick: () => mover(pos, -1) }, h('span', { 'aria-hidden': 'true' }, '▲'));
        const baixo = h('button', { type: 'button', class: 'ord-btn', disabled: pos === n - 1 || travado, 'aria-label': `${t('ordemBaixo')}: ${tx(ex.itens[idx]).replace(/[`*]/g, '')}`, onclick: () => mover(pos, 1) }, h('span', { 'aria-hidden': 'true' }, '▼'));
        return h('li', { class: 'ord-item' }, h('span', { class: 'ord-n', 'aria-hidden': 'true' }, String(pos + 1)), rico(ex.itens[idx], 'span', { class: 'ft' }), h('span', { class: 'ord-acoes' }, cima, baixo));
      }));
      if (foco) {
        const [pos, dir] = foco;
        const alvo = lista.children[pos]?.querySelectorAll('button')[dir < 0 ? 0 : 1];
        (alvo && !alvo.disabled ? alvo : lista.children[pos]?.querySelector('button:not([disabled])'))?.focus();
      }
    };
    const mover = (pos, d) => {
      const novo = pos + d;
      [ordem[pos], ordem[novo]] = [ordem[novo], ordem[pos]];
      pintar([novo, d]);
      const vivo = document.getElementById('anuncio');
      if (vivo) vivo.textContent = `${tx(ex.itens[ordem[novo]])}: ${t('posicao', { a: novo + 1, b: n })}`;
    };
    pintar();
    return {
      el: h('div', {}, h('p', { class: 'instrucao' }, L('Use Subir e Descer até a ordem fazer sentido.', 'Use Up and Down until the order makes sense.')), lista),
      focar: () => lista.querySelector('button:not([disabled])'),
      conferir() {
        const fora = ordem.filter((x, i) => x !== i).length;
        if (!fora) return { ok: true };
        return { ok: false, quase: fora === 2, msg: L(`${fora} etapas fora do lugar.`, `${fora} steps out of place.`), detalhe: `fora ${fora}` };
      },
      travar() { travado = true; pintar(); },
    };
  },
  cacar, codigo, circuito, bancada,
  // a notícia é montada parte por parte; a manchete em cima muda junto, como uma prova de jornal
  manchete(ex) {
    const partes = ex.campos.map(c => ({ c, nome: novoId('mn') })), prova = h('p', { class: 'mn-texto' });
    const blocos = partes.map(p => { p.inputs = p.c.opcoes.map((o, i) => h('input', { type: 'radio', name: p.nome, id: `${p.nome}-${i}`, value: String(i), class: 'visualmente-oculto', onchange: () => { p.fs.classList.remove('certa', 'errada'); p.aviso.textContent = ''; pintar(); } }));
      p.aviso = h('p', { class: 'mn-aviso' }); p.fs = h('fieldset', { class: 'mn-parte' }, h('legend', {}, tx(p.c.nome)), p.c.opcoes.map((o, i) => h('label', { class: 'mn-op', for: `${p.nome}-${i}` }, p.inputs[i], rico(o.texto, 'span'))), p.aviso); return p.fs; });
    const marcada = p => p.inputs.findIndex(x => x.checked);
    const pintar = () => prova.replaceChildren(...partes.flatMap(p => { const i = marcada(p); return [i < 0 ? h('span', { class: 'mn-falta' }, `[${tx(p.c.nome).toLowerCase()}]`) : rico(p.c.opcoes[i].texto, 'span')]; }).flatMap((x, i) => i && !/^[;,.]/.test(x.textContent) ? [' ', x] : [x]));
    pintar();
    return {
      el: h('div', { class: 'manchete' }, h('div', { class: 'mn-jornal' }, h('p', { class: 'mn-cab' }, L('Diário da Parede', 'The Daily Wall')), prova), blocos), focar: () => partes[0].inputs[0],
      conferir() {
        if (partes.some(p => marcada(p) < 0)) return { vazio: L('Escolha uma versão para cada parte.', 'Pick a version for each part.') };
        const ruins = partes.filter(p => !p.c.opcoes[marcada(p)].certa);
        partes.forEach(p => { const o = p.c.opcoes[marcada(p)]; p.fs.classList.toggle('errada', !o.certa); p.fs.classList.toggle('certa', !!o.certa); p.aviso.replaceChildren(h('b', {}, o.certa ? '✓ ' : '✕ '), rico(o.porque, 'span')); });
        return ruins.length ? { ok: false, quase: ruins.length === 1, msg: L(`${ruins.length === 1 ? 'Uma parte diz' : `${ruins.length} partes dizem`} mais do que a fonte sustenta (com ✕).`, `${ruins.length === 1 ? 'One part says' : `${ruins.length} parts say`} more than the source supports (with ✕).`), detalhe: `partes ${ruins.length}` } : { ok: true };
      },
      travar() { partes.forEach(p => p.inputs.forEach(x => { x.disabled = true; })); },
    };
  },
  numero(ex) {
    const id = novoId('num');
    const inp = h('input', { id, type: 'text', inputmode: 'decimal', autocomplete: 'off', class: 'num-campo', placeholder: L('digite um número', 'type a number') });
    return {
      el: h('p', { class: 'num-linha' }, h('label', { for: id }, tx(ex.rotulo) || L('Sua resposta', 'Your answer')), h('span', { class: 'num-caixa' }, inp, ex.unidade ? h('span', { class: 'num-un' }, tx(ex.unidade)) : null)),
      focar: () => inp,
      conferir() {
        let bruto = inp.value.replace(/\s/g, '').replace('%', '');
        if (/^-?\d{1,3}([.,]\d{3})+$/.test(bruto) && Math.abs(ex.resposta) >= 1000) bruto = bruto.replace(/[.,]/g, ''); // 25.088 ou 25,088 = vinte e cinco mil
        const v = parseFloat(bruto.replace(',', '.'));
        if (!isFinite(v)) return { vazio: t('digiteNumero') };
        const ok = Math.abs(v - ex.resposta) <= (ex.tolerancia ?? 0.05) + 1e-9;
        if (ok) return { ok: true };
        return { ok: false, porque: ex.dicaErro, detalhe: 'numero' };
      },
      travar() { inp.disabled = true; },
    };
  },
};

export function montarExercicio(ex) {
  const tipo = TIPOS[ex.tipo];
  if (!tipo) throw new Error(`tipo de exercício desconhecido: ${ex.tipo}`);
  return tipo(ex);
}

function limpar(el, ...k) { el.replaceChildren(...k.flat(Infinity).filter(x => x != null && x !== '').map(x => (x instanceof Node ? x : document.createTextNode(String(x))))); }
