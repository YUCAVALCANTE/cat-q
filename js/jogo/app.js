// Cat.q: abertura do jogo, rotas e telas (a planta do Observatório Listrado com uma sala por mundo, caderno, selos).
// Rotas: #/  #/mundo/N  #/missao/ID  #/revisao  #/diagnostico[/N]  #/projeto  #/diario  #/conquistas  #/certificado  #/oficina  #/gata  #/fontes
import { aindaFechada } from './cuidados.js';
import { t, tx, L, getLang, setLang, idiomaInicial, nomeMundo } from './i18n.js';
import { h, rico, fala, anunciar, limpar, rodape, cena, bicho, img, definirListras, cliqueSeparado } from './ui.js';
import * as E from './estado.js';
import { catViva } from './mascote.js';
import { icone } from './icones.js';
import { ligarSons, vozLigada, vozDoBicho } from './sons.js';
import { andarNoMapa } from './caminho.js';
import { telaMissao } from './missao.js';
import { telaRevisao, itensDevidos } from './revisao.js';
import { telaDiagnostico } from './diagnostico.js';
import { telaProjeto } from './projeto.js';
import { telaCertificado } from './certificado.js';
import { telaGata, telaFontes } from './paginas.js';
import { telaOficina } from './oficina.js';
import { calcularConquistas, selo } from './conquistas.js';
import { fecharFoco } from './foco.js';
import { situacao, mundoLiberado, feitasNoMundo, proximaMissao, totalFeitas, dominio } from './progresso.js';
import { iniciarMetricas } from './metricas.js';
import { iniciarConta, botaoConta, usuario, telaDeConsulta } from './conta.js';

const raiz = document.getElementById('app');
const topo = document.getElementById('topo');
let C = null;

// clicar no bicho, em qualquer tela: ele dá um pulinho e fala
document.addEventListener('click', e => {
  const b = e.target.closest?.('.cat-viva');
  if (!b) return;
  if (!document.documentElement.classList.contains('sem-movimento')) b.animate?.([{ transform: 'translateY(0)' }, { transform: 'translateY(-7%)' }, { transform: 'translateY(0)' }], { duration: 420, easing: 'ease-out', composite: 'add' });
  vozDoBicho();
});

const viajante = () => h('span', { class: 'marco-anda', 'aria-hidden': 'true' }, img('cat', 640, 640)); // quem anda pelo mapa até o mundo da vez
// ---------- ajustes visuais ----------
function aplicarAjustes() {
  const a = E.estado().ajustes;
  ligarSons(a.sons !== false, a.somBicho ?? a.sons !== false); // quem já jogava sem som continua sem som
  document.documentElement.classList.toggle('texto-maior', !!a.textoMaior);
  document.documentElement.classList.toggle('contraste', !!a.contraste);
  definirListras(a.listras !== false);
  const reduz = a.animacoes === false || (a.animacoes == null && matchMedia('(prefers-reduced-motion: reduce)').matches);
  document.documentElement.classList.toggle('sem-movimento', reduz);
}

