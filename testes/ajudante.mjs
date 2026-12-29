// Ajudante dos testes do Cat.q: responde cada tipo de exercício pela interface, usando a resposta certa do conteúdo.
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { distribuicao } from '../js/jogo/quantica.js';
export const RAIZ = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
export const C = JSON.parse(fs.readFileSync(path.join(RAIZ, 'conteudo/jogo.json'), 'utf8'));
const tx = (o, l = 'pt') => typeof o === 'string' ? o : o[l];
const limpa = s => s.replace(/\*\*/g, '').replace(/\s+/g, ' ').trim();

// monta a solução tocando nas peças: tira o que sobra do circuito inicial e põe o resto na ordem
async function montarCircuito(p, corpo, ex) {
  const ini = ex.inicial || [], sol = ex.solucao, fixos = ex.fixos || 0; let k = fixos; while (k < ini.length && ini[k] === sol[k]) k++;
  for (let i = ini.length; i > k; i--) { await corpo.locator('.cq-passos .cq-bt:not(.fixo)').last().click(); await corpo.locator('.cq-mover button', { hasText: 'Tirar' }).click(); }
  for (const o of sol.slice(k)) await corpo.locator('.cq-portas button').nth(ex.portas.indexOf(o)).click();
}

export async function responder(p, ex, certo = true) {
  const corpo = p.locator('.foco-corpo');
  if (ex.tipo === 'escolha') {
    const i = ex.opcoes.findIndex(o => o.certa === certo);
    await corpo.locator('.fichas label').nth(i).click();
  } else if (ex.tipo === 'multipla') {
    for (const [i, o] of ex.opcoes.entries()) if (o.certa) await corpo.locator('.fichas label').nth(i).click();
  } else if (ex.tipo === 'classificar') {
    for (const [i, it] of ex.itens.entries()) {
      let k = ex.categorias.findIndex(c => c.id === it.cat);
      if (!certo && i === 0) k = (k + 1) % ex.categorias.length; // erra de propósito o primeiro item
      await corpo.locator('fieldset.item-cl').nth(i).locator('.gaveta-op').nth(k).click();
    }
  } else if (ex.tipo === 'ordenar') {
    const certos = ex.itens.map(o => limpa(tx(o)));
    for (let pos = 0; pos < certos.length; pos++) {
      for (let g = 0; g < 20; g++) {
        const atuais = (await corpo.locator('.ord-item .ft').allTextContents()).map(limpa);
        const onde = atuais.indexOf(certos[pos]);
        if (onde === pos) break;
        await corpo.locator('.ord-item').nth(onde).locator('.ord-btn').first().click();
      }
    }
  } else if (ex.tipo === 'cacar') {
    const marcas = corpo.locator('.df-cacar input'), txt = ex.linhas.map(l => typeof l === 'string' ? l : l.pt), dif = txt.some(l => /^[+-]/.test(l) && !l.startsWith('--')), muda = txt.map((l, i) => [l, i]).filter(([l]) => dif ? /^[+-]/.test(l) : l.trim()).map(([, i]) => i);
    for (const i of certo ? ex.alvos : [muda.find(i => !ex.alvos.includes(i))]) await marcas.nth(muda.indexOf(i)).check();
  } else if (ex.tipo === 'circuito') {
    // desenha o histograma nas barras (a soma tem de dar 100); errado = tudo no resultado menos provável, ou o circuito inicial medido como está
    const prev = ex.modo === 'prever'; if (!prev && certo) await montarCircuito(p, corpo, ex);
    const D = distribuicao(ex.n, prev ? ex.inicial : certo ? ex.solucao : ex.inicial || [], ex.ruido), alvo = D.map(x => Math.round(x * 100)); alvo[alvo.indexOf(Math.max(...alvo))] += 100 - alvo.reduce((x, y) => x + y, 0);
    const barras = prev && !certo ? D.map((_, i) => i === D.indexOf(Math.min(...D)) ? 100 : 0) : alvo;
    for (const v of [0, 1]) for (const [i, x] of barras.entries()) await corpo.locator('.hist input[type=range]').nth(i).evaluate((e, x) => { e.value = x; e.dispatchEvent(new Event('input', { bubbles: true })); }, v ? x : 0);
    if (!prev) await corpo.locator('.cq-mil').click();
  } else if (ex.tipo === 'manchete') {
    let base = 0; for (const [k, c] of ex.campos.entries()) { const i = c.opcoes.findIndex(o => o.certa); await corpo.locator('.manchete label').nth(base + (certo || k ? i : (i + 1) % c.opcoes.length)).click(); base += c.opcoes.length; }
  } else if (ex.tipo === 'bancada') {
    // prevê, escolhe e roda cada configuração da solução, como uma pessoa
    if (ex.prever) { const pv = corpo.locator('.prever input').first(); if (await pv.isEnabled()) await corpo.locator('.prever input').nth(ex.prever.certa).check(); }
    for (const v of certo ? ex.solucao : ex.solucao.slice(0, 1)) {
      for (const [k, c] of ex.campos.entries()) if (v[c.id] !== undefined) await corpo.locator('.ms-campo:not(.prever)').nth(k).locator('input').nth(c.ops.findIndex(o => o.v === v[c.id])).check();
      await corpo.locator('.ms-soltar').click();
      await p.waitForFunction(() => { const b = document.querySelector('.foco-corpo .ms-soltar'); return b && !b.disabled && document.querySelector('.foco-corpo .bc-tab'); }, null, { timeout: 60000 });
    }
  } else if (ex.tipo === 'codigo') {
    await corpo.locator('.ed-area').fill(tx(certo ? ex.solucao : ex.inicial, await p.evaluate(() => document.documentElement.lang === 'en' ? 'en' : 'pt')));
  } else if (ex.tipo === 'numero') {
    await corpo.locator('input.num-campo').fill(String(ex.resposta).replace('.', ','));
  } else throw new Error('tipo ' + ex.tipo);
}

