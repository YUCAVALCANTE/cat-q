// Cat.q: a oficina livre. Duas mesas, sem nota: montar qualquer circuito de até 10 linhas (com ruído, se quiser) e escrever Python na forma do Qiskit.
// Tudo roda no aparelho. O circuito sai como código do Qiskit e as medidas saem em CSV.
import { t, L, getLang } from './i18n.js';
import { h, img, limpar, rodape, anunciar } from './ui.js';
import { catViva } from './mascote.js';
import { circuito, descricao, PORTAS } from './circuito.js';
import { emQiskit, rotulo } from './quantica.js';
import { criarEditor } from './editor.js';
import { rodar, parar } from './python.js';
import { quadroSaida } from './quadros.js';
import * as E from './estado.js';

const botao = (rot, cls, fn) => h('button', { type: 'button', class: `btn ${cls}`, onclick: fn }, rot);
export function baixar(nome, texto, tipo) { const a = h('a', { href: URL.createObjectURL(new Blob([texto], { type: tipo })), download: nome }); document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); E.ajustar('oficina', 1); }
const EXEMPLOS = () => [
  [L('Moeda honesta', 'Fair coin'), 1, ['H 0']], [L('A moeda jogada duas vezes', 'The coin tossed twice'), 1, ['H 0', 'H 0']], [L('Par emaranhado', 'Entangled pair'), 2, ['H 0', 'CX 0 1']],
  [L('Cinco linhas que combinam', 'Five lines that agree'), 5, ['H 0', 'CX 0 1', 'CX 1 2', 'CX 2 3', 'CX 3 4']], [L('Uma porta entre quatro', 'One door in four'), 2, ['H 0', 'H 1', 'CZ 0 1', 'H 0', 'H 1', 'X 0', 'X 1', 'CZ 0 1', 'X 0', 'X 1', 'H 0', 'H 1']]];
const PADRAO = ['X', 'H', 'Z', 'S', 'T', 'RY30', 'RY45', 'RY60', 'RY90', 'M'], DUPLAS = ['CX', 'CZ', 'SWAP'];