function abrirAjustes() {
  const voltar = document.activeElement;
  const a = E.estado().ajustes;
  const fechar = () => { dlg.close(); dlg.remove(); voltar?.focus?.(); };
  const alternar = (chave, rot, desc) => {
    const id = `aj-${chave}`;
    const c = h('input', { type: 'checkbox', id, role: 'switch', onchange: () => { if (chave === 'sons') E.ajustar('somBicho', vozLigada()); E.ajustar(chave, c.checked); aplicarAjustes(); if (chave === 'somBicho') vozDoBicho(); } });
    c.checked = chave === 'animacoes' ? !document.documentElement.classList.contains('sem-movimento') : chave === 'somBicho' ? vozLigada() : a[chave] !== false && !!a[chave];
    return h('div', { class: 'aj-linha' }, h('label', { for: id }, rot), c, desc ? h('p', { class: 'small' }, desc) : null);
  };
  let confirmar = false; const separado = cliqueSeparado();
  const apagar = h('button', { type: 'button', class: 'btn vazado perigo', onclick: e => {
    if (!separado(e)) return;
    if (!confirmar) { confirmar = true; apagar.textContent = t('apagarQ'); return; }
    E.limparProgresso(usuario()?.id); anunciar(t('apagado')); fechar(); rota();
  } }, usuario() ? L('Apagar meu progresso neste aparelho e na conta', 'Delete my progress on this device and in the account') : t('apagar'));
  const dlg = h('dialog', { class: 'ajustes', 'aria-labelledby': 'aj-t' },
    h('div', { class: 'aj-cab' }, h('h2', { id: 'aj-t' }, t('ajustes')), h('button', { type: 'button', class: 'botao-icone', 'aria-label': t('fechar'), onclick: fechar }, '✕')),
    h('div', { class: 'aj-linha' }, h('span', { id: 'aj-idioma' }, t('idioma')),
      h('div', { class: 'seg', role: 'group', 'aria-labelledby': 'aj-idioma' }, ['pt', 'en'].map(l => h('button', { type: 'button', 'aria-pressed': String(getLang() === l), onclick: () => { trocarIdioma(l); fechar(); } }, l === 'pt' ? 'Português' : 'English')))),
    alternar('textoMaior', t('textoMaior')), alternar('contraste', t('contraste')), alternar('animacoes', t('animacoes')), alternar('sons', L('Sons do jogo', 'Game sounds')), alternar('somBicho', L('Som do bicho', 'Animal sounds')), alternar('listras', t('listras'), t('listrasTx')),
    alternar('metricas', t('metricas'), t('metricasTx')), h('hr'), apagar);
  dlg.addEventListener('cancel', e => { e.preventDefault(); fechar(); });
  document.body.append(dlg);
  dlg.showModal();
}

function trocarIdioma(l) {
  setLang(l, true);
  document.title = t('titulo');
  const u = new URL(location.href); u.searchParams.delete('lang'); history.replaceState(null, '', u);
  rota();
}

// ---------- topo ----------
function montarTopo() {
  limpar(topo).append(h('div', { class: 'topo-in' },
    h('a', { class: 'voltar-cf', href: '/code-fauna/', 'aria-label': t('voltarCf') }, h('span', { 'aria-hidden': 'true' }, '‹'), h('span', { class: 'vt', 'aria-hidden': 'true' }, ' Code Fauna')),
    h('a', { class: 'marca', href: '#/' }, 'Cat.q'),
    h('nav', { class: 'topo-acoes', 'aria-label': L('Atalhos', 'Shortcuts') },
      h('div', { class: 'lang', role: 'group', 'aria-label': L('Idioma', 'Language') }, ['pt', 'en'].map(l => h('button', { type: 'button', lang: l, 'aria-pressed': String(getLang() === l), 'aria-label': l === 'pt' ? 'PT, Português' : 'EN, English', onclick: () => { if (getLang() !== l) trocarIdioma(l); } }, l.toUpperCase()))),
      h('button', { type: 'button', class: 'chave-listras', 'aria-pressed': String(E.estado().ajustes.listras !== false), 'aria-label': t('listras'), title: t('listras'), onclick: e => { const v = E.estado().ajustes.listras === false; E.ajustar('listras', v); definirListras(v); e.currentTarget.setAttribute('aria-pressed', String(v)); anunciar(v ? L('Listras largas e paradas', 'Wide, still stripes') : L('Sem listras', 'No stripes')); } }, h('span', { class: 'cl-ic', 'aria-hidden': 'true' })),
      h('button', { type: 'button', class: 'botao-icone', 'aria-label': t('ajustes'), onclick: abrirAjustes }, icone('engrenagem')),
      botaoConta())));
}

