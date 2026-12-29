// Cat.q: projeto final, "Noite aberta no observatório". Passos sem dica: circuitos, bancadas, Python e decisões, por um de dois caminhos (circuito ou carta).
// No fim, o parecer por dimensão da rubrica e a nota de entrega, para baixar.
// Aprovado, entra em missoes['projeto-final'] = { concluida, nota } (o banco confere no certificado).
import { t, tx, L } from './i18n.js';
import { h, rico, ricoBlocos, fala, anunciar, limpar, rodape, cena, img } from './ui.js';
import * as E from './estado.js';
import { abrirFoco } from './foco.js';
import { contexto, montarExercicio } from './exercicios.js';
import { guia } from './mascote.js';
import { som } from './sons.js';
import { ev } from './metricas.js';
import { totalFeitas, proximaMissao } from './progresso.js';
import { idsGanhas, novasDesde, avisoNovas } from './conquistas.js';

const DIM = () => ({ conceitos: L('Conceitos e previsões', 'Concepts and predictions'), plano: L('Experimento e plano', 'Experiment and plan'), limites: L('Limites, ruído e comparação clássica', 'Limits, noise and the classical comparison'), comunicacao: L('Conversa com o público', 'Talking to the public') });
const BANCADA = () => L('na mesa', 'hands-on');

