// Segurança visual: as listras do Cat.q são largas e paradas, e nunca tomam a tela.
// Referência: ITU-R BT.1702-3 e WCAG (padrão regular com mais de cinco pares de listras claras e escuras, diferença de 20 cd/m² ou mais,
// parado, não pode passar de 40% da tela). A conta inclui botões e fichas repetidos, então erra para mais. É uma triagem automática, não um laudo.
// Mede cada dobra das telas com mais arte, no computador e no celular. Uso: node testes/padroes.mjs http://localhost:8765/ [--ver]
import { createRequire } from 'module';
import { C, CHAVE, cdn } from './ajudante.mjs';
const { chromium } = createRequire(import.meta.url)('playwright');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/'), ver = process.argv.includes('--ver'), TETO = .4;
const feitas = JSON.stringify({ v: 1, missoes: Object.fromEntries(C.ordem.map(id => [id, { etapas: {}, concluida: true, concluidaEm: Date.now(), passo: 0, previsoes: {}, erros: [] }])) });
// roda na página de medida: a parte da imagem coberta por mais de cinco pares claro-escuro seguidos, na linha ou na coluna
const medir = async png => {
  const i = new Image(); i.src = `data:image/png;base64,${png}`; await i.decode(); const E = 3, L = Math.round(i.width / E), A = Math.round(i.height / E), c = document.createElement('canvas'); c.width = L; c.height = A;
  const g = c.getContext('2d'); g.imageSmoothingQuality = 'high'; g.drawImage(i, 0, 0, L, A); const d = g.getImageData(0, 0, L, A).data, lin = v => (v /= 255) <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4;
  const Y = new Float32Array(L * A); for (let k = 0; k < Y.length; k++) Y[k] = .2126 * lin(d[k * 4]) + .7152 * lin(d[k * 4 + 1]) + .0722 * lin(d[k * 4 + 2]);
  const J = 50, pares = (x0, y0, dx, dy) => { let a = 9, b = 0; for (let k = -J; k <= J; k++) { const x = x0 + k * dx, y = y0 + k * dy; if (x < 0 || y < 0 || x >= L || y >= A) continue; const v = Y[y * L + x]; a = Math.min(a, v); b = Math.max(b, v); }
    if (b - a < .1) return 0; const m = (a + b) / 2, f = (b - a) * .15; let lado = 0, t = 0; for (let k = -J; k <= J; k++) { const x = x0 + k * dx, y = y0 + k * dy; if (x < 0 || y < 0 || x >= L || y >= A) continue; const v = Y[y * L + x], s = v > m + f ? 1 : v < m - f ? -1 : 0; if (s && s !== lado) { if (lado) t++; lado = s; } } return t / 2; };
  let n = 0, t = 0; for (let y = 4; y < A; y += 8) for (let x = 4; x < L; x += 8) { t++; if (Math.max(pares(x, y, 1, 0), pares(x, y, 0, 1)) > 5) n++; } return n / t;
};
const b = await chromium.launch(), reg = await (await b.newContext()).newPage(), ruins = []; let n = 0, pior = [0, ''];
await Promise.all([['computador', { viewport: { width: 1366, height: 768 } }], ['celular', { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true }]].map(async ([rot, op]) => {
  const ctx = await b.newContext({ bypassCSP: true, locale: 'pt-BR', reducedMotion: 'reduce', ...op }); await cdn(ctx); await ctx.addInitScript(([k, e]) => localStorage.setItem(k, e), [CHAVE, feitas]); const p = await ctx.newPage();
  for (const r of ['#/', '#/mundo/3', '#/mundo/5', '#/mundo/8', '#/mundo/12', '#/missao/m07a', '#/conquistas', '#/oficina', '#/projeto', 'ementa/']) {
    await p.goto('about:blank'); await p.goto(BASE + r); await p.locator('h1').first().waitFor(); await p.addStyleTag({ content: '*, *::placeholder { color: transparent !important; text-decoration-color: transparent !important; }' }); await p.waitForTimeout(350); // linhas de texto não são o padrão que se mede
    const alt = await p.evaluate(() => document.documentElement.scrollHeight), passo = op.viewport.height;
    for (let y = 0, k = 0; y < alt && k < 9; y += passo, k++) { await p.evaluate(y => scrollTo(0, y), y); await p.waitForTimeout(90); const v = await reg.evaluate(medir, (await p.screenshot()).toString('base64')); n++; const nome = `${rot} ${r} dobra ${k + 1}`;
      if (ver) console.log(`${(v * 100).toFixed(1)}%  ${nome}`); if (v > pior[0]) pior = [v, nome]; if (v > TETO) ruins.push(`${nome}: ${(v * 100).toFixed(0)}% da tela em padrão regular`); }
  }
}));
await b.close(); console.log(`${n} telas medidas; a maior área de padrão regular foi ${(pior[0] * 100).toFixed(1)}% (${pior[1]}); teto ${TETO * 100}%`);
if (ruins.length) { console.log('FALHOU:\n  ' + ruins.join('\n  ')); process.exit(1); }
console.log('ok: nenhuma tela passa do teto');