// ---------- início: a Cat na colina, e a planta do observatório com quatro alas de três salas ----------
function telaInicio() {
  const st = E.estado(), prox = proximaMissao(C), novo = !Object.keys(st.missoes).length, vivo = catViva('na-colina');
  setTimeout(() => vivo.reagir(novo ? null : 'feliz'), 500);
  const destino = prox ? [`#/missao/${prox}`, novo ? t('comecar') : t('continuar')] : st.missoes[C.projeto.id]?.concluida ? ['#/certificado', t('certificado')] : ['#/projeto', t('projeto')];
  const entrada = h('section', { class: 'entrada', 'aria-labelledby': 'titulo' }, img('cena', 1500, 760, { class: 'entrada-fundo', fetchpriority: 'high' }), h('div', { class: 'entrada-in' },
    h('div', { class: 'entrada-tx' },
      h('h1', { id: 'titulo', tabindex: '-1' }, img('logo', 860, 290, { alt: 'Cat.q', fetchpriority: 'high' })),
      h('p', { class: 'slogan' }, t('slogan')), h('p', { class: 'lead' }, t('lead')),
      prox && !novo ? h('p', { class: 'proxima' }, t('proximaMissao'), ' ', h('b', {}, tx(C.missoes[prox].titulo))) : null,
      h('p', { class: 'acoes' }, h('a', { class: 'btn tinta grande', href: destino[0] }, destino[1])),
      novo ? h('p', { class: 'small' }, t('primeiraVez'), ' ', h('a', { href: '#/diagnostico' }, t('jaSei')), '. ', t('avisoListras')) : null), vivo.el));
  limpar(raiz).append(h('div', { class: 'inicio' }, entrada, planta(), totalFeitas(C) ? placar() : null, prateleira(), rodape()));
  const vez = proximaMissao(C);
  andarNoMapa(raiz.querySelector('.marco-anda'), [...raiz.querySelectorAll('[data-mundo]')].map(el => ({ id: el.dataset.mundo, el })), String(vez ? C.missoes[vez].mundo : ''), { olha: 0 });
}

function planta() {
  const prox = proximaMissao(C), tudo = totalFeitas(C) >= C.ordem.length, comecou = Object.keys(E.estado().missoes).length;
  const ala = k => h('li', { class: 'ala', 'data-ato': k }, h('h3', { class: 'ala-nome' }, h('span', {}, `${t('ato', { n: k })} · ${tx(C.atos[k - 1].nome)}`), h('small', {}, tx(C.atos[k - 1].frase))),
    h('div', { class: 'salas-in' }, (k === 1 ? ['anda', 'c2', 'desce'] : ['sobe', 'c1', 'anda', 'c2', 'desce']).map(x => h('span', { class: `tapete t-${x}`, 'aria-hidden': 'true' })), h('ol', { class: 'salas' }, C.mundos.filter(m => m.ato === k).map(m => {
      const lib = mundoLiberado(C, m), f = feitasNoMundo(m), n = m.missoes.length, nn = String(m.numero).padStart(2, '0'), aqui = prox && m.missoes.includes(prox);
      const estado = f === n ? 'pronto' : lib ? 'traco' : 'tracejado';
      const corpo = [cena(m.numero, aqui ? 'pronto' : estado), aqui ? h('span', { class: 'sala-aqui' }, img('retrato-cat', 240, 240), comecou ? L('você está aqui', 'you are here') : L('comece aqui', 'start here')) : null,
        h('span', { class: 'sala-nome' }, h('b', {}, `${nn}. ${nomeMundo(m.numero)}`), h('span', { class: 'sala-tema' }, tx(m.tema)),
          h('span', { class: 'sala-listras', 'aria-hidden': 'true' }, m.missoes.map((_, i) => h('i', { class: i < f ? 'feita' : '' }))), h('span', { class: 'visualmente-oculto' }, `. ${lib ? t('missoesDe', { a: f, b: n }) : t('travado', { n: String(m.numero - 1).padStart(2, '0') })}`))];
      return h('li', { class: `sala ${lib ? estado : 'fechado'}`, 'data-mundo': m.numero }, lib ? h('a', { href: `#/mundo/${m.numero}` }, corpo) : h('div', { class: 'sala-in' }, corpo), aqui ? viajante() : null);
    }))));
  return h('section', { class: 'mapa', 'aria-labelledby': 'mapa-t' }, h('div', { class: 'mapa-tit' }, h('h2', { id: 'mapa-t' }, t('estante')), h('p', {}, t('estanteTx'))),
    h('div', { class: 'planta' }, h('ol', { class: 'alas' }, C.atos.map((_, i) => ala(i + 1))),
      h('a', { class: `cupula${tudo ? ' aberta' : ''}`, href: '#/projeto' }, ['desce', 'c1', 'anda'].map(x => h('span', { class: `tapete t-${x}`, 'aria-hidden': 'true' })), img('eco', 220, 220), h('span', {}, h('span', { class: 'cup-rot' }, t('projeto'), h('span', { class: 'visualmente-oculto' }, ': ')), h('b', {}, tx(C.projeto.titulo)), h('span', {}, E.estado().missoes[C.projeto.id]?.concluida ? t('concluida') : tudo ? t('comecarMissao') : L(`Abre com as ${C.ordem.length} missões prontas`, `Opens with all ${C.ordem.length} missions done`))))));
}

