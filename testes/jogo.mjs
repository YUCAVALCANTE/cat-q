// Joga o Cat.q inteiro pela interface, no Chromium: as 36 missões em ordem (cada tipo de exercício, com o Python rodando de verdade),
// erra de propósito para ver o retorno, usa as dicas, confere a planta, o caderno, a oficina livre, os selos, a revisão, o "Já sei um pouco",
// os dois caminhos do projeto final e o certificado; também inglês, celular e falhas de rede. As partes rodam ao mesmo tempo, cada uma no seu navegador limpo.
// Uso: node testes/jogo.mjs http://localhost:8765/ [parte: inicio, ala1, ala2, ala3, ala4, projeto, telas, rede]
import { createRequire } from 'module';
import { C, CHAVE, jogarMissao, fazerProjeto, responder, botao, cdn } from './ajudante.mjs';
const { chromium } = createRequire(import.meta.url)('playwright');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/'), SO = process.argv[3];
let falhas = 0, oks = 0;
const ok = (c, m) => { if (c) oks++; else { falhas++; console.log('  FALHOU:', m); } };
const erros = [], tipos = new Set(), b = await chromium.launch();
const feita = (dias = 0) => ({ etapas: { 0: { pista: 0, demo: false } }, transf: null, concluida: true, concluidaEm: Date.now() - dias * 86400000, passo: 0, previsoes: {}, erros: [] });
const ate = (q, dias) => ({ v: 1, missoes: Object.fromEntries(C.ordem.slice(0, q).map(id => [id, feita(dias)])) });
// página nova, com o progresso pedido
async function abrir(estado, op = {}, cair = false) {
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, locale: 'pt-BR', ...op }); await cdn(ctx, { cair });
  if (estado) await ctx.addInitScript(([k, e]) => { if (!localStorage.getItem(k)) localStorage.setItem(k, e); }, [CHAVE, JSON.stringify(estado)]);
  const p = await ctx.newPage(); p.setDefaultTimeout(15000);
  p.on('pageerror', e => erros.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource|ERR_/.test(m.text())) erros.push(m.text()); });
  return p;
}
const lido = p => p.evaluate(k => JSON.parse(localStorage.getItem(k)), CHAVE);

const ala = n => async () => {
  const ids = C.mundos.filter(m => m.ato === n).flatMap(m => m.missoes), p = await abrir(ate(C.ordem.indexOf(ids[0])));
  await p.goto(BASE); await p.locator('.entrada h1').waitFor();
  for (const id of ids) {
    await jogarMissao(p, BASE, id, { aoExercicio: ex => tipos.add(ex.tipo) });
    ok((await p.locator('.fim h1').textContent()).length > 4, `${id} concluída`);
    ok(await botao(p, id === C.ordem.at(-1) ? 'Projeto final' : 'Próxima missão').count() === 1, `${id}: botão para seguir`);
  }
  const st = await lido(p); ok(ids.every(id => st.missoes[id]?.concluida), `ala ${n}: progresso salvo`); ok(st.xp > 200, `ala ${n}: XP (${st.xp})`);
};