function mesaCircuito() {
  let n = 2, ops = ['H 0', 'CX 0 1'], ruido = 0, b = null;
  const lugar = h('div', {}), saida = h('div', { class: 'acoes' });
  // um controle da bancada: fichas lado a lado, uma apertada
  const sel = (id, rot, v, ops_, fn) => { const bs = ops_.map(([x, tx_]) => h('button', { type: 'button', class: 'of-ficha', 'aria-pressed': String(x === v), onclick: () => { bs.forEach((b_, i) => b_.setAttribute('aria-pressed', String(ops_[i][0] === x))); fn(x); document.getElementById(id)?.querySelector('[aria-pressed=true]')?.focus({ preventScroll: true }); } }, tx_)); return h('div', { class: 'of-campo', id, role: 'group', 'aria-labelledby': `${id}-r` }, h('span', { class: 'of-rot', id: `${id}-r` }, rot), h('span', { class: 'of-fichas' }, bs)); };
  const campos = h('div', { class: 'of-campos' }), paleta = h('div', { class: 'of-paleta' });
  let alvo = 0, ctr = 1;
  function montarPaleta() {
    const linhas = Array.from({ length: n }, (_, i) => [i, `q${i}`]); alvo = Math.min(alvo, n - 1); if (ctr >= n || ctr === alvo) ctr = linhas.map(x => x[0]).find(x => x !== alvo) ?? 0;
    const porta = (g, op) => h('button', { type: 'button', class: 'cq-porta', title: descricao(g), 'aria-label': `${L('Pôr', 'Add')} ${/^RY/.test(g) ? `R${g.slice(2)}` : g}: ${descricao(g)}`, onclick: () => b.por(op()) }, h('b', { class: `porta p-${g[0]}`, 'aria-hidden': 'true' }, PORTAS[g]?.[0] || `R${g.slice(2)}`));
    limpar(paleta).append(h('p', { class: 'q-tit' }, L('Portas', 'Gates')), h('div', { class: 'of-linha' }, sel('of-alvo', L('Na linha', 'On line'), alvo, linhas, v => { alvo = v; montarPaleta(); }), h('div', { class: 'cq-portas' }, PADRAO.filter(g => g !== 'M' || n < 5).map(g => porta(g, () => `${g} ${alvo}`)))),
      n > 1 ? h('div', { class: 'of-linha' }, sel('of-ctr', L('Com controle em', 'With control on'), ctr, linhas.filter(x => x[0] !== alvo), v => { ctr = v; }), h('div', { class: 'cq-portas' }, DUPLAS.map(g => porta(g, () => `${g} ${ctr} ${alvo}`)))) : null,
      h('p', { class: 'small cq-dica' }, L('A porta entra no fim, ou depois do passo escolhido. Toque num passo para mover ou tirar.', 'The gate goes at the end, or after the chosen step. Tap a step to move or remove it.')));
  }
  function montar() {
    if (n > 4) ruido = 0;
    b = circuito({ modo: 'livre', n, inicial: ops, max: 24, ruido: ruido ? { p: ruido / 100, e: 0 } : null, semente: 13 });
    limpar(campos).append(sel('of-ex', L('Começar de um circuito pronto', 'Start from a ready-made circuit'), EXEMPLOS().findIndex(x => x[1] === n && x[2].join() === ops.join()), EXEMPLOS().map((x, i) => [i, x[0]]), i => { const x = EXEMPLOS()[i]; n = x[1]; ops = [...x[2]]; montar(); }),
      sel('of-n', L('Linhas', 'Lines'), n, Array.from({ length: 10 }, (_, i) => [i + 1, String(i + 1)]), v => { ops = b.valores().filter(o => o.split(' ').slice(1).every(q => +q < v) && (v < 5 || o[0] !== 'M')); n = v; montar(); }),
      n < 5 ? sel('of-r', L('Ruído por porta', 'Noise per gate'), ruido, [[0, L('nenhum', 'none')], [1, '1%'], [5, '5%'], [10, '10%']], v => { ruido = v; ops = b.valores(); montar(); }) : h('p', { class: 'small' }, L('Com 5 linhas ou mais, sem ruído e sem medida no meio: a conta ficaria pesada para o aparelho.', 'With 5 lines or more, no noise and no mid-circuit measurement: the sums would be heavy for your device.')));
    montarPaleta();
    limpar(lugar).append(b.el);
    limpar(saida).append(b.recomecar, botao(L('Tirar tudo', 'Remove everything'), 'vazado', () => b.definir([])),
      botao(L('Baixar em Python (Qiskit)', 'Download as Python (Qiskit)'), 'vazado', () => { baixar('cat-q-circuito.py', emQiskit(n, b.valores(), 1000, L('Circuito da oficina do Cat.q', 'Circuit from the Cat.q workshop')), 'text/x-python;charset=utf-8'); anunciar(L('Código baixado.', 'Code downloaded.')); }),
      botao(L('Baixar as medidas (CSV)', 'Download the measurements (CSV)'), 'vazado', () => { const a = b.atual(); if (!a.vezes) { anunciar(L('Meça primeiro.', 'Measure first.')); b.el.querySelector('.cq-mil').focus(); return; } baixar('cat-q-medidas.csv', `\ufeff${L('resultado,vezes', 'result,count')}\r\n${a.cont.map((c, i) => [c, i]).filter(x => x[0]).map(([c, i]) => `"${rotulo(i, n)}",${c}`).join('\r\n')}\r\n`, 'text/csv;charset=utf-8'); anunciar(L('Medidas baixadas.', 'Measurements downloaded.')); }));
  }
  montar();
  return h('section', { class: 'of-mesa of-bancada', 'aria-labelledby': 'of-1' }, h('h2', { id: 'of-1' }, L('Montar um circuito', 'Build a circuit')), h('p', {}, L('Até 10 linhas e 24 portas. O sorteio usa sempre a semente 13, para você repetir a mesma experiência.', 'Up to 10 lines and 24 gates. The draw always uses seed 13, so you can repeat the same experiment.')), campos, h('div', { class: 'of-tampo' }, paleta, lugar), saida);
}