// Pyodide: no CI vem do CDN; sem acesso ao CDN, PYODIDE=/pasta/do/pacote serve os mesmos arquivos do npm. cair: simula a internet fora.
export async function cdn(ctx, { cair = false } = {}) {
  const pasta = process.env.PYODIDE;
  if (!cair && !pasta) return;
  await ctx.route('https://cdn.jsdelivr.net/**', r => {
    const f = !cair && path.join(pasta, new URL(r.request().url()).pathname.split('/').pop());
    if (!f || !fs.existsSync(f)) return r.abort();
    const tipo = { js: 'text/javascript', wasm: 'application/wasm', json: 'application/json' }[f.split('.').pop()] || 'application/octet-stream';
    return r.fulfill({ path: f, contentType: tipo, headers: { 'access-control-allow-origin': '*' } });
  });
}

export const CHAVE = 'cat-q:v1';
export const botao = (p, nome) => p.locator('.piso-botoes .btn', { hasText: nome });

// Joga uma missão inteira; devolve a página na tela de fim
export async function jogarMissao(p, base, id, { aoExercicio } = {}) {
  const mi = C.missoes[id];
  // começa do início da missão (sem retomar de onde parou) e recarrega a página
  await p.evaluate(([m, k]) => { try { const e = JSON.parse(localStorage.getItem(k)); if (e?.missoes?.[m]) { e.missoes[m].passo = 0; localStorage.setItem(k, JSON.stringify(e)); } } catch { /* nada */ } }, [id, CHAVE]).catch(() => {});
  await p.goto(`${base}?m=${id}#/missao/${id}`);
  await botao(p, 'Começar a missão').click();
  for (const [k, ex] of [...mi.etapas, mi.transf].entries()) {
    await p.locator('.foco-corpo h1').waitFor();
    if (aoExercicio) await aoExercicio(ex, k);
    await responder(p, ex);
    await botao(p, 'Verificar').click();
    await p.locator('.retorno.ok').waitFor({ timeout: 60000 }).catch(async () => {
      throw new Error(`${id} exercício ${k + 1} (${ex.tipo}) não ficou certo: ${await p.locator('.retorno').textContent().catch(() => '')}`);
    });
    await botao(p, 'Seguir').click();
  }
  await botao(p, 'Anotar e concluir').click();
  await p.locator('.fim').waitFor();
}

export async function fazerProjeto(p, base, qual = 0) {
  const K = C.projeto.caminhos[qual];
  await p.goto(`${base}#/projeto`);
  await p.locator('.pf-caminho').nth(qual).click();
  await botao(p, 'Começar').click();
  for (const d of K.decisoes) {
    await p.locator('.foco-corpo h1').waitFor();
    const tema = await p.locator('.foco-corpo .kicker').first().textContent();
    if (d.lab) {
      await responder(p, { ...d.lab, enunciado: d.enunciado });
      await botao(p, 'Registrar').click();
      await p.waitForFunction(t => document.querySelector('.foco-corpo .kicker')?.textContent !== t, tema, { timeout: 60000 });
      continue;
    }
    const melhor = d.opcoes.reduce((m, o, i) => o.pontos > d.opcoes[m].pontos ? i : m, 0);
    await p.locator('.foco-corpo .fichas label').nth(melhor).click();
    await botao(p, 'Registrar').click();
  }
  await p.locator('.parecer').waitFor();
}