function placar() {
  const st = E.estado(), nv = E.nivel(), meta = st.meta?.porSemana || 0, frac = nv.prox ? Math.min(1, ((st.xp || 0) - nv.atual) / (nv.prox - nv.atual)) : 1, barra = h('i');
  barra.style.width = `${Math.max(3, frac * 100).toFixed(0)}%`;
  return h('section', { class: 'placar', 'aria-label': L('Seu placar', 'Your score') }, h('dl', {}, h('div', {}, h('dt', {}, t('nivel')), h('dd', {}, `${nv.n} · ${t(`nivelNome${nv.n}`)}`)), h('div', {}, h('dt', {}, 'XP'), h('dd', {}, String(st.xp || 0))), h('div', {}, h('dt', {}, t('sequencia')), h('dd', {}, String(E.sequencia())))),
    h('div', { class: 'regua', role: 'img', 'aria-label': nv.prox ? L(`Faltam ${nv.prox - (st.xp || 0)} XP para o próximo nível`, `${nv.prox - (st.xp || 0)} XP to the next level`) : L('Nível máximo', 'Top level') }, barra), h('p', { class: 'small falta-xp', 'aria-hidden': 'true' }, nv.prox ? L(`Faltam ${nv.prox - (st.xp || 0)} XP para o próximo nível`, `${nv.prox - (st.xp || 0)} XP to the next level`) : L('Nível máximo', 'Top level')),
    h('div', { class: 'meta' }, h('span', { id: 'meta-rot' }, t('meta'), meta ? `: ${t('metaDias', { a: Math.min(E.diasNaSemana(), meta), b: meta })}` : ''), h('div', { class: 'seg', role: 'group', 'aria-labelledby': 'meta-rot' }, [2, 3, 5].map(n => h('button', { type: 'button', 'aria-pressed': String(meta === n), onclick: () => { E.definirMeta(meta === n ? 0 : n); rota(); } }, L(`${n} dias`, `${n} days`))))));
}

function prateleira() {
  const dev = itensDevidos(C).length, conq = calcularConquistas(C, E.estado());
  const item = (href, arte, rot, sub) => h('li', {}, h('a', { href }, img(arte, 320, 320, { loading: 'lazy' }), h('b', {}, rot), h('small', {}, sub)));
  return h('nav', { class: 'prateleira', 'aria-label': t('gavetas') }, h('ul', {},
    item('#/oficina', 'mesa/oficina', t('oficina'), t('oficinaTx')), item('#/revisao', 'mesa/revisao', t('revisao'), dev ? t('revisaoTx', { n: dev }) : t('revisaoNada')),
    item('#/diario', 'mesa/diario', t('diario'), t('diarioTx', { n: totalFeitas(C) })), item('#/conquistas', 'mesa/selos', t('conquistas'), t('conquistasTx', { a: conq.filter(c => c.ganha).length, b: conq.length })),
    item('#/diagnostico', 'mesa/ja-sei', t('jaSei'), t('jaSeiTx')), item('#/certificado', 'mesa/certificado', t('certificado'), t('certificadoTx', { a: totalFeitas(C), b: C.ordem.length }))));
}