export function telaProjeto(C, raiz) {
  const P = C.projeto; let K = P.caminhos[0], N = K.decisoes.length;
  if (totalFeitas(C) < C.ordem.length) { fechado(C, raiz); return; }
  const F = abrirFoco(raiz, { rotuloFechar: L('Fechar o projeto', 'Close the project') });
  const G = guia(limpar, rico), dizer = G.dizer; F.lado.append(G.el);
  const escolhas = [], antes = idsGanhas(C, E.estado());
  let i = -1;
  const foco = () => { F.corpo.querySelector('h1').focus({ preventScroll: true }); scrollTo({ top: 0 }); };
  function abertura() {
    F.progresso(0, { atual: 0, total: N });
    const passos = h('ol', { class: 'pf-passos' });
    const listar = () => limpar(passos).append(K.decisoes.map(d => h('li', {}, tx(d.tema), d.lab ? h('small', {}, BANCADA()) : null)));
    const escolher = h('fieldset', { class: 'pf-caminhos' }, h('legend', {}, L('Escolha o que o público vai ver', 'Choose what the public will see')), P.caminhos.map(k => { const inp = h('input', { type: 'radio', name: 'caminho', id: `pc-${k.id}`, value: k.id, class: 'visualmente-oculto', onchange: () => { K = k; N = k.decisoes.length; listar(); F.progresso(0, { atual: 0, total: N }); } }); if (k === K) inp.checked = true;
      return h('label', { class: 'pf-caminho', for: `pc-${k.id}` }, inp, img(k.arte, 320, 320), h('b', {}, tx(k.nome)), rico(k.desc, 'span')); }));
    listar();
    limpar(F.corpo).append(h('p', { class: 'kicker' }, t('projeto')), h('h1', { tabindex: '-1' }, tx(P.titulo)), fala('cat', rico(P.cenario)), escolher,
      h('section', { class: 'ideia' }, h('h2', {}, L('Como funciona', 'How it works')), ricoBlocos(P.como), passos));
    dizer(L('Hoje a bancada é sua. Eu fico na porta, recebendo o público.', 'Today the bench is yours. I\'ll be at the door, greeting the public.')); G.reagir('feliz');
    limpar(F.botoes).append(h('button', { type: 'button', class: 'btn tinta', onclick: () => { i = 0; passo(); } }, L('Começar o projeto', 'Start the project'))); foco();
  }
  function passo() {
    F.progresso(i / N, { atual: i + 1, total: N }); F.pedirConfirmacao(true); G.reagir(null);
    const d = K.decisoes[i], x = montarExercicio(d.lab || { tipo: 'escolha', enunciado: d.enunciado, opcoes: d.opcoes });
    const aviso = h('p', { class: 'retorno aviso', hidden: true, role: 'status' });
    limpar(F.corpo).append(h('p', { class: 'kicker' }, `${t('projeto')} · ${tx(d.tema)}`), rico(d.enunciado, 'h1', { tabindex: '-1' }), (d.contexto || []).map(contexto), x.el, aviso);
    dizer(d.lab ? L('Aqui não tem dica. Registre quando achar que está pronto.', 'No hints here. Record it when you think it\'s ready.') : L('Pense em quem nunca ouviu falar de qubit.', 'Think of someone who has never heard of qubits.'));
    limpar(F.botoes).append(d.lab ? x.recomecar : null, h('button', { type: 'button', class: 'btn tinta', onclick: async e => {
      const bt = e.currentTarget; bt.disabled = true; const r = await x.conferir(); bt.disabled = false; if (!x.el.isConnected) return;
      if (r.vazio) { aviso.hidden = false; aviso.textContent = r.vazio; anunciar(r.vazio); return; }
      escolhas[i] = d.lab ? { ok: !!r.ok } : [...F.corpo.querySelectorAll('input[type=radio]')].findIndex(y => y.checked);
      i++; i < N ? passo() : parecer();
    } }, L('Registrar', 'Record'))); foco();
  }
  function parecer() {
    F.progresso(1, { atual: N, total: N, fim: true, concluido: L('Noite pronta', 'Night ready') }); F.pedirConfirmacao(false);
    const max = d => d.pontos || Math.max(...d.opcoes.map(o => o.pontos)), pts = (d, k) => (d.lab ? (escolhas[k].ok ? d.pontos : 0) : d.opcoes[escolhas[k]].pontos);
    const nota = K.decisoes.reduce((s, d, k) => s + pts(d, k), 0), essenciais = K.decisoes.every((d, k) => !d.essencial || pts(d, k) === max(d)), ok = nota >= P.minimo && essenciais;
    ev('resposta', { licao: 'projeto-final', acertou: ok, detalhe: `nota ${nota}` });
    if (ok) { const m = E.missao('projeto-final'); m.nota = Math.max(m.nota || 0, nota); E.concluirMissao('projeto-final'); E.registrarAtividade(); E.salvar(); som.fim(); }
    G.reagir(ok ? 'feliz' : 'preocupa');
    const novas = novasDesde(C, E.estado(), antes), D = DIM();
    limpar(F.corpo).append(h('p', { class: 'kicker' }, t('projeto')), h('h1', { tabindex: '-1' }, ok ? L('O observatório está aberto!', 'The observatory is open!') : L('Quase: o plano volta para a mesa', 'Almost: the plan goes back to the table')),
      h('p', { class: 'fim-xp' }, L(`Nota: ${nota} de 100 (mínimo ${P.minimo})`, `Score: ${nota} out of 100 (minimum ${P.minimo})`)),
      essenciais ? null : h('p', { class: 'retorno aviso' }, L('Um dos passos essenciais ficou com problema. Eles não se compensam com outros acertos: quem sai daqui repete o que ouviu.', 'One of the essential steps has a problem. Other right answers don\'t offset it: visitors will repeat what they heard here.')), avisoNovas(novas),
      h('ul', { class: 'rubrica' }, Object.keys(D).map(dim => { const ds = K.decisoes.map((d, k) => [d, k]).filter(([d]) => d.dimensao === dim); return h('li', {}, h('span', {}, D[dim]), h('b', {}, `${ds.reduce((s, [d, k]) => s + pts(d, k), 0)}/${ds.reduce((s, [d]) => s + max(d), 0)}`)); })),
      ok ? h('section', { class: 'nota-final' }, h('p', { class: 'q-tit' }, L('O folheto da noite', 'The open night leaflet')), h('pre', { tabindex: '0', role: 'region', 'aria-label': L('Folheto da noite', 'Open night leaflet') }, tx(K.entrega))) : null,
      h('ol', { class: 'parecer' }, K.decisoes.map((d, k) => { const p = pts(d, k), m = max(d); return h('li', { class: p === m ? 'cheio' : 'parcial' }, h('p', { class: 'par-tit' }, h('b', {}, tx(d.tema)), h('span', {}, `${p === m ? '✓ ' : ''}${p}/${m}`)), rico(d.lab ? (p === m ? d.porque_ok : d.porque_nao) : d.opcoes[escolhas[k]].porque)); })));
    dizer(ok ? L('Previu, mediu e disse o limite. A oficina livre continua aberta.', 'You predicted, measured and stated the limit. The open workshop stays open.') : L('Leia o parecer de cada passo e tente de novo. Vale a melhor nota.', 'Read the verdict on each step and try again. Your best score counts.'));
    limpar(F.botoes).append(h('button', { type: 'button', class: 'btn vazado', onclick: () => { escolhas.length = 0; abertura(); } }, L('Refazer', 'Redo')), ok ? h('a', { class: 'btn vazado', href: '#/oficina' }, t('oficina')) : null, ok ? h('a', { class: 'btn tinta', href: '#/certificado' }, t('certificado')) : null);
    foco(); anunciar(F.corpo.querySelector('h1').textContent);
  }
  abertura();
}

function fechado(C, raiz) {
  const P = C.projeto, falta = C.ordem.length - totalFeitas(C), prox = proximaMissao(C);
  limpar(raiz).append(h('div', { class: 'pagina' }, h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')), h('section', { class: 'papel' }, h('div', { class: 'cena-topo' }, cena(12, 'traco')), h('p', { class: 'kicker' }, t('projeto')), h('h1', { tabindex: '-1' }, tx(P.titulo)),
    h('p', { class: 'lead' }, L(`Abre quando as ${C.ordem.length} missões estiverem prontas. ${falta === 1 ? 'Falta 1' : `Faltam ${falta}`}.`, `Opens when all ${C.ordem.length} missions are done. ${falta} to go.`)), fala('cat', rico(P.cenario)),
    h('ul', { class: 'pf-dois' }, P.caminhos.map(k => h('li', {}, h('b', {}, tx(k.nome)), ' ', rico(k.desc, 'span')))),
    prox ? h('p', { class: 'acoes' }, h('a', { class: 'btn tinta', href: `#/missao/${prox}` }, L('Ir para a próxima missão', 'Go to the next mission'))) : null), rodape()));
  raiz.querySelector('h1').focus();
}