const CODIGO = { pt: `from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)
qc.measure_all()

sampler = StatevectorSampler(seed=7)
contagens = sampler.run([qc], shots=1000).result()[0].data.meas.get_counts()
print(contagens)
`, en: `from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)
qc.measure_all()

sampler = StatevectorSampler(seed=7)
counts = sampler.run([qc], shots=1000).result()[0].data.meas.get_counts()
print(counts)
` };
function mesaPython() {
  const saida = h('div', { class: 'of-res', role: 'status' }), ed = criarEditor({ codigo: CODIGO[getLang()], rotulo: L('Editor de Python livre', 'Free Python editor') }); let rodando = false;
  const bt = botao(L('Rodar', 'Run'), 'tinta', async () => {
    if (rodando) { parar(); return; } rodando = true; bt.textContent = L('Parar', 'Stop'); limpar(saida).append(h('p', {}, L('Abrindo o Python (uns 10 MB, só na primeira vez)…', 'Opening Python (about 10 MB, first time only)…')));
    const r = await rodar({ codigo: ed.valor, casos: [{ antes: '', depois: '', espera: 'passa' }] }, () => limpar(saida).append(h('p', {}, L('Rodando…', 'Running…')))); rodando = false; bt.textContent = L('Rodar', 'Run');
    const c = r.casos?.[0], erro = r.semPython ? L('O Python não abriu. Confira a internet e tente de novo.', 'Python didn\'t open. Check your connection and try again.') : r.erro ? L('Parou antes de terminar.', 'It stopped before finishing.') : c?.estado === 'erro' || c?.estado === 'falhou' ? `${c.tipo}${c.linha ? L(`, linha ${c.linha}`, `, line ${c.linha}`) : ''}: ${c.msg}` : '';
    limpar(saida).append(erro ? h('p', { class: 'retorno aviso' }, erro) : null, r.saida ? quadroSaida(r.saida) : erro ? null : h('p', {}, L('Rodou sem escrever nada. Use print(…) para ver um valor.', 'It ran without printing anything. Use print(…) to see a value.')));
  });
  return h('section', { class: 'of-mesa of-fita', 'aria-labelledby': 'of-2' }, h('h2', { id: 'of-2' }, L('Escrever em Python', 'Write in Python')), h('p', {}, L('Aqui roda uma versão pequena do Qiskit, feita para este jogo: os mesmos nomes, só a parte que as missões usam. O arquivo baixado roda no Qiskit de verdade, no seu computador.', 'This runs a small version of Qiskit made for this game: the same names, only the part the missions use. The downloaded file runs on the real Qiskit, on your computer.')),
    h('div', { class: 'quadro q-editor' }, ed.el), h('div', { class: 'acoes' }, bt, botao(L('Baixar o arquivo (.py)', 'Download the file (.py)'), 'vazado', () => baixar('cat-q.py', `# pip install qiskit\n${ed.valor}`, 'text/x-python;charset=utf-8'))), saida);
}

export function telaOficina(raiz) {
  const vivo = catViva(); // a Cat fica na bancada e reage a cada medida
  const cabeca = h('div', { class: 'cena-cat' }, h('div', {}, h('h1', { tabindex: '-1' }, t('oficina')), h('p', { class: 'lead' }, L('Sem missão e sem nota. Monte, erre, meça e leve o código com você.', 'No mission and no score. Build, get it wrong, measure and take the code with you.'))), h('div', { class: 'cc-bicho', 'aria-hidden': 'true' }, vivo.el, img('mesa/oficina', 320, 320, { class: 'cc-mesa' })));
  raiz.addEventListener('click', e => { if (vivo.el.isConnected && e.target.closest('.cq-medir')) vivo.reagir('feliz'); });
  limpar(raiz).append(h('div', { class: 'pagina larga' }, h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')), h('article', { class: 'papel oficina' }, cabeca, mesaCircuito(), mesaPython()), rodape()));
  raiz.querySelector('h1').focus();
}