// ---------- um mundo: a sala com as três missões ----------
function telaMundo(n) {
  const m = C.mundos[n - 1];
  if (!m || !mundoLiberado(C, m)) { if (m) aindaFechada(); location.replace('#/'); return; }
  const pronto = feitasNoMundo(m) === m.missoes.length;
  limpar(raiz).append(h('div', { class: 'pagina larga' }, h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')),
    h('article', { class: 'papel mundo', 'data-mundo': m.numero }, h('div', { class: 'mundo-topo' }, h('figure', { class: 'mundo-fig', 'aria-hidden': 'true' }, cena(m.numero), bicho(C.missoes[m.missoes[m.missoes.length - 1]].quem)),
      h('div', {}, h('p', { class: 'kicker' }, `${t('ato', { n: m.ato })} · ${tx(C.atos[m.ato - 1].nome)} · ${t('mundo', { n: String(m.numero).padStart(2, '0') })}`), h('h1', { tabindex: '-1' }, nomeMundo(m.numero)), h('p', { class: 'mundo-tema' }, tx(m.tema)), rico(m.missao, 'p', { class: 'lead' }))),
      h('ol', { class: 'sumario' }, m.missoes.map((id, i) => { const mi = C.missoes[id], sit = situacao(C, id), d = dominio(C, id), rot = t(sit === 'concluida' ? 'jogarDeNovo' : sit === 'emAndamento' ? 'retomar' : 'jogar');
        return h('li', { class: sit }, h('span', { class: 'cap-n', 'aria-hidden': 'true' }, String(i + 1)), h('div', { class: 'cap-tx' }, h('p', { class: 'cap-tit' }, tx(mi.titulo), mi.desafio ? h('span', { class: 'tag' }, t('desafioAto')) : null), h('p', { class: 'small' }, sit === 'travada' ? L('Abre depois da anterior', 'Opens after the previous one') : t(sit), d ? ` · ${t(`nivel${d}`)}` : '')),
          sit === 'travada' ? null : h('a', { class: `btn mini ${sit === 'concluida' ? 'vazado' : 'tinta'}`, href: `#/missao/${id}`, 'aria-label': `${rot}: ${tx(mi.titulo)}` }, rot)); })),
      h('section', { class: 'sabe' }, h('h2', {}, t('vaiSaber')), rico(m.sabe))), rodape()));
  raiz.querySelector('h1').focus();
}

// ---------- caderno: as regras das missões concluídas e as palavras de cada mundo ----------
function telaDiario() {
  const feita = id => E.estado().missoes[id]?.concluida, mundos = C.mundos.filter(m => m.missoes.some(feita));
  limpar(raiz).append(h('div', { class: 'pagina' }, h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')), h('article', { class: 'papel' }, h('h1', { tabindex: '-1' }, t('diario')),
    mundos.length ? mundos.map(m => h('section', { class: 'regra-mundo', 'data-ato': m.ato }, h('h2', {}, cena(m.numero, 'pronto', 'cena-mini'), `${String(m.numero).padStart(2, '0')} · ${nomeMundo(m.numero)}`), h('ul', {}, m.missoes.filter(feita).map(id => h('li', {}, h('b', {}, tx(C.missoes[id].titulo)), rico(C.missoes[id].regra), h('details', {}, h('summary', {}, t('termos')), h('dl', {}, C.missoes[id].termos.map(x => h('div', {}, h('dt', {}, tx(x.t)), h('dd', {}, rico(x.d, 'span')))))))))))
      : fala('cat', h('p', {}, L('O caderno ainda está em branco. Cada missão concluída deixa aqui uma regra.', 'The notebook is still blank. Each mission you complete leaves a rule here.')))), rodape()));
  raiz.querySelector('h1').focus();
}

function telaConquistas() {
  const lista = calcularConquistas(C, E.estado());
  limpar(raiz).append(h('div', { class: 'pagina larga' }, h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')), h('article', { class: 'papel' }, h('div', { class: 'cena-cat' }, h('div', {}, h('h1', { tabindex: '-1' }, t('conquistas')), h('p', { class: 'lead' }, L('Carimbos por coisas que o jogo viu você fazer. Não liberam nada: são só bons de ganhar.', 'Stamps for things the game saw you do. They unlock nothing: they\'re just nice to earn.')), h('p', { class: 'kicker' }, t('conquistasTx', { a: lista.filter(c => c.ganha).length, b: lista.length }))), h('div', { class: 'cc-bicho', 'aria-hidden': 'true' }, img('cat-feliz', 640, 640, { class: 'cc-fixa' }), img('selos/primeira', 200, 200, { class: 'cc-selo' }))),
    h('ul', { class: 'selos' }, lista.map(c => h('li', { class: c.ganha ? 'ganho' : 'falta' }, selo(c, c.ganha), h('b', {}, tx(c.nome)), h('small', {}, tx(c.desc)), h('small', { class: 'selo-prog' }, c.ganha ? L('Ganho', 'Earned') : `${c.a}/${c.b}`))))), rodape()));
  raiz.querySelector('h1').focus();
}

