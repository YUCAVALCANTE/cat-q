// Cat.q: os sons do jogo, calculados na hora com Web Audio, sem nenhum arquivo. Duas ondas que entram em acordo ou brigam.
// Dois controles nos ajustes: os sons do jogo e a voz do bicho. Nada toca antes do primeiro toque da pessoa.
let ligado = true, voz = true, a = null, ultimo = 0;
export const somLigado = () => ligado;
export const vozLigada = () => voz;
export function ligarSons(sons, bicho) { ligado = !!sons; voz = !!bicho; }

const mesa = (a, saida) => {
  const tom = (f, t, d, v, tipo = 'sine', { ate = f, ataque = 0.006, meio = 0 } = {}) => {
    const o = a.createOscillator(), g = a.createGain(); o.type = tipo; o.frequency.setValueAtTime(f, t);
    if (meio) o.frequency.exponentialRampToValueAtTime(meio, t + d * 0.4);
    o.frequency.exponentialRampToValueAtTime(ate, t + d);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    o.connect(g).connect(saida); o.start(t); o.stop(t + d + 0.03);
  };
  const sopro = (t, d, v, f, { ate = f, q = 1, ataque = 0.01, tipo = 'bandpass' } = {}) => {
    const n = Math.ceil(a.sampleRate * d), b = a.createBuffer(1, n, a.sampleRate), x = b.getChannelData(0); for (let i = 0; i < n; i++) x[i] = Math.random() * 2 - 1;
    const s = a.createBufferSource(), k = a.createBiquadFilter(), g = a.createGain(); s.buffer = b; k.type = tipo; k.Q.value = q; k.frequency.setValueAtTime(f, t); k.frequency.exponentialRampToValueAtTime(ate, t + d);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    s.connect(k).connect(g).connect(saida); s.start(t);
  };
  const voz = (t, d, v, alt, formas, { tremor = 0, q = 5, ataque = 0.04, solta = 0.35, tipo = 'sawtooth', ar = 0 } = {}) => {
    const o = a.createOscillator(), g = a.createGain(), linha = (p, L) => L.forEach((x, i) => i ? p.linearRampToValueAtTime(x, t + d * i / (L.length - 1)) : p.setValueAtTime(x, t));
    o.type = tipo; linha(o.frequency, alt.length > 1 ? alt : [alt[0], alt[0]]);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.setValueAtTime(v, t + Math.max(ataque, d * (1 - solta))); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    let fim = g; if (tremor) { const m = a.createGain(), l = a.createOscillator(), p = a.createGain(); m.gain.value = 0.55; p.gain.value = 0.45; l.frequency.value = tremor; l.connect(p).connect(m.gain); g.connect(m); fim = m; l.start(t); l.stop(t + d); }
    formas.forEach(([L, w]) => { const k = a.createBiquadFilter(), z = a.createGain(); k.type = 'bandpass'; k.Q.value = q; linha(k.frequency, L.length > 1 ? L : [L[0], L[0]]); z.gain.value = w; o.connect(k).connect(z).connect(g); if (ar) sopro(t, d, v * w * ar, L[0], { ate: L.at(-1), q, ataque }); });
    fim.connect(saida); o.start(t); o.stop(t + d + 0.05);
  };
  return { tom, sopro, voz, a, saida };
};
const VOLUME = {certo: 0.3, erro: 0.51, pagina: 0.44, fim: 0.33, bicho: 0.46};
const SONS = {
  pagina: ({ voz, sopro }, t) => { voz(t, .42, .8, [150, 165, 230], [[[420, 520, 700], 1], [[1300, 1500, 1800], .35]], { tremor: 26, q: 3, ataque: .04, solta: .3, ar: .5 }); sopro(t, .38, .25, 500, { ate: 900, q: .8, ataque: .05 }); return .5; },
  certo: ({ tom }, t) => { tom(660, t, 1, 0.24); tom(672, t, 1, 0.24, 'sine', { ate: 660 }); tom(990, t + 0.14, 1, 0.16); tom(1002, t + 0.14, 1, 0.16, 'sine', { ate: 990 }); tom(1980, t + 0.14, 0.3, 0.05); return 1.2; },
  erro: ({ tom }, t) => { tom(311, t, 0.55, 0.34, 'triangle'); tom(330, t, 0.55, 0.34, 'triangle'); return 0.6; },
  fim: ({ tom }, t) => { [330, 495, 660, 825, 990, 1320].forEach((f, i) => { tom(f, t + i * 0.12, 1.5, 0.13); tom(f * 1.012, t + i * 0.12, 1.5, 0.13, 'sine', { ate: f }); }); return 2.2; },
  // um miado curto (a boca abre e fecha) e um pouco de ronrom
  bicho: ({ a, saida, sopro }, t) => {
    const o = a.createOscillator(), g = a.createGain(), d = 0.62; o.type = 'sawtooth';
    o.frequency.setValueAtTime(470, t); o.frequency.linearRampToValueAtTime(690, t + 0.2); o.frequency.linearRampToValueAtTime(430, t + d);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(0.7, t + 0.09); g.gain.setValueAtTime(0.7, t + 0.3); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    [[480, 1050, 520, 1], [2300, 1700, 950, 0.55], [3300, 2900, 2500, 0.16]].forEach(([i, m, f, v]) => { const k = a.createBiquadFilter(), q = a.createGain(); k.type = 'bandpass'; k.Q.value = 5; k.frequency.setValueAtTime(i, t); k.frequency.linearRampToValueAtTime(m, t + 0.24); k.frequency.linearRampToValueAtTime(f, t + d); q.gain.value = v; o.connect(k).connect(q).connect(g); });
    g.connect(saida); o.start(t); o.stop(t + d + 0.05);
    for (let i = 0; i < 34; i++) { const fora = i > 16; sopro(t + 0.85 + i * 0.04 + (fora ? 0.1 : 0), 0.036, 0.75 * Math.sin(Math.PI * ((i % 17) + 1) / 18), fora ? 230 : 320, { q: 0.9, ataque: 0.008, tipo: 'lowpass' }); }
    return 2.4;
  },
  
};
function tocar(nome) {
  if (document.hidden || (navigator.userActivation && !navigator.userActivation.hasBeenActive)) return;
  try {
    a ||= new (window.AudioContext || window.webkitAudioContext)();
    if (a.state === 'suspended') a.resume();
    const g = a.createGain(); g.gain.value = VOLUME[nome]; g.connect(a.destination);
    SONS[nome](mesa(a, g), a.currentTime + 0.02);
  } catch { /* sem áudio, sem problema */ }
}
// dois sons no mesmo instante viram um só
function efeito(nome) {
  if (!ligado || performance.now() - ultimo < 250) return;
  ultimo = performance.now(); tocar(nome);
}
export const som = { certo: () => efeito('certo'), erro: () => efeito('erro'), pagina: () => efeito('pagina'), fim: () => efeito('fim') };
let falou = 0;
export function vozDoBicho() {
  if (!voz || performance.now() - falou < 900) return;
  falou = performance.now(); tocar('bicho');
}