const PARTES = {
  async inicio() {
    const p = await abrir(); await p.goto(BASE); await p.locator('.entrada h1').waitFor();
    ok(await p.locator('.sala').count() === 12, 'a planta tem as 12 salas'); ok(await p.locator('.sala.fechado').count() === 11, 'só a primeira sala aberta no começo');
    ok(await p.locator('.cupula:not(.aberta)').count() === 1, 'projeto final fechado no começo');
    ok(await p.locator('.voltar-cf[href="/code-fauna/"]').count() === 1, 'botão de voltar à Code Fauna no topo');
    ok(await p.locator('a[href="/code-fauna/privacidade/"]').count() === 1, 'link de privacidade no rodapé');
    await p.locator('.chave-listras').click(); ok(await p.locator('html.liso').count() === 1 && await p.locator('img[data-arte][src*="-liso"]').count() > 5, 'o botão do topo troca as listras por cores lisas'); await p.locator('.chave-listras').click();
    await p.goto(`${BASE}#/projeto`); await p.locator('main .papel h1').waitFor(); ok(/36/.test(await p.locator('main .papel').textContent()), 'o projeto fechado diz quanto falta');
    const m1 = C.missoes.m01a; await p.goto(`${BASE}#/missao/m01a`); await botao(p, 'Começar a missão').click();
    await botao(p, 'Verificar').click(); ok(await p.locator('.retorno.aviso').count() === 1, 'verificar sem responder avisa');
    await responder(p, m1.etapas[0], false); await botao(p, 'Verificar').click();
    ok(await p.locator('.retorno.nao, .retorno.aviso').count() === 1, 'resposta errada não passa'); ok((await p.locator('.balao').textContent()).length > 10, 'a Cat dá uma dica depois do erro');
    for (let i = 0; i < 3 && !await p.locator('.raciocinio').count(); i++) await p.locator('.piso-botoes .btn').first().click();
    ok(await p.locator('.foco-corpo .raciocinio .rac-tit').count() === 1 && (await p.locator('.raciocinio').textContent()).length > 40, 'a última dica mostra o raciocínio inteiro');
    await p.locator('.foco-fechar').click(); ok(await p.locator('dialog.sair-dialogo[open]').count() === 1, 'o ✕ no meio da missão pede confirmação');
    await p.locator('dialog.sair-dialogo button', { hasText: 'Continuar na missão' }).click();
    ok(await p.locator('dialog.sair-dialogo[open]').count() === 0 && /#\/missao\/m01a/.test(p.url()), 'continuar fecha o diálogo e fica na missão');
    // "Já sei um pouco" no celular libera a ala 2
    const q = await abrir(null, { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true }); await q.goto(`${BASE}#/diagnostico/2`);
    const ato2 = C.mundos.filter(m => m.ato === 2);
    for (const id of [0, 1, 2, 3].map(k => ato2[k % ato2.length].missoes[(k + Math.floor(k / ato2.length)) % 2])) { const ex = C.missoes[id].revisao[0]; await q.locator('.foco-corpo .fichas label').nth(ex.opcoes.findIndex(o => o.certa)).click(); await q.locator('.piso-botoes .btn').click(); }
    await q.goto(BASE); await q.locator('.entrada h1').waitFor(); ok(await q.locator('.sala a[href="#/mundo/4"]').count() === 1, 'diagnóstico liberou a ala 2');
    ok(await q.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'celular sem rolagem lateral');
    await q.goto(`${BASE}?lang=en`); await q.locator('.entrada h1').waitFor(); ok(/Start|Continue/.test(await q.locator('.entrada .btn').first().textContent()), 'inglês pelo ?lang=en'); ok(await q.evaluate(() => document.documentElement.lang) === 'en', 'lang="en" no html');
  },
  ala1: ala(1), ala2: ala(2), ala3: ala(3), ala4: ala(4),
  async projeto() {
    await Promise.all([0, 1].map(async qual => {
      const p = await abrir(ate(36)); await fazerProjeto(p, BASE, qual);
      ok((await p.locator('.foco-corpo h1').textContent()).includes('observatório está aberto'), `projeto (${C.projeto.caminhos[qual].id}) aprovado com as melhores respostas`);
      ok(/100 de 100/.test(await p.locator('.fim-xp').first().textContent()), 'nota 100'); ok((await p.locator('.nota-final pre').textContent()).length > 200, 'folheto da noite');
      if (qual) return;
      await p.goto(`${BASE}#/conquistas`); await p.locator('.selos').waitFor(); ok(await p.locator('.selos li.ganho').count() >= 4, `selos ganhos (${await p.locator('.selos li.ganho').count()})`);
      await p.goto(`${BASE}#/certificado`); await p.locator('.certificado').waitFor(); ok((await p.locator('.cert-texto').textContent()).includes('36 missões'), 'certificado com as 36 missões');
    }));
  },
  async telas() {
    const p = await abrir(ate(36, 2)); await p.goto(BASE); await p.locator('.entrada h1').waitFor();
    ok(await p.locator('.sala.pronto').count() === 12, 'as 12 salas acesas'); ok(await p.locator('.cupula.aberta').count() === 1, 'projeto final aberto');
    await p.goto(`${BASE}#/mundo/5`); await p.locator('.sumario li').first().waitFor(); ok(await p.locator('.sumario li.concluida').count() === 3, 'mundo 5 com as 3 missões concluídas');
    await p.goto(`${BASE}#/diario`); await p.locator('.regra-mundo').first().waitFor(); ok(await p.locator('.regra-mundo').count() === 12, 'caderno com as regras dos 12 mundos');
    await p.goto(`${BASE}#/revisao`); await p.locator('.foco-corpo h1').waitFor(); ok(await p.locator('.foco-corpo .fichas label').count() >= 3, 'revisão mostra uma ficha');
    // oficina livre: um circuito pronto, uma medida, os arquivos e o Python
    await p.goto(`${BASE}#/oficina`); await p.locator('#of-ex button').last().click(); ok(await p.locator('.oficina .cq-passos .cq-bt').count() > 1, 'o circuito pronto entra na bancada');
    await p.locator('.oficina .cq-mil').click(); ok(/1\.000 medidas/.test(await p.locator('.oficina .cq-comp').textContent()), 'mede mil vezes');
    for (const [nome, re] of [['Baixar em Python', /\.py$/], ['Baixar as medidas', /\.csv$/]]) { const [d] = await Promise.all([p.waitForEvent('download'), p.locator('.oficina button', { hasText: nome }).click()]); ok(re.test(d.suggestedFilename()), `${nome}: ${d.suggestedFilename()}`); }
    await p.locator('.of-fita button', { hasText: /^Rodar$/ }).click(); await p.locator('.of-fita .of-res', { hasText: /'00'|'11'/ }).waitFor({ timeout: 60000 }).then(() => ok(true), () => ok(false, 'o Python livre mostra as contagens'));
    for (const r of ['gata', 'fontes']) { await p.goto(`${BASE}#/${r}`); await p.locator('.papel h1').waitFor(); ok(await p.locator('.papel a[href^="https://"]').count() >= 4, `${r}: página com fontes`); }
  },
  async rede() {
    const id = C.ordem.find(i => C.missoes[i].etapas[0].tipo === 'codigo' || C.missoes[i].etapas[1].tipo === 'codigo'), k = C.missoes[id].etapas.findIndex(x => x.tipo === 'codigo') + 1, st = ate(C.ordem.indexOf(id)); st.missoes[id] = { etapas: {}, previsoes: {}, erros: [], passo: k };
    await Promise.all([
      (async () => { // mexer no código enquanto o Python ainda roda: vale o que está escrito, não o resultado velho
        const g = await abrir(st); g.setDefaultTimeout(60000); await g.goto(`${BASE}#/missao/${id}`); await g.locator('.cd-rodar').waitFor(); await botao(g, 'Verificar').click(); await responder(g, C.missoes[id].etapas[k - 1]);
        ok(await g.locator('.retorno.ok').waitFor().then(() => true, () => false), 'código mudado durante a execução: confere o texto de agora'); })(),
      (async () => { const g = await abrir(st, {}, true); g.setDefaultTimeout(30000); await g.goto(`${BASE}#/missao/${id}`); await g.locator('.cd-rodar').click();
        ok(await g.locator('.cd-estado button').waitFor().then(() => true, () => false), 'sem o Python, avisa e oferece tentar de novo'); })(),
      (async () => { const f = await abrir(); let cai = true; await f.route('**/conteudo/jogo.json*', r => cai ? r.abort() : r.continue()); await f.goto(BASE); await f.locator('.erro-carga').waitFor(); cai = false; await f.locator('.erro-carga button').click();
        ok(await f.locator('.sala').first().waitFor({ timeout: 5000 }).then(() => true, () => false), 'tentar de novo carrega o jogo'); })()]);
  },
};
const quais = SO ? [SO] : Object.keys(PARTES);
await Promise.all(quais.map(n => PARTES[n]().catch(e => { falhas++; console.log(`  FALHOU (${n}):`, e.message.split('\n').slice(0, 4).join(' ')); })));
if (!SO) ok(['escolha', 'multipla', 'classificar', 'ordenar', 'cacar', 'circuito', 'manchete', 'bancada', 'codigo', 'numero'].every(t => tipos.has(t)), `todos os tipos jogados (${[...tipos].join(', ')})`);
ok(!erros.length, 'sem erros de JavaScript: ' + [...new Set(erros)].join(' | '));
await b.close();
console.log(`jogo: ${oks} verificações certas, ${falhas} falhas`);
process.exit(falhas ? 1 : 0);