// ---------- roteador ----------
function rota() {
  if (!C) return;
  document.querySelectorAll('dialog[open]').forEach(d => { if (!d.classList.contains('ajustes')) return; });
  const [, tela, arg] = (location.hash || '#/').replace(/^#/, '').split('/');
  fecharFoco();
  const ato = tela === 'mundo' ? C.mundos[arg - 1]?.ato : tela === 'missao' ? C.mundos[(C.missoes[arg]?.mundo || 1) - 1].ato : tela === 'projeto' || tela === 'certificado' ? 4 : tela === 'oficina' ? 2 : tela === 'revisao' ? 3 : 1;
  document.body.dataset.ato = ato || 1;
  montarTopo();
  document.title = t('titulo');
  if (tela === 'missao') telaMissao(C, raiz, arg);
  else if (tela === 'mundo') telaMundo(+arg);
  else if (tela === 'revisao') telaRevisao(C, raiz);
  else if (tela === 'diagnostico') telaDiagnostico(C, raiz, arg ? +arg : null);
  else if (tela === 'projeto') telaProjeto(C, raiz);
  else if (tela === 'diario') telaDiario();
  else if (tela === 'conquistas') telaConquistas();
  else if (tela === 'oficina') telaOficina(raiz);
  else if (tela === 'gata') telaGata(raiz);
  else if (tela === 'fontes') telaFontes(raiz);
  else if (tela === 'certificado') { limpar(raiz); telaCertificado(C, raiz); raiz.querySelector('h1')?.focus(); }
  else { telaInicio(); if (rota.vezes++) raiz.querySelector('h1')?.focus(); else scrollTo(0, 0); }
}
rota.vezes = 0;

// baixa as missões; se a internet falhar, avisa e deixa tentar de novo sem perder nada
async function baixar() {
  while (!C) {
    try {
      const r = await fetch('conteudo/jogo.json?v=1');
      if (!r.ok) throw new Error(String(r.status));
      C = await r.json();
    } catch {
      montarTopo();
      await new Promise(ok => {
        limpar(raiz).append(h('div', { class: 'pagina' }, h('section', { class: 'papel erro-carga', role: 'alert' }, img('retrato-cat-preocupa', 240, 240), h('h1', { tabindex: '-1' }, t('erroCarregar')), h('p', {}, L('Seu progresso está guardado neste aparelho. Confira a conexão e tente de novo.', 'Your progress is saved on this device. Check your connection and try again.')),
          h('p', { class: 'acoes' }, h('button', { type: 'button', class: 'btn tinta', onclick: e => { e.currentTarget.disabled = true; ok(); } }, t('tentarDeNovo'))))));
        raiz.querySelector('button').focus();
      });
    }
  }
}

async function iniciar() {
  E.carregar();
  setLang(idiomaInicial(), true); // guarda o idioma resolvido: a 404 e os outros jogos da Code Fauna abrem no mesmo
  aplicarAjustes();
  matchMedia('(prefers-reduced-motion: reduce)').addEventListener?.('change', aplicarAjustes);
  await baixar();
  addEventListener('hashchange', rota);
  iniciarMetricas();
  rota();
  if (!E.armazenamentoOk()) anunciar(t('semArmazenamento'));
  const aoMudarConta = () => { if (!document.body.classList.contains('em-foco')) rota(); else montarTopo(); };
  // Chegou progresso da conta ou de outra aba: a tela não é refeita por baixo de quem está respondendo, escrevendo ou navegando nela.
  let quem = usuario()?.id;
  const semAtrapalhar = () => {
    const trocou = quem !== usuario()?.id, foco = document.activeElement, campos = 'input, textarea, select, [contenteditable="true"]';
    quem = usuario()?.id;
    const ocupada = raiz.contains(foco) && (trocou ? foco.matches(campos) : foco !== raiz && !foco.matches('h1'));
    if (ocupada || (!trocou && (!telaDeConsulta() || raiz.querySelector('input[type="text"], textarea, [contenteditable="true"]')))) { montarTopo(); return; }
    const y = scrollY; aoMudarConta(); if (!trocou) scrollTo(0, y);
  };
  E.quandoVierDeFora(() => { aplicarAjustes(); semAtrapalhar(); });
  iniciarConta(semAtrapalhar);
}
iniciar();
